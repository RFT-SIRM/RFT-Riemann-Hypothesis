# Robin and Lagarias criteria

These are two different arithmetic equivalences. They must not be merged into one inequality.

## Robin criterion

Let

\[
\sigma(n)=\sum_{d\mid n}d
\]

be the sum-of-divisors function and let gamma be Euler's constant.

**Robin's criterion:** RH is equivalent to

\[
\sigma(n)<e^{\gamma}n\log\log n
\qquad\text{for every integer }n>5040.
\]

The strict inequality and the lower cutoff are part of the statement.

Source: Guy Robin, “Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann”, Journal de théorie des nombres de Bordeaux 63 (1984), 187–213:
https://www.numdam.org/item/JTNB_1984__63_187_0/

## Lagarias criterion

Let

\[
H_n=\sum_{j=1}^{n}\frac1j.
\]

**Lagarias's criterion:** RH is equivalent to

\[
\sigma(n)\le H_n+\exp(H_n)\log(H_n)
\qquad\text{for every integer }n\ge1,
\]

with equality only for n = 1.

The all-n quantifier and equality exception are part of the formulation.

Source: Jeffrey C. Lagarias, “An Elementary Problem Equivalent to the Riemann Hypothesis”, American Mathematical Monthly 109 (2002), 534–543:
https://doi.org/10.1080/00029890.2002.11919883
Preprint: https://arxiv.org/abs/math/0008177

## Research questions

- Which arithmetic subclaims admit exact certificates for small n?
- What estimates for large n carry the actual equivalence proof?
- Can one identify a genuinely new inequality that is not already a reformulation of a known criterion?
- What is the formal status of sigma, harmonic numbers, logarithm, and Euler's constant in the pinned environment?

Checking all n up to a large cutoff is finite evidence only. It cannot establish either universal inequality.
