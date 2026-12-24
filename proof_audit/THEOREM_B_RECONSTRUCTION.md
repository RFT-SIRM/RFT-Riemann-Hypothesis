# Theorem B — enough forms: source-level reconstruction

**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, project `grh-compact`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.  
**Primary declaration:** `New.Data.enough_forms`, `grh-compact/src/New/Endgame/ShortAndEnough.lean`.  
**Status:** exact statement and proof architecture reconstructed; classical analytic/automorphic inputs itemized. This is not a HUMAN_RECONSTRUCTED proof. No local Lean build or checker replay is claimed.

Pinned sources: [ShortAndEnough.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean), [FillingTheorem.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/FillingTheorem.lean), [OneDeterminant.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean).

## 1. Exact statement

For the admissible datum $D$ and the projected Poincaré maps
$$
P_s:=D.\mathrm{projectedPoincare}(s):
\mathrm{ramifiedColumns}\longrightarrow\mathrm{rows}
\qquad(s\in G),
$$
`Data.enough_forms` proves
$$
0<\dim_{\mathbb C}(\mathrm{Column}),\qquad
0<D.\mathrm{rowDim},
$$
and there is a finite subset $t\subseteq G$ with
$$
|t|\,\dim_{\mathbb C}(\mathrm{Column})
\leq 5D.\mathrm{rowDim}\,
\log(1+b^2),
$$
while
$$
\dim_{\mathbb C}\left(
\sum_{s\in t}\mathrm{range}(P_s)
\right)
\geq (1-4b^{-2})D.\mathrm{rowDim}.
$$
Here $D.\mathrm{rowDim}=\dim_{\mathbb C}(\mathrm{rows})$. The finite set $t$ consists of translates in the finite group $G$. The conclusion is near-spanning, not exact spanning: the permitted missing dimension is at most $4b^{-2}\,D.\mathrm{rowDim}$.

## 2. The spread property that feeds the theorem

The definition `IsSpread` in `New/Heights/OneDeterminant.lean` is:

For every subspace $F\leq W$, writing $\phi=\dim(F)/\dim(W)$, there is an index $s\in\Theta$ such that
$$
\dim\bigl(B_s^{-1}(F)\bigr)
\leq \left(\frac{1+\phi}{2}+\eta\right)\dim(V).
$$
In this project $V=\mathrm{ramifiedColumns}$, $W=\mathrm{rows}$, $B_s=P_s$, and the filling theorem proves `IsSpread` with $\eta=b^{-2}$.

This is a uniform statement over **every** target subspace $F$. It says that some translate has a sufficiently small preimage of $F$; equivalently, its image contributes a definite amount of new dimension modulo $F$. It is stronger than saying that the union of all Poincaré images spans the rows.

## 3. Source of the spread estimate

`Data.ramifiedColumns_fill_rows` in `New/Filling/FillingTheorem.lean` proves the required `IsSpread` statement. The proof has four distinct inputs.

1. **Quantitative Poincaré/Petersson identity.** The source map `Data.poincare` is chosen to realize `D.filling_fits.poincareMap`. Its Petersson pairing is identified with the amplitude sum used by the Bessel-system formalism. This supplies the inner-product identity required by `Fits.exists_translate_finrank_comap_le`.

2. **Small central-projection defect.** The tuple of central idempotents $e_0$ projects to the desired row type. The source invokes `bad_share_le` and `filling.eq_1` to bound the coefficient defect of each projection by the required $b^{-8}$-scale. The residue-field cardinality and chosen-place factors are part of these estimates.

3. **Second-moment bound.** `Fits.exists_translate_finrank_comap_le` in `New/Filling/Moments.lean` combines the unitary representation identity, the amplitude-sum formula, the central-projection trace estimate, and the rank bound
$$
\dim\mathrm{range}(e_0)
\leq |G|\cdot\mathrm{besselDegree}\cdot\mathrm{mass}(E,r).
$$
It yields a translate for which the preimage of any given subspace has dimension at most
$$
\left(\frac{1+\phi}{2}+\frac{19}{2}b^{-4}\right)
\dim(\mathrm{Column})
$$
at the intermediate level. This is the quantitative “spread” estimate coming from the second moment.

4. **Ramifying-operator correction.** `New/Columns/ChainValuation.lean` proves
$$
\dim\ker(1-z_w)
\leq (N-1)^{-1}\dim(\mathrm{Column})
$$
for each central factor, and sums the loss over the primes dividing the chosen different-generator. The same operator preserves a controlled shortness bound. The scale inequality $b^9\leq N-1$ makes this additional dimension loss small enough to absorb the intermediate $b^{-4}$ error into the final $b^{-2}$ spread parameter. The result is the exact `IsSpread` bound for $P_s$ on ramified columns.

The row dimension estimate `D.finrank_rows_le_mass` in `New/Filling/RowDimension.lean` supplies the rank hypothesis used in the second-moment step. The proof of `D.finrank_rows_ne_zero` in `FillingTheorem.lean` follows from the spread statement and the nontriviality of the column space.

