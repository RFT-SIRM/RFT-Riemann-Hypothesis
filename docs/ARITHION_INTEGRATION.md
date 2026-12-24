# ARITHION exact operator integration

**Integration stage:** A1 — exact finite boundary-Schur regression.  
**Status:** implemented in CI; the result is a finite exact computation, not a new universal theorem.

## Why ARITHION belongs in this repository

The Riemann-Hypothesis research repository contains an independently derived matrix-valued Schur recursion for the actual non-uniform SU(2) connection on the pinned Sierpiński-gasket graphs. The recursion carries both the six-dimensional corner response and the eight-dimensional response augmented by the flux-edge neighbour. Its derivation depends on one exceptional copy-2 edge-orientation reversal and a spectral-shift correction at the three glue vertices.

ARITHION v0.2.1 already implements the exact finite structures needed to test this construction: Q(i) matrices, validated SU(2) elements, finite graphs and gauge connections, exact matrix inversion, and Schur complements. The integration therefore uses ARITHION's operator engine on a real calculation from this repository, rather than merely listing it as portfolio context.

## A1 — implemented finite regression

The script `proof_audit/check_arithion_exact_schur.py` does the following:

1. Reads only graph vertices, edges, and ordered faces from the immutable Evgeny-Theorem source revision `f3f0442c2070d938d72a7487260d1a50784ab687`.
2. Rebuilds the connection Laplacian independently using ARITHION `FiniteGraph`, `GaugeConnection`, `SU2Element`, `Matrix`, and `GaussianRational`.
3. Uses the exact rational unit-circle point `cos(theta/2)=3/5`, `sin(theta/2)=4/5` and the negative spectral parameter `z=-1`. All operator entries and all Schur eliminations are in Q(i); no floating-point value enters this check.
4. Computes the level-one corner and augmented responses directly from the full graph matrix.
5. Applies the exceptional copy-2 edge flip, assembles the three-copy parent skeleton, applies the glue spectral-shift correction, and computes the recursively predicted level-two responses with ARITHION's exact Schur complement.
6. Independently builds the full level-two operator and compares both results entry by entry using exact Gaussian-rational equality.
7. Repeats the comparison for the non-commuting x/y/z face-axis connection and the fixed-axis commuting control. It also checks exact gauge covariance on a face loop and non-commutation of the x and y rotations at the selected rational point.

The CI run checks the six-dimensional corner response and the eight-dimensional augmented response in both configurations. It prints deterministic SHA-256 digests of the exact resulting matrices.

## Reproduction

The workflow checks out:

- ARITHION v0.2.1 at `57f6454d4caecd32f795beae703561c881d8bdf8`;
- Evgeny-Theorem at `f3f0442c2070d938d72a7487260d1a50784ab687`.

After those pinned checkouts, the exact regression is:

```bash
python -m pip install --no-deps ./external/ARITHION
ET_PATH="$PWD/external/Evgeny-Theorem" python proof_audit/check_arithion_exact_schur.py
```

The same workflow continues to run the existing NumPy/mpmath regression scripts. They remain useful numerical cross-checks and are not replaced by this exact computation.

## Evidence boundary

A passing A1 check establishes agreement between two exact finite calculations for the specified levels, rational point, spectral parameter, and two connection configurations. It tests the implementation of the written Schur recursion against the direct finite graph operator.

It does **not**:

- prove the Schur recursion for every level or every real angle;
- replace the written induction in [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md);
- establish a continuum or zero-angle limit;
- identify the graph spectrum, heat trace, or determinant with the Riemann zeta function;
- prove RH or an equivalent RH criterion;
- verify the complete ARITHION Python implementation in Lean.

The external graph builder is pinned and read-only. ARITHION is a pinned CI verification dependency, not a runtime dependency of the Riemann research scripts and not a dependency of either external RH proof.

## Staged engineering roadmap

| Stage | Target | Acceptance gate |
|---|---|---|
| **A1 — finite Schur cross-check** | Exact Q(i) direct-versus-recursive comparison for the corner and augmented responses at levels 1 and 2. | Both connection configurations pass in CI at the immutable ARITHION and graph-source pins. |
| A2 — Green-pair arithmetic | Recompute the reduced-Laplacian Green pairings using ARITHION's exact Q matrix operations and compare with the existing fraction-free Bareiss implementation. | Exact equality at the current finite certificate levels; no changes to the all-level written proof status. |
| A3 — larger operator windows | Extend exact Schur comparisons to additional levels and rational unit-circle points, with runtime and memory recorded before expanding CI limits. | Deterministic exact checks with measured CI cost and no floating-point coercions. |
| A4 — typed expression/certificate boundary | Encode selected scalar formulas and certificate payloads using ARITHION's typed language only after the source-to-core and verifier boundaries are explicit. | Differential checks against Lean and Rust plus canonical-format and adversarial tests. |
| A5 — analytic bridge research | Investigate any spectral-zeta, heat-kernel, or RH-criterion map as a separate mathematical project. | A precisely stated identity or theorem with hypotheses and a complete proof; no promotion from numerical similarity. |

The stages deliberately keep the mathematics, executable engine, and formal theorem status separate. Passing A1 is an engineering verification result for a finite matrix recursion, not an advancement of the RH claim ledger.
