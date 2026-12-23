# Theorem A — short forms: source-level reconstruction

**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, project `grh-compact`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.  
**Primary declaration:** `New.Data.short_forms`, `grh-compact/src/New/Endgame/ShortAndEnough.lean`.  
**Status:** exact statement and proof-dependency map reconstructed; classical obligations itemized. This is not a HUMAN_RECONSTRUCTED proof. The pinned Lean source was not built or replayed locally.

Pinned source: [ShortAndEnough.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean).

## 1. Fixed arithmetic and admissible data

The fixed record `P : Parameters` in `New/Data/Different.lean` has:
- (N_0>0), (18480\mid N_0);
- (d) prime, (N_0\mid2(d+1)), (N_0\nmid d+1), i.e. (d\equiv N_0/2-1\pmod{N_0});
- (K=\mathbb Q(\sqrt{-d})), and (E=K(\zeta_{N_1})), where (N_1=3^c2^sN_0) and (c=\lfloor\log_3s\rfloor+5).

The structure `D : Data P` in `New/Data/AdmissibleData.lean` stores all assumptions used by Theorem A, not just scale variables:

| Constructor fields | Required content |
|---|---|
| `logX, logB, logX₁, s, m, r, s_le` | Three logarithmic scales and chain/rank parameters; (s\le32\log x). |
| `thick` and its place-class conditions | A finite set of infinite places satisfying the prescribed quadratic-character condition and the three-term-free relation. |
| `g, piG` | Two distinct prime generators with the required congruences and size bounds, and an algebraic integer with norm (g_0g_1). |
| `scale` | (10^{12}c(P)\le\log\log b), (100\log\log b\le\log x), (10^6\log x\le\log x_1), (10^6\log x_1\le\log b), (6\log\log x_1\le\log\log b). |
| `m_mem, r_mem, m_pow, r_pow` | (sqrt x\le m\le2\sqrt x), (x^5\le r\le3x^5), plus specified power-of-two and power-of-three conditions. |
| `exists_prime_window` | Primes in the required residue class in short logarithmic windows throughout the stated range. |

Derived quantities include (x=e^{\log X}), (x_1=e^{\log X_1}), (b=e^{\log B}), (k=r+1-m), and (f), the number of infinite places of (E). The finite group (G) is the selected product of general-linear groups over residue fields. The column space consists of algebraic forms on a definite unitary group; the row space consists of automorphic forms on an indefinite unitary group. These are the pinned source spaces, not arbitrary Hilbert spaces.

`New.Data.exists_data` in `New/Data/DataExist.lean` proves that for (0<\varepsilon/6) and (\varepsilon<1/100), all sufficiently large (x) admit (D) with
$$
\log x_1=x^{\varepsilon/6},\quad
\log\log b=\varepsilon\log x,
$$
and the required lower bound on the number of thick places.

## 2. Source and target objects

- **Ramified columns:** `Data.ramifiedColumns` in `New/Columns/ChainValuation.lean` is the range of the ramifying operator, the product over primes dividing the chosen different-generator of factors (1-z_w), where (z_w) is central translation. It is a specific subspace of the columns.
- **Integral ramified columns:** `Data.integralRamified` in `ShortAndEnough.lean` consists of those ramified columns that are integral at every rational prime and every (p)-adic embedding. Integrality means the Weyl gauge of every value is at most one; see `integralFormsAt` in `Lib/Adelic/CuspForms/ClassReps.lean`.
- **Poincaré map:** `Data.poincare` in `New/Filling/FillingTheorem.lean` is the chosen Poincaré-series map from columns to principal forms.
- **Seesaw scalar:** `Data.seesaw` in `New/Seesaw/SeesawTheorem.lean` supplies a nonzero (c_{ss}\in\mathbb C^\times). Its identity equates the (m)-fold theta-lift chain of the Poincaré series of (c_{ss}\phi) with the definite-side chain (B_\mu^\Psi\phi), for a suitable good datum (Psi).
- **Projection and translation:** `scaledInclusion` is (c_{ss}) times the inclusion of ramified columns. `goodProjTranslate(s)` applies the translate and the central idempotent (e_0) selecting the good representation type. Thus
$$
  B_s=\mathrm{goodProjTranslate}(s)\circ\mathrm{poincare}\circ\mathrm{scaledInclusion}.
$$
  The norm in A1 is measured after the theta-lift map (\Theta_1), restricted to rows.

