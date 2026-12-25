# RH-BRIDGE-01: research record

**Status: WORKING DRAFT.** This note establishes no bridge to the Riemann zeta function and does not change the status of any claim in `data/claims.json`. Statements are marked PROVED (proof given here), CHECKED (finite exact computation), CONDITIONAL, or OPEN. Section 6 separates the literature that was retrieved from the literature that was not.

## 1. Audit of the starting result

Claim: for the pinned index-oriented SU(2) gasket connection and its commuting control, $\lambda_m^{NC}-\lambda_m^C=(2\cdot3^{m-1}+1)/36$ for $m\ge1$.

**Reduction (PROVED).** Write $X=\sum_a (Pq_a)\otimes(i\sigma_a/2)$. Its $2\times2$ Gram matrix is $\tfrac14\sum_a|Pq_a|^2\,I$ because $\langle Pq_a,Pq_b\rangle$ is symmetric and $\sigma_a\sigma_b+\sigma_b\sigma_a=2\delta_{ab}$. The control has Gram $\tfrac14|P\sum_aq_a|^2 I$. Hence
$$\lambda^{NC}-\lambda^{C}=\tfrac14\Big(\sum_a|Pq_a|^2-\big|P\textstyle\sum_aq_a\big|^2\Big)=-\tfrac12\sum_{a<b}\langle Pq_a,Pq_b\rangle .$$

**Independent finite check (CHECKED).** `computational/green_pair_exact_check.py` builds $P_m$ in exact rational arithmetic from the pinned graph builder (Evgeny-Theorem `7763e61`, blob-identical to the other pins for `sg_graph.py`) and evaluates the left side above without the Green-pair formula:

| m | vertices | edges | $\lambda^{NC}-\lambda^C$ | $(2\cdot3^{m-1}+1)/36$ |
|---|---|---|---|---|
| 1 | 6 | 9 | 1/12 | 1/12 |
| 2 | 15 | 27 | 7/36 | 7/36 |
| 3 | 42 | 81 | 19/36 | 19/36 |
| 4 | 123 | 243 | 55/36 | 55/36 |
| 5 | 366 | 729 | 163/36 | 163/36 |

This confirms the coefficient and the orientation convention for five levels. It does **not** audit the induction, the copy-2 reversal lemma or the invariance of the local Green pairings for all $m$. Those remain WRITTEN_PROOF.

## 2. The four routes

| | Reusable | Missing | Known obstruction | Novelty |
|---|---|---|---|---|
| A. Spectral zeta, heat kernel, limit | weak limits $\nu_\theta,\nu^c_\theta$ on $[0,8]$; exact moments $I_k$; fixed-mass effective action | behaviour of $\nu_\theta$ near $0$; a refinement scaling that keeps the spectrum non-trivial; any identification with an arithmetic function | bounded support gives an entire limit (Prop. 1) | unknown; the gasket spectral zeta is classical, the twisted version is not checked against it |
| B. Classical RH criteria | none beyond the criterion passports | a map from the cycle-space determinant or $\eta_\theta$ to Li, Weil, Nyman–Beurling, Robin, Lagarias or $\pi(x)$ data | none proved; no candidate map exists | none |
| C. Arithmetic graph family | nothing from the Sierpiński family | a new family with a prime-indexed cycle structure and proved multiplicities | not studied here | would be new, nothing constructed |
| D. Finite graph-Artin layer | an exact $Q_8$ voltage cover for the non-commuting connection and a $C_4$ cover for the control at $\theta=\pi$; Bass determinant specialization to $H_m(\pi)$ | a limiting family with an arithmetic interpretation or a map to a number-field $L$-function | each finite graph $L$-function is rational in its graph variable and uses graph cycles, not rational primes | exact finite graph-theoretic bridge; no classical RH bridge |

Routes A–C remain open or obstructed as described. Route D is now established as a finite graph-Artin identity in [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md); it is an intermediate graph-theoretic connection, not an arithmetic bridge to classical RH.

## 3. Route A

**Proposition 1 (PROVED).** Let $\nu$ be a finite signed Borel measure on $[0,8]$ and $\mu>0$. Then $Z(s)=\int_{[0,8]}(x+\mu)^{-s}\,d\nu(x)$ is entire. If $\nu_m\to\nu$ weakly with total variations bounded, then $Z_m\to Z$ locally uniformly in $s$.

