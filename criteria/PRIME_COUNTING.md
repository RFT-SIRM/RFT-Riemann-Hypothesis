# von Koch and prime-counting criteria

## Definitions

Let the von Mangoldt function be
$$
\Lambda(n)=
\begin{cases}
\log p,&n=p^k\text{ for a prime }p\text{ and integer }k\geq1,\\
0,&\text{otherwise},
\end{cases}
$$
and define, for real \(x\geq2\),
$$
\psi(x)=\sum_{n\leq x}\Lambda(n),
\qquad
\pi(x)=\#\{p\leq x:p\text{ prime}\}.
$$
Fix the logarithmic-integral normalization
$$
\operatorname{Li}_2(x)=\int_2^x\frac{dt}{\log t}.
$$
It differs by an additive constant from the principal-value convention \(\operatorname{li}(x)\); this does not affect the asymptotic error term below.

## Equivalent RH statements

**von Koch's prime-counting form** is
$$
\boxed{
\pi(x)=\operatorname{Li}_2(x)+O\!\left(\sqrt{x}\log x\right)
\quad(x\to\infty).
}
$$

An equivalent Chebyshev-function form is
$$
\boxed{
\psi(x)=x+O\!\left(\sqrt{x}(\log x)^2\right)
\quad(x\to\infty).
}
$$
Both estimates are equivalent to RH. The equivalence uses the explicit formula and the standard relations between \(\pi(x)\), prime powers, and \(\psi(x)\); the two error expressions are not identical term by term.

## Sources

- Helge von Koch, “Sur la distribution des nombres premiers,” *Acta Mathematica* 24 (1901), no. 1, 159–182. DOI: [10.1007/BF02403071](https://doi.org/10.1007/BF02403071). [Original article at Project Euclid](https://projecteuclid.org/journals/acta-mathematica/volume-24/issue-none/Sur-la-distribution-des-nombres-premiers/10.1007/BF02403071.pdf).
- American Institute of Mathematics, *The Riemann Hypothesis*, sections C.1.b and C.2.a.i: [AIM notes](https://www.aimath.org/WWN/rh/rh.pdf).
- Jeffrey C. Lagarias, “An Elementary Problem Equivalent to the Riemann Hypothesis,” [arXiv:math/0008177](https://arxiv.org/abs/math/0008177).

## Research obligations

- Fix endpoint conventions for \(\pi(x)\), \(\psi(x)\), and the logarithmic integral in any formal theorem.
- Derive the passage between the two summatory forms with the prime-power contribution and partial summation explicit.
- Preserve whether a source states \(O(\sqrt{x}\log x)\), \(O(\sqrt{x}\log^2x)\), or \(O(x^{1/2+\varepsilon})\); these forms are related but not interchangeable without an argument.
- A finite numerical plot is not the asymptotic theorem.

**Passport status:** definitions, both standard RH-equivalent error forms, original von Koch source, and integral convention recorded. No independent proof of the asymptotic equivalences is claimed.