The arithmetic accounting is also fixed in the source:
$$
\mathrm{budget}=f\,a\,(\log b)^3,\qquad
h_{main}=m k\,\mathrm{dirCost},\qquad
\mathrm{remainder}=\sum_{\tau\in\mathrm{tops}}
(\mathrm{primeSum}(a,\tau)-\mathrm{mainAsk}).
$$
`Data.remainder_eq` expresses this remainder in terms of the relevant prime-error sums at (x) and (x_1).

## 3. Exact theorem statement

The pinned declaration `Data.short_forms` proves existence of a positive rational normalization (q\in\mathbb Q_{>0}) and a map (B=qB_s) with both properties below.

### A1 — spanning family and simultaneous archimedean bound

There is a set (S\subseteq\mathrm{integralRamified}) with
$$
\operatorname{span}_{\mathbb C}(S)=\mathrm{ramifiedColumns},
$$
such that for every (phi\in S), every (s\in G), and every (\sigma\in\operatorname{Aut}(\mathbb C)),
$$
\operatorname{normSqAt}(\Theta_1(B_s\phi),\sigma)
\le\exp\left(h_{main}-m\,\mathrm{remainder}
+\log(b)\,\mathrm{budget}\right).
$$
The quantifier over (\sigma) is simultaneous over all complex conjugates, not just the identity embedding.

### A2 — uniform p-adic index bound for finite translate families

For every finite (t\subseteq G), every (n), and every family (y:\mathrm{Fin}(n)\to\mathrm{rows}), if each (y_i) lies in (B_s(\mathrm{integralRamified})) for some (s\in t), then
$$
\mathrm{IndexLe}\left(y,\,
|t|\cdot\dim_{\mathbb C}(\mathrm{Column})\cdot\mathrm{budget}\right).
$$

`IndexLe` is stronger than ordinary integrality. It supplies local exponents (e_\ell) whose sum over every finite set of primes is bounded by the displayed global quantity. For every prime (\ell), (p)-adic embedding, and permitted twist, an (O_\iota)-matrix (u) exists with determinant norm at least (e^{-e_\ell}), such that the row combinations given by (u) acquire integral theta-lift images.

The underlying `IndexDvd` in `New/Core/ModuleIndex.lean` says that every finite family in a source module (M) admits a square matrix over the valuation ring whose determinant divides (z) and whose row combinations lie in the target integral submodule (N). `IndexDvd.sup` combines finitely many translated families, raising the divisor exponent to the number of translates. This is the source of the factor (|t|) in A2.

## 4. Proof chain in the pinned declaration

1. **Choose (q) from local gain/loss data.** The proof forms a finite-support exponent function from `allowedLoss` and the gain at non-split primes, including the exceptional level prime (N). It then invokes `exists_rat_log_eq_and_padic_norm_eq` to obtain a positive rational (q) with the specified real logarithm and local (p)-adic norms. Thus (q) is the global scalar that coordinates local integrality corrections.
2. **Extract a good seesaw datum and a spanning family.** The proof obtains (Psi), auxiliary data, and (S) from `D.seesaw.choose_spec` and `D.span_short_ramifiedColumns`. `IsShort` includes all-prime integrality and the bound on all complex conjugates.
3. **Bound the lifted size.** `Data.IsGoodDatum.weylNormSq_Bmu_le` in `New/Columns/LocalStatement.lean` controls norm growth along the theta chain by starting size, per-row height, non-split-prime gain, and budget. `Data.normSqAt_goodProjTranslate_le` in `New/Rows/MonomialCoefficientVector.lean` controls the finite-group projection/translation. `Data.heightPerRow_le`, the remainder identity, and scale estimates produce the exponent in A1.
4. **Bound each local index.** `Data.exists_indexDvd_Bmu_divisible` in `New/Columns/LocalStatement.lean` supplies, for each prime (\ell), a submodule whose index divisor is (\ell^j), with (j\le\mathrm{allowedLoss}(\ell)\dim(\mathrm{Column})), and whose elements become integral after the needed prime-power rescaling under every allowed twist and good datum.
5. **Aggregate primes and translates.** The rational (q) aligns local exponents, `IndexDvd.sup` combines the finite set of translates, and `Data.sum_allowedLoss_mul_log_le` in `New/Columns/SizeEstimates.lean` bounds the weighted total local loss by the global budget. This yields A2.

## 5. Classical obligations not yet reconstructed

