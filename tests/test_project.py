from __future__ import annotations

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

    def test_external_proof_is_pinned_and_read_only(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        external = pins["external_proof"]
        self.assertEqual(external["commit"], "72fead102f663d5c7a407964a13dc0cf9d977207")
        self.assertEqual(external["mathlib_commit"], "56a005855ea17e0b0958f73ec801ae140b0a1679")
        self.assertEqual(external["handling"], "READ_ONLY_EXTERNAL_SOURCE")
        self.assertEqual(external["local_reproduction_status"], "NOT_RUN")

    def test_portfolio_repositories_are_context_only(self) -> None:
        pins = read_json(ROOT / "data" / "source-pins.json")
        for item in pins["programme_context"]:
            with self.subTest(repository=item["repository"]):
                self.assertEqual(item["purpose"], "methodological_context_only")
                self.assertEqual(len(item["commit"]), 40)


if __name__ == "__main__":
    unittest.main()
