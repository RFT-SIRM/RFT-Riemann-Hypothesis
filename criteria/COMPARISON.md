# Comparative map of classical RH criteria

**Audit snapshot:** 23 December 2026.  
**Scope:** exact formulations and proof-obligation comparison. These are established classical equivalences; this document does not reprove them.

## 1. Six formulations, six universal obligations

| Criterion | Object quantified over | Equivalent condition | Main burden exposed by the formulation |
|---|---|---|---|
| Li | Every integer \(n\geq1\) | Nonnegativity of the Li coefficient \(\lambda_n\). | Uniform coefficient positivity and control of the symmetric zero sum. |
| Weil/Bombieri | Every nonzero complex \(g\in C_0^\infty((0,\infty))\) | Strict positivity of a Mellin quadratic functional. | Explicit formula, archimedean term, test-function admissibility, and zero-sum convergence. |
| Nyman–Beurling | A complex span and its closure in \(L^2(0,1)\) | Density of fractional-part functions or approximation of the constant indicator. | Hardy-space/Blaschke-product structure and exact Mellin transforms of the generators. |
| Robin | Every integer \(n\geq5041\) | A strict upper bound for \(\sigma(n)\). | Extremal divisor-sum ratios and the transition to highly/colossally abundant integers. |
| Lagarias | Every integer \(n\geq1\) | A harmonic-number inequality with one equality case. | Equivalence to Robin's bound and sharp global control of \(\sigma(n)\). |
| von Koch | All sufficiently large real \(x\) | \(\pi(x)-\operatorname{Li}_2(x)=O(\sqrt{x}\log x)\), equivalently the stated \(\psi\)-error. | Zero-sensitive prime-counting error bounds and the explicit formula. |

These criteria are not separate hypotheses to be solved independently. A proof of any one exact equivalence yields RH and hence the others. Numerical validation of finitely many coefficients, functions, integers, or values of \(x\) never establishes the universal quantifier.

## 2. Relation to the published compact proof

The pinned Alpöge/Sernau proof is organized around a specialized one-sided prime-error bound for weighted primes in a residue class with a quadratic-character/non-splitting weight. Its chain is mapped in [PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](../proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md).

That route is structurally closest to the prime-counting family, because both control summatory prime objects using analytic information about zeta/L-functions. They are not the same theorem:
- von Koch is a global estimate for \(\pi(x)\), equivalently a standard \(\psi(x)\) error bound;
- the published proof controls a normalized, character-weighted prime-error function for a selected modulus and uses a one-sided Landau argument;
- a map from that specialized estimate to the global von Koch criterion requires its own explicit deduction.

The Weil and Li formulations also use explicit-formula structures, but their positivity quantifiers are not automatically supplied by the one-sided estimate. Nyman–Beurling and the divisor-sum criteria move the problem into functional analysis and extremal arithmetic; they do not remove the proof obligations.

## 3. Normalization controls

- **Zeros:** zero sums count nontrivial zeros with multiplicity. Conditional sums retain their source's symmetric limiting prescription.
- **Mellin transform:** use \(\widetilde g(s)=\int_0^\infty g(x)x^{s-1}\,dx\); do not replace it with a Fourier transform without the logarithmic change of variables and measure.
- **Test functions:** the Weil passport uses the full complex-valued \(C_0^\infty((0,\infty))\) class. A selected finite subfamily is not the criterion.
- **Scalar field:** the Nyman passport records the complex version. Real-coefficient variants must be treated explicitly.
- **Divisor sums:** Robin has strict inequality and cutoff \(n\geq5041\); Lagarias has a non-strict inequality for all \(n\geq1\) with equality only at \(n=1\).
- **Prime counting:** \(\operatorname{Li}_2(x)=\int_2^xdt/\log t\) differs by a constant from the principal-value logarithmic integral; the Big-O statement is unaffected, but a formal definition must choose one convention.

## 4. Research-selection boundary

No criterion is selected here as the first RFT-SIRM proof route. S14 must first specify one candidate RFT object and a theorem-level map to one exact criterion, including all domains, normalizations, and hypotheses. Only then should novelty and proof obligations be compared with the literature.

The portfolio bridge audit remains negative at this snapshot: no current graph, SU(2), cosmology, or field-theory invariant has a proved identification with a zeta zero, prime explicit formula, or RH quadratic form. General-Field-Theory FT-4 is a candidate for investigation, not an established bridge. See [RFT_PORTFOLIO_BRIDGE_AUDIT.md](../proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md).

**Acceptance:** exact statements, source passports, and their principal proof-obligation differences are recorded. This is not a proof of RH, not a proof of each equivalence, and not selection of the independent RFT-SIRM target.
