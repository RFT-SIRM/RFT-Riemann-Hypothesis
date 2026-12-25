# RH-BRIDGE-01: research record

**Status: WORKING DRAFT.** This note establishes no bridge to the Riemann zeta function and does not change the status of any claim in `data/claims.json`. Statements are marked PROVED (proof given here), CHECKED (finite exact computation), CONDITIONAL, or OPEN. Section 6 separates the literature that was retrieved from the literature that was not.

## 1. Audit of the starting result

Claim: for the pinned index-oriented SU(2) gasket connection and its commuting control, λₘ<sup>NC</sup>−λₘ<sup>C</sup>=(2·3<sup>m−1</sup>+1)/36 for m≥1.

**Reduction (PROVED).** Write X=∑ₐ (Pqₐ)⊗(iσₐ/2). Its 2×2 Gram matrix is (1)/(4)∑ₐ|Pqₐ|² I because ⟨ Pqₐ,Pq<sub>b</sub>⟩ is symmetric and σₐσ<sub>b</sub>+σ<sub>b</sub>σₐ=2δ<sub>ab</sub>. The control has Gram (1)/(4)|P∑ₐqₐ|² I. Hence
```math
\lambda^{NC}-\lambda^{C}=\tfrac14\Big(\sum_a|Pq_a|^2-\big|P\textstyle\sum_aq_a\big|^2\Big)=-\tfrac12\sum_{a<b}\langle Pq_a,Pq_b\rangle .
```

**Independent finite check (CHECKED).** `computational/green_pair_exact_check.py` builds Pₘ in exact rational arithmetic from the pinned graph builder (Evgeny-Theorem `7763e61`, blob-identical to the other pins for `sg_graph.py`) and evaluates the left side above without the Green-pair formula:

| m | vertices | edges | λ<sup>NC</sup>−λ<sup>C</sup> | (2·3<sup>m−1</sup>+1)/36 |
|---|---|---|---|---|
| 1 | 6 | 9 | 1/12 | 1/12 |
| 2 | 15 | 27 | 7/36 | 7/36 |
| 3 | 42 | 81 | 19/36 | 19/36 |
| 4 | 123 | 243 | 55/36 | 55/36 |
| 5 | 366 | 729 | 163/36 | 163/36 |

This confirms the coefficient and the orientation convention for five levels. It does **not** audit the induction, the copy-2 reversal lemma or the invariance of the local Green pairings for all m. Those remain WRITTEN_PROOF.

## 2. The four routes

| | Reusable | Missing | Known obstruction | Novelty |
|---|---|---|---|---|
| A. Spectral zeta, heat kernel, limit | weak limits ν<sub>θ</sub>,ν<sup>c</sup><sub>θ</sub> on [0,8]; exact moments Iₖ; fixed-mass effective action | behaviour of ν<sub>θ</sub> near 0; a refinement scaling that keeps the spectrum non-trivial; any identification with an arithmetic function | bounded support gives an entire limit (Prop. 1) | unknown; the gasket spectral zeta is classical, the twisted version is not checked against it |
| B. Classical RH criteria | none beyond the criterion passports | a map from the cycle-space determinant or η<sub>θ</sub> to Li, Weil, Nyman–Beurling, Robin, Lagarias or π(x) data | none proved; no candidate map exists | none |
| C. Arithmetic graph family | nothing from the Sierpiński family | a new family with a prime-indexed cycle structure and proved multiplicities | not studied here | would be new, nothing constructed |
| D. Finite graph-Artin layer | an exact Q₈ voltage cover for the non-commuting connection and a C₄ cover for the control at θ=π; Bass determinant specialization to Hₘ(π) | a limiting family with an arithmetic interpretation or a map to a number-field L-function | each finite graph L-function is rational in its graph variable and uses graph cycles, not rational primes | exact finite graph-theoretic bridge; no classical RH bridge |

Routes A–C remain open or obstructed as described. Route D is now established as a finite graph-Artin identity in [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md); it is an intermediate graph-theoretic connection, not an arithmetic bridge to classical RH.

## 3. Route A

**Proposition 1 (PROVED).** Let ν be a finite signed Borel measure on [0,8] and μ>0. Then Z(s)=∫<sub>[0,8]</sub>(x+μ)<sup>−s</sup> dν(x) is entire. If νₘ→ν weakly with total variations bounded, then Zₘ→ Z locally uniformly in s.

