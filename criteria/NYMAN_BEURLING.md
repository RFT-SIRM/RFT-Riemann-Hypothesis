# Nyman–Beurling criterion

## Statement

For 0 < theta ≤ 1 and 0 < x < 1, define

\[
\rho_{\theta}(x)=\left\{\frac{\theta}{x}\right\},
\]

where braces denote fractional part.

Consider the finite linear combinations

\[
f(x)=\sum_{j=1}^{N}c_j\rho_{\theta_j}(x),
\qquad
0<\theta_j\le1,
\qquad
\sum_{j=1}^{N}c_j\theta_j=0.
\]

The Nyman–Beurling criterion states that RH is equivalent to density of this family in L2(0,1), with the exact function-space and closure conventions as specified by the source.

## Source

Nyman–Beurling criterion overview and references:
https://mathworld.wolfram.com/Nyman-BeurlingCriterion.html

A modern source using the fractional-part notation rho_theta(t) is:
https://www.numdam.org/item/10.5802/cml.71.pdf

## Research questions

- Fix the real or complex scalar field and the exact closure statement.
- Record the precise class of admissible theta values and coefficient constraints.
- Identify the equivalent formulation in terms of distance to the constant function, if used.
- Determine what functional-analytic statements are available in the pinned Mathlib environment.

A finite approximation of the target function is not the density theorem.
