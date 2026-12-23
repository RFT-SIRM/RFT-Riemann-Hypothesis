# Weil positivity criterion

## Statement at the structural level

Weil's criterion expresses RH as non-negativity of a quadratic form obtained from Weil's explicit formula, for every test function in the appropriate admissible class.

A common Mellin-transform presentation writes, for an admissible test function g and its Mellin transform G,

$$
Q_W(g)=\sum_{\rho}G(\rho)\,
\overline{G(1-\overline{\rho})},
$$

where rho ranges over the nontrivial zeros with multiplicity. Under RH, the terms on the critical line take the corresponding squared-modulus form. Precise formula conventions can differ by normalization and by the placement of archimedean and prime terms.

## Critical proof obligation

The phrase “admissible test function” is part of the theorem, not a detail. A formalization must freeze:

- the smoothness and support conditions;
- Mellin-transform normalization;
- decay and symmetry conditions;
- convergence or limiting prescription for the zero sum;
- the exact quadratic form and sign convention;
- the equivalence theorem being used.

This project will not silently replace Weil's admissible class by an arbitrary set of smooth compactly supported functions. The exact class must be transcribed from a chosen primary source and checked before a Lean statement is written.

## Sources

- Weil's explicit-formula positivity criterion; concise statement and bibliography: https://mathworld.wolfram.com/WeilsPositivityCriterion.html

## Research questions

- Which formulation minimizes convention ambiguity?
- Can the prime and archimedean terms be separated into an explicitly positive or negative form?
- What is the exact test-function space available in the pinned Mathlib environment?
- Can a useful subfamily of tests be handled exactly without mistaking a subfamily for the full criterion?

**Status:** OPEN — source-level admissibility and sign conventions still need a primary-text audit.
