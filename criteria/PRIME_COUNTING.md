# von Koch and prime-counting criteria

## Chebyshev-function formulation

Let the von Mangoldt function be

$$
\Lambda(n)=
\begin{cases}
\log p,& n=p^k\text{ for a prime }p\text{ and integer }k\ge1,\\
0,&\text{otherwise},
\end{cases}
$$

and define

$$
\psi(x)=\sum_{n\le x}\Lambda(n).
$$

A classical equivalent form of RH is

$$
\boxed{
\psi(x)=x+O\!\left(x^{1/2}(\log x)^2\right)
\quad (x\to\infty).
}
$$

A related prime-counting form is

$$
\pi(x)=\operatorname{Li}(x)+O\!\left(x^{1/2}\log x\right)
\quad (x\to\infty).
$$

The exact theorem statement, treatment of real x, and logarithmic-integral convention must match the cited source.

## Sources

- MAA review of Equivalents of the Riemann Hypothesis, Volume Two: https://old.maa.org/press/maa-reviews/equivalents-of-the-riemann-hypothesis-volume-two-analytic-equivalents
- Brent's exposition on primes, zeta, and sums over zeros: https://maths-people.anu.edu.au/~brent/pd/Brent-CARMA21.pdf

## Research questions

- Which error term formulation offers the cleanest bridge to an exact prime-sum estimate?
- Can the error bound be derived with all implied constants and ranges explicit?
- How does the inert-prime estimate in the published proof compare with the classical global psi(x) estimate?
- Which portions of the explicit formula can be formalized independently?

A numerical prime-counting error plot over a finite interval is not the asymptotic estimate.
