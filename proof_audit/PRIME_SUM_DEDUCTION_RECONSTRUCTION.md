# Prime-sum deduction — source-level reconstruction

**Source pin:** lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, project grh-compact, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.  
**Primary declarations:** Data.remainder_eq, Data.heightPerRow_le, Data.star_inequality, Data.eventually_primeError_le_rpow, entireL_ne_zero_of_primeError_le, and New.grh.  
**Status:** the exact source-level chain, normalizations, scale choices, and constants are mapped; classical obligations are itemized. This is not a self-contained classical proof and does not promote the external result to a local RFT-SIRM theorem. The pinned Lean project was not built or replayed here.

Pinned source files:
- [New/Main.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean)
- [ShortAndEnough.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean)
- [PrimeError.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean)
- [OneSidedCriterion.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean)
- [PolarLandau.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/Landau/PolarLandau.lean)
- [ZeroFreeTwist.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean)

## 1. The exact chain

The compact proof does not jump directly from a spectral or numerical observation to RH. Its formal route is:
\[
\text{Theorems A, B, C}
\Longrightarrow
\text{star inequality}
\Longrightarrow
\text{one-sided prime-error bound}
\Longrightarrow
\text{zero-free half-plane for Dirichlet }L\text{-functions}
\Longrightarrow
\text{GRH for Dirichlet }L\text{-functions}
\Longrightarrow
\text{RH for }\zeta.
\]

The first three inputs are reconstructed separately in:
- [Theorem A — short forms](THEOREM_A_RECONSTRUCTION.md);
- [Theorem B — enough forms](THEOREM_B_RECONSTRUCTION.md);
- [Theorem C — integral forms are long](THEOREM_C_RECONSTRUCTION.md).

Their classical automorphic and local prerequisites remain open in those records. The deduction below records how the pinned formal source joins these inputs; it does not silently close their outstanding obligations.

## 2. Main inequality from A, B, and C

Write
\[
d=\mathrm{rowDim},\qquad L=\log b\cdot\mathrm{budget},\qquad
h=\mathrm{mainHeight}-m\,\mathrm{remainder}+L.
\]

Theorem A supplies short integral forms with simultaneous all-conjugates size control and a local index bound. Theorem B selects a finite translate family whose images miss at most \(4b^{-2}d\) dimensions and whose total translate cost is at most \(5d\log(1+b^2)\). Selecting a basis from these images gives a family \(y\) with
\[
n\ge(1-4b^{-2})d,\qquad
\delta\le5d\log(1+b^2)\,\mathrm{budget},
\]
and, for every complex automorphism \(\sigma\),
\[
\mathrm{covolumeSq}(\Theta_1\circ y,\sigma)\le\exp(nh).
\]

Theorem C then gives
\[
d(\mathrm{mainHeight}-3L)\le nh+2\delta.
\]
The source also proves the crude scale estimate
\[
-h\le b^2x^{99}.
\]
Using \(d-n\le4d/b^2\) and the index estimate,
\[
\begin{aligned}
d(\mathrm{mainHeight}-3L)
&\le dh+(d-n)(-h)+2\delta\\
&\le dh+4dx^{99}
  +10d\log(1+b^2)\,\mathrm{budget}.
\end{aligned}
\]
Substituting \(h=\mathrm{mainHeight}-m\,\mathrm{remainder}+L\), cancelling the common main-height term, and dividing by \(d>0\) yields
\[
m\,\mathrm{remainder}
\le4L+4x^{99}
 +10\log(1+b^2)\,\mathrm{budget}.
\]
The admissible scale inequalities recorded in Data.le_of_hasLogBound absorb the right-hand side into
\[
\boxed{m\,\mathrm{remainder}
\le(\log b)^2\,\mathrm{budget}.}
\]
This is Data.star_inequality in New/Main.lean. It is the decisive output of A/B/C for the prime-counting stage.

## 3. The prime-error function and its exact normalization

