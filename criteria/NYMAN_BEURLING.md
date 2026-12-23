# Nyman–Beurling criterion

## Exact \(L^2\) statement

For \(0<\theta\leq1\) and \(0<t\leq1\), define
$$
\rho_\theta(t)=\left\{\frac{\theta}{t}\right\},
$$
where \(\{u\}=u-\lfloor u\rfloor\) is the fractional part.

Let \(\mathcal B\) be the complex linear space of finite combinations
$$
f(t)=\sum_{k=1}^{N}c_k\rho_{\theta_k}(t),
\qquad
c_k\in\mathbb C,\quad 0<\theta_k\leq1,\quad
\sum_{k=1}^{N}c_k\theta_k=0.
$$
The ambient space is complex \(L^2((0,1),dt)\), with Lebesgue measure.

The following statements are equivalent:
1. \(\zeta(s)\neq0\) for every \(s\) with \(\Re s>1/2\);
2. \(\mathcal B\) is dense in \(L^2(0,1)\);
3. the indicator \(1_{(0,1]}\) belongs to the \(L^2\)-closure of \(\mathcal B\).

By the functional equation and symmetry of nontrivial zeros about \(\Re s=1/2\), item 1 is equivalent to RH.

The coefficient field is \(\mathbb C\) in this formulation. Real-coefficient variants occur in the literature; the scalar field must be explicit in any formal closure statement.

## Sources

- Bertil Nyman, *On the One-Dimensional Translation Group and Semi-Group in Certain Function Spaces*, Ph.D. thesis, Uppsala University (1950).
- Arne Beurling, “A Closure Problem Related to the Riemann Zeta-Function,” *Proceedings of the National Academy of Sciences* 41 (1955), no. 5, 312–314. DOI: [10.1073/pnas.41.5.312](https://doi.org/10.1073/pnas.41.5.312).
- Anne de Roton, “Généralisation du critère de Beurling et Nyman pour l'hypothèse de Riemann,” *Comptes Rendus Mathématique* 340 (2005), 191–194. DOI: [10.1016/j.crma.2004.11.023](https://doi.org/10.1016/j.crma.2004.11.023). The article states the complex-valued fractional-part space and the equivalent density assertions.

## Research obligations

- Freeze the complex scalar field and Lebesgue \(L^2\) convention.
- Reconstruct the equivalence between density of the entire space and approximation of the indicator.
- Track the Mellin transform identity for the generators and the zero-free half-plane argument.
- A finite-dimensional approximation to the indicator is not the density theorem.

**Passport status:** generators, coefficient constraint, scalar field, ambient space, closure formulation, and source references recorded. No independent proof of the equivalence is claimed.
