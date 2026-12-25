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
    "WRITTEN_PROOF",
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
    try:
        registry = read_json(ROOT / "data" / "claims.json")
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
        pins = read_json(ROOT / "data" / "source-pins.json")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return errors + [f"Cannot read source pins: {exc}"]

    external = pins.get("external_proof", {})
    for field in ("repository", "subdirectory", "lean_toolchain", "mathlib_repository", "handling"):
        if not external.get(field):
            errors.append(f"external_proof.{field} is required")
    for field in ("commit", "mathlib_commit"):
        if not SHA_RE.fullmatch(str(external.get(field, ""))):
            errors.append(f"external_proof.{field} must be a full 40-character commit SHA")
    if external.get("handling") != "READ_ONLY_EXTERNAL_SOURCE":
        errors.append("Alpöge/Sernau source must remain explicitly read-only")
    if external.get("local_reproduction_status") != "NOT_RUN":
        errors.append("Alpöge/Sernau reproduction status must remain NOT_RUN until reported")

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

    maintenance = pins.get("upstream_maintenance_projects")
    if not isinstance(maintenance, list) or len(maintenance) != 1:
        errors.append("upstream_maintenance_projects must contain the pinned Lean community cleanup")
        maintenance = []
    for index, item in enumerate(maintenance):
        label = f"upstream_maintenance_projects[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label} must be an object")
            continue
        for field in ("repository", "lean_toolchain", "license", "based_on_repository", "purpose", "handling"):
            if not item.get(field):
                errors.append(f"{label}.{field} is required")
        for field in ("commit", "based_on_commit"):
            if not SHA_RE.fullmatch(str(item.get(field, ""))):
                errors.append(f"{label}.{field} must be a full 40-character commit SHA")
        if item.get("repository") != "leanprover-community/riemann-hypothesis":
            errors.append("the maintenance pin must identify the Lean community cleanup repository")
        if item.get("commit") != "cd181234705059a5719c24808d66945e79a23cab":
            errors.append("the Lean community maintenance commit differs from the audited pin")
        if item.get("lean_toolchain") != "leanprover/lean4:v4.38.0-rc2":
            errors.append("the Lean community maintenance toolchain differs from the audited pin")
        if item.get("based_on_repository") != "lsernau/grh-lean":
            errors.append("the maintenance lineage must identify the Sernau source repository")
        if item.get("based_on_commit") != "72fead102f663d5c7a407964a13dc0cf9d977207":
            errors.append("the maintenance lineage must point to the pinned Sernau source")
        if item.get("purpose") != "COMMUNITY_MAINTENANCE_OF_ALPOGE_SERNAU_PROOF":
            errors.append("the community cleanup must not be classified as an independent proof")
        if item.get("handling") != "READ_ONLY_EXTERNAL_SOURCE":
            errors.append("the community cleanup must remain a read-only reference")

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

    return errors


def markdown_without_code(content: str) -> str:
    """Remove fenced and inline code so only rendered Markdown is inspected."""
    kept: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    backtick = chr(96)
    for line in content.splitlines():
        opening = re.match(r"^ {0,3}(" + re.escape(backtick) + r"{3,}|~{3,})", line)
        if fence_char is None and opening:
            fence_char = opening.group(1)[0]
            fence_length = len(opening.group(1))
            continue
        if fence_char is not None:
            marker = re.escape(fence_char)
            if re.match(rf"^ {{0,3}}{marker}{{{fence_length},}}[ \t]*$", line):
                fence_char = None
                fence_length = 0
            continue
        kept.append(re.sub(r"(" + re.escape(backtick) + r"+).*?\1", "", line))
    return "\n".join(kept)


def validate_math_delimiters() -> list[str]:
    """Require fenced GitHub math blocks and readable, delimiter-free inline notation."""
    errors: list[str] = []
    math_command = re.compile(r"\\[A-Za-z]+")
    backtick = chr(96)
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if any(part.startswith(".") for part in relative.parts):
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        fence_char: str | None = None
        fence_length = 0
        fence_info = ""
        math_content_lines = 0
        for line_number, line in enumerate(lines, start=1):
            opening = re.match(r"^ {0,3}(" + re.escape(backtick) + r"{3,}|~{3,})(.*)$", line)
            if fence_char is None and opening:
                fence_char = opening.group(1)[0]
                fence_length = len(opening.group(1))
                info = opening.group(2).strip()
                fence_info = info.split(maxsplit=1)[0] if info else ""
                math_content_lines = 0
                continue
            if fence_char is not None:
                if fence_info == "math":
                    if line.strip():
                        math_content_lines += 1
                    if "$" in line:
                        errors.append(f"{relative}:{line_number} contains a dollar delimiter inside a math block")
                closing = re.match(r"^ {0,3}" + re.escape(fence_char) + "{" + str(fence_length) + r",}[ \t]*$", line)
                if closing:
                    if fence_info == "math" and math_content_lines == 0:
                        errors.append(f"{relative}:{line_number} has an empty math block")
                    fence_char = None
                    fence_length = 0
                    fence_info = ""
                continue

            visible = re.sub(r"(" + re.escape(backtick) + r"+).*?\1", "", line)
            for marker in (r"\(", r"\)", r"\[", r"\]"):
                if marker in visible:
                    errors.append(f"{relative}:{line_number} uses unsupported math delimiter {marker}")
            if "$" in visible:
                errors.append(f"{relative}:{line_number} uses a dollar math delimiter; use a fenced math block or Unicode/HTML inline notation")
            if math_command.search(visible):
                errors.append(f"{relative}:{line_number} contains raw TeX outside a fenced math block")

        if fence_char is not None:
            errors.append(f"{relative} has an unclosed fenced block")
    return errors
def validate_local_links() -> list[str]:
    errors: list[str] = []
    for markdown in ROOT.rglob("*.md"):
        if any(part.startswith(".") for part in markdown.relative_to(ROOT).parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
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
    errors.extend(validate_math_delimiters())
    errors.extend(validate_local_links())
    required_files = [
        "README.md",
        "docs/NEXT_SESSION.md",
        "docs/SESSION_PLAN.md",
        "LICENSE",
        "NOTICE",
        ".zenodo.json",
        "ENGINE_AND_RESEARCH_PROVENANCE.md",
        "docs/RELEASE_NOTES_0.1.1.md",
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
        "proof_audit/PROOF_SPINE.md",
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
    print("Research registry, source pins, mathematics, required files, and local links: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
