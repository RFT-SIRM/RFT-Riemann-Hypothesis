# Computational research

**Scope:** the repository now includes exact finite graph-Artin cover checks and bounded spectral regressions. No numerical or finite graph computation proving the classical Riemann Hypothesis is claimed.

This directory is reserved for exact and numerical subprojects with explicit evidence boundaries.


## Finite graph-Artin cover check

`check_quaternion_voltage_cover.py` uses integer quaternion arithmetic and the pinned Sierpiński graph builder. It checks the Q8 and C4 face-cycle holonomy groups and connectedness of both derived voltage covers for levels 1 through 4. This is an exact finite combinatorial regression for the stated voltage assignment; it is not a calculation of the classical zeta function and does not settle the limiting graph-Artin pole problem.

The independent `research-bridge` CI job runs this check together with bounded slices of the five research calculations. The scripts retain their full exploratory defaults when run outside CI.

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
