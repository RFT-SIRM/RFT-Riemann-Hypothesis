# RFT–Riemann Hypothesis 0.1.0

**Release date:** 24 December 2026  
**License:** Apache-2.0 for original repository material

## Scope

This is the first citable research snapshot of the RFT–Riemann Hypothesis project. The repository audits public Lean formalizations, records the classical proof-reconstruction obligations, compares standard equivalent RH criteria, and develops a separate finite-graph spectral research line.

## Principal finite-graph result

For the pinned index-oriented Sierpiński graph family, the written all-level Green-pair induction proves
```math
\lambda_m^{NC}-\lambda_m^C
=\frac{2\cdot3^{m-1}+1}{36},\qquad m\ge1,
```
where the two terms are the scalar cycle-space Gram eigenvalues of the non-commuting rank-two SU(2) connection and its commuting control.

The proof derives the unique colour-1 edge-orientation reversal in the third copy from the first-appearance vertex numbering at every level, and accounts for the additional one-dimensional macro-cycle created by three-copy gluing. The full proof and immutable upstream source revisions are in [CYCLE_GREEN_PAIR_RECURSION.md](../proof_audit/CYCLE_GREEN_PAIR_RECURSION.md). The finite-angle determinant and DLSF normalization checks are documented in [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md).

## Verification and evidence boundary

The project CI runs the registry and link validator, unit tests, the pinned graph/operator checkout, the boundary Schur recursion, the high-precision small-angle diagnostics, the fixed-graph DLSF determinant check, and the Green-pair regression. The Green-pair script checks exact rational data through level 4 and independent floating-point data through level 6.

The all-level result is recorded as a **written classical proof**. It is not yet Lean-checked or independently peer-reviewed. The fixed-graph determinant theorem does not justify exchanging the infinite-refinement and zero-angle limits. No identity with the Riemann zeta function, an L-function, a prime-counting function, or an RH-equivalent criterion is established. This release does **not** claim to prove the Riemann Hypothesis.

## Sources and provenance

The graph and SU(2) edge conventions are frozen to RFT-SIRM/Evgeny-Theorem at commit f3f0442c2070d938d72a7487260d1a50784ab687. The three-copy gluing and copy-2 orientation lemma are pinned to RFT-SIRM/General-Field-Theory at commit cb553d701feac8cbeab3ddbe49dc77fb6f0be82b. The finite-graph determinant expansion cites Kassel and Lévy, [arXiv:2610.16963](https://arxiv.org/abs/2610.16963).

Author-reported development effort for this research snapshot: six hours and USD 0.00 in direct out-of-pocket spending. These figures have not been independently audited.