*Proof.* For x∈[0,8] and s=σ+iτ, |(x+μ)<sup>−s</sup>|≤max(μ<sup>−σ</sup>,(8+μ)<sup>−σ</sup>), locally bounded in s and holomorphic in s for each x. Differentiation under the integral (or Morera) gives holomorphy. Locally uniform convergence: {x↦(x+μ)<sup>−s</sup>} for s in a compact set is uniformly bounded and equicontinuous on [0,8], so weak convergence is uniform over that family by Arzelà–Ascoli. □

**Corollary (PROVED).** No fixed-μ>0 limit of these normalized transforms can equal a meromorphic function with a non-removable pole. In particular, for nonzero a and c, it cannot equal c ζ(as+b) as a meromorphic function, because the affine pullback retains the pole. This applies to the fixed-mass transform of η<sub>θ</sub> as well. The argument does **not** rule out entire functions such as the completed function ξ(s); an identification with ξ would require additional growth, functional-equation, and zero-set analysis.

**Proposition 2 (PROVED): level-independent gap.** For every level m≥1, every θ and both the non-commuting and the commuting connection,
```math
\lambda_{\min}(H_m)\ \ge\ g(\theta)=2-2\cos\frac{d(\theta)}3,\qquad d(\theta)=\operatorname{dist}\big(\theta/2,\,2\pi\mathbb Z\big),
```
and g(θ)>0 exactly when θ∉4πℤ.

*Proof.* (i) Structure of the graph (CHECKED for m≤7 by `computational/spectral_gap_check.py`, and immediate from the recursive construction): the edge set of Gₘ is the disjoint union of the edge sets of the 3<sup>m</sup> leaf triangles, and every vertex lies in at least one leaf triangle. (ii) With the convention of `operators.py`, ⟨ψ,Hₘψ⟩=∑<sub>{a,b}∈ Eₘ</sub>‖ψₐ−U<sub>ab</sub>ψ<sub>b</sub>‖²=∑<sub>T</sub> q<sub>T</sub>(ψ|<sub>T</sub>), where q<sub>T</sub> is the same form restricted to the three edges of T. (iii) On a triangle exactly one edge carries a non-trivial transport U=e<sup>−i(θ/2)σ</sup> for a unit axis σ (the others are the identity). A gauge transformation puts the triangle operator in the form of a 3-cycle with holonomy U, whose spectrum is {2−2cos((±θ/2+2π k)/3):k=0,1,2}. Its smallest value is g(θ), the same for every triangle and every axis. (iv) Hence ⟨ψ,Hₘψ⟩≥ g∑<sub>T</sub>‖ψ|<sub>T</sub>‖²=g∑<sub>v</sub>mult(v)‖ψ<sub>v</sub>‖²≥ g‖ψ‖², because mult(v)≥1. □

Numerically (CHECKED) the triangle spectrum matches g(θ) to 2·10<sup>−15</sup>, and λ<sub>min</sub>(Hₘ)≥ g(θ) at 44 angles for m≤4 with smallest margin 3.5·10<sup>−5</sup>. The values of λ<sub>min</sub>(Hₘ) for m≤6 (non-commuting, θ=π: 0.4429,0.5915,0.6520,0.6699,0.6721,0.6721) increase with m and stabilize. The bound is not sharp, and monotonicity in m is an observation that is not proved.

**Corollary 2 (PROVED).** For every fixed θ∉4πℤ, all spectra and hence all weak limits ν<sub>θ</sub>,ν<sub>θ</sub><sup>c</sup> are supported in [g(θ),8]. Then ∫ x<sup>−s</sup> dν<sub>θ</sub> and ∫ x<sup>−s</sup>dη<sub>θ</sub> are entire in s for every μ≥0. A fixed-angle, bounded, unscaled construction therefore cannot give a function with a pole, with or without the mass μ. Any non-entire limit must have θₘ→4πℤ along the refinement, since λ<sub>min</sub>≥ g(θₘ)≈ d(θₘ)²/18.

**What is not covered.** Corollaries 1 and 2 exclude the bounded, unscaled construction at fixed angle, with or without mass. The following are OPEN and not excluded:

