#!/usr/bin/env python3
"""Validate the RFT-Riemann-Hypothesis research registry and source pins."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_STATUSES = {
    "ESTABLISHED_DEFINITION",
    "EXTERNAL_FORMALIZATION",
    "LEAN_CHECKED_LOCAL",
    "LEAN_CHECKED_IMPORTED",
    "HUMAN_RECONSTRUCTED",
    "EXACT_CERTIFICATE",
    "NUMERICALLY_REPRODUCED",
    "PROPOSED",
    "OPEN",
    "NOT_ESTABLISHED",
    "REFUTED",
}
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def validate_registry() -> list[str]:
    errors: list[str] = []
    claims_path = ROOT / "data" / "claims.json"
    pins_path = ROOT / "data" / "source-pins.json"

    try:
        registry = read_json(claims_path)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"Cannot read claims registry: {exc}"]

    claims = registry.get("claims")
    if registry.get("schema_version") != 1 or not isinstance(claims, list) or not claims:
        errors.append("claims.json must have schema_version 1 and a non-empty claims array")
        claims = []

    seen: set[str] = set()
    required = {"id", "title", "status", "scope", "sources", "source_revision", "open_obligations"}
    for index, claim in enumerate(claims):
        label = f"claims[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{label} must be an object")
            continue
        missing = required - claim.keys()
        if missing:
            errors.append(f"{label} is missing fields: {', '.join(sorted(missing))}")
            continue
        claim_id = claim["id"]
        if not isinstance(claim_id, str) or not claim_id.strip():
            errors.append(f"{label}.id must be a non-empty string")
        elif claim_id in seen:
            errors.append(f"duplicate claim id: {claim_id}")
        else:
            seen.add(claim_id)
        if claim["status"] not in ALLOWED_STATUSES:
            errors.append(f"{label} has unknown status: {claim['status']}")
        if not isinstance(claim["sources"], list) or not claim["sources"]:
            errors.append(f"{label}.sources must be a non-empty list")
        if not isinstance(claim["scope"], str) or not claim["scope"].strip():
            errors.append(f"{label}.scope must explain the evidence boundary")
        if not isinstance(claim["open_obligations"], list):
            errors.append(f"{label}.open_obligations must be a list")
        if claim["status"] == "EXTERNAL_FORMALIZATION":
            revision = claim["source_revision"]
            if not isinstance(revision, str) or not revision:
                errors.append(f"{label} external formalization must name a source revision")

    try:
        pins = read_json(pins_path)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return errors + [f"Cannot read source pins: {exc}"]

    external = pins.get("external_proof", {})
    for field in ("repository", "subdirectory", "lean_toolchain", "mathlib_repository", "handling"):
        if not external.get(field):
            errors.append(f"external_proof.{field} is required")
    for field in ("commit", "mathlib_commit"):
        if not SHA_RE.fullmatch(str(external.get(field, ""))):
            errors.append(f"external_proof.{field} must be a full 40-character commit SHA")

    additional = pins.get("additional_external_proofs", [])
    if not isinstance(additional, list) or not additional:
        errors.append("additional_external_proofs must contain the separately pinned OpenAI artifact")
        additional = []
    for index, item in enumerate(additional):
        label = f"additional_external_proofs[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label} must be an object")
            continue
        for field in ("repository", "subdirectory", "lean_toolchain", "mathlib_repository", "handling"):
            if not item.get(field):
                errors.append(f"{label}.{field} is required")
        for field in ("commit", "mathlib_commit"):
            if not SHA_RE.fullmatch(str(item.get(field, ""))):
                errors.append(f"{label}.{field} must be a full 40-character commit SHA")
        if item.get("handling") != "READ_ONLY_EXTERNAL_SOURCE":
            errors.append(f"{label} must remain a read-only external source")
        if item.get("local_reproduction_status") != "NOT_RUN":
            errors.append(f"{label} local reproduction status must remain NOT_RUN until reported")
    if additional:
        openai = additional[0]
        if openai.get("repository") != "openai/math":
            errors.append("the second external proof pin must identify openai/math")
        if openai.get("commit") != "0a7d702ba75db81ba09de7600adeefcd637588c1":
            errors.append("the OpenAI proof source commit differs from the audited immutable pin")
        if openai.get("lean_toolchain") != "leanprover/lean4:v4.34.1":
            errors.append("the OpenAI proof source must retain Lean v4.34.1")
        if openai.get("mathlib_commit") != "d13f23b723b8a846827a245b89c10fc7d3f11612":
            errors.append("the OpenAI proof source must retain its pinned Mathlib commit")

    programme = pins.get("programme_context")
    if not isinstance(programme, list) or len(programme) < 5:
        errors.append("programme_context must contain at least five pinned RFT-SIRM repositories")
    else:
        for index, item in enumerate(programme):
            if not isinstance(item, dict):
                errors.append(f"programme_context[{index}] must be an object")
                continue
            if not SHA_RE.fullmatch(str(item.get("commit", ""))):
                errors.append(f"programme_context[{index}] must use a full commit SHA")
            if item.get("purpose") != "methodological_context_only":
                errors.append(f"programme_context[{index}] must remain contextual, not a proof dependency")

    if external.get("handling") != "READ_ONLY_EXTERNAL_SOURCE":
        errors.append("external proof must remain explicitly read-only")
    if external.get("local_reproduction_status") != "NOT_RUN":
        errors.append("local reproduction status must not be promoted without a report")

    return errors


def validate_local_links() -> list[str]:
    errors: list[str] = []
    for markdown in ROOT.rglob("*.md"):
        if any(part.startswith(".") for part in markdown.relative_to(ROOT).parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            target = target.strip().strip("<>")
            if not target or target.startswith("#"):
                continue
            if target.startswith(("https://", "http://", "mailto:", "ftp://")):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            resolved = (markdown.parent / path_part).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{markdown.relative_to(ROOT)} links outside the repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{markdown.relative_to(ROOT)} has a missing local link: {target}")
    return errors


def validate_project() -> list[str]:
    errors = validate_registry()
    errors.extend(validate_local_links())
    required_files = [
        "README.md",
        "docs/NEXT_SESSION.md",
        "LICENSE",
        "NOTICE",
        "CITATION.cff",
        "CHARTER.md",
        "RH_STATEMENT.md",
        "CURRENT_STATUS.md",
        "METHODOLOGY.md",
        "CLAIMS_AND_EVIDENCE.md",
        "OPEN_PROBLEMS.md",
        "ROADMAP.md",
        "references/PINNED_SOURCES.md",
        "references/PROGRAMME_SOURCE_PINS.md",
        "proof_audit/FIVE_THEOREMS.md",
        "proof_audit/OPENAI_ERH.md",
        "criteria/README.md",
    ]
    for relative in required_files:
        if not (ROOT / relative).is_file():
            errors.append(f"required project file is missing: {relative}")
    return errors


def main() -> int:
    errors = validate_project()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Project registry, source pins, required documents, and local Markdown links: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
