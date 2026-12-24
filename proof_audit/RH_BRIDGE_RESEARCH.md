# RH-BRIDGE-01: research record

**Status: WORKING DRAFT.** This note establishes no bridge to the Riemann zeta function and does not change the status of any claim in `data/claims.json`. Statements are marked PROVED (proof given here), CHECKED (finite exact computation), CONDITIONAL, or OPEN. Literature references in section 6 are listed from memory and have not been retrieved against primary sources in this pass.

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

## 2. The three routes

| | Reusable | Missing | Known obstruction | Novelty |
|---|---|---|---|---|
| A. Spectral zeta, heat kernel, limit | weak limits $\nu_\theta,\nu^c_\theta$ on $[0,8]$; exact moments $I_k$; fixed-mass effective action | behaviour of $\nu_\theta$ near $0$; a refinement scaling that keeps the spectrum non-trivial; any identification with an arithmetic function | bounded support gives an entire limit (Prop. 1) | unknown; the gasket spectral zeta is classical, the twisted version is not checked against it |
| B. Classical RH criteria | none beyond the criterion passports | a map from the cycle-space determinant or $\eta_\theta$ to Li, Weil, Nyman–Beurling, Robin, Lagarias or $\pi(x)$ data | none proved; no candidate map exists | none |
| C. Arithmetic graph family | nothing from the Sierpiński family | a new family with a prime-indexed cycle structure and proved multiplicities | not studied here | would be new, nothing constructed |

Route A was worked, because it is the only one with defined objects to start from.

## 3. Route A

**Proposition 1 (PROVED).** Let $\nu$ be a finite signed Borel measure on $[0,8]$ and $\mu>0$. Then $Z(s)=\int_{[0,8]}(x+\mu)^{-s}\,d\nu(x)$ is entire. If $\nu_m\to\nu$ weakly with total variations bounded, then $Z_m\to Z$ locally uniformly in $s$.

*Proof.* For $x\in[0,8]$ and $s=\sigma+i\tau$, $|(x+\mu)^{-s}|\le\max(\mu^{-\sigma},(8+\mu)^{-\sigma})$, locally bounded in $s$ and holomorphic in $s$ for each $x$. Differentiation under the integral (or Morera) gives holomorphy. Locally uniform convergence: $\{x\mapsto(x+\mu)^{-s}\}$ for $s$ in a compact set is uniformly bounded and equicontinuous on $[0,8]$, so weak convergence is uniform over that family by Arzelà–Ascoli. $\square$

**Corollary (PROVED).** No fixed-$\mu>0$ limit of the normalized spectral zeta of a family of operators with spectra in $[0,8]$ equals $c\,\zeta(as+b)$, $\xi$, or any function with a pole in $\mathbb C$. This applies to $\eta_\theta$ as well. It is already recorded in the portfolio audit and is restated here with proof.

**Proposition 2 (CONDITIONAL).** If the unscaled fixed-angle family has a level-independent spectral gap $g>0$, then $\nu_\theta$ is supported in $[g,8]$ and $\int x^{-s}d\nu_\theta$ is entire already at $\mu=0$. The gap is the local-face gap in the audit; its uniformity in $m$ is not closed in this note.

**What is not covered.** The Corollary excludes only the fixed-mass bounded construction. The following are OPEN and not excluded:

1. a non-uniform limit $\mu_m\downarrow0$ with $\theta_m\to0$, which needs the small-$x$ behaviour of the limiting measures, not derived here;
2. a refinement scaling (the audit records that the standard $(3/2)5^m$ scaling sends the fixed-angle bottom of the spectrum to infinity and that $\theta_m=O(5^{-m/2})$ is necessary but not sufficient; neither statement is re-derived here);
3. an unbounded limiting operator.

**Necessary conditions for any identification with $\zeta$ (PROVED consequences of classical facts, CONDITIONAL on the limit existing).** A Hilbert–Pólya type identification needs spectral data whose counting function is $N(T)=\frac T{2\pi}\log\frac T{2\pi e}+O(\log T)$ (Riemann–von Mangoldt). A pole of $\int x^{-s}d\nu$ at $s=1$ needs mass near $0$ of order $\nu([0,\varepsilon])\sim\varepsilon$. Self-similar gasket decimation gives power-law counting with log-periodic corrections, with the exponent set by the ratio $\log 3/\log 5$ (to be confirmed against the literature in section 6 for the twisted case, which is not covered by the classical results). If the twisted family keeps that three-copy, factor-five decimation, the exponent sits at $\log3/\log5\approx0.683$, not at $1$, and the counting law has no $\log$ factor. This is a structural mismatch but is **not** a theorem for the twisted operator.

## 4. Outcome

None of the acceptance criteria A, B or C is met.

- A (bridge): no.
- B (obstruction): only the weak form (Proposition 1). The obstruction for the full limiting procedure, including non-uniform $\mu$, scaling and unbounded limits, is not proved.
- C (new arithmetic family): not constructed.

What the pass did achieve: an independent finite confirmation of the coefficient for $m\le5$ by a method that does not use the Green-pair formula, a proof of the entire-limit statement, and a precise list of three open lemmas whose resolution would decide route A.

## 5. Next steps

1. Determine the small-$x$ behaviour of $\nu_\theta$ and $\nu^c_\theta$: first the level-independent gap at fixed angle, then the density near $0$ under a scaling law derived from the Schur recursion.
2. Check the log-periodic decimation structure of the twisted operator against the classical gasket results.
3. Only if a quantity with a pole or an arithmetic coefficient pattern appears, test it against one fixed RH criterion with its full normalization.
4. Formalize nothing until a paper proof of a new statement exists.

## 6. Literature to retrieve and check

Not retrieved in this pass: Teplyaev on spectral zeta functions of fractals and complex dynamics; Fukushima–Shima on the gasket spectrum; Kassel–Lévy on the infinitesimal determinant (already cited in the Boundary Schur note); Riemann–von Mangoldt counting formula; Montgomery's pair-correlation paper; Berry–Keating and Connes on spectral approaches to $\zeta$; Terras and Ihara on graph zeta functions.