1. a limit with θₘ→4πℤ (so that g(θₘ)→0), possibly with μₘ↓0, which needs the small-x behaviour of the limiting measures, not derived here;
2. a refinement scaling (the audit records that the standard (3/2)5<sup>m</sup> scaling sends the fixed-angle bottom of the spectrum to infinity and that θₘ=O(5<sup>−m/2</sup>) is necessary but not sufficient; neither statement is re-derived here);
3. an unbounded limiting operator.

**Necessary conditions for any identification with ζ (PROVED consequences of classical facts, CONDITIONAL on the limit existing).** A Hilbert–Pólya type identification needs spectral data whose counting function is N(T)=(T)/(2π)log(T)/(2π e)+O(log T) (Riemann–von Mangoldt). A pole of ∫ x<sup>−s</sup>dν at s=1 needs mass near 0 of order ν([0,ε])∼ε. Self-similar gasket decimation gives power-law counting with log-periodic corrections, with the exponent set by the ratio log 3/log 5 (to be confirmed against the literature in section 6 for the twisted case, which is not covered by the classical results). If the twisted family keeps that three-copy, factor-five decimation, the exponent sits at log3/log5≈0.683, not at 1, and the counting law has no log factor. This is a structural mismatch but is **not** a theorem for the twisted operator. Section 3a gives numerical support that the low spectrum of the rescaled family converges.

## 3a. Numerical exploration of the regime θₘ=c 5<sup>−m/2</sup> (NUMERICAL, not a proof)

`computational/low_spectrum_scaling.py` computes 5<sup>m</sup> times the lowest eigenvalues of the non-commuting operator Hₘ(θₘ) with θₘ=c 5<sup>−m/2</sup> for m≤6 (dense double-precision diagonalization).

| c | 5<sup>m</sup>λ₁ for m=1,…,6 | 5<sup>m</sup>λ₃ for m=1,…,6 |
|---|---|---|
| 0 | 0 (doubly degenerate) | 8.486, 14.258, 16.817, 17.669, 17.944, 18.033 |
| 1 | 0.0547, 0.0727, 0.0784, 0.0802, 0.0808, 0.0810 | 8.223, 13.950, 16.649, 17.621, 17.962, 18.084 |
| 3 | 0.4699, 0.6501, 0.7058, 0.7227, 0.7278, 0.7293 | 7.718, 13.585, 16.731, 17.983, 18.468, 18.658 |
| 10 | 3.922, 6.731, 7.758, 8.032, 8.100, 8.114 | 6.865, 15.191, 21.520, 24.123, 25.155, 25.583 |

Observations:

1. For every fixed index j and every tested c, the sequence 5<sup>m</sup>λ<sub>j</sub>(Hₘ(θₘ)) converges (the differences decrease geometrically), and the low eigenvalues are doubly degenerate. The limit for c=0 is close to 18 for the first non-zero eigenvalue.
2. The ground level behaves like 0.081 c² in the limit (c=1: 0.0810, c=3: 0.7293, c=10: 8.114), consistent with the quadratic bound of Proposition 2.
3. Hence the scaling θₘ=O(5<sup>−m/2</sup>) produces a one-parameter family of rescaled operators with a **discrete** limiting spectrum, and no accumulation at 0 other than the usual one at infinity.

Consequence for the bridge question (CONDITIONAL on the numerical limit existing and on the classical gasket counting law carrying over to the twisted operator): the natural limiting object is a magnetic Laplacian on the Sierpiński gasket with flux parameter c. Its spectral zeta function would be governed by the gasket spectral dimension dₛ=2log3/log5, giving a first singularity at s=dₛ/2=log3/log5≈0.683. That is different from s=1, and the counting function would have power-law growth with log-periodic corrections, not (T)/(2π)log T. This is not proved here. It was not checked numerically either: the levels reached (m≤6) are too few to fit the counting exponent reliably.

## 3b. The ground-state slope is the Green-pair Gram eigenvalue

Let Nₘ=|Vₘ| and let λ<sup>NC</sup>ₘ=(1)/(4)∑ₐ‖Pqₐ‖², λ<sup>C</sup>ₘ=(1)/(4)‖P∑ₐqₐ‖² be the cycle-space Gram eigenvalues of Section 1.

**Proposition 3 (PROVED by second-order perturbation theory; CHECKED for m≤5).** For every level m,
```math
\lim_{\theta\to0}\frac{\lambda_{\min}(H_m(\theta))}{\theta^2}=\frac{\lambda_m^{NC}}{N_m},\qquad \lim_{\theta\to0}\frac{\lambda_{\min}(H^{C}_m(\theta))}{\theta^2}=\frac{\lambda_m^{C}}{N_m},
```
and in both cases the lowest eigenvalue is twofold degenerate to this order.

