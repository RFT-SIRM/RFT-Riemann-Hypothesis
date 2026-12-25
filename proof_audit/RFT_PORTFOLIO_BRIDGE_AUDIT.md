# RFT-SIRM portfolio: audit of possible bridges to RH

**Snapshot:** 25 December 2026  
**Status:** static source audit plus a finite graph-Artin follow-up result; no RFT-SIRM bridge to the classical Riemann zeta function has been established.

## 1. Purpose and standard of evidence

This note asks whether exact theorems already present in the RFT-SIRM portfolio imply, or provide a proved map to, a statement about the meromorphic Riemann zeta function, its nontrivial zeros, or a known equivalent RH criterion.

A shared use of spectra, traces, determinants, SU(2), graph operators, or recursive structures is not such a map. A valid bridge needs an explicit identity or theorem with its domains, normalization, limiting process, hypotheses, and proof.

The source repositories below are read-only references, pinned to the exact revisions listed in [PROGRAMME_SOURCE_PINS.md](../references/PROGRAMME_SOURCE_PINS.md).

## 2. Source-by-source findings

### Evgeny-Theorem

**Pinned source:** [847d87934af049717a5c7e8796087f7ef41ae3e1](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/847d87934af049717a5c7e8796087f7ef41ae3e1).

The principal object is a finite-dimensional operator on the level-m Sierpiński graph, with Hilbert space ℂ<sup>|Vₘ|</sup> ⊗ ℂ² and SU(2) edge connections. The main result is an exact fourth-moment trace-defect identity for the specified non-commuting connection and commuting control, proved in Lean for every level and real angle.

The repository also contains higher-moment results with distinct proof boundaries: H⁶ and H⁸ recurrences plus exact finite transition certificates; H¹⁰ Lean transport and affine results from the stated levels; and H¹² Lean recurrence/affine results with exact finite polynomial certificates for its residual terms.

**RH bridge found:** none in the inspected theorem statement, Lean proof map, or simplex arithmetic theorem. These are exact trace identities for a specified finite graph-operator family. They do not identify a spectral parameter with the imaginary part of a zeta zero, and they do not give a trace formula for the Riemann zeta function or a prime-counting function.

