# Weil positivity criterion

## Exact Mellin-functional formulation

This passport fixes the strengthened zero-side formulation of Weil's quadratic-functional criterion given by Bombieri.

Let
\[
g\in C_0^\infty((0,\infty);\mathbb C),
\qquad
G(s)=\widetilde g(s):=\int_0^\infty g(x)x^{s-1}\,dx.
\]
Let \(\widetilde{\bar g}\) be the Mellin transform of the pointwise complex conjugate of \(g\). Define
\[
Q_W(g):=
\sum_{\rho}
\widetilde g(\rho)\widetilde{\bar g}(1-\rho)
=
\sum_{\rho}
G(\rho)\overline{G(1-\overline{\rho})},
\]
where the sum is over all nontrivial zeros of \(\zeta(s)\), counted with multiplicity.

**Bombieri's strengthened Weil criterion:** RH is equivalent to
\[
Q_W(g)>0
\]
for every nonzero complex-valued \(g\in C_0^\infty((0,\infty))\).

On RH, \(1-\overline{\rho}=\rho\), and therefore
\[
Q_W(g)=\sum_\rho |G(\rho)|^2.
\]
The strict sign in this formulation is part of the cited theorem. It must not be silently replaced with a different quadratic-functional normalization or a different test-function class.

## Relation to the explicit formula

Weil's criterion is rooted in positivity of the explicit formula on an admissible space of test functions. The displayed Bombieri formulation fixes the Mellin transform and test class on the zero side. A finite or otherwise restricted subfamily of test functions is not the full criterion.

## Sources

- André Weil, “Sur les ‘formules explicites’ de la théorie des nombres premiers,” *Comm. Lund* (volume dedicated to Marcel Riesz), 1952, 252–265.
- Enrico Bombieri, “Remarks on Weil's quadratic functional in the theory of prime numbers, I,” *Rendiconti di Matematica e delle sue Applicazioni*, series 9, 11 (2000), no. 3, 183–233. [Article and PDF](https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_183_0).

## Research obligations

- Reconstruct the explicit-formula identity with the exact Mellin transform, involution, prime sum, and archimedean term.
- Establish convergence of the zero sum in the chosen test class and preserve multiplicities.
- Verify the converse implication in the exact Bombieri formulation; positivity on finitely many tests is not sufficient.
- Compare any proposed local quadratic-form or spectral model with this exact normalization before transferring a theorem.

**Passport status:** test class, Mellin convention, strict sign, zero multiplicities, and primary theorem source recorded. The equivalence is not independently reproved here.