*Proof.* Hₘ(θ) is a Hermitian matrix whose entries are polynomials in cos(θ/2) and sin(θ/2), hence analytic in θ, and Hₘ(0)=Δ⊗ I₂ has kernel {1⊗ξ:ξ∈ℂ²}. By Rellich–Kato analytic perturbation theory the two eigenvalues that start at 0 are θ²μ<sub>1,2</sub>+O(θ³), where μ<sub>1,2</sub> are the eigenvalues of the second-order effective form on the kernel, which is the Schur complement obtained by minimizing over the first-order correction. Concretely, take ψ<sub>v</sub>=ξ+θϕ<sub>v</sub>. With Uₑ=e<sup>−iθσₑ/2</sup> on the flux edges and Uₑ=I elsewhere,
```math
\|\psi_a-U_e\psi_b\|^2=\theta^2\Big\|\varphi_a-\varphi_b+\tfrac i2\,\sigma_e\xi\,\mathbf 1_{e\text{ flux}}\Big\|^2+O(\theta^3).
```
Minimizing ∑ₑ(·) over ϕ gives θ²‖Pw‖² with w=∑ₐqₐ⊗(i)/(2)σₐξ, because the minimizer removes exactly the component of w in the range of the coboundary, i.e. P is the projection onto its orthogonal complement (the cycle space). Then
```math
\|Pw\|^2=\tfrac14\sum_{a,b}\langle Pq_a,Pq_b\rangle\,\langle\sigma_a\xi,\sigma_b\xi\rangle=\tfrac14\sum_a\|Pq_a\|^2=\lambda^{NC}_m\|\xi\|^2,
```
since ⟨ Pqₐ,Pq<sub>b</sub>⟩ is real and symmetric, while for a≠ b the quantity ⟨ξ,σₐσ<sub>b</sub>ξ⟩ is purely imaginary and antisymmetric, so the cross terms cancel. The effective form is therefore λₘ<sup>NC</sup>‖ξ‖² on a space of norm ‖1⊗ξ‖²=Nₘ‖ξ‖², which gives both claims. For the control, w=P∑ₐqₐ⊗(i)/(2)σ<sub>z</sub>ξ and the same computation gives λ<sup>C</sup>ₘ. □

**Check.** `computational/ground_state_slope_check.py` computes λ<sup>NC</sup>ₘ,λ<sup>C</sup>ₘ exactly and compares with the lowest eigenvalue of Hₘ(10<sup>−3</sup>)/θ²:

| m | Nₘ | λ<sup>NC</sup>ₘ | λ<sup>NC</sup>ₘ/Nₘ | eigenvalue slope | λ<sup>C</sup>ₘ | λ<sup>C</sup>ₘ/Nₘ |
|---|---|---|---|---|---|---|
| 1 | 6 | 1/3 | 0.055556 | 0.055554 | 1/4 | 0.041667 |
| 2 | 15 | 59/54 | 0.072840 | 0.072839 | 97/108 | 0.059877 |
| 3 | 42 | 6668/2025 | 0.078401 | 0.078401 | 22397/8100 | 0.065835 |
| 4 | 123 | 599371/60750 | 0.080213 | 0.080214 | 1013117/121500 | 0.067792 |
| 5 | 366 | 13474457/455625 | 0.080802 | 0.080803 | 45645953/1822500 | 0.068431 |

The differences of consecutive values of λ<sup>NC</sup>ₘ/Nₘ decrease by a factor of about 1/3, consistent with the limit ≈0.0811 seen in Section 3a. The difference λ<sup>NC</sup>ₘ−λ<sup>C</sup>ₘ=(2·3<sup>m−1</sup>+1)/36 is the written all-level theorem. The denominators of λₘ<sup>NC</sup> and λₘ<sup>C</sup> contain powers of 5, which is the gasket resistance renormalization factor 5/3; this is an observation and is not derived here.

