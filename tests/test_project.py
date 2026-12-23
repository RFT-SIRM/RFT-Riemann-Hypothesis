from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_project import ALLOWED_STATUSES, read_json, validate_project  # noqa: E402


class ResearchProjectTests(unittest.TestCase):
    def test_project_integrity(self) -> None:
        self.assertEqual(validate_project(), [])

    def test_claim_identifiers_are_unique(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        identifiers = [item["id"] for item in registry["claims"]]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_every_claim_uses_a_known_status(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        for claim in registry["claims"]:
            with self.subTest(claim=claim["id"]):
                self.assertIn(claim["status"], ALLOWED_STATUSES)

    def test_alpoge_proof_is_pinned_and_read_only(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        external = pins["external_proof"]
        self.assertEqual(external["commit"], "72fead102f663d5c7a407964a13dc0cf9d977207")
        self.assertEqual(external["mathlib_commit"], "56a005855ea17e0b0958f73ec801ae140b0a1679")
        self.assertEqual(external["handling"], "READ_ONLY_EXTERNAL_SOURCE")
        self.assertEqual(external["local_reproduction_status"], "NOT_RUN")

    def test_openai_extended_proof_is_pinned_separately_and_read_only(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        self.assertEqual(len(pins["additional_external_proofs"]), 1)
        external = pins["additional_external_proofs"][0]
        self.assertEqual(external["repository"], "openai/math")
        self.assertEqual(external["commit"], "0a7d702ba75db81ba09de7600adeefcd637588c1")
        self.assertEqual(external["lean_toolchain"], "leanprover/lean4:v4.34.1")
        self.assertEqual(external["mathlib_commit"], "d13f23b723b8a846827a245b89c10fc7d3f11612")
        self.assertEqual(external["handling"], "READ_ONLY_EXTERNAL_SOURCE")
        self.assertEqual(external["local_reproduction_status"], "NOT_RUN")

    def test_community_cleanup_is_not_counted_as_a_new_proof(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        self.assertEqual(len(pins["upstream_maintenance_projects"]), 1)
        source = pins["upstream_maintenance_projects"][0]
        self.assertEqual(source["repository"], "leanprover-community/riemann-hypothesis")
        self.assertEqual(source["commit"], "cd181234705059a5719c24808d66945e79a23cab")
        self.assertEqual(source["based_on_repository"], "lsernau/grh-lean")
        self.assertEqual(source["based_on_commit"], "72fead102f663d5c7a407964a13dc0cf9d977207")
        self.assertEqual(source["purpose"], "COMMUNITY_MAINTENANCE_OF_ALPOGE_SERNAU_PROOF")
        self.assertEqual(source["handling"], "READ_ONLY_EXTERNAL_SOURCE")

    def test_github_math_display_delimiters_are_balanced(self) -> None:
        markdown_files = [
            "README.md",
            "docs/RELEASE_NOTES_0.1.0.md",
            "docs/RELEASE_NOTES_0.1.1.md",
            "ENGINE_AND_RESEARCH_PROVENANCE.md",
            "docs/RELEASE_NOTES_0.1.1.md",
            "ENGINE_AND_RESEARCH_PROVENANCE.md",
            "RH_STATEMENT.md",
            "criteria/LI_CRITERION.md",
            "criteria/WEIL_CRITERION.md",
            "criteria/NYMAN_BEURLING.md",
            "criteria/ROBIN_LAGARIAS.md",
            "criteria/PRIME_COUNTING.md",
        ]
        for relative in markdown_files:
            content = (ROOT / relative).read_text(encoding="utf-8")
            with self.subTest(file=relative):
                self.assertEqual(content.count("$") % 2, 0)
                self.assertNotRegex(content, r"(?m)^[ \t]*\$(?!\$)[ \t]*$")
                self.assertNotIn(r"\[", content)
                self.assertNotIn(r"\]", content)

    def test_all_level_green_pair_result_is_a_written_proof(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(
            item for item in registry["claims"]
            if item["id"] == "RFT-SG-GREEN-001"
        )
        self.assertEqual(claim["status"], "WRITTEN_PROOF")
        self.assertIsNone(claim["source_revision"])
        self.assertIn("does not imply the Riemann Hypothesis", claim["scope"])
        for source in claim["sources"]:
            self.assertTrue((ROOT / source).is_file(), source)

        proof = (ROOT / "proof_audit" / "CYCLE_GREEN_PAIR_RECURSION.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("2\\cdot3^{m-1}+1", proof)
        self.assertIn("f3f0442c2070d938d72a7487260d1a50784ab687", proof)
        self.assertIn("cb553d701feac8cbeab3ddbe49dc77fb6f0be82b", proof)

        pins = read_json(ROOT / "data" / "source-pins.json")
        dependencies = pins["research_dependencies"]
        self.assertEqual(dependencies[0]["commit"], "f3f0442c2070d938d72a7487260d1a50784ab687")
        self.assertEqual(dependencies[1]["commit"], "cb553d701feac8cbeab3ddbe49dc77fb6f0be82b")

    def test_portfolio_repositories_are_context_only(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        for item in pins["programme_context"]:
            with self.subTest(repository=item["repository"]):
                self.assertEqual(item["purpose"], "methodological_context_only")
                self.assertEqual(len(item["commit"]), 40)

    def test_computational_platform_is_separately_pinned(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        platform = pins["computational_platform"]
        self.assertEqual(platform["repository"], "RFT-SIRM/ARITHION")
        self.assertEqual(platform["release_tag"], "v0.2.1")
        self.assertEqual(platform["release_commit"], "57f6454d4caecd32f795beae703561c881d8bdf8")
        self.assertEqual(platform["inspected_main_commit"], "2e835b2bcf941ed629d68df189263b55a77d8739")
        self.assertEqual(platform["ci_run"], "51291869845")
        self.assertEqual(platform["tests_per_python_version"], 433)
        self.assertEqual(platform["ci_conclusion"], "success")
        self.assertEqual(
            platform["relationship_to_this_repository"],
            "SHARED_RESEARCH_PROGRAMME_CONTEXT_NOT_RUNTIME_DEPENDENCY"
        )

    def test_zenodo_metadata_matches_citation_metadata(self) -> None:
        metadata = read_json(ROOT / ".zenodo.json")
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertEqual(metadata["title"], "RFT–Riemann Hypothesis")
        self.assertEqual(metadata["version"], "0.1.1")
        self.assertEqual(metadata["upload_type"], "software")
        self.assertEqual(metadata["access_right"], "open")
        self.assertEqual(metadata["license"], "Apache-2.0")
        self.assertIn('title: "RFT–Riemann Hypothesis"', citation)
        self.assertIn('version: "0.1.1"', citation)
        self.assertIn("0009-0007-8052-390X", citation)
        self.assertIn("ARITHION v0.2.1", metadata["description"])
        self.assertIn("Riemann-Hypothesis repository", metadata["description"])
        self.assertNotIn(r"\\[", metadata["description"])
        self.assertNotIn(r"\\(", metadata["description"])

    def test_computational_platform_is_separately_pinned(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        platform = pins["computational_platform"]
        self.assertEqual(platform["repository"], "RFT-SIRM/ARITHION")
        self.assertEqual(platform["release_tag"], "v0.2.1")
        self.assertEqual(platform["release_commit"], "57f6454d4caecd32f795beae703561c881d8bdf8")
        self.assertEqual(platform["inspected_main_commit"], "2e835b2bcf941ed629d68df189263b55a77d8739")
        self.assertEqual(platform["ci_run"], "51291869845")
        self.assertEqual(
            platform["relationship_to_this_repository"],
            "SHARED_RESEARCH_PROGRAMME_CONTEXT_NOT_RUNTIME_DEPENDENCY"
        )

    def test_zenodo_metadata_matches_citation_metadata(self) -> None:
        metadata = read_json(ROOT / ".zenodo.json")
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertEqual(metadata["title"], "RFT–Riemann Hypothesis")
        self.assertEqual(metadata["version"], "0.1.1")
        self.assertEqual(metadata["upload_type"], "software")
        self.assertEqual(metadata["access_right"], "open")
        self.assertEqual(metadata["license"], "Apache-2.0")
        self.assertIn('title: "RFT–Riemann Hypothesis"', citation)
        self.assertIn('version: "0.1.1"', citation)
        self.assertIn("0009-0007-8052-390X", citation)
        self.assertIn("ARITHION v0.2.1", metadata["description"])
        self.assertIn("Riemann-Hypothesis repository", metadata["description"])
        self.assertNotIn(r"\[", metadata["description"])
        self.assertNotIn(r"\(", metadata["description"])


if __name__ == "__main__":
    unittest.main()
