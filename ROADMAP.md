# Roadmap

Work proceeds through sequential sessions. Each has one deliverable and one acceptance gate. See docs/SESSION_PLAN.md.

## R0 — Research foundation
**COMPLETE**

The target, charter, status snapshot, source pins, RFT-SIRM context, claim ledger, criteria directory, author metadata, Apache-2.0 licensing, and project-integrity CI are in place.

## R1 — External proof audit
**IN PROGRESS**

| Session | Task | Status |
|---|---|---|
| S1 | Static audit of Alpöge/Sernau theorem statements and proof spine | COMPLETE |
| S2 | Pin and classify the community maintenance lineage | COMPLETE |
| S3 | Static theorem and dependency map for OpenAI Math | COMPLETE |
| S4 | Machine/resource readiness and go/no-go | COMPLETE |
| S5 | Alpöge/Sernau compact build | BLOCKED — runner below published requirements |
| S6 | Alpöge/Sernau axiom and independent checker sequence | BLOCKED — depends on S5; Comparator needs more RAM |
| S7 | OpenAI Math target build/check in its own environment | BLOCKED — Lean/Lake and dependency access unavailable |
| S8 | Dependency comparison between both formalization lines | IN PROGRESS — preliminary static audit |

S3 is complete: the OpenAI target theorem, the prime-excess / finite-comparison proof spine, the Hecke and Artin extensions, the finite Euler-factor convention, and the pinned 59-package environment are mapped in proof_audit/OPENAI_ERH.md. This does not represent a local Lean build.

S4 is complete as a readiness assessment. The available execution container is insufficient for the Alpöge/Sernau build and lacks the Lean/Lake installation and dependency access required to reproduce OpenAI Math. The measured environment and source-specific decisions are in docs/RESOURCE_AUDIT.md. These are execution-environment blockers, not repository or mathematical counterexamples. S8 is now in progress as a source-level dependency comparison; preliminary findings and remaining checks are recorded in proof_audit/DEPENDENCY_COMPARISON.md.

## R2 — Classical reconstruction
**IN PROGRESS**

| Session | Task | Status |
|---|---|---|
| S9 | Theorem A: short forms | COMPLETE — source-level statement/proof map; classical obligations itemized |
| S10 | Theorem B: enough forms | COMPLETE — source-level statement/proof map; classical obligations itemized |
| S11 | Theorem C: integral forms are long | COMPLETE — source-level statement/proof map; classical obligations itemized |
| S12 | Main inequality and prime-error deduction | COMPLETE — source-level chain mapped; classical obligations itemized |

Theorems A, B, C, and the final prime-sum deduction now have source-level reconstruction records: [Theorem A](proof_audit/THEOREM_A_RECONSTRUCTION.md), [Theorem B](proof_audit/THEOREM_B_RECONSTRUCTION.md), [Theorem C](proof_audit/THEOREM_C_RECONSTRUCTION.md), and [the prime-sum/RH deduction](proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md). S9–S12 met the plan's itemized-obligation acceptance gates. Their outstanding classical dependencies remain open; none is labelled HUMAN_RECONSTRUCTED, and no local Lean replay is claimed.

## R3 — Equivalent criteria and target selection
**IN PROGRESS**

| Session | Task | Status |
|---|---|---|
| S13 | Exact passports for Li, Weil/Bombieri, Nyman–Beurling, Robin, Lagarias, and von Koch | COMPLETE — statements, conventions, sources, and obligations recorded |
| S14 | Select one independent RFT-SIRM target | OPEN — requires a theorem-level bridge to an exact RH criterion |

The six source passports are cross-compared in [criteria/COMPARISON.md](criteria/COMPARISON.md). S13 does not reprove the classical equivalences and does not claim an existing RFT-SIRM invariant is already linked to zeta.

**Finite-graph milestone (24 December 2026):** the pinned index-oriented SU(2) gasket has a written all-level theorem for its infinitesimal cycle-space Gram difference:

