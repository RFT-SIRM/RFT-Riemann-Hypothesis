# Robin and Lagarias criteria

These are two distinct arithmetic equivalences. Their inequalities, quantifiers, and exceptional cases must not be merged.

## Robin criterion

Let
\[
\sigma(n)=\sum_{d\mid n}d
\]
be the sum-of-divisors function and let \(\gamma\) be Euler's constant.

**Robin's criterion:** RH is equivalent to
\[
\sigma(n)<e^\gamma n\log\log n
\qquad\text{for every integer }n\geq5041.
\]
The strict inequality and cutoff \(n>5040\) are part of the theorem.

**Original source:** Guy Robin, “Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann,” *Journal de Mathématiques Pures et Appliquées* 63 (1984), fascicle 2, 187–213. A scan of the original paper is available [here](https://zakuski.utsa.edu/~jagy/Robin_1984.pdf). The previous journal attribution to *Journal de théorie des nombres de Bordeaux* was incorrect.

## Lagarias criterion

Let
\[
H_n=\sum_{j=1}^{n}\frac1j.
\]

**Lagarias's criterion:** RH is equivalent to
\[
\sigma(n)\leq H_n+\exp(H_n)\log(H_n)
\qquad\text{for every integer }n\geq1,
\]
with equality only for \(n=1\).

The all-\(n\) quantifier and equality exception are part of the formulation. This is not Robin's inequality with only a changed constant; it is a separate equivalent statement.

**Original source:** Jeffrey C. Lagarias, “An Elementary Problem Equivalent to the Riemann Hypothesis,” *The American Mathematical Monthly* 109 (2002), no. 6, 534–543. DOI: [10.1080/00029890.2002.11919883](https://doi.org/10.1080/00029890.2002.11919883). Author preprint: [arXiv:math/0008177](https://arxiv.org/abs/math/0008177).

## Research obligations

- Reconstruct Robin's extremal-integer implications with the exact cutoff and strictness.
- Reconstruct Lagarias's conversion to Robin's inequality, including the harmonic-number estimates.
- Exact certificates for small \(n\) check finite cases only; they do not prove either universal inequality.
- Any new divisor inequality must be compared with both criteria before it is presented as novel.

**Passport status:** both exact statements and exceptional cases recorded; Robin's journal attribution corrected. Neither equivalence is independently reproved here.