## 4. From spread to few translates

The general lemma `exists_few_translates` in `New/Heights/OneDeterminant.lean` is a finite-dimensional greedy argument. It applies to any family of linear maps $B_s:V\to W$ with positive finite dimensions, provided `IsSpread B η` and $\eta>0$.

Write
$$
T(t)=\sum_{s\in t}\mathrm{range}(B_s),\qquad
c(t)=\dim(W/T(t)).
$$
The source uses the logarithmic potential
$$
\Psi(F)=5\dim(W)\,
\log\left(1+
\frac{\dim(W/F)}{\eta\dim(W)}
\right).
$$
It chooses a maximal finite set $t$ subject to
$$
|t|\dim(V)+\Psi(T(t))
\leq \Psi(0).
$$

The spread inequality bounds the kernel of $V\to W/F$, hence gives a lower bound for the rank contributed by a suitable new image in the quotient $W/F$. The potential estimate in the pinned proof shows that whenever the remaining codimension exceeds $4\eta\dim(W)$, some new translate decreases $\Psi$ by at least $\dim(V)$. Such a translate would increase the displayed objective if it were not already selected, contradicting maximality. Therefore
$$
c(t)\leq4\eta\dim(W).
$$
Since $\Psi(T(t))\geq0$, the same maximality constraint gives
$$
|t|\dim(V)\leq
5\dim(W)\log(1+\eta^{-1}).
$$

Putting $\eta=b^{-2}$, $V=\mathrm{Column}$, $W=\mathrm{rows}$ yields exactly the two numerical bounds in Theorem B. The finite-group index set makes the maximal finite set well-defined. The positivity of `finrank Column` comes from `D.columnCoords.nontrivial`; the positivity of `rowDim` comes from `D.finrank_rows_ne_zero`.

This is the mathematical content of the source's potential argument. The formal proof, including the constant estimates, is in the pinned lemma; a standalone classical write-up of the potential-drop inequalities is still required before claiming a complete classical reconstruction.

## 5. Itemized classical obligations still open

| ID | Pinned formal input | Classical derivation/source check still required | Main files |
|---|---|---|---|
| B-1 | `D.filling_fits.petersson_poincare`, `Data.poincare` | Reconstruct the Poincaré-series map and the exact Petersson inner-product/amplitude-sum identity, with the source/target representations and normalizations fixed. | `New/Filling/FillingTheorem.lean`, `New/Filling/Moments.lean` |
| B-2 | `bad_share_le`, `Filling.re_trace_besselS_le` | Derive the small trace of the bad central projections, including the $b^{-8}$ hypothesis, residue-field factors, chosen places, and exact constant. | `New/Trace/BadShare.lean`, `New/Filling/Moments.lean` |
| B-3 | `Fits.exists_translate_finrank_comap_le` | Present the second-moment argument in classical form: positive-type amplitude kernel, Bessel decomposition, unitary action, rank/mass bound, and passage from the averaged estimate to one good translate with the $19b^{-4}/2$ error. | `New/Filling/Moments.lean`, `New/Filling/CrudeEnergy.lean`, `New/Filling/FiniteSystem.lean` |
| B-4 | `D.ramifyingOp_finrank_comap_and_short`, `D.ramifiedColumns_fill_rows` | Check the loss of dimension under each central factor, its sum over the primes dividing the different-generator, and the absorption into $b^{-2}$ using $N-1\ge b^9$. | `New/Columns/ChainValuation.lean`, `New/Filling/FillingTheorem.lean` |
| B-5 | `IsSpread`, `exists_few_translates` | Write the greedy maximality/potential argument as a standalone proof, including the rank gain in $W/F$, the strict potential drop for codimension $>4\eta\dim W$, termination on finite $G$, and the constants 5 and 4. | `New/Heights/OneDeterminant.lean` |
| B-6 | `D.finrank_rows_ne_zero`, `D.finrank_rows_le_mass` | Verify the nonzero row-space argument and the class-mass/formal-degree estimate under the exact level and stabilizer hypotheses. | `New/Filling/RowDimension.lean`, `New/Filling/FillingTheorem.lean` |

### Literature boundary

The pinned source comments identify the Poincaré/Petersson and second-moment background with Petersson (1932), Benedetto–Fickus (2003), and Muić (2010); the generic greedy/covering discussion also mentions Wolsey (1982), Bost (2001), and Laurent (1994). These references are source-reported context, not independently verified replacements for B-1–B-6. The broader upstream reference audit is limited (see [the pinned compact reference table](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md)).

## 6. Acceptance status

S10 is **complete at the planned itemized-obligation level**: the exact near-spanning conclusion, the spread interface, the second-moment/Poincaré source chain, the ramifying correction, the greedy finite-translate argument, and six outstanding classical obligation groups are recorded. This does not claim a self-contained classical proof or promote Theorem B to `HUMAN_RECONSTRUCTED`.

The pinned Lean source was not built, its theorem-specific axioms were not printed locally, and no independent kernel replay was performed.