*Proof.* For $x\in[0,8]$ and $s=\sigma+i\tau$, $|(x+\mu)^{-s}|\le\max(\mu^{-\sigma},(8+\mu)^{-\sigma})$, locally bounded in $s$ and holomorphic in $s$ for each $x$. Differentiation under the integral (or Morera) gives holomorphy. Locally uniform convergence: $\{x\mapsto(x+\mu)^{-s}\}$ for $s$ in a compact set is uniformly bounded and equicontinuous on $[0,8]$, so weak convergence is uniform over that family by Arzelà–Ascoli. $\square$

**Corollary (PROVED).** No fixed-$\mu>0$ limit of these normalized transforms can equal a meromorphic function with a non-removable pole. In particular, for nonzero $a$ and $c$, it cannot equal $c\,\zeta(as+b)$ as a meromorphic function, because the affine pullback retains the pole. This applies to the fixed-mass transform of $\eta_\theta$ as well. The argument does **not** rule out entire functions such as the completed function $\xi(s)$; an identification with $\xi$ would require additional growth, functional-equation, and zero-set analysis.

**Proposition 2 (PROVED): level-independent gap.** For every level $m\ge1$, every $\theta$ and both the non-commuting and the commuting connection,
$$\lambda_{\min}(H_m)\ \ge\ g(\theta)=2-2\cos\frac{d(\theta)}3,\qquad d(\theta)=\operatorname{dist}\big(\theta/2,\,2\pi\mathbb Z\big),$$
and $g(\theta)>0$ exactly when $\theta\notin4\pi\mathbb Z$.

*Proof.* (i) Structure of the graph (CHECKED for $m\le7$ by `computational/spectral_gap_check.py`, and immediate from the recursive construction): the edge set of $G_m$ is the disjoint union of the edge sets of the $3^m$ leaf triangles, and every vertex lies in at least one leaf triangle. (ii) With the convention of `operators.py`, $\langle\psi,H_m\psi\rangle=\sum_{\{a,b\}\in E_m}\|\psi_a-U_{ab}\psi_b\|^2=\sum_T q_T(\psi|_T)$, where $q_T$ is the same form restricted to the three edges of $T$. (iii) On a triangle exactly one edge carries a non-trivial transport $U=e^{-i(\theta/2)\sigma}$ for a unit axis $\sigma$ (the others are the identity). A gauge transformation puts the triangle operator in the form of a 3-cycle with holonomy $U$, whose spectrum is $\{2-2\cos((\pm\theta/2+2\pi k)/3):k=0,1,2\}$. Its smallest value is $g(\theta)$, the same for every triangle and every axis. (iv) Hence $\langle\psi,H_m\psi\rangle\ge g\sum_T\|\psi|_T\|^2=g\sum_v\mathrm{mult}(v)\|\psi_v\|^2\ge g\|\psi\|^2$, because $\mathrm{mult}(v)\ge1$. $\square$

Numerically (CHECKED) the triangle spectrum matches $g(\theta)$ to $2\cdot10^{-15}$, and $\lambda_{\min}(H_m)\ge g(\theta)$ at 44 angles for $m\le4$ with smallest margin $3.5\cdot10^{-5}$. The values of $\lambda_{\min}(H_m)$ for $m\le6$ (non-commuting, $\theta=\pi$: $0.4429,0.5915,0.6520,0.6699,0.6721,0.6721$) increase with $m$ and stabilize. The bound is not sharp, and monotonicity in $m$ is an observation that is not proved.

**Corollary 2 (PROVED).** For every fixed $\theta\notin4\pi\mathbb Z$, all spectra and hence all weak limits $\nu_\theta,\nu_\theta^c$ are supported in $[g(\theta),8]$. Then $\int x^{-s}\,d\nu_\theta$ and $\int x^{-s}d\eta_\theta$ are entire in $s$ for every $\mu\ge0$. A fixed-angle, bounded, unscaled construction therefore cannot give a function with a pole, with or without the mass $\mu$. Any non-entire limit must have $\theta_m\to4\pi\mathbb Z$ along the refinement, since $\lambda_{\min}\ge g(\theta_m)\approx d(\theta_m)^2/18$.

**What is not covered.** Corollaries 1 and 2 exclude the bounded, unscaled construction at fixed angle, with or without mass. The following are OPEN and not excluded:

1. a limit with $\theta_m\to4\pi\mathbb Z$ (so that $g(\theta_m)\to0$), possibly with $\mu_m\downarrow0$, which needs the small-$x$ behaviour of the limiting measures, not derived here;
2. a refinement scaling (the audit records that the standard $(3/2)5^m$ scaling sends the fixed-angle bottom of the spectrum to infinity and that $\theta_m=O(5^{-m/2})$ is necessary but not sufficient; neither statement is re-derived here);
3. an unbounded limiting operator.

**Necessary conditions for any identification with $\zeta$ (PROVED consequences of classical facts, CONDITIONAL on the limit existing).** A Hilbert–Pólya type identification needs spectral data whose counting function is $N(T)=\frac T{2\pi}\log\frac T{2\pi e}+O(\log T)$ (Riemann–von Mangoldt). A pole of $\int x^{-s}d\nu$ at $s=1$ needs mass near $0$ of order $\nu([0,\varepsilon])\sim\varepsilon$. Self-similar gasket decimation gives power-law counting with log-periodic corrections, with the exponent set by the ratio $\log 3/\log 5$ (to be confirmed against the literature in section 6 for the twisted case, which is not covered by the classical results). If the twisted family keeps that three-copy, factor-five decimation, the exponent sits at $\log3/\log5\approx0.683$, not at $1$, and the counting law has no $\log$ factor. This is a structural mismatch but is **not** a theorem for the twisted operator. Section 3a gives numerical support that the low spectrum of the rescaled family converges.

## 3a. Numerical exploration of the regime $\theta_m=c\,5^{-m/2}$ (NUMERICAL, not a proof)

`computational/low_spectrum_scaling.py` computes $5^m$ times the lowest eigenvalues of the non-commuting operator $H_m(\theta_m)$ with $\theta_m=c\,5^{-m/2}$ for $m\le6$ (dense double-precision diagonalization).

| $c$ | $5^m\lambda_1$ for $m=1,\dots,6$ | $5^m\lambda_3$ for $m=1,\dots,6$ |
|---|---|---|
| 0 | 0 (doubly degenerate) | 8.486, 14.258, 16.817, 17.669, 17.944, 18.033 |
| 1 | 0.0547, 0.0727, 0.0784, 0.0802, 0.0808, 0.0810 | 8.223, 13.950, 16.649, 17.621, 17.962, 18.084 |
| 3 | 0.4699, 0.6501, 0.7058, 0.7227, 0.7278, 0.7293 | 7.718, 13.585, 16.731, 17.983, 18.468, 18.658 |
| 10 | 3.922, 6.731, 7.758, 8.032, 8.100, 8.114 | 6.865, 15.191, 21.520, 24.123, 25.155, 25.583 |

Observations:

1. For every fixed index $j$ and every tested $c$, the sequence $5^m\lambda_j(H_m(\theta_m))$ converges (the differences decrease geometrically), and the low eigenvalues are doubly degenerate. The limit for $c=0$ is close to $18$ for the first non-zero eigenvalue.
2. The ground level behaves like $0.081\,c^2$ in the limit ($c=1$: $0.0810$, $c=3$: $0.7293$, $c=10$: $8.114$), consistent with the quadratic bound of Proposition 2.
3. Hence the scaling $\theta_m=O(5^{-m/2})$ produces a one-parameter family of rescaled operators with a **discrete** limiting spectrum, and no accumulation at $0$ other than the usual one at infinity.

Consequence for the bridge question (CONDITIONAL on the numerical limit existing and on the classical gasket counting law carrying over to the twisted operator): the natural limiting object is a magnetic Laplacian on the Sierpiński gasket with flux parameter $c$. Its spectral zeta function would be governed by the gasket spectral dimension $d_s=2\log3/\log5$, giving a first singularity at $s=d_s/2=\log3/\log5\approx0.683$. That is different from $s=1$, and the counting function would have power-law growth with log-periodic corrections, not $\frac T{2\pi}\log T$. This is not proved here. It was not checked numerically either: the levels reached ($m\le6$) are too few to fit the counting exponent reliably.

## 3b. The ground-state slope is the Green-pair Gram eigenvalue

Let $N_m=|V_m|$ and let $\lambda^{NC}_m=\tfrac14\sum_a\|Pq_a\|^2$, $\lambda^{C}_m=\tfrac14\|P\sum_aq_a\|^2$ be the cycle-space Gram eigenvalues of Section 1.

