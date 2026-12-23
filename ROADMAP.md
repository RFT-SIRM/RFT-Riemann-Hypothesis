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

## R4 — New theorem and formalization
**OPEN**

Complete the paper proof first. Then use exact arithmetic for finite subclaims, pinned Lean/Mathlib, axiom audit, and independent verification.

## R5 — Independent assessment
**OPEN**

Prepare a self-contained exposition and obtain independent mathematical scrutiny. Do not overstate whether the result is a lemma, a partial equivalent, an alternative route, or a full RH proof.

## Global rule

Project-integrity CI is not a proof check. A numerical scan is not a universal theorem. An existing RFT-SIRM result is not an RH result without a proved mathematical bridge.