For a prime \(d_0\) and modulus \(M\), the source uses the weight
\[
\lambda_{M,d_0}(\nu)
=\mathbf 1_{\nu\equiv1\pmod M}\,
\Lambda(\nu)\left(1-\left(\frac{\nu}{d_0}\right)\right).
\]
The Legendre-symbol factor selects the non-split contribution. The weighted sums are
\[
S_r(x)=x^{-r}\sum_{1\le\nu\le x}
\lambda_{M,d_0}(\nu)\nu^{r-1},
\qquad r\in\{0,1\}.
\]
The normalized remainder is
\[
R_M(x)=S_0(x)-S_1(x)-\frac{\log x}{\varphi(M)}
-\Re\,D_{M,d_0}(1),
\]
where \(D_{M,d_0}\) is the finite average of logarithmic derivatives of the completed/entire Dirichlet L-functions and their quadratic twists. This is the source definition primeError; the final constant is part of the normalization and cannot be dropped.

For integer \(A\ge x>0\), primeError_eq_sum gives the exact finite-sum identity
\[
R_M(x)=
\sum_{\nu\le A}
\frac{\lambda_{M,d_0}(\nu)}{A}
\left(\frac A\nu-\frac A x\right)_+
-\frac{\log x}{\varphi(M)}
-\Re D_{M,d_0}(1).
\]
The source proves re_logDerivMean_one at \(M=1\), identifying the constant as \(-1-\mathrm{chowlaSelbergConst}(d_0)\). In Data.remainder_eq, the class action on the top places gives the exact relation
\[
\mathrm{remainder}
=a\left[
\#\mathrm{thick}\,(R_{N_0}(x)-R_{N_0}(x_1))
+\#\mathrm{tops}\,R_1(x_1)
\right].
\]
The main logarithmic terms cancel against mainAsk; the modulus-\(N_0\) constant cancels in the difference. These signs and constants are essential to the later scale argument.

## 4. From the main inequality to a one-sided bound

For \(0<\varepsilon/6\) and \(\varepsilon<1/100\), exists_data supplies admissible data at every sufficiently large \(x\), including
\[
\log b=x^\varepsilon,\qquad
\log x_1=x^{\varepsilon/6},
\]
and the required lower bound on the number of thick places.

For \(d_0\equiv7\pmod8\) and \((d_0,M)=1\), the source proves that
\[
E_M(v):=R_M(e^v)
\]
is IsPolar. Its Laplace transform has a meromorphic continuation with residue
\[
r_{M,d_0}(s)=
\frac{
\displaystyle\sum_{\xi\bmod M}
\left(
\operatorname{ord}_s\widetilde L(\xi)
-\operatorname{ord}_s\widetilde L(\xi\,\chi_{d_0})
\right)}
{\varphi(M)\,s(1-s)}.
\]
Here \(\widetilde L\) denotes the pinned source's entire continuation. The residue formula follows in the source from the logarithmic-derivative Dirichlet series, the Mellin/Laplace representation of the weighted von Mangoldt sum, and the analytic orders of the twisted and untwisted L-functions. It is not merely a numerical approximation to a prime sum.