<p align="center">
  <strong>λ<sub>m</sub><sup>NC</sup> − λ<sub>m</sub><sup>C</sup> = (2 · 3<sup>m−1</sup> + 1) / 36, &nbsp; m ≥ 1.</strong>
</p>

The proof is documented in [CYCLE_GREEN_PAIR_RECURSION.md](proof_audit/CYCLE_GREEN_PAIR_RECURSION.md). It is a finite-graph result; it does not establish a continuum limit or a theorem-level bridge to zeta/RH. S14 remains open.

**Finite graph–Artin layer (25 December 2026):** at θ = π, the pinned non-commuting connection gives the two-dimensional representation of a connected Q₈ voltage cover. The commuting control gives the two one-dimensional characters of a connected C₄ cover. The Bass–Stark–Terras formula identifies the corresponding graph-Artin determinant factor at u = 1 with the finite-level connection Laplacian. See [TWISTED_IHARA_ARTIN_BRIDGE.md](proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md) and the integer-quaternion regression in CI. This is a finite graph-theoretic result, not a number-field zeta identity; S14 and RH-BRIDGE-01 remain open.

**Graph-Artin weak-limit theorem (25 December 2026):** the normalized non-universal pole measures converge weakly to the quadratic-root push-forward of the unique limiting local spectral measure of the twisted adjacency operators. The adjacency support has the certified enclosure [−2 − √3, 2 + √3]. The supports of the corresponding pole measures are contained in the circle |u| = 1/√3 together with two symmetric real intervals [−a₊, −a₋] and [a₋, a₊], where a<sub>±</sub> = (2 + √3 ± √(4√3 − 5)) / 6. This is an enclosure, not an exact description of the support. The proofs are in [GRAPH_ARTIN_WEAK_LIMIT.md](proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md) and [GRAPH_ARTIN_POLE_DISTRIBUTION.md](proof_audit/GRAPH_ARTIN_POLE_DISTRIBUTION.md).

**Graph-Artin Stieltjes transform:** the differentiated Schur/Dirichlet log-determinant series gives the adjacency Stieltjes transform for real w > 2 + √3 and throughout both non-real half-planes, with explicit derivative-tail bounds. The pole-measure transform follows by an exact rational substitution. See [GRAPH_ARTIN_STIELTJES.md](proof_audit/GRAPH_ARTIN_STIELTJES.md). The exact support components, an explicit density, and an arithmetic interpretation remain open.

## R4 — New theorem and formalization
**IN PROGRESS — finite-graph theorem written; formalization and independent review open**

The local Lean package now kernel-checks the scalar algebra, the preliminary barycentric three-copy geometry, exact edge coverage by ordered leaf-face sides (`RFT-GRAPH-ARTIN-LEAN-004`), and individual-face nondegeneracy with exactly three distinct sides (`RFT-GRAPH-ARTIN-LEAN-005`, source revision `96558e4403f235a62d16d912b5a3cf8225b6bf4f`). The next formalization gate is cross-face: prove that distinct ordered leaf faces share at most one vertex, hence their side Finsets are disjoint; then combine this with coverage to establish unique edge ownership and the face-edge partition. Exact global V/E/F counts and correspondence with the pinned source indices remain open, as do oriented Q₈/C₄ transports, the graph-derived cycle recurrence, fourth-moment trace identification, weak-limit measure argument, and analytic Schur results. The continuum zero-angle/refinement limit and any RH bridge remain separate open problems.

## R5 — Independent assessment
**OPEN**

Prepare a self-contained exposition and obtain independent mathematical scrutiny. Do not overstate whether the result is a lemma, a partial equivalent, an alternative route, or a full RH proof.

## Global rule

Project-integrity CI is not a proof check. A numerical scan is not a universal theorem. An existing RFT-SIRM result is not an RH result without a proved mathematical bridge.