**Consequence.** The all-level Green-pair theorem is not an isolated finite-graph identity. Together with Proposition 3 it fixes the exact difference of the ground-state slopes of the twisted operator and its control: lim<sub>θ→0</sub>θ<sup>−2</sup>(λ<sub>min</sub>(H<sup>NC</sup>ₘ)−λ<sub>min</sub>(H<sup>C</sup>ₘ))=(2·3<sup>m−1</sup>+1)/(36Nₘ). Whether the individual quantities λ<sup>NC</sup>ₘ/Nₘ have a closed form in m (which would give the exact limit of the ground-state coefficient of the rescaled limiting operator) is OPEN.

## 3c. The limit of the ground-state slope (NUMERICAL)

`computational/gram_limit_extrapolation.py` evaluates λ<sup>NC</sup>ₘ/Nₘ and λ<sup>C</sup>ₘ/Nₘ for m≤9 (sparse LU, double precision; the exact values for m≤5 in Section 3b and the exact reconstruction for m=6,7 below agree with it):

| m | Nₘ | λ<sup>NC</sup>ₘ/Nₘ | λ<sup>C</sup>ₘ/Nₘ |
|---|---|---|---|
| 6 | 1095 | 0.0809944 | 0.0686402 |
| 7 | 3282 | 0.0810575 | 0.0687090 |
| 8 | 9843 | 0.0810783 | 0.0687317 |
| 9 | 29526 | 0.0810852 | 0.0687392 |

Consecutive differences decrease by factors between 0.32 and 0.331, approaching 1/3. Aitken extrapolation of the last values gives
```math
\lim_m\frac{\lambda^{NC}_m}{N_m}\approx0.081089,\qquad\lim_m\frac{\lambda^{C}_m}{N_m}\approx0.068743,
```
each with an uncertainty that I estimate at a few units of the last digit (the extrapolated values were still drifting in the seventh digit between m=7 and m=9). Their difference, 0.012346, equals 1/81 to the printed accuracy, which is the limit of (2·3<sup>m−1</sup>+1)/(36Nₘ) with Nₘ=(3<sup>m+1</sup>+3)/2; this is an exact consequence of the all-level theorem.

Exact values for m=6,7 (reconstructed from the double-precision solve by multiplying by 2·3<sup>m+1</sup>5<sup>m−1</sup>, which gives integers for λ<sup>NC</sup> to within 4·10<sup>−4</sup> and half-integers for λ<sup>C</sup>; the same reconstruction reproduces the exact values for m≤5 and the all-level difference formula for m=6,7): λ<sup>NC</sup>₆=1212265735/(2·3⁷·5⁵) and λ<sup>NC</sup>₇=54544614676/(2·3⁸·5⁶). These two are numerically reconstructed and not exactly computed.

**Exploratory fit (NUMERICAL; not a negative theorem).** A search over constant-coefficient recurrences of order at most three and a selected short list of exponential-polynomial terms did not find a simple fit for the two separate sequences. This search used numerically reconstructed higher-level values. In particular, the displayed m=6,7 values are reconstructed from double-precision solves, not exact rational computations. Therefore the earlier description of this search as "CHECKED, exact arithmetic on the seven values" would overstate the evidence. No non-existence theorem for a recurrence or finite exponential-sum representation is claimed. The observed values are only a guide for choosing the next Schur-recursion calculation.

The m≤9 sequence and Aitken extrapolation differ from 3/37≈0.081081 at the displayed precision. This is a numerical observation, not a proof that 3/37 cannot be the limit.

## 4. Outcome

None of the RH-oriented acceptance criteria A, B or C is met. Route D establishes a finite graph-Artin connection, but does not meet the classical zeta/RH bridge criterion.

- A (bridge): no.
- B (obstruction): proved for the fixed-angle bounded construction, with or without mass (Propositions 1 and 2). The obstruction for the full limiting procedure, including θₘ→4πℤ, scaling and unbounded limits, is not proved.
- C (new arithmetic family): not constructed.
- D (finite graph-Artin layer): established for each finite level at θ=π; no classical zeta identification follows.

What the pass did achieve: an independent finite confirmation of the coefficient for m≤5 by a method that does not use the Green-pair formula, a proof of the entire-limit statement, a proof that the spectral gap of the unscaled family is level-independent (Proposition 2), a proof that the ground-state slope at small angle equals the Green-pair Gram eigenvalue divided by the number of vertices (Proposition 3), and a precise list of open lemmas whose resolution would decide route A.

## 5. Next steps

