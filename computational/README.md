# Computational research

**Status: finite exact operator verification is integrated; no RH computation or RH proof is claimed.**

The ARITHION-backed finite Schur regression is documented in [ARITHION integration](../docs/ARITHION_INTEGRATION.md) and implemented by `proof_audit/check_arithion_exact_schur.py`. At the pinned rational point and spectral parameter, it compares exact Q(i) boundary responses at levels 1 and 2 for the non-commuting connection and its commuting control. This is a finite cross-check of the written recursion, not a universal all-level proof, continuum result, or zeta/RH bridge.

## Required records

Every computational project must include:

- exact mathematical quantity being computed;
- finite input range;
- algorithm and implementation revision;
- numeric precision and rounding mode, or exact arithmetic domain;
- proof or justification of every error bound;
- independent verifier or cross-check;
- machine-readable result and human-readable report;
- a statement of what the calculation does not prove.

## Separation of evidence

- EXACT FINITE CERTIFICATE: proves a specified finite identity or inequality.
- NUMERICALLY REPRODUCED: reproduces numerical values under stated settings.
- LEAN-CHECKED: a theorem accepted by the Lean kernel in a pinned build.
- OPEN: a universal theorem or error bound remains unproved.

No large finite zero computation, prime scan, spectral fit, or coefficient table is to be represented as a proof of RH.
