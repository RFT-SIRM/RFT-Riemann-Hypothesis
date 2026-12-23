# Equivalent criteria for RH

This directory treats classical RH equivalences as distinct mathematical targets. These are not the five theorem declarations in the published compact Lean proof; see proof_audit/FIVE_THEOREMS.md for that separate map.

## Criteria included

| Family | Core formulation | Main mathematical setting |
|---|---|---|
| Li | Non-negativity of all Li coefficients. | Completed zeta function and its zeros. |
| Weil | Positivity of a quadratic form from the explicit formula. | Admissible smooth test functions and prime/archimedean terms. |
| Nyman–Beurling | Density of a span of fractional-part functions in L2(0,1). | Functional analysis. |
| Robin | A strict divisor-sum inequality for all integers n > 5040. | Multiplicative number theory. |
| Lagarias | A harmonic-number inequality for every n ≥ 1, with equality only at n = 1. | Elementary arithmetic form. |
| von Koch / prime counting | A square-root error term for the Chebyshev or prime-counting function. | Analytic number theory. |

Robin and Lagarias are two separate inequalities, even though the working passport is grouped in one file.

## Comparison protocol

For each criterion, record:

1. exact statement and quantifiers;
2. definitions and normalization;
3. original theorem and a stable reference;
4. assumptions and exceptional cases;
5. exact implication both ways between the criterion and RH;
6. formal coverage in Mathlib, if any;
7. possible exact finite subclaims;
8. the actual unresolved proof obligation.

A criterion is not “easier” merely because it has a finite-looking statement. Its equivalence proof may contain the same analytic difficulty as RH.