1. Derive a recursion for λ<sup>NC</sup>ₘ and λ<sup>C</sup>ₘ from the Schur complements in `BOUNDARY_SCHUR_RECURSION.md`. The numerical reconnaissance has not found a low-order constant-coefficient recurrence, but it does not rule one out.
2. Treat the regime θₘ→4πℤ: determine the small-x behaviour of the spectral measures, and the density near 0, under a scaling law derived from the Schur recursion. The fixed-angle gap is closed by Proposition 2.
3. Check the log-periodic decimation structure of the twisted operator against the classical gasket results.
4. Only if a quantity with a pole or an arithmetic coefficient pattern appears, test it against one fixed RH criterion with its full normalization.
5. Formalize nothing until a paper proof of a new statement exists.

## 6. Literature

**Retrieved and read (abstracts and the statements quoted below only; proofs not re-checked):**

- A. Teplyaev, *Spectral zeta functions of fractals and the complex dynamics of polynomials*, Trans. Amer. Math. Soc. 359 (2007), 4339–4358, arXiv:math/0505546. For the Laplacian on the Sierpiński gasket the spectral zeta function has a meromorphic continuation to a half-plane with poles in an arithmetic progression, and is a product of a polynomial zeta function and a geometric part. In the paper's convention ζ(s)=∑λ<sub>j</sub><sup>−s/2</sup> the leading pole is at the spectral dimension, which for the gasket is 2log3/log5; in the convention ∑λ<sub>j</sub><sup>−s</sup> used above it is at log3/log5. **This is for the untwisted Laplacian only.**
- The same paper proves that the Riemann zeta function is the zeta function of a quadratic polynomial associated with the Laplacian on an interval. This is the classical statement that the eigenvalues of the Dirichlet or Neumann interval Laplacian are (jπ)², so ∑λ<sub>j</sub><sup>−s/2</sup>=π<sup>s</sup>ζ(s). **It says nothing about the non-trivial zeros**: the spectrum here is the integers, not the zero heights. It must not be read as support for a gasket bridge.
- Fukushima–Shima, *On a spectral analysis for the Sierpiński gasket*, Potential Anal. 1 (1992), 1–35 (listed in the bibliography of the Teplyaev paper; not read).
- Derfel–Grabner–Vogl, *The zeta function of the Laplacian on certain fractals*, Trans. Amer. Math. Soc. (analytic continuation and pole structure for a class of self-similar fractals; abstract read only).

**Not retrieved in this pass:** any treatment of magnetic or non-Abelian connection Laplacians on the gasket (the closest classical objects to the rescaled limit in section 3a); Kassel–Lévy on the infinitesimal determinant (cited in the Boundary Schur note); the Riemann–von Mangoldt counting formula; Montgomery's pair-correlation paper; Berry–Keating and Connes on spectral approaches to ζ; Terras and Ihara on graph zeta functions.

Whether the existence of the limit in section 3a, and the pole structure of its spectral zeta function, are known for the twisted operator is **not established by this survey**.


## 7. Route D: the finite Q8/C4 Artin graph L-functions

At θ=π, the pinned edge matrices are exactly −iσₓ, −iσ<sub>y</sub>, and −iσ<sub>z</sub>. They form the faithful two-dimensional representation of the quaternion group Q₈. The non-commuting edge assignment therefore defines a connected Q₈ voltage cover of each finite Sierpiński graph. The commuting control defines a connected C₄ cover, and its spin representation splits into two scalar characters.

For the corresponding graph Artin L-function, the Bass-Stark-Terras determinant formula specializes at u=1 to the same connection Laplacian Hₘ(π). Because the proved local-face gap gives Hₘ(π)≥(2−√(3))I, the determinant is nonzero and the leading pole coefficient is explicit. The complete domains, edge orientation, cover construction, Euler product, determinant identity, and Laurent normalization are proved in [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md).

The integer-quaternion cover test is [check_quaternion_voltage_cover.py](../computational/check_quaternion_voltage_cover.py). CI runs it on levels 1 through 4. The same job runs bounded reproducibility slices of the five numerical/exact scripts introduced in this research branch; their full exploratory ranges remain explicitly labelled as exact finite checks or floating-point diagnostics, not universal theorems.

**Boundary:** graph prime cycles are not rational primes, and these finite Artin graph L-functions are rational functions in u. This result does not identify ζ(s), ξ(s), any number-field L-function, or their zeros. The RH-BRIDGE-01 acceptance item remains OPEN.
