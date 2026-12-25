from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_project import ALLOWED_STATUSES, read_json, validate_math_delimiters, validate_project  # noqa: E402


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
        external = read_json(ROOT / "data" / "source-pins.json")["external_proof"]
        self.assertEqual(external["commit"], "72fead102f663d5c7a407964a13dc0cf9d977207")
        self.assertEqual(external["mathlib_commit"], "56a005855ea17e0b0958f73ec801ae140b0a1679")
        self.assertEqual(external["handling"], "READ_ONLY_EXTERNAL_SOURCE")
        self.assertEqual(external["local_reproduction_status"], "NOT_RUN")

    def test_openai_extended_proof_is_pinned_separately_and_read_only(self) -> None:
        external = read_json(ROOT / "data" / "source-pins.json")["additional_external_proofs"][0]
        self.assertEqual(external["repository"], "openai/math")
        self.assertEqual(external["commit"], "0a7d702ba75db81ba09de7600adeefcd637588c1")
        self.assertEqual(external["lean_toolchain"], "leanprover/lean4:v4.34.1")
        self.assertEqual(external["mathlib_commit"], "d13f23b723b8a846827a245b89c10fc7d3f11612")
        self.assertEqual(external["handling"], "READ_ONLY_EXTERNAL_SOURCE")
        self.assertEqual(external["local_reproduction_status"], "NOT_RUN")

    def test_community_cleanup_is_not_counted_as_a_new_proof(self) -> None:
        source = read_json(ROOT / "data" / "source-pins.json")["upstream_maintenance_projects"][0]
        self.assertEqual(source["repository"], "leanprover-community/riemann-hypothesis")
        self.assertEqual(source["commit"], "cd181234705059a5719c24808d66945e79a23cab")
        self.assertEqual(source["based_on_repository"], "lsernau/grh-lean")
        self.assertEqual(source["based_on_commit"], "72fead102f663d5c7a407964a13dc0cf9d977207")
        self.assertEqual(source["purpose"], "COMMUNITY_MAINTENANCE_OF_ALPOGE_SERNAU_PROOF")
        self.assertEqual(source["handling"], "READ_ONLY_EXTERNAL_SOURCE")

    def test_markdown_math_uses_fenced_blocks_without_dollar_delimiters(self) -> None:
        self.assertEqual(validate_math_delimiters(), [])

    def test_all_level_green_pair_result_is_a_written_proof(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(item for item in registry["claims"] if item["id"] == "RFT-SG-GREEN-001")
        self.assertEqual(claim["status"], "WRITTEN_PROOF")
        self.assertIsNone(claim["source_revision"])
        self.assertIn("does not imply the Riemann Hypothesis", claim["scope"])
        for source in claim["sources"]:
            self.assertTrue((ROOT / source).is_file(), source)
        proof = (ROOT / "proof_audit" / "CYCLE_GREEN_PAIR_RECURSION.md").read_text(encoding="utf-8")
        self.assertIn("2\\cdot3^{m-1}+1", proof)
        self.assertIn("f3f0442c2070d938d72a7487260d1a50784ab687", proof)
        self.assertIn("cb553d701feac8cbeab3ddbe49dc77fb6f0be82b", proof)
        dependencies = read_json(ROOT / "data" / "source-pins.json")["research_dependencies"]
        self.assertEqual(dependencies[0]["commit"], "f3f0442c2070d938d72a7487260d1a50784ab687")
        self.assertEqual(dependencies[1]["commit"], "cb553d701feac8cbeab3ddbe49dc77fb6f0be82b")

    def test_q8_artin_graph_bridge_has_a_finite_graph_evidence_boundary(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(item for item in registry["claims"] if item["id"] == "RFT-GRAPH-ARTIN-001")
        self.assertEqual(claim["status"], "WRITTEN_PROOF")
        self.assertIn("not the Riemann zeta function", claim["scope"])
        for source in claim["sources"]:
            self.assertTrue((ROOT / source).is_file(), source)
        report = (ROOT / "proof_audit" / "TWISTED_IHARA_ARTIN_BRIDGE.md").read_text(encoding="utf-8")
        self.assertIn("Stark and Terras", report)
        self.assertIn("2(r_m-1)", report)
        source_pins = (ROOT / "references" / "PROGRAMME_SOURCE_PINS.md").read_text(encoding="utf-8")
        self.assertIn("f3f0442c2070d938d72a7487260d1a50784ab687", source_pins)

    def test_graph_artin_pole_distribution_claim_has_explicit_limits(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(item for item in registry["claims"] if item["id"] == "RFT-GRAPH-ARTIN-POLES-001")
        self.assertEqual(claim["status"], "WRITTEN_PROOF")
        self.assertIn("weakly", claim["scope"])
        self.assertIn("proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md", claim["sources"])
        for source in claim["sources"]:
            self.assertTrue((ROOT / source).is_file(), source)
        weak_limit = (ROOT / "proof_audit" / "GRAPH_ARTIN_WEAK_LIMIT.md").read_text(encoding="utf-8")
        self.assertIn(r"3u^2-\lambda u+1=0", weak_limit)
        self.assertIn(r"\operatorname{supp}\sigma_\rho", weak_limit)
        self.assertIn("finite-rank boundary correction", weak_limit)
        self.assertIn("a_+", weak_limit)
        self.assertIn(r"L^1_{\mathrm{loc}}", weak_limit)
        note = (ROOT / "proof_audit" / "GRAPH_ARTIN_POLE_DISTRIBUTION.md").read_text(encoding="utf-8")
        for exact_statement in (r"|u-1|\ge\frac17", r"\longrightarrow-\frac19", r"\longrightarrow-\frac12\log3"):
            self.assertIn(exact_statement, note)
        self.assertIn(r"\longrightarrow-\frac8{729}", note)
        survey = (ROOT / "computational" / "graph_artin_pole_survey.py").read_text(encoding="utf-8")
        self.assertIn("exact_T == -Fraction(3**(level - 1) + 5, 81)", survey)
        self.assertIn("mean(u^4)", survey)
        self.assertIn("Q = I - u*M + 3*u*u*I", survey)
        self.assertIn("boundary_factor = boundary_identity - 2*u*G", survey)
        self.assertIn("shortest_path_length(adjacency, source, target) == 2**level", survey)
        self.assertIn("RH-GRAPH-ARTIN-01", (ROOT / "OPEN_PROBLEMS.md").read_text(encoding="utf-8"))

    def test_graph_artin_stieltjes_transform_has_rigorous_tail(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(item for item in registry["claims"] if item["id"] == "RFT-GRAPH-ARTIN-POLES-001")
        self.assertIn("proof_audit/GRAPH_ARTIN_STIELTJES.md", claim["sources"])
        proof = (ROOT / "proof_audit" / "GRAPH_ARTIN_STIELTJES.md").read_text(encoding="utf-8")
        for exact in (
            r"m_{\sigma_\rho}(4+t)",
            r"\frac{1+64/\delta^2}{\delta\,3^{M+1}}",
            r"m_{\mu_\rho}(z)",
            r"3z+\frac1z",
        ):
            self.assertIn(exact, proof)
        script = (ROOT / "proof_audit" / "check_graph_artin_stieltjes.py").read_text(encoding="utf-8")
        self.assertIn("schur_with_derivative", script)
        self.assertIn("finite-rank bound", script)
        self.assertIn("series-tail", script)
        self.assertIn("GAP = 2.0 - math.sqrt(3.0)", script)
        self.assertIn("for mass in (-0.1, 0.0, 1.0, 2.0, 4.0)", script)
        self.assertIn("delta = mass + GAP", script)
        self.assertIn("def finite_complex_transform", script)
        self.assertIn("def check_commuting_complex_characters", script)
        self.assertIn("def stieltjes_boundary_scan", script)
        self.assertIn("Poisson-smoothed density only; not an exact support test", script)
        self.assertIn("eta = abs(parameter.imag)", script)
        self.assertIn("half-plane-series-tail", script)

    def test_graph_artin_lean_project_is_exactly_pinned(self) -> None:
        self.assertEqual(
            (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip(),
            "leanprover/lean4:v4.37.1",
        )
        lakefile = (ROOT / "lakefile.lean").read_text(encoding="utf-8")
        manifest = read_json(ROOT / "lake-manifest.json")
        self.assertIn("58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf", lakefile)
        mathlib = next(item for item in manifest["packages"] if item["name"] == "mathlib")
        self.assertEqual(mathlib["rev"], "58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf")
        for relative in (
            "GraphArtin.lean",
            "GraphArtin/FourCycle.lean",
            "GraphArtin/Sierpinski.lean",
            "GraphArtin/Stieltjes.lean",
            "GraphArtin/AxiomAudit.lean",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)
        stieltjes = (ROOT / "GraphArtin" / "Stieltjes.lean").read_text(encoding="utf-8")
        four_cycle = (ROOT / "GraphArtin" / "FourCycle.lean").read_text(encoding="utf-8")
        self.assertIn("symmetricRootStieltjes_identity", stieltjes)
        self.assertIn("weightedFourCycleSum_recurrence", four_cycle)
        self.assertIn("q8C4FourthMomentDifference_closed", four_cycle)

    def test_graph_artin_lean_claims_report_the_exact_kernel_scope(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claims = {item["id"]: item for item in registry["claims"]}
        for claim_id in ("RFT-GRAPH-ARTIN-LEAN-001", "RFT-GRAPH-ARTIN-LEAN-002"):
            self.assertEqual(claims[claim_id]["status"], "LEAN_CHECKED_LOCAL")
            self.assertEqual(
                claims[claim_id]["source_revision"],
                "8facb7809c76f517a2508438f0a9a0178d633d81",
            )
        self.assertEqual(
            claims["RFT-GRAPH-ARTIN-POLES-001"]["status"],
            "WRITTEN_PROOF",
        )
        scope = (ROOT / "docs" / "LEAN_FORMALIZATION.md").read_text(encoding="utf-8")
        self.assertIn("does not yet formalize", scope)
        for relative in (
            "GraphArtin/FourCycle.lean",
            "GraphArtin/Sierpinski.lean",
            "GraphArtin/Stieltjes.lean",
            "GraphArtin/AxiomAudit.lean",
        ):
            source = (ROOT / relative).read_text(encoding="utf-8")
            self.assertNotIn("sorryAx", source)
            self.assertNotIn("admit", source)

    def test_graph_artin_recursive_face_edge_coverage_is_kernel_checked(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(
            item for item in registry["claims"]
            if item["id"] == "RFT-GRAPH-ARTIN-LEAN-004"
        )
        self.assertEqual(claim["status"], "LEAN_CHECKED_LOCAL")
        self.assertEqual(
            claim["source_revision"],
            "RFT-Riemann-Hypothesis@1f1adcedf7b50a30fd5ca054c385698e2977d25b",
        )
        self.assertIn("pairwise disjoint", claim["scope"])
        for source in claim["sources"]:
            if source.startswith("https://"):
                continue
            self.assertTrue((ROOT / source).is_file(), source)
        geometry = (ROOT / "GraphArtin" / "Sierpinski.lean").read_text(encoding="utf-8")
        self.assertIn("theorem sgEdges_eq_sgFaceEdgesList", geometry)
        self.assertIn("theorem sgFaceFluxEdge_mem_graph", geometry)
        audit = (ROOT / "GraphArtin" / "AxiomAudit.lean").read_text(encoding="utf-8")
        self.assertIn("#print axioms RFT.GraphArtin.sgEdges_eq_sgFaceEdgesList", audit)
        self.assertIn("#print axioms RFT.GraphArtin.sgFaceFluxEdge_mem_graph", audit)
        scope = (ROOT / "docs" / "LEAN_FORMALIZATION.md").read_text(encoding="utf-8")
        self.assertIn("exact edge coverage", scope)
        self.assertIn("pairwise disjointness", scope)
        self.assertNotIn("face-edge partition is kernel-checked", scope)
        self.assertNotIn("sorryAx", geometry)
        self.assertNotIn("admit", geometry)

    def test_graph_artin_leaf_faces_are_kernel_checked_and_non_degenerate(self) -> None:
        registry = read_json(ROOT / "data" / "claims.json")
        claim = next(
            item for item in registry["claims"]
            if item["id"] == "RFT-GRAPH-ARTIN-LEAN-005"
        )
        self.assertEqual(claim["status"], "LEAN_CHECKED_LOCAL")
        self.assertEqual(
            claim["source_revision"],
            "RFT-Riemann-Hypothesis@96558e4403f235a62d16d912b5a3cf8225b6bf4f",
        )
        self.assertIn("pairwise disjoint", claim["scope"])
        for source in claim["sources"]:
            if source.startswith("https://"):
                continue
            self.assertTrue((ROOT / source).is_file(), source)
        geometry = (ROOT / "GraphArtin" / "Sierpinski.lean").read_text(encoding="utf-8")
        for declaration in (
            "theorem sgFacesOrdered_nondegenerate",
            "theorem sgFaceEdges_card_of_vertices_distinct",
            "theorem sgFacesOrdered_faceEdges_card",
        ):
            self.assertIn(declaration, geometry)
        audit = (ROOT / "GraphArtin" / "AxiomAudit.lean").read_text(encoding="utf-8")
        for declaration in (
            "sgFacesOrdered_nondegenerate",
            "sgFaceEdges_card_of_vertices_distinct",
            "sgFacesOrdered_faceEdges_card",
        ):
            self.assertIn(f"#print axioms RFT.GraphArtin.{declaration}", audit)
        scope = (ROOT / "docs" / "LEAN_FORMALIZATION.md").read_text(encoding="utf-8")
        self.assertIn("three pairwise distinct vertices", scope)
        self.assertIn("does not prove", scope)
        self.assertNotIn("pairwise disjointness is kernel-checked", scope)
        self.assertNotIn("sorryAx", geometry)
        self.assertNotIn("admit", geometry)

    def test_portfolio_repositories_are_context_only(self) -> None:
        for item in read_json(ROOT / "data" / "source-pins.json")["programme_context"]:
            with self.subTest(repository=item["repository"]):
                self.assertEqual(item["purpose"], "methodological_context_only")
                self.assertEqual(len(item["commit"]), 40)

    def test_computational_platform_is_separately_pinned(self) -> None:
        platform = read_json(ROOT / "data" / "source-pins.json")["computational_platform"]
        self.assertEqual(platform["repository"], "RFT-SIRM/ARITHION")
        self.assertEqual(platform["release_tag"], "v0.2.1")
        self.assertEqual(platform["release_commit"], "57f6454d4caecd32f795beae703561c881d8bdf8")
        self.assertEqual(platform["inspected_main_commit"], "2e835b2bcf941ed629d68df189263b55a77d8739")
        self.assertEqual(platform["ci_run"], "51291869845")
        self.assertEqual(platform["tests_per_python_version"], 433)
        self.assertEqual(platform["ci_conclusion"], "success")
        self.assertEqual(platform["relationship_to_this_repository"], "SHARED_RESEARCH_PROGRAMME_CONTEXT_NOT_RUNTIME_DEPENDENCY")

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
        self.assertIn("λ<sub>m</sub><sup>NC</sup> − λ<sub>m</sub><sup>C</sup>", metadata["description"])
        self.assertIn("3<sup>m−1</sup>", metadata["description"])
        related = next(item for item in metadata["related_identifiers"] if "ARITHION" in item["identifier"])
        self.assertEqual(related["relation"], "references")

    def test_finite_graph_formula_is_displayed_on_the_research_surfaces(self) -> None:
        paths = [
            "README.md", "CURRENT_STATUS.md", "docs/RELEASE_NOTES_0.1.0.md",
            "docs/RELEASE_NOTES_0.1.1.md", "proof_audit/CYCLE_GREEN_PAIR_RECURSION.md",
            "proof_audit/BOUNDARY_SCHUR_RECURSION.md"
        ]
        formula = re.compile(r"\\lambda_m\^\{?NC\}?\s*-\s*\\lambda_m\^\{?C\}?")
        for relative in paths:
            with self.subTest(file=relative):
                self.assertRegex((ROOT / relative).read_text(encoding="utf-8"), formula)
        claims = (ROOT / "CLAIMS_AND_EVIDENCE.md").read_text(encoding="utf-8")
        self.assertIn("(2·3<sup>m-1</sup>+1)/(36)", claims)


if __name__ == "__main__":
    unittest.main()
