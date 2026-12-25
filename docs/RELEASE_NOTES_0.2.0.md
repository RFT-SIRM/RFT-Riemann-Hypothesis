# RFT–Riemann Hypothesis 0.2.0

**Release date:** 25 December 2026  
**Release type:** finite graph-Artin research and partial Lean-formalization milestone  
**License:** Apache-2.0 for original repository material

## Summary

Version 0.2.0 records a substantial research expansion since v0.1.1. It adds a finite graph-Artin construction for the pinned Sierpiński-gasket SU(2) connection, a written analysis of the associated pole distributions and their weak limits, Stieltjes-transform formulas from a finite-dimensional Schur/Dirichlet recursion, a new local Lean library, and source-pinned CI coverage for these components.

The release does not change the status of the Riemann Hypothesis: no proof of RH or RH-equivalent criterion is claimed.

## Finite graph-Artin construction

At angle θ = π, the pinned non-commuting SU(2) edge transports realize the faithful two-dimensional representation of Q₈. The commuting control is the direct sum of the two one-dimensional characters of C₄. The connected voltage covers and the explicit matrix identification yield a finite graph-Artin determinant identity through the Bass–Stark–Terras formula.

This identity concerns L-functions of finite graph covers. Their Euler factors are indexed by primitive graph cycles, not by rational primes. No number-field L-function or classical zeta-function interpretation is established.

Derivation: [TWISTED_IHARA_ARTIN_BRIDGE.md](../proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md).

## Pole distribution and weak convergence

For every finite graph level m ≥ 1:

- The Q₈ graph-Artin factor has a pole of exact order 3^(m+1) − 3 at each of u = +1 and u = −1.
- Each individual C₄ character has pole order (3^(m+1) − 3) / 2 at each of those points.
- Every other pole is excluded from fixed 1/7-neighbourhoods of both +1 and −1, uniformly in the graph level.

The normalized non-universal pole measures converge weakly. Their limiting measures are characterized as quadratic-root push-forwards of the limiting local spectral measures of the twisted adjacency operators. The proof gives an explicit support enclosure but does not claim that the enclosure is the exact support or provide a closed-form density.

Derivations: [GRAPH_ARTIN_POLE_DISTRIBUTION.md](../proof_audit/GRAPH_ARTIN_POLE_DISTRIBUTION.md) and [GRAPH_ARTIN_WEAK_LIMIT.md](../proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md).

## Stieltjes transforms

The finite-dimensional Schur/Dirichlet recursion yields Stieltjes-transform representations for the limiting twisted-adjacency spectral measures and the non-universal graph-Artin pole measures. The derivation includes local uniform convergence and explicit geometric truncation bounds, on the real domain and in both non-real half-planes.

These measure-level statements are written proofs supported by source-pinned numerical regressions. They are not yet Lean theorems.

Derivation: [GRAPH_ARTIN_STIELTJES.md](../proof_audit/GRAPH_ARTIN_STIELTJES.md).

## Partial Lean formalization

The local Lean project is pinned to Lean 4.37.1 and Mathlib v4.37.1. The GraphArtin library builds, and its theorem-specific audit covers 32 declarations. The audit reports no sorryAx.

The checked declarations cover selected scalar recurrence consequences, pointwise algebraic identities, and portions of the recursive graph geometry, including exact face-edge coverage and nondegeneracy/cardinality of individual faces.

This is a partial formalization, not a Lean proof of the complete graph-Artin results. Source-index and orientation correspondence, the full voltage-cover and determinant arguments, pole-distribution estimates, the weak-limit theorem, and the measure-level Stieltjes and Schur-recursion arguments remain outside Lean. Common Lean/Mathlib axioms such as propext, Classical.choice, and Quot.sound appear in the audit; no claim of axiom-free formalization is made.

Formalization boundary and next steps: [LEAN_FORMALIZATION.md](LEAN_FORMALIZATION.md).

## Reproducibility and CI

The repository workflow covers three groups of checks:

1. Project registry, source pins, document links, Python unit tests, and source-pinned Schur, Stieltjes, DLSF, and Green-pair regressions.
2. Lean 4.37.1 build of GraphArtin and the 32-declaration theorem-specific axiom audit.
3. Finite graph-Artin voltage-cover, pole-survey, moment, ground-state, spectral-gap, and bounded scaling regressions.

The release candidate is to be accepted only with all workflow jobs successful on its exact commit. These checks do not upgrade written proofs to Lean-checked results and do not verify the external RH proof artifacts, which remain read-only references.

## Continuing limitations

This release does not establish:

- an identification of graph cycles with rational primes;
- an identity with the Riemann zeta function or a number-field L-function;
- an RH-equivalent prime-counting or spectral criterion;
- a continuum-limit or infinite-refinement/zero-angle interchange;
- a complete Lean formalization of the graph-Artin or weak-limit proofs;
- a proof of the Riemann Hypothesis.

The all-level finite-graph Green-pair identity remains classified as WRITTEN_PROOF, not as a Lean theorem or an independently peer-reviewed result.

## Citation and archive metadata

The release version is synchronized across CITATION.cff, .zenodo.json, and the local Lake package version. The Zenodo metadata identifies the code snapshot and retains the Apache-2.0 license boundary. External repositories, papers, Mathlib, and pinned proof artifacts are not relicensed by this repository.
