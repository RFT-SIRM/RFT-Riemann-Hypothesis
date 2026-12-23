# Li criterion

## Statement

Let xi(s) be the completed Riemann xi-function,

$$
\xi(s)=\frac12 s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s).
$$

For each positive integer n, define the Li coefficient by

$$
\lambda_n =
\frac{1}{(n-1)!}
\left.
\frac{d^n}{ds^n}
\left(s^{n-1}\log \xi(s)\right)
\right|_{s=1}.
$$

With the corresponding symmetric limiting convention over nontrivial zeros rho, it can also be written as

$$
\lambda_n=\sum_{\rho}\left(1-\left(1-\frac1{\rho}\right)^n\right).
$$

**Li's criterion:** RH is equivalent to

$$
\lambda_n\ge 0\qquad\text{for every integer }n\ge1.
$$

## Source and conventions

Xian-Jin Li, “The positivity of a sequence of numbers and the Riemann hypothesis”, Journal of Number Theory 65 (1997), 325–333. DOI: https://doi.org/10.1006/jnth.1997.2141

The sum over zeros is not an ordinary absolutely convergent sum. Its symmetric limiting convention and multiplicity convention must be preserved. The xi-function normalization must also match the source.

## Research questions

- Which exact definition of xi and which derivative identity are used in the formal source?
- Can the coefficients be expressed through exact rational or algebraic approximations with certified error bounds?
- What part of positivity can be reduced to a family of exact inequalities?
- Does the pinned Mathlib revision contain an adequate formal definition or proof of the equivalence?

No coefficient computation, however extensive, proves positivity for every n without a universal argument.
