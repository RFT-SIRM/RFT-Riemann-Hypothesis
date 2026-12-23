# Li criterion

## Exact statement

Use the completed Riemann xi-function
\[
\xi(s)=\frac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s).
\]
It is entire, and its zeros are precisely the nontrivial zeros of \(\zeta(s)\), with multiplicity.

For every integer \(n\geq1\), define
\[
\lambda_n=
\frac{1}{(n-1)!}
\left.
\frac{d^n}{ds^n}
\left(s^{n-1}\log\xi(s)\right)
\right|_{s=1},
\]
using a local analytic branch of \(\log\xi\) near \(s=1\).

**Li's criterion:** RH is equivalent to
\[
\lambda_n\geq0\qquad\text{for every integer }n\geq1.
\]

The coefficient also has the symmetric zero-sum representation
\[
\lambda_n=
\lim_{T\to\infty}
\sum_{\substack{\rho\\|\operatorname{Im}\rho|\leq T}}
\left(1-\left(1-\frac1{\rho}\right)^n\right),
\]
where nontrivial zeros are counted with multiplicity. The limit is symmetric in the ordinates; this is not an unordered or absolutely convergent sum.

Multiplication of \(\xi\) by a nonzero constant does not change \(\lambda_n\): its logarithm adds a constant, and the \(n\)-th derivative of \(s^{n-1}\) is zero for \(n\geq1\). The functional-equation normalization and zero-order convention must nevertheless be kept fixed in a derivation.

## Sources

- Xian-Jin Li, “The Positivity of a Sequence of Numbers and the Riemann Hypothesis,” *Journal of Number Theory* 65 (1997), no. 2, 325–333. DOI: [10.1006/jnth.1997.2137](https://doi.org/10.1006/jnth.1997.2137).
- Jeffrey C. Lagarias, “Li Coefficients: Computation and Properties,” [arXiv:math/0404394](https://arxiv.org/abs/math/0404394), for the coefficient and symmetric zero-sum formulation.

## Research obligations

- Derive the coefficient identity from the Hadamard product with the stated symmetric limiting convention.
- Check analytic continuation, zero multiplicities, and the local logarithm convention against the pinned Lean/Mathlib revision.
- A finite list of computed coefficients is finite evidence only; it does not establish \(\lambda_n\geq0\) for every \(n\).

**Passport status:** statement, derivative normalization, multiplicities, symmetric ordinate limit, and bibliographic identifier recorded. No independent proof of the equivalence is claimed.