**Proposition 3 (PROVED by second-order perturbation theory; CHECKED for $m\le5$).** For every level $m$,
$$\lim_{\theta\to0}\frac{\lambda_{\min}(H_m(\theta))}{\theta^2}=\frac{\lambda_m^{NC}}{N_m},\qquad \lim_{\theta\to0}\frac{\lambda_{\min}(H^{C}_m(\theta))}{\theta^2}=\frac{\lambda_m^{C}}{N_m},$$
and in both cases the lowest eigenvalue is twofold degenerate to this order.

*Proof.* $H_m(\theta)$ is a Hermitian matrix whose entries are polynomials in $\cos(\theta/2)$ and $\sin(\theta/2)$, hence analytic in $\theta$, and $H_m(0)=\Delta\otimes I_2$ has kernel $\{\mathbf 1\otimes\xi:\xi\in\mathbb C^2\}$. By Rellich–Kato analytic perturbation theory the two eigenvalues that start at $0$ are $\theta^2\mu_{1,2}+O(\theta^3)$, where $\mu_{1,2}$ are the eigenvalues of the second-order effective form on the kernel, which is the Schur complement obtained by minimizing over the first-order correction. Concretely, take $\psi_v=\xi+\theta\varphi_v$. With $U_e=e^{-i\theta\sigma_e/2}$ on the flux edges and $U_e=I$ elsewhere,
$$\|\psi_a-U_e\psi_b\|^2=\theta^2\Big\|\varphi_a-\varphi_b+\tfrac i2\,\sigma_e\xi\,\mathbf 1_{e\text{ flux}}\Big\|^2+O(\theta^3).$$
Minimizing $\sum_e(\cdot)$ over $\varphi$ gives $\theta^2\|Pw\|^2$ with $w=\sum_aq_a\otimes\tfrac i2\sigma_a\xi$, because the minimizer removes exactly the component of $w$ in the range of the coboundary, i.e. $P$ is the projection onto its orthogonal complement (the cycle space). Then
$$\|Pw\|^2=\tfrac14\sum_{a,b}\langle Pq_a,Pq_b\rangle\,\langle\sigma_a\xi,\sigma_b\xi\rangle=\tfrac14\sum_a\|Pq_a\|^2=\lambda^{NC}_m\|\xi\|^2,$$
since $\langle Pq_a,Pq_b\rangle$ is real and symmetric, while for $a\ne b$ the quantity $\langle\xi,\sigma_a\sigma_b\xi\rangle$ is purely imaginary and antisymmetric, so the cross terms cancel. The effective form is therefore $\lambda_m^{NC}\|\xi\|^2$ on a space of norm $\|\mathbf 1\otimes\xi\|^2=N_m\|\xi\|^2$, which gives both claims. For the control, $w=P\sum_aq_a\otimes\tfrac i2\sigma_z\xi$ and the same computation gives $\lambda^C_m$. $\square$

**Check.** `computational/ground_state_slope_check.py` computes $\lambda^{NC}_m,\lambda^C_m$ exactly and compares with the lowest eigenvalue of $H_m(10^{-3})/\theta^2$:

| $m$ | $N_m$ | $\lambda^{NC}_m$ | $\lambda^{NC}_m/N_m$ | eigenvalue slope | $\lambda^C_m$ | $\lambda^C_m/N_m$ |
|---|---|---|---|---|---|---|
| 1 | 6 | 1/3 | 0.055556 | 0.055554 | 1/4 | 0.041667 |
| 2 | 15 | 59/54 | 0.072840 | 0.072839 | 97/108 | 0.059877 |
| 3 | 42 | 6668/2025 | 0.078401 | 0.078401 | 22397/8100 | 0.065835 |
| 4 | 123 | 599371/60750 | 0.080213 | 0.080214 | 1013117/121500 | 0.067792 |
| 5 | 366 | 13474457/455625 | 0.080802 | 0.080803 | 45645953/1822500 | 0.068431 |

The differences of consecutive values of $\lambda^{NC}_m/N_m$ decrease by a factor of about $1/3$, consistent with the limit $\approx0.0811$ seen in Section 3a. The difference $\lambda^{NC}_m-\lambda^C_m=(2\cdot3^{m-1}+1)/36$ is the written all-level theorem. The denominators of $\lambda_m^{NC}$ and $\lambda_m^{C}$ contain powers of $5$, which is the gasket resistance renormalization factor $5/3$; this is an observation and is not derived here.