The generic lemma IsPolar.exists_window_sub_mul_le says that for two polar functions and every sufficiently large \(t\), each \(X\in[0,e^t]\) admits \(u\in[t,t^2]\) such that
\[
E(u)-X E'(u)\le e^{-t}.
\]
Its formal proof uses moment bounds for derivatives of the Laplace transform, differentiation under the integral sign, Taylor expansion, and the choice \(k=\lceil t^2/9\rceil\). In the RH application, the two functions are \(R_{N_0}(e^v)\) and \(R_1(e^v)\), and \(X=\#\mathrm{tops}/\#\mathrm{thick}\). The new \(u\) is used as the second logarithmic scale \(\log x_1\).

Combining the exact remainder identity with star_inequality gives
\[
R_{N_0}(x)
\le
\frac{(\log b)^2\,\mathrm{budget}}
{m\,a\,\#\mathrm{thick}}
+e^{-10^6\log x}.
\]
The admissible scale bounds, \(m\ge\sqrt{x}\), and
\(\#\mathrm{thick}\ge\#\mathrm{tops}/\log b\) control the first term. With the source's slack scale comparisons, the theorem eventually_primeError_le_rpow concludes
\[
\boxed{R_{N_0}(x)\le x^{8\varepsilon-1/2}}
\quad\text{for all sufficiently large }x.
\]
Equivalently, with \(\beta=1/2+8\varepsilon\),
\[
R_{N_0}(x)\le x^{\beta-1}.
\]
The estimate is one-sided; no absolute-value bound is asserted.

## 5. The one-sided Landau criterion

The generic criterion entireL_ne_zero_of_primeError_le has the following hypotheses:

- \(\beta>1/2\);
- \(a\in(\mathbb Z/M\mathbb Z)^\times\);
- every prime \(d_0\equiv a\pmod M\) satisfies \(d_0\equiv7\pmod8\) and \((d_0,M)=1\);
- for every such prime, \(R_M(x)\le x^{\beta-1}\) eventually.

It concludes that every entire Dirichlet L-function modulo \(M\) is nonzero in \(\Re s>\beta\), with the stated principal-character pole exception.

The proof first selects, in the prescribed prime class, a prime \(d_0\) for which all quadratic twists \(\xi\chi_{d_0}\) are zero-free on the strip
\[
\Re s\ge\beta,\qquad |\Im s|\le|\Im\rho|.
\]
The pinned lemma exists_entireL_quadTwist_ne_zero obtains this prime from a zero-density estimate for quadratic twists. The selected zero-free twists have order zero throughout the relevant real interval. The untwisted analytic orders are nonnegative on the real axis, so the displayed residue \(r_{M,d_0}(x)\) has the nonnegative sign required by Landau's lemma.

The source's IsPolar.landau is the one-sided Laplace-transform theorem: if \(E(v)\le e^{(\beta-1)v}\) eventually and the real residues are nonnegative for \(x>\beta\), then all residues with real part greater than \(\beta\) vanish. Applied to \(E(v)=R_M(e^v)\), this contradicts the nonzero order forced by an assumed zero of the untwisted L-function at \(\rho\). This is the analytic reason a one-sided prime-error estimate is sufficient.

## 6. The final modulus and the Riemann zeta function

Assume a zero \(\rho\) of a Dirichlet L-function lies to the right of the critical line, and put
\[
\varepsilon=
\frac{\min(\Re\rho,1)-1/2}{51},
\qquad
\beta=\frac12+8\varepsilon.
\]
Then \(0<\varepsilon<1/100\) and \(\beta<\Re\rho\), so the one-sided estimate applies.

For a character modulo \(q\), the source passes to
\[
M=18480q
\]
and chooses the unit class
\[
a=9240q-1=\frac M2-1\pmod M.
\]
This class is a unit and is \(7\pmod8\). Every prime in it therefore meets the quadratic-twist criterion; its parameter data satisfy the coprimality hypotheses. The source changes the character level from \(q\) to \(M\), transfers the assumed zero, and invokes the one-sided criterion with the bound \(R_M(x)\le x^{\beta-1}\). Contradiction proves New.grh: no non-exceptional Dirichlet L-function zero lies in \(\Re s>1/2\).

The functional equation then gives New.zeros_on_line for Dirichlet L-functions in the critical strip. Specializing to the principal character of modulus \(1\), and using the completed zeta functional equation and the zero set of the Gamma factor to separate the trivial zeros, New.zeta_zeros_on_line yields the Riemann Hypothesis statement fixed by the pinned source.

## 7. Classical obligations still open

The following are the missing human-readable derivations and literature checks behind the source-level chain. They are not defects alleged in the pinned Lean development.

| ID | Formal input | Classical work still required | Main source |
|---|---|---|---|
| D-1 | star_inequality | Write the A/B/C covolume comparison with all dimensions, missing-rank loss, index budget, and scale inequalities explicit. The proof depends on the outstanding A-1…A-7, B-1…B-6, and C-1…C-6 obligations already itemized in their reconstruction files. | New/Main.lean, New/Endgame/LongForms.lean |
| D-2 | heightPerRow_le, abs_mainHeight_add_remainder_le | Reconstruct the level-prime choice, Stirling estimate, Chowla–Selberg constant normalization, and the crude \(b^2x^{99}\) error bound with all scale hypotheses. | New/Endgame/ShortAndEnough.lean |
| D-3 | primeError_eq_sum, remainder_eq | Present the exact finite weighted von Mangoldt identity and the class-action/counting argument that converts the top-place sum into \(R_{N_0}(x)-R_{N_0}(x_1)\) plus \(R_1(x_1)\). Track the main terms and logarithmic-derivative constants. | New/Endgame/PrimeError.lean, New/Endgame/ShortAndEnough.lean |
| D-4 | isPolar_primeError | Give a classical Mellin/Laplace derivation of the meromorphic continuation and the residue formula, including convergence, pole removal, and analytic-order conventions for every twisted L-function. | New/Endgame/PrimeError.lean |
| D-5 | IsPolar.eventually_moment_le, IsPolar.exists_window_sub_mul_le | Write the analytic moment argument independently: differentiation under the integral sign, Taylor coefficient bounds, the choice \(k\sim t^2/9\), and the three-term integral contradiction with its constants. | New/Endgame/OneSidedCriterion.lean, Lib/Analytic/Landau/PolarLandau.lean |
| D-6 | zero_density_quadTwist, exists_entireL_quadTwist_ne_zero | Check and reconstruct the quadratic-twist zero-density estimate in the exact uniformity needed for all characters and the bounded vertical strip. The source attributes the method to Jutila (1975); verify the original theorem, parity, conductor changes, and arithmetic-progression selection. | Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean |
| D-7 | IsPolar.landau, entireL_ne_zero_of_primeError_le | Give the positive-residue Landau argument in classical form and check the residue sign at every real \(x>\beta\), the selected twist's zero-freeness, the pole exception, and the contradiction at the proposed zero. | Lib/Analytic/Landau/PolarLandau.lean, New/Endgame/OneSidedCriterion.lean |
| D-8 | New.grh, New.zeros_on_line, New.zeta_zeros_on_line | Re-derive the change of modulus \(M=18480q\), the unit residue class, the \(\varepsilon\) choice, the zero-free conclusion, and the functional-equation/Gamma-factor treatment of nontrivial versus trivial zeros. | New/Main.lean, pinned Statements.lean, Mathlib functional-equation declarations |

### Literature boundary

The pinned comments identify Davenport for the weighted residue-class sum, Montgomery–Vaughan and Widder for Landau's lemma, Jutila (Acta Arith. 27 (1975), 191–198) for quadratic-twist mean values/zero density, Pintz and Kaczorowski for sign-change context, and Montgomery–Vaughan / Suzuki for one-sided prime-error criteria. These are source-reported pointers, not yet independent validations that every cited theorem has precisely the hypotheses used here. Check the actual papers and theorem statements before treating any citation as a completed classical prerequisite.

## 8. Acceptance status

S12 is **complete at the planned itemized source-reconstruction level**: the exact prime-error normalization, the A/B/C-to-main-inequality constants, the second-scale window, the one-sided Landau criterion, the quadratic-twist zero-free input, the modulus change, and the functional-equation conclusion are mapped. The eight D-obligation groups above remain open. Theorems A–C also retain their previously listed classical obligations.

This is not a self-contained classical proof, not a local Lean formalization of RH, and not evidence that RFT-SIRM has proved RH. No local pinned Lean build, theorem-specific #print axioms, Comparator run, or independent kernel replay was performed in this repository.
