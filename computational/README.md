# Computational research

**Status: no RH computation is claimed in the bootstrap snapshot.**

This directory is reserved for exact and numerical subprojects with explicit evidence boundaries.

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