**Consequence.** The all-level Green-pair theorem is not an isolated finite-graph identity. Together with Proposition 3 it fixes the exact difference of the ground-state slopes of the twisted operator and its control: $\lim_{\theta\to0}\theta^{-2}(\lambda_{\min}(H^{NC}_m)-\lambda_{\min}(H^C_m))=(2\cdot3^{m-1}+1)/(36N_m)$. Whether the individual quantities $\lambda^{NC}_m/N_m$ have a closed form in $m$ (which would give the exact limit of the ground-state coefficient of the rescaled limiting operator) is OPEN.

## 3c. The limit of the ground-state slope (NUMERICAL)

`computational/gram_limit_extrapolation.py` evaluates $\lambda^{NC}_m/N_m$ and $\lambda^{C}_m/N_m$ for $m\le9$ (sparse LU, double precision; the exact values for $m\le5$ in Section 3b and the exact reconstruction for $m=6,7$ below agree with it):

| $m$ | $N_m$ | $\lambda^{NC}_m/N_m$ | $\lambda^{C}_m/N_m$ |
|---|---|---|---|
| 6 | 1095 | 0.0809944 | 0.0686402 |
| 7 | 3282 | 0.0810575 | 0.0687090 |
| 8 | 9843 | 0.0810783 | 0.0687317 |
| 9 | 29526 | 0.0810852 | 0.0687392 |

Consecutive differences decrease by factors between $0.32$ and $0.331$, approaching $1/3$. Aitken extrapolation of the last values gives
$$\lim_m\frac{\lambda^{NC}_m}{N_m}\approx0.081089,\qquad\lim_m\frac{\lambda^{C}_m}{N_m}\approx0.068743,$$
each with an uncertainty that I estimate at a few units of the last digit (the extrapolated values were still drifting in the seventh digit between $m=7$ and $m=9$). Their difference, $0.012346$, equals $1/81$ to the printed accuracy, which is the limit of $(2\cdot3^{m-1}+1)/(36N_m)$ with $N_m=(3^{m+1}+3)/2$; this is an exact consequence of the all-level theorem.

Exact values for $m=6,7$ (reconstructed from the double-precision solve by multiplying by $2\cdot3^{m+1}5^{m-1}$, which gives integers for $\lambda^{NC}$ to within $4\cdot10^{-4}$ and half-integers for $\lambda^C$; the same reconstruction reproduces the exact values for $m\le5$ and the all-level difference formula for $m=6,7$): $\lambda^{NC}_6=1212265735/(2\cdot3^7\cdot5^5)$ and $\lambda^{NC}_7=54544614676/(2\cdot3^8\cdot5^6)$. These two are numerically reconstructed and not exactly computed.

**Exploratory fit (NUMERICAL; not a negative theorem).** A search over constant-coefficient recurrences of order at most three and a selected short list of exponential-polynomial terms did not find a simple fit for the two separate sequences. This search used numerically reconstructed higher-level values. In particular, the displayed $m=6,7$ values are reconstructed from double-precision solves, not exact rational computations. Therefore the earlier description of this search as "CHECKED, exact arithmetic on the seven values" would overstate the evidence. No non-existence theorem for a recurrence or finite exponential-sum representation is claimed. The observed values are only a guide for choosing the next Schur-recursion calculation.

The $m\le9$ sequence and Aitken extrapolation differ from $3/37\approx0.081081$ at the displayed precision. This is a numerical observation, not a proof that $3/37$ cannot be the limit.

## 4. Outcome

None of the RH-oriented acceptance criteria A, B or C is met. Route D establishes a finite graph-Artin connection, but does not meet the classical zeta/RH bridge criterion.

- A (bridge): no.
- B (obstruction): proved for the fixed-angle bounded construction, with or without mass (Propositions 1 and 2). The obstruction for the full limiting procedure, including $\theta_m\to4\pi\mathbb Z$, scaling and unbounded limits, is not proved.
- C (new arithmetic family): not constructed.
- D (finite graph-Artin layer): established for each finite level at $\theta=\pi$; no classical zeta identification follows.

What the pass did achieve: an independent finite confirmation of the coefficient for $m\le5$ by a method that does not use the Green-pair formula, a proof of the entire-limit statement, a proof that the spectral gap of the unscaled family is level-independent (Proposition 2), a proof that the ground-state slope at small angle equals the Green-pair Gram eigenvalue divided by the number of vertices (Proposition 3), and a precise list of open lemmas whose resolution would decide route A.

## 5. Next steps