The Lean source contains proofs of these intermediate declarations at its pinned revision. The following are **not alleged defects in that formalization**; they are the mathematical inputs this repository has not yet independently rewritten and checked as a readable classical derivation.

| ID | Pinned formal input | Missing classical derivation / source verification | Main files |
|---|---|---|---|
| A-1 | `New.Data.exists_data` | Construct admissible data for every sufficiently large (x): simultaneous scales; thick places with the three-term-free property; the two primes and generator of prescribed norm; prime windows in the required residue class. The source uses class-group pigeonholing, prime-in-progression existence, and a Behrend-type construction. All constants and exceptional cases need a single explicit derivation. | `New/Data/DataExist.lean`, `New/Data/AdmissibleData.lean`, `New/Data/Different.lean` |
| A-2 | `Data.span_short_ramifiedColumns` | Show that integral algebraic forms with simultaneous conjugate bounds span the ramified column space. This passes through `span_isShort_eq_top`, a short-basis construction for a standard space, the different/cyclotomic hypotheses, and the dimension loss of the ramifying operator. | `New/Columns/ChainValuation.lean` |
| A-3 | `Data.ramifiedColumns_fill_rows`, `Data.poincare` | Recover the quantitative Poincaré filling statement: finite-level translates and the good-type idempotent fill target rows with the exact (((1+\phi)/2+b^{-2}))-dimension bound. The representation, bad-share estimate, Petersson pairing, and normalizations must be checked together. | `New/Filling/FillingTheorem.lean`, `New/Filling/RowDimension.lean`, `New/Filling/Moments.lean` |
| A-4 | `Data.seesaw` | Reconstruct the identity between the definite theta-lift chain and the indefinite Poincaré chain, including local/global Bessel or Fourier–Jacobi period transfer, admissible finite data, integrality of unfolded coefficients, and the nonzero scalar independent of the source form and twist. | `New/Seesaw/SeesawTheorem.lean`, `New/Seesaw/UnfoldingStages.lean`, `New/Filling/FillingTheorem.lean` |
| A-5 | `Data.weylNormSq_Bmu_le`, `normSqAt_goodProjTranslate_le` | Derive the uniform all-conjugates bound: operator growth across all (m) lifts, finite-group projection, standard-class cardinalities, and exact per-row contribution. | `New/Columns/LocalStatement.lean`, `New/Rows/MonomialCoefficientVector.lean` |
| A-6 | `Data.exists_indexDvd_Bmu_divisible` | Prove the local p-adic statement for every prime and allowed twist: Hecke transfer, marked-prime operators, valuation gains/losses, and determinant/index estimate. Separate the exceptional level prime, ramified primes, and non-split primes exactly as `allowedLoss` does. | `New/Columns/LocalStatement.lean`, `New/Columns/MarkedPrimeType.lean`, `New/Columns/TwistedHeckeType.lean`, `New/Core/ModuleIndex.lean` |
| A-7 | `Data.sum_allowedLoss_mul_log_le`, `Data.heightPerRow_le`, `Data.remainder_eq` | Verify the global accounting: local losses sum to (f a(\log b)^3); the level prime pays the lift excess; prime sums and main terms cancel with the stated signs and normalizations. | `New/Columns/SizeEstimates.lean`, `New/Endgame/ShortAndEnough.lean` |

### Literature boundary

The pinned compact guide and source comments cite automorphic, theta-lifting, local-divisibility, and height results. The upstream `REFERENCES.md` reports 57 of 196 citations checked directly, 30 at second hand, 7 without a precise place, and 102 works found without a place; citations in 76 further files were outside that check. This is a starting map, not completed validation of all prerequisites. The Seesaw source comments cite Wang (2025), Gomez–Zhu (2014), and Gan–Ichino (2016); the Hecke-transfer sources cite Liu (2025), Zhang (2022), Berger (2009), and Prasanna (2006). Their exact theorem hypotheses and their role in each formal sublemma still need checking against the original papers. See the [pinned compact reference table](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md).

## 6. Acceptance status

S9 is **complete at the planned itemized-obligation level**: the exact theorem statement, ambient assumptions, definitions, proof architecture, named formal inputs, and seven unresolved classical obligation groups are recorded. This does **not** promote Theorem A to `HUMAN_RECONSTRUCTED`; the obligations above must be discharged before that status is justified.

No local build of the pinned external project, `#print axioms` run, Comparator run, or independent kernel replay was performed in this session.
