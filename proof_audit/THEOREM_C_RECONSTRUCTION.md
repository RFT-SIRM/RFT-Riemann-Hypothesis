# Theorem C — integral forms are long: source-level reconstruction

**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, project `grh-compact`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.  
**Primary declaration:** `New.Data.integral_forms_long`, `grh-compact/src/New/Endgame/LongForms.lean`.  
**Status:** exact statement, quantitative height balance, and proof architecture reconstructed; classical automorphic/Selmer/product-formula inputs itemized. This is not a HUMAN_RECONSTRUCTED proof. No local Lean build, theorem-specific axiom report, or checker replay is claimed.

Pinned sources: [LongForms.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean), [RowVolume.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean), [LiftVolumeHeight.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean), [OneDeterminant.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean).

## 1. Exact statement and hypotheses

Put (D_r=\mathrm{rowDim}=\dim_{\mathbb C}(\mathrm{rows})), (H=\mathrm{mainHeight}), and (L=\mathrm{logB}\cdot\mathrm{budget}). The pinned theorem is conditional on:

- a linearly independent family (y:\mathrm{Fin}(n)\to\mathrm{rows});
- the near-spanning lower bound
  [
  (1-4b^{-2})D_r\le n;
  ]
- a local-to-global index bound `D.IndexLe y δ`;
- an all-automorphism covolume estimate
  [
  \operatorname{covolumeSq}(\Theta_1\circ y,\sigma)\le e^V
  \quad\text{for every }\sigma\in\operatorname{Aut}(\mathbb C).
  ]

Under these hypotheses, `Data.integral_forms_long` proves
[
\boxed{D_r\bigl(H-3L\bigr)\le V+2\delta.}
]
In the source notation this is
[
D.\mathrm{rowDim}
\left(D.\mathrm{mainHeight}
-3D.\mathrm{logB}\,D.\mathrm{budget}\right)
\le V+2\delta.
]

The theorem is a lower bound on the covolume/height cost of the lifted family. It is not by itself RH; it is the third quantitative input in the A/B/C argument.

## 2. The two height estimates

The proof constructs, for every prime (ell) and every field isomorphism (\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell), an (m)-fold twist (\theta_\iota) satisfying `Data.IsFitFamily`. It then bounds the same normalized volume ratio in opposite directions.

### C1 — upper height of the twisted-to-untwisted volume ratio

The lemma `Data.heightLe_volume_rows` proves
[
\operatorname{HeightLe}
\left(V+2\delta+D_r b,\;
\iota\mapsto\frac{\mathfrak z(\theta_\iota)}{\mathfrak z(1)}
\right).
]

Here:
- the input family (y) supplies the initial independent vectors and the all-conjugates Gram/covolume bound (e^V);
- `D.IndexLe y δ` supplies a local determinant-divisor budget (\delta);
- `D.crude_rows` supplies a spanning family of auxiliary rows. These rows have bounded conjugate norms and become integral after the prescribed scalar correction for twists at primes coprime to their level norm;
- `exists_extend_basis_of_span_eq_top` completes (y) to a basis using that spanning family;
- `one_determinant` converts the archimedean Gram bound, the local index matrices, the scalar-height cost, and integrality of pairings into a height bound for the determinant ratio.

The key determinant lemma is in `New/Heights/OneDeterminant.lean`. In its general form, if a basis has an all-conjugates Gram determinant bound (e^\alpha), a nonzero scalar (\gamma) has height cost (g), local exponents (e_\ell) sum to at most (\delta), and local matrices of determinant norm at least (e^{-e_\ell}|\iota(\gamma)|^k) recombine the lifted basis into an integral lattice with integral pairings, then the squared-volume ratio has height at most
[
\alpha+2\delta+kg.
]
The two occurrences of (\delta) come from the local determinant/Gram comparison. In Theorem C the crude-row scalar contributes the (D_r b) term after the source's scale estimates.

### C2 — opposing height bound from the factorization into single lifts

The lemma `Data.volume_iota_eq_prod_liftVolume` in `New/Rows/RowVolume.lean` factors the full (m)-fold lift volume:
[
\mathfrak z(\vartheta)
=|c_{\mathrm{vol}}(\vartheta)|^{D_r}
\prod_{j=1}^{m}\lambda_j(\vartheta^j),
\qquad
\lambda_j(\vartheta^j)=\mathrm{liftVolume}(\vartheta,j).
]
The scalar (c_{\mathrm{vol}}) is nonzero and has `CostsSquares` cost (m^2). The identity is obtained from the auxiliary-lift inner-product formula, the iterated/triangular lift identity, common Hecke–Rallis comparison factors, and the chosen terminal level index.