1. Derive a recursion for $\lambda^{NC}_m$ and $\lambda^C_m$ from the Schur complements in `BOUNDARY_SCHUR_RECURSION.md`. The numerical reconnaissance has not found a low-order constant-coefficient recurrence, but it does not rule one out.
2. Treat the regime $\theta_m\to4\pi\mathbb Z$: determine the small-$x$ behaviour of the spectral measures, and the density near $0$, under a scaling law derived from the Schur recursion. The fixed-angle gap is closed by Proposition 2.
3. Check the log-periodic decimation structure of the twisted operator against the classical gasket results.
4. Only if a quantity with a pole or an arithmetic coefficient pattern appears, test it against one fixed RH criterion with its full normalization.
5. Formalize nothing until a paper proof of a new statement exists.

## 6. Literature

**Retrieved and read (abstracts and the statements quoted below only; proofs not re-checked):**

- A. Teplyaev, *Spectral zeta functions of fractals and the complex dynamics of polynomials*, Trans. Amer. Math. Soc. 359 (2007), 4339–4358, arXiv:math/0505546. For the Laplacian on the Sierpiński gasket the spectral zeta function has a meromorphic continuation to a half-plane with poles in an arithmetic progression, and is a product of a polynomial zeta function and a geometric part. In the paper's convention $\zeta(s)=\sum\lambda_j^{-s/2}$ the leading pole is at the spectral dimension, which for the gasket is $2\log3/\log5$; in the convention $\sum\lambda_j^{-s}$ used above it is at $\log3/\log5$. **This is for the untwisted Laplacian only.**
- The same paper proves that the Riemann zeta function is the zeta function of a quadratic polynomial associated with the Laplacian on an interval. This is the classical statement that the eigenvalues of the Dirichlet or Neumann interval Laplacian are $(j\pi)^2$, so $\sum\lambda_j^{-s/2}=\pi^s\zeta(s)$. **It says nothing about the non-trivial zeros**: the spectrum here is the integers, not the zero heights. It must not be read as support for a gasket bridge.
- Fukushima–Shima, *On a spectral analysis for the Sierpiński gasket*, Potential Anal. 1 (1992), 1–35 (listed in the bibliography of the Teplyaev paper; not read).
- Derfel–Grabner–Vogl, *The zeta function of the Laplacian on certain fractals*, Trans. Amer. Math. Soc. (analytic continuation and pole structure for a class of self-similar fractals; abstract read only).

**Not retrieved in this pass:** any treatment of magnetic or non-Abelian connection Laplacians on the gasket (the closest classical objects to the rescaled limit in section 3a); Kassel–Lévy on the infinitesimal determinant (cited in the Boundary Schur note); the Riemann–von Mangoldt counting formula; Montgomery's pair-correlation paper; Berry–Keating and Connes on spectral approaches to $\zeta$; Terras and Ihara on graph zeta functions.

Whether the existence of the limit in section 3a, and the pole structure of its spectral zeta function, are known for the twisted operator is **not established by this survey**.


## 7. Route D: the finite Q8/C4 Artin graph L-functions

At $\\theta=\\pi$, the pinned edge matrices are exactly $-i\\sigma_x$, $-i\\sigma_y$, and $-i\\sigma_z$. They form the faithful two-dimensional representation of the quaternion group $Q_8$. The non-commuting edge assignment therefore defines a connected $Q_8$ voltage cover of each finite Sierpiński graph. The commuting control defines a connected $C_4$ cover, and its spin representation splits into two scalar characters.

For the corresponding graph Artin L-function, the Bass-Stark-Terras determinant formula specializes at $u=1$ to the same connection Laplacian $H_m(\\pi)$. Because the proved local-face gap gives $H_m(\\pi)\\ge(2-\\sqrt3)I$, the determinant is nonzero and the leading pole coefficient is explicit. The complete domains, edge orientation, cover construction, Euler product, determinant identity, and Laurent normalization are proved in [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md).

The integer-quaternion cover test is [check_quaternion_voltage_cover.py](../computational/check_quaternion_voltage_cover.py). CI runs it on levels 1 through 4. The same job runs bounded reproducibility slices of the five numerical/exact scripts introduced in this research branch; their full exploratory ranges remain explicitly labelled as exact finite checks or floating-point diagnostics, not universal theorems.

**Boundary:** graph prime cycles are not rational primes, and these finite Artin graph L-functions are rational functions in $u$. This result does not identify $\\zeta(s)$, $\\xi(s)$, any number-field L-function, or their zeros. The RH-BRIDGE-01 acceptance item remains OPEN.
