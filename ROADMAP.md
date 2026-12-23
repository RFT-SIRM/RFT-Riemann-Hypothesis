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
| S4 | Machine/resource readiness and go/no-go | NEXT |
| S5 | Alpöge/Sernau compact build | NOT RUN |
| S6 | Alpöge/Sernau axiom and independent checker sequence | NOT RUN |
| S7 | OpenAI Math target build/check in its own environment | NOT RUN |
| S8 | Dependency comparison between both formalization lines | OPEN |

S3 is complete: the OpenAI target theorem, the prime-excess / finite-comparison proof spine, the Hecke and Artin extensions, the finite Euler-factor convention, and the pinned 59-package environment are mapped in proof_audit/OPENAI_ERH.md. This does not represent a local Lean build.

The next gate is S4. Alpöge/Sernau upstream reports around 24 GB RAM for the build and 64 GB for Comparator. Those estimates apply only to that source. OpenAI Math resource requirements must be measured separately.

## R2 — Classical reconstruction
**OPEN**

Reconstruct A, B, C, the main inequality, the one-sided prime-error bound, and the Landau non-vanishing deduction in S9–S12.

## R3 — Equivalent criteria and target selection
**OPEN**

Audit Li, Weil, Nyman–Beurling, Robin, Lagarias, and prime-counting formulations; then select one target connected to an RFT-SIRM invariant by a proved bridge.

## R4 — New theorem and formalization
**OPEN**

Complete the paper proof first. Then use exact arithmetic for finite subclaims, pinned Lean/Mathlib, axiom audit, and independent verification.

## R5 — Independent assessment
**OPEN**

Prepare a self-contained exposition and obtain independent mathematical scrutiny. Do not overstate whether the result is a lemma, a partial equivalent, an alternative route, or a full RH proof.

## Global rule

Project-integrity CI is not a proof check. A numerical scan is not a universal theorem. An existing RFT-SIRM result is not an RH result without a proved mathematical bridge.