For every (jin{1,ldots,m}), `heightLe_liftVolume_ratio` in `New/Rows/LiftVolumeHeight.lean` proves
[
\operatorname{HeightLe}
\left(D_r k(\mathrm{logB}\,B_0-\mathrm{dirCost}),\;
\iota\mapsto
\frac{\lambda_j(1)}{\lambda_j(\theta_\iota^j)}
\right),
\qquad
B_0=\frac{\mathrm{budget}}{mk}.
]
Its proof compares the two single-step Gram volumes using a compressed Gram operator. The archimedean determinant bound is obtained from comparison forms and a trace/eigenvalue estimate. The local (\ell)-adic determinant bound uses the denominator statement in `IsFitFamily`, integral test vectors, and a p-adic Auerbach-basis construction. The remaining Hecke-value ratio is controlled by `heightLe_inv_heckeValueProd_div` in `New/Rows/HeckeValueHeight.lean`.

Multiplying over (j), using (mkB_0=\mathrm{budget}) and (mk\,\mathrm{dirCost}=H), and including the scalar (c_{\mathrm{vol}}), gives
[
\operatorname{HeightLe}
\left(2D_r(2L-H),\;
\iota\mapsto
\frac{\mathfrak z(1)^2}{\mathfrak z(\theta_\iota)^2}
\right).
]
The factor 2 is because the squared volume ratio is used.

## 3. The twist and integrality interfaces

The twist family is not an arbitrary choice. `exists_isFitFamily` in `New/Selmer/FitTwistsExist.lean` constructs one twist for each prime/embedding pair. The exact structure `Data.IsFitFamily` in `New/Selmer/FitTwists.lean` requires:

1. the twist conductor/level norm is coprime to the corresponding rational prime;
2. for every lift index (j), local denominators of the good-lift image and the relevant rank-one trivial-lift lines are controlled by exponents (\gamma_\ell) with
   [
   \sum_{\ell\in T}\gamma_\ell\le B_0
   ]
   for every finite set of primes (T);
3. inverse ratios of ramified-pair Hecke values have height at most (x^{999}).

The construction uses finite Hecke eigenspace decompositions, rank-one row data, Selmer-length shortening after anticyclotomic twisting, and a denominator estimate `denominatorLe_rowBudget`. The local row budget is summed over primes using the product/factorization bounds in `FitTwistsExist.lean`; the global allowance is (B_0=\mathrm{budget}/(mk)). The source comments relate these inputs to Ribet-style congruence methods, Selmer groups, and integrality of Petersson-norm ratios. Those references still require an independent statement-by-statement literature check.

The auxiliary spanning family `D.crude_rows` in `New/Exchange/CrudeRows.lean` is also a substantive input, not a free completion lemma. It proves that forms on the selected principal level are spanned by (y) for which:
- for every twist and every prime coprime to the twist level, the corrected full lift is integral;
- every complex conjugate of the untwisted row form has squared Weyl norm at most (e^{x_1^2b^2}).

Its proof passes through tidy grid-period data, a grid-path climb of cost (2m^2) squares, clearing denominators of end periods, an end-period archimedean bound, and a pairing identity. The resulting scalar costs (2m^2) squares. The period, integrality, and uniform conjugate estimates are all needed by the determinant step.

## 4. Product-formula closure of Theorem C

The height of a family (z_\iota) is defined in `New/Heights/Heights.lean` using one common nonzero multiplier (A), an archimedean bound on every conjugate of (A), local bounds on (\iota(Az_\iota)), and a uniform bound for the sum of local exponents over finite sets of primes. Heights are subadditive under products and scale under powers.

The exact closure in `Data.integral_forms_long` is:
[
R_\iota=\frac{\mathfrak z(\theta_\iota)}{\mathfrak z(1)},
\qquad
R_\iota^2\,R_\iota^{-2}=1.
]
C1 gives `HeightLe` for (R^2) with bound (2(V+2\delta+D_rb)); C2 gives `HeightLe` for (R^{-2}) with bound (2D_r(2L-H)). Their product is the constant family (1), so `HeightLe.nonneg` and the rational product formula imply
[
0\le
2(V+2\delta+D_rb)+2D_r(2L-H).
]
The source's scale estimate gives (b\le L). Rearranging yields
[
D_r(H-3L)\le V+2\delta,
]
which is precisely Theorem C.

This is the global mechanism: the first height estimate sees the finite-family index and archimedean size; the second sees the gain from the (m) individual theta lifts; the product formula prevents both opposing height bounds from being simultaneously too small.

## 5. How C joins A and B

The source lemma `Data.exists_family_covolumeSq_le` in `LongForms.lean` combines the already mapped A and B statements:

- A supplies a spanning set of short integral ramified forms, a uniform all-conjugates norm bound, and a finite-translate local index estimate.
- B selects finitely many translates whose projected Poincaré images span at least (1-4b^{-2}) of the row dimension, with total translate cost at most (5D_r\log(1+b^2)).
- A basis is selected from the resulting image family. Its length (n), index (delta), and squared covolume satisfy
  [
  (1-4b^{-2})D_r\le n,\qquad
  \delta\le5D_r\log(1+b^2)\,\mathrm{budget},
  ]
  and
  [
  \operatorname{covolumeSq}(\Theta_1\circ y,\sigma)
  \le
  \exp\left(n(H-m\,\mathrm{remainder}+L)\right)
  ]
  for every complex automorphism (sigma).

These are exactly the hypotheses needed to feed C into the global main inequality. The chain is not complete until those source-level estimates and all their classical inputs are reconstructed; no stronger status is assigned here.

## 6. Classical obligations still open

| ID | Pinned formal input | Classical derivation / source verification still required | Main files |
|---|---|---|---|
| C-1 | `Data.exists_isFitFamily`, `Data.IsFitFamily` | Reconstruct the twist selection for every prime and (\ell)-adic embedding; the finite Hecke eigenspace/rank-one row reduction; Selmer-length shortening; the Ribet-style denominator estimate; the finite-prime budget (B_0); and the Hecke-value height bound. Check all hypotheses for every lift index and every ramified pair. | `New/Selmer/FitTwistsExist.lean`, `New/Selmer/FitTwists.lean`, `New/Selmer/DenominatorBound.lean`, `New/Selmer/RibetElement.lean`, `New/Rows/HeckeValueHeight.lean` |
| C-2 | `Data.crude_rows` | Reconstruct the spanning argument for the auxiliary rows, tidy/grid-period identities, the (2m^2)-square scalar cost, clearing denominators in the end-period, integrality at primes prime to the twist level, and the all-conjugates bound (e^{x_1^2b^2}). | `New/Exchange/CrudeRows.lean`, `New/Exchange/CostOfSquares.lean`, `New/Exchange/GridFirstColumns.lean` |
| C-3 | `Data.volume_iota_eq_prod_liftVolume` | Derive the factorization of the full chain Gram determinant into the scalar factor and the (m) single-lift determinants. Check the auxiliary-lift injectivity/inner-product identity, iterated triangular lift identity, common Hecke–Rallis constants, and terminal level-index normalization. | `New/Rows/RowVolume.lean`, `New/Trace/GoodFormTransfer.lean`, `New/Rows/LiftVolumeHeight.lean` |
| C-4 | `heightLe_liftVolume_ratio`, `norm_det_compressedGramOp_{padic,arch}_le` | Reconstruct the compressed-Gram determinant identity, the archimedean eigenvalue/trace bound, the local p-adic Auerbach and integrality argument, and the Hecke-value ratio contribution. Keep the full quantification over twists, conjugates, primes, and embeddings explicit. | `New/Rows/LiftVolumeHeight.lean`, `New/Rows/ComparisonForms.lean`, `New/Rows/HeckeValueHeight.lean` |
| C-5 | `exists_extend_basis_of_span_eq_top`, `one_determinant`, `heightLe_volume_rows` | Write the basis-completion and determinant-height argument classically: the crude auxiliary forms complete the near-spanning independent family, local index matrices and the scalar cost produce integral lifted combinations, integral pairings bound the Gram determinant p-adically, and all-conjugate size controls it archimedeanly. | `New/Heights/OneDeterminant.lean`, `New/Exchange/CrudeRows.lean`, `New/Endgame/LongForms.lean` |
| C-6 | `HeightLe.nonneg`, `log_product_formula`, final rearrangement | Derive the height calculus and nonnegativity of the constant family (1) from the rational product formula, then verify the exact factor of two, the (b\le\mathrm{logB}\cdot\mathrm{budget}) estimate, and the coefficient (3) in (H-3L). | `New/Heights/Heights.lean`, `New/Endgame/LongForms.lean` |

### Literature boundary

The pinned source comments name the literature supporting the ingredients, including Ribet/Wiles and later Selmer-twist work, Prasanna's integrality of Petersson-norm ratios, Harris's cohomological automorphic forms, Grobner–Harris–Lin period factorization, Böcherer–Dummigan–Schulze-Pillot and Zhang on theta-lift/Selmer comparisons, and Gaudron/Bombieri–Gubler on heights. These comments are provenance pointers, not substitutes for checking exact theorem statements and hypotheses. The wider upstream bibliography audit is incomplete (see the pinned compact `REFERENCES.md`): many citations have not been checked directly or have no precise location.

## 7. Acceptance status

S11 is **complete at the planned itemized-obligation level**: the exact theorem hypotheses and conclusion, both opposing height estimates, the Selmer-twist and crude-row interfaces, the full-volume factorization, the determinant/product-formula mechanism, and six groups of outstanding classical inputs are recorded. This does not claim a self-contained classical proof or promote Theorem C to `HUMAN_RECONSTRUCTED`.

The pinned Lean source remains an external read-only artifact. No local Lean build, `#print axioms` report, Comparator run, or independent kernel replay has been performed here.
