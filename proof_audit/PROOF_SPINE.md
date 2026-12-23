# Proof spine of the compact Alpöge/Sernau development

**Source:** lsernau/grh-lean/grh-compact/  
**Commit:** 72fead102f663d5c7a407964a13dc0cf9d977207

This is a source map for the compact Lean artifact, not a classical proof.

## 1. Main chain

The compact source states the final argument in src/New/Main.lean:

1. Theorem A (Data.short_forms) constructs short lifts with controlled norms and an index bound.
2. Theorem B (Data.enough_forms) supplies a small set of translates spanning almost all target forms.
3. Theorem C (Data.integral_forms_long) supplies a lower bound for the covolume of a nearly spanning integral family, using integral forms and height estimates.
4. These ingredients are combined in star_inequality to control the remainder in the weighted prime count:

$$
m\,\mathrm{remainder}\leq (\log b)^2\,\mathrm{budget}.
$$

5. The estimate on the remainder is converted into an eventual one-sided prime-sum estimate in eventually_primeError_le_rpow. The source comment describes the exponent as $8\varepsilon-\tfrac12$.
6. A Landau-type lemma, entireL_ne_zero_of_primeError_le, turns the one-sided prime-error bound into non-vanishing of the relevant entire L-function in a right half-plane.
7. New.grh obtains the Dirichlet L-function non-vanishing statement for all moduli and characters, with the principal-character pole exception.
8. New.zeros_on_line and New.zeta_zeros_on_line use the functional equation to place the relevant zeros on the critical line.

## 2. Source map

| Mathematical role | Lean declaration | Source file |
|---|---|---|
| Theorem A: short forms | Data.short_forms | src/New/Endgame/ShortAndEnough.lean |
| Theorem B: enough forms | Data.enough_forms | src/New/Endgame/ShortAndEnough.lean |
| Level prime pays the excess | Data.heightPerRow_le | src/New/Endgame/ShortAndEnough.lean |
| Prime-error remainder identity | Data.remainder_eq | src/New/Endgame/ShortAndEnough.lean |
| Theorem C: integral forms are long | Data.integral_forms_long | src/New/Endgame/LongForms.lean |
| Family assembled from A and B | Data.exists_family_covolumeSq_le | src/New/Endgame/LongForms.lean |
| Main inequality | star_inequality | src/New/Main.lean |
| One-sided prime-error estimate | eventually_primeError_le_rpow | src/New/Main.lean |
| Landau non-vanishing step | entireL_ne_zero_of_primeError_le | src/New/Endgame/OneSidedCriterion.lean |
| Dirichlet L-function non-vanishing | New.grh | src/New/Main.lean |
| Final zero-location deductions | New.zeros_on_line, New.zeta_zeros_on_line | src/New/Main.lean |

The guide identifies A as the short-forms theorem, B as the enough-forms theorem, and C as the integral-forms-long theorem. The compact Main file records how they feed the main inequality; this table fixes the source locations at the pinned revision.

## 3. What the reconstruction must recover

The classical reconstruction must recover:

- the arithmetic construction of the auxiliary imaginary quadratic field and the inert-prime class used in the reduction;
- the precise weighted prime sums and the meaning of the remainder;
- the geometric and automorphic objects behind the source forms, target forms, projected Poincaré series, and theta lifts;
- the quantitative norm and index bounds in A and B;
- the covolume and height estimates in C, including the product-formula input;
- all choices of scales, admissible ranges, and exceptional cases;
- the exact cancellations that yield the main inequality;
- the one-sided analytic criterion and its implication for non-vanishing.

A Lean declaration is evidence that the kernel accepts a term of the stated type in the pinned environment. It is not a substitute for deriving these mathematical estimates in a readable exposition.

## 4. Reading order

1. Statements.lean and Main.lean — freeze theorem types and final deduction.
2. New/Main.lean — read the proof-spine comment, scale table, main inequality, prime-error bound, and final GRH deduction.
3. New/Endgame/ShortAndEnough.lean — A, B, the level choice, and the remainder identity.
4. New/Endgame/LongForms.lean — C and the covolume assembly.
5. New/Endgame/OneSidedCriterion.lean — the analytic criterion and Landau lemma.
6. Follow each imported definition and theorem to its source and cited literature before writing a classical proof.

## 5. Current status

This source map has been inspected against the pinned repository. The proof has not been rebuilt locally here. Theorem A, B, and C have not yet been independently reconstructed in classical mathematics.