Sources: [THEOREM.md](https://github.com/RFT-SIRM/Evgeny-Theorem/blob/847d87934af049717a5c7e8796087f7ef41ae3e1/THEOREM.md), [formalization/README.md](https://github.com/RFT-SIRM/Evgeny-Theorem/blob/847d87934af049717a5c7e8796087f7ef41ae3e1/formalization/README.md), [SimplexArithmetic.lean](https://github.com/RFT-SIRM/Evgeny-Theorem/blob/847d87934af049717a5c7e8796087f7ef41ae3e1/formalization/EvgenyTheorem/SimplexArithmetic.lean).

### Phi-Genesis

**Pinned source:** [917d29113462a162c7db4d243580bbecee68a589](https://github.com/RFT-SIRM/Phi-Genesis/commit/917d29113462a162c7db4d243580bbecee68a589).

The main formal results concern the least eigenvalue of a recursively defined Sierpiński-gasket graph Laplacian. The selected Schur root is identified with the least eigenvalue, enclosed in an exact rational interval, and shown to converge. A separate theorem establishes a quadratic root-shift law for the selected root sequence.

**RH bridge found:** none in the inspected spectral-limit dossier and Lean proof map. The theorem concerns one selected eigenvalue sequence of a graph family; it does not identify the full spectrum with the nontrivial zeta zeros or provide an explicit formula.

Sources: [spectral-limit.md](https://github.com/RFT-SIRM/Phi-Genesis/blob/917d29113462a162c7db4d243580bbecee68a589/docs/spectral-limit.md), [PROOF_MAP.md](https://github.com/RFT-SIRM/Phi-Genesis/blob/917d29113462a162c7db4d243580bbecee68a589/computational/spectral_gap_theta_2pi/PROOF_MAP.md).

### General-Field-Theory

**Pinned source:** [cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/commit/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b).

The finite-graph model uses a positive-semidefinite connection Laplacian Hₘ, a Gaussian effective action Γₘ(μ) = log det(Hₘ + μI), and trace-moment expansions for large positive μ. The project separates local Lean identities, imported H⁴ results, written arguments, and exact finite certificates. Its open problem FT-4 explicitly asks what replaces the large-μ expansion at small μ, including a possible spectral-zeta or heat-kernel characterization.

**RH bridge found:** none. The spectral-zeta / heat-kernel question is an open problem for the finite-graph operator family, not an identification with the Riemann zeta function.

Sources: [README.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/README.md), [MATHEMATICAL_SETTING.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/MATHEMATICAL_SETTING.md), [OPEN_PROBLEMS.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/OPEN_PROBLEMS.md).

### RFT-Cosmology-Genesis

**Pinned source:** [2c56fd1dc17b2f9da62e8eb46bc3683eecd09f09](https://github.com/RFT-SIRM/RFT-Cosmology-Genesis/commit/2c56fd1dc17b2f9da62e8eb46bc3683eecd09f09).

The inspected theorem proves an exact scalar invariant, a finite-level remainder identity, and convergence. The higher normalized trace-moment sequences use separately pinned upstream results and retain their own proof boundaries. The repository explicitly does not claim an operator-to-scalar bridge beyond its stated definitions, a physical derivation of the coupling, or a connection with zeta.

**RH bridge found:** none. This line inherits finite-graph spectral data and does not give an RH criterion or an analytic continuation identity.

Sources: [EXACT_INVARIANT_REMAINDER_THEOREM.md](https://github.com/RFT-SIRM/RFT-Cosmology-Genesis/blob/2c56fd1dc17b2f9da62e8eb46bc3683eecd09f09/EXACT_INVARIANT_REMAINDER_THEOREM.md), [README.md](https://github.com/RFT-SIRM/RFT-Cosmology-Genesis/blob/2c56fd1dc17b2f9da62e8eb46bc3683eecd09f09/README.md).

### ARITHION

**Pinned source:** [2e835b2bcf941ed629d68df189263b55a77d8739](https://github.com/RFT-SIRM/ARITHION/commit/2e835b2bcf941ed629d68df189263b55a77d8739).

The inspected README describes exact rational and Gaussian-rational computation, proof-carrying certificates, independent certificate verification, and Lean reference models for selected semantic properties. It explicitly distinguishes theorem-level results from finite tests and records remaining source-to-core and Python-to-Lean refinement boundaries.

**RH bridge found:** none. This is potentially useful verification infrastructure for exact finite arithmetic, but it is not a general analytic-number-theory library and does not establish properties of ζ(s).

Source: [README.md](https://github.com/RFT-SIRM/ARITHION/blob/2e835b2bcf941ed629d68df189263b55a77d8739/README.md).

## 3. The closest researchable substrate: finite spectral zeta and heat trace

General-Field-Theory's FT-4 is the closest inspected open problem to a spectral-analytic research programme. It asks for a small-μ characterization of the effective action using a spectral zeta function or heat kernel.

For a fixed graph level m, let the eigenvalues of Hₘ, counted with multiplicity, be λₘ,₁, …, λₘ,ₙ. The source establishes Hₘ ≥ 0. For μ > 0, define the finite spectral zeta function

<p align="center">
  <strong>Zₘ(s; μ) = Σⱼ (λₘ,ⱼ + μ)⁻ˢ.</strong>
</p>

and the heat trace

<p align="center">
  <strong>Kₘ(t) = Tr(exp(−t Hₘ)).</strong>
</p>

The finite-dimensional spectral theorem gives the Mellin representation

<p align="center">
  <strong>
    Zₘ(s; μ) = Γ(s)⁻¹
    ∫<sub>0</sub><sup>∞</sup> t<sup>s−1</sup> e<sup>−μt</sup> Kₘ(t) dt,
    &nbsp; Re(s) &gt; 0.
  </strong>
</p>

Because the sum is finite and every λₘ,ⱼ + μ is positive, Zₘ(s; μ) is entire in s. Direct differentiation of the finite sum gives

<p align="center">
  <strong>−Zₘ′(0; μ) = log det(Hₘ + μI) = Γₘ(μ).</strong>
</p>

These are finite-dimensional identities. They provide a precise starting point for FT-4, but they are not new Riemann-zeta theorems and do not prove RH.

## 4. The first obstruction is already visible

The graph operators in the inspected setting are uniformly bounded and positive semidefinite; the stated norm bound is at most 8. For fixed μ > 0, their shifted eigenvalues therefore lie in the compact interval [μ, 8 + μ].

If the normalized empirical spectral measures

<p align="center">
  <strong>νₘ = Nₘ⁻¹ Σⱼ δ<sub>λₘ,ⱼ</sub></strong>
</p>

converge weakly to a measure supported on [0, 8], then for fixed μ > 0 the normalized transforms converge pointwise to an integral of (x + μ)⁻ˢ against that compactly supported measure. This limiting transform is entire in s. Consequently, this fixed-μ, bounded-spectrum construction does not directly reproduce the meromorphic Riemann zeta function, which has a pole at s = 1.

A meaningful zeta connection would require additional mathematics: for example, a justified non-uniform μ ↓ 0 limit, a renormalization with proved analytic continuation, or a different unbounded limiting operator. It would then still require an exact identification with ζ, the completed ξ-function, a prime explicit formula, or a proved equivalent RH criterion. None of these bridges is present in the inspected sources.

**Updated status (23 December 2026).** The weak convergence of both normalized empirical spectral measures νₘ and νₘ^c is now proved at written-proof level, using the all-order recurrence in the pinned GFT source, which explicitly says its argument applies separately to Tr(Hₘ^k) and Tr((Hₘ^c)^k). Compact support [0,8] and polynomial density give the weak limits. The fixed-positive-mass heat-trace, log-determinant, and resolvent limits are derived in [FIXED_MASS_SPECTRAL_LIMIT.md](FIXED_MASS_SPECTRAL_LIMIT.md). The all-order recurrence itself is not yet a Lean theorem: GFT formalizes key locality and copy-decomposition steps, not the complete stabilization argument. The fixed-angle μ↓0 limit is now closed at written-proof level by the level-independent local-face gap in [FIXED_MASS_SPECTRAL_LIMIT.md](FIXED_MASS_SPECTRAL_LIMIT.md), §7. The unshifted spectral-zeta difference for this bounded, unscaled family is entire (or identically zero at θ∈2πℤ), so this transform does not directly yield the Riemann-zeta pole. The standard continuum scale $(3/2)5^m$ sends the fixed-angle spectral bottom to infinity. A level-dependent face angle must approach trivial holonomy at least at scale $O(5^{-m/2})$ to avoid the local-bound obstruction, but the source defines no gauge-curvature scaling on the resistance space. Moreover, the standard SG spectral-zeta polynomial $z(5-4z)$ differs from the interval polynomial $2z(2-z)$ whose polynomial zeta yields the Riemann zeta. Defining and proving a continuum gauge-field limit, and every theorem-level RH-criterion bridge, remain **OPEN**. No RH bridge is claimed.

## 5. Recommended order of work

1. Keep the finite operator, multiplicity convention, positivity, and the [0,8] spectral bound frozen at the pinned source.
2. Formalize or independently reconstruct the all-order recurrence in Lean; the current weak-limit theorem relies on the written all-order recurrence, while only its key locality/decomposition components are Lean-formalized.
3. Use the exact local-face spectrum to establish the level-independent gap for the unscaled connection Laplacians and close the fixed-angle mu-down-to-zero limit.
4. Do not rescale the fixed-angle family mechanically: the standard $(3/2)5^m$ scaling makes its gap diverge. First define a level-dependent holonomy/curvature law on the resistance space and prove the connection-Laplacian convergence; a finite local lower bound requires $d_{4\pi\mathbb Z}(\theta_m)=O(5^{-m/2})$, which is necessary but not sufficient.
5. Compare the resulting unnormalized spectral zeta with the established gasket decimation formula, and seek an exact theorem-level identity with one fixed RH criterion only if a genuine arithmetic formula appears. Stop the route if it does not; shared spectral terminology is not evidence.

This is a candidate research substrate, not a selected independent proof route. The formalization choice remains deferred until the external dependency audit and the criterion-by-criterion comparison are complete.

**Additional model audit:** the exact compatibility check in [MAGNETIC_DECIMATION_COMPATIBILITY.md](MAGNETIC_DECIMATION_COMPATIBILITY.md) shows that the commuting control's upward flux signs are nonuniform because edge transports are assigned after sorting vertex indices. It also gives a gauge-invariant commutator certificate for the non-Abelian connection. Chen–Guo magnetic spectral decimation is therefore not a theorem about the current operator.


**Boundary Schur recursion:** the actual index-oriented connection admits a closed 6-by-6 / 8-by-8 boundary Schur recursion, including its exceptional copy-2 edge flip. See [BOUNDARY_SCHUR_RECURSION.md](BOUNDARY_SCHUR_RECURSION.md). The recursion is written-proof level and checked numerically against the pinned source through level 4; it is not a scalar spectral-decimation formula. The same skeleton gives exact scalar Dirichlet determinant recurrences and a full log-determinant reconstruction from a 6-by-6 boundary response.


**Normalized determinant density:** the boundary/Dirichlet recursion also yields a convergent series for the per-degree-of-freedom log-determinant at every positive mass, with a rigorous geometric tail bound; see §9 of [BOUNDARY_SCHUR_RECURSION.md](BOUNDARY_SCHUR_RECURSION.md). This supplies a fixed-size evaluation method, not an arithmetic RH identity.


**Independent representation check:** a pinned-source test at $\theta=\pi/2,\mu=100$ now compares the constant-size determinant series with the exact GFT moment expansion through $k=8$, including separate analytic tail bounds. This cross-check supports the determinant recursion independently of its finite-level Schur regression, but it is not an RH bridge.


**Massless fixed-angle evaluation:** the determinant series can be evaluated at $\mu=0$ whenever $\theta\notin4\pi\mathbb Z$, since the local-face gap supplies a positive lower spectral bound. The CI calculation includes this case at $\theta=\pi/2$ and also samples $\mu=10^{-1},10^{-3}$. This is consistent with the earlier massless-limit proof and is not a separate RH bridge.


**Angle dependence:** the pinned 23-point massless scan is in [BOUNDARY_SCHUR_RECURSION.md](BOUNDARY_SCHUR_RECURSION.md), §11. Its reflection asymmetry has an exact high-mass expansion with an explicit tail, derived from (I_7,I_8) in §12. This proves non-evenness in angle but neither universal positivity nor an RH bridge.


**New finite-level bridge to established graph theory:** Kassel--Lévy's DLSF infinitesimal determinant theorem applies to the pinned rank-two SU(2) connection after the explicit identification $A_e=i\sigma_{a(e)}/2$ in increasing-index orientation. The finite-graph leading determinant ratio is the ratio of two cycle-space Gram determinants; see §19 of [BOUNDARY_SCHUR_RECURSION.md](BOUNDARY_SCHUR_RECURSION.md). This theorem is not an RH bridge and does not settle the infinite-refinement/zero-angle limit.


**DLSF normalization calibration:** the finite-level determinant coefficient is expressed using raw edge-column forms as $T_m^2\Gamma_m(A)$. The explicit $|V_m|^2$ in the Schur formula is cancelled by the normalization of the two constant zero modes. A three-cycle regression verifies this normalization directly.


**All-level infinitesimal graph theorem (24 December 2026):** the three colour-source Green pairings for the pinned index-oriented SU(2) gasket are now derived by an exact three-copy induction. This proves $\lambda_m^{NC}-\lambda_m^C=(2\cdot3^{m-1}+1)/36$ for every finite level $m\ge1$; see [CYCLE_GREEN_PAIR_RECURSION.md](CYCLE_GREEN_PAIR_RECURSION.md). The theorem is a finite-graph result and does not imply a continuum limit, a zeta/L-function identity, or RH.


## 6. Finite graph-Artin intermediate result — 25 December 2026

A new finite graph-theoretic layer is now established for the pinned Sierpiński/SU(2) connection. At theta = pi, the three non-commuting edge transports are exactly the two-dimensional representation of Q8; the commuting control is the direct sum of the two characters of C4. The face-cycle voltage assignments generate these groups, and the corresponding derived covers are connected.

For each finite level m, the twisted adjacency matrix gives the pinned connection Laplacian H_m(pi) = D_m tensor I_2 - M_(rho,m). The Bass–Stark–Terras determinant formula for the associated graph Artin L-function specializes at u = 1 to this same matrix. The local-face gap makes the determinant nonzero and gives the explicit leading Laurent coefficient. The written derivation is [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md); the exact integer-quaternion regression is [check_quaternion_voltage_cover.py](../computational/check_quaternion_voltage_cover.py), which checks both covers through level 4.

This is a proved finite graph-Artin identity, not a number-field L-function or the classical Riemann zeta function. Its Euler factors are indexed by primitive graph cycles, not rational primes. It neither identifies the nontrivial zeta zeros nor supplies an RH-equivalent criterion. The asymptotic pole distribution of the Q8/C4 graph-Artin families is tracked separately in [RH-GRAPH-ARTIN-01](../OPEN_PROBLEMS.md#rh-graph-artin-01). The classical RH bridge remains open.
