# RFT-Riemann-Hypothesis — continuation handoff

Snapshot: 25 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis  
Default branch: main  
Research author: Evgeny Zaprudnov · RFT-SIRM Research  
ORCID: https://orcid.org/0009-0007-8052-390X

## Start each session

1. Inspect the live default branch, HEAD SHA, and latest CI.
2. Read README.md, docs/SESSION_PLAN.md, CURRENT_STATUS.md, and ROADMAP.md.
3. Open the exact pinned source files before making mathematical claims.
4. Work only on the current acceptance gate. Do not create branches or PRs by default.

## Completed research gates

- **S0:** research foundation, exact RH target, claim ledger, source pins, criteria index, authorship and license boundaries.
- **S1:** pinned Alpöge/Sernau theorem types and A/B/C → star_inequality → prime-error bound → Landau non-vanishing → New.grh proof spine.
- **S2:** community cleanup classified as the same Alpöge/Sernau proof lineage, not a third independent proof.
- **S3:** static audit of the OpenAI extended formalization. Full map: [proof_audit/OPENAI_ERH.md](../proof_audit/OPENAI_ERH.md).
- **S4:** measured the available execution container and recorded a source-specific NO-GO decision for both Lean builds. Details: [docs/RESOURCE_AUDIT.md](RESOURCE_AUDIT.md).
- **RH-GRAPH-ARTIN-01 weak-limit gate:** proved the unique weak limit of the normalized non-universal Q8/C4 graph-Artin pole measures as a quadratic-root push-forward of the local adjacency spectral limit. Full written proof: [GRAPH_ARTIN_WEAK_LIMIT.md](../proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md). Explicit density and an arithmetic bridge remain open.
- **Graph-Artin Stieltjes gate:** derived the limiting adjacency Stieltjes transform for real $w>2+\sqrt3$ and every nonreal $w$ from the differentiated finite-dimensional Schur/Dirichlet series, with explicit derivative-tail bounds; the pole-measure transform is an exact rational substitution. The two local-face gaps sharpen the adjacency support to $[-2-\sqrt3,2+\sqrt3]$ and the corresponding pole-support enclosure to shorter real intervals. Proofs: [GRAPH_ARTIN_STIELTJES.md](../proof_audit/GRAPH_ARTIN_STIELTJES.md) and [GRAPH_ARTIN_WEAK_LIMIT.md](../proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md). The optional finite-$\\eta$ scan reports candidate bands only; use the complex Stieltjes boundary values as $\\eta\\downarrow0$ to locate the actual support components; no explicit density or arithmetic bridge is claimed.
- **Lean algebraic and graph-geometry slices passed:** the initial algebraic declarations were kernel-checked at `8facb7809c76f517a2508438f0a9a0178d633d81`; child-map geometry at `1bba785461801796b50a73522fd0b1b3c8198363`; edge coverage at `1f1adcedf7b50a30fd5ca054c385698e2977d25b`; and individual-face nondegeneracy/cardinality at `96558e4403f235a62d16d912b5a3cf8225b6bf4f`. At the latest revision, Lean 4.37.1 / Mathlib v4.37.1 passed `lake build GraphArtin` and `AxiomAudit` for all 32 declarations. Twenty-six report `[propext, Classical.choice, Quot.sound]`, three child-map injectivity declarations report only `[propext]`, `sgFacesOrdered_nondegenerate` reports `[propext, Quot.sound]`, and `sgFaceAxis_lt_three` plus `sgFaceVerticesDistinct_map` report no axioms; no `sorryAx` occurs. The new `RFT-GRAPH-ARTIN-LEAN-005` proves that every ordered leaf face is nondegenerate and its own side Finset has cardinality three. This still does not prove pairwise disjointness across faces, unique edge ownership, exact V/E/F counts, or source-index correspondence. Next: prove distinct faces share at most one vertex, then establish the face-edge partition and exact graph counts. The weighted cycle recurrence derivation, fourth-moment trace identity, full weak-limit and Schur proofs remain open. See [LEAN_FORMALIZATION.md](../docs/LEAN_FORMALIZATION.md).

## Last verified project-integrity CI

The current release-candidate snapshot `295f952f598c8c9aafaff29e17a5a02829db1695` on `main` passed project-integrity run [51461795348](https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis/actions/runs/51461795348). The single integrity job completed all 11 workflow steps successfully, including repository validation, Python unit tests, the pinned SU(2) source checkout, boundary Schur recursion, 90-digit small-angle diagnostics, DLSF determinant verification, and Green-pair recurrence regressions. The workflow validates this repository's local checks; it does not compile either external Lean project or provide theorem-specific axiom reports.

## External source pins

**Alpöge/Sernau compact**
- lsernau/grh-lean @ 72fead102f663d5c7a407964a13dc0cf9d977207
- Project grh-compact/; Lean v4.35.0.
- Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Local build/replay: **NOT RUN**.

**Community maintenance**
- leanprover-community/riemann-hypothesis @ cd181234705059a5719c24808d66945e79a23cab.
- Lean v4.38.0-rc2; based on the readable Sernau edition above.
- Local build: **NOT RUN**; read-only reference.

**OpenAI Math**
- openai/math @ 0a7d702ba75db81ba09de7600adeefcd637588c1.
- Lean project lean/; Lean v4.34.1.
- Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612; 59 packages in the manifest.
- Static theorem and dependency map: [proof_audit/OPENAI_ERH.md](../proof_audit/OPENAI_ERH.md).
- Local build/replay: **NOT RUN**.

## Mathematical map to preserve

The Alpöge/Sernau A/B/C route and the OpenAI finite-comparison route are distinct proof architectures. Do not merge them into one chain:

- Alpöge/Sernau: short forms, enough forms, integral forms/covolume → star_inequality → one-sided prime-error estimate → Landau non-vanishing → Dirichlet L-function nonvanishing → RH.
- OpenAI: off-line Dedekind-zeta zero → Frobenius prime excess → digit primes → arithmetic upper bound and geometric unbounded-gain construction for the same functionals → finite-comparison contradiction → Dedekind ERH → RH over Q. Hecke and Artin strip statements follow from the critical-line theorem through the class-field-theory and transport modules.

Neither proof line has been locally rebuilt in this repository. Their mathematical dependency independence remains unassessed; S8 must compare the actual import and theorem dependency graphs.

## S8 dependency audit — expanded current result

The detailed source map is in [proof_audit/DEPENDENCY_COMPARISON.md](../proof_audit/DEPENDENCY_COMPARISON.md). Sernau's target path is `Main.lean → New.Main → Statements → Mathlib`; `Statements.lean` imports the Mathlib umbrella, and the compact Lake project also sets the local `Lib`, `New`, and `Main` targets. OpenAI's root imports seven modules. Six form the RH comparison route; `LFunction.CriticalStrip` is an additional import for Hecke/Artin and related L-function results.

The OpenAI root branches were expanded through the prime-excess/Frobenius/Chebotarev chain, digit-prime construction, activation/pressure/price chain, and comparison/digit-circuit/unbounded-gain chain. This is a bounded source-level map, not a complete transitive closure. A module import is not automatically a dependency of the final RH proof term.

At the two Mathlib pins, the aggregate `Mathlib.lean` inventories contain 8,626 and 8,531 public imports, with 8,502 common module names. That is library-inventory overlap only. In the five selected module comparisons: CStarAlgebra.Classes has the same Git blob; DedekindZeta declaration code is identical after comment/import normalization (the complete blobs differ); both inspected non-vanishing theorem bodies are identical; Nonvanishing also has three extra imports and three auxiliary `convert!` edits in the OpenAI snapshot; NormalForm and Valuation show version drift.

Six `import all` edges across five OpenAI RH-path modules expose private declarations from the named modules and their relevant private-import closure. They are not namespace-wide wildcard imports. The OpenAI Rational path directly uses Mathlib's zeta non-vanishing theorem; the Sernau Main path instead states its prime-error/Landau route without naming that theorem. Neither observation determines complete proof-term provenance.

The finite-comparison theorem's source quantifiers have now been checked: both arithmetic and geometric bounds use the same (K,Q,sa,g,H,J,C), normalized gain, and `Scale.large Q.q sa` filter. The arithmetic implementation gives the cap (B=5); the proof chooses (R>B), intersects the two eventual sets with the frequent prime-excess set, and applies the upper estimate to the constructed configuration.

The two prime inputs are proved through separate supporting chains. `PrimeTarget` uses the off-line zero, normal closure, Frobenius Dirichlet series, explicit formula, smoothing, and a Tauberian/Chebotarev argument. `HasDigitPrimes` uses principal degree-one primes and balanced generators, with Hecke-character density. The selected analytic support constructs Dedekind-zeta continuation and Tate-functional-equation reflection, proves Hecke zero-freeness on `Re(s) ≥ 1` except the trivial pole by 3–4–1 boundary inequalities and Euler products, and obtains the order at s=1 from Landau's positive-cone argument. The local Fourier-testing Tauberian proof derives prime-weight mean and Chebotarev band estimates. This remains a bounded source check, not proof of a complete acyclic import DAG or a Lean replay.

The analytic support was expanded further. Dedekind-zeta continuation is constructed from the trivial Hecke L-function after removing its simple pole; the equality on Re(s)>1 follows from Euler-product uniqueness, and zero reflection follows from the Tate functional equation. The Hecke modules prove zero-freeness on Re(s) ≥ 1 except the trivial pole: a 3–4–1 residue argument handles Re(s)=1, and Euler products handle Re(s)>1; the order at s=1 comes from Landau's positive-cone argument. Frobenius analytic continuation is assembled from finite Hecke-character expansions and residue identities. The Chebotarev derivation uses a local Fourier-testing Tauberian criterion that proves theta asymptotics and a natural prime-weight mean. The prime-ideal correction is bounded by R(p)=8p^(-3/2), a summable series. This is bounded source evidence, not a complete import-DAG or kernel-term audit.

The earlier selected-file text scan found no explicit `sorry` or top-level `axiom` declarations in 9 Sernau and 8 OpenAI files. It is not a transitive scan or a Lean axiom report. No local pinned Lean build has been performed. Full OpenAI import closure, package reachability, theorem-term provenance, theorem-specific axiom reports, and independent kernel replay remain open.
## Current continuation point — 25 December 2026

- Active research branch: `research/rh-bridge-01`. Inspect the live branch head and latest CI at the start of the next session rather than relying on a frozen SHA.
- PR [#2 — Finite graph-Artin bridge for the SU(2) Sierpinski connection](https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis/pull/2) is open and unmerged. Its base is `main`; do not merge until the current required checks are green and the mathematical review is complete.
- The finite graph-Artin identity and exact Q8/C4 voltage-cover verifier are recorded in [TWISTED_IHARA_ARTIN_BRIDGE.md](../proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md) and [check_quaternion_voltage_cover.py](../computational/check_quaternion_voltage_cover.py).
- The dedicated graph-Artin CI job completed successfully on the preceding code head `15ba3bd9c84ed368d5366a4e9d778c88578ceeff`. The later documentation commits require their own CI confirmation. Recheck the live run for the current PR head rather than copying an earlier green status.
- The pole-distribution theorem now includes exact universal pole orders, a uniform $1/7$ exclusion radius, compact support, moments through order four, and Q8/C4 fourth-moment separation tending to $-8/729$. The remaining target under `RH-GRAPH-ARTIN-01` is uniqueness and identification of the weak limit; keep it separate from classical `RH-BRIDGE-01`.
- The finite graph-Artin identity is not a number-field L-function or a classical zeta identity. Graph cycles are not rational primes, and no RH proof is claimed.
- S8 remains open. The complete OpenAI target import closure, reachable package roots, theorem-term provenance, theorem-specific axiom checks, and pinned Lean replay remain open.
## RFT-SIRM portfolio bridge audit

Read [proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md](../proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md). The pinned portfolio sources were checked against theorem-level RH bridges. None is established. General-Field-Theory FT-4 is the nearest testable spectral-zeta / heat-kernel substrate, but its finite-level identities do not identify the Riemann zeta function and the required refinement / small-mass limit remains open. Do not call this an RH proof route.

The README and RH_STATEMENT.md now present the central RH formula using Unicode mathematical notation rather than visible TeX delimiters.

## Next engineering gate

S5/S6 require a dedicated runner with resources meeting the pinned Alpöge/Sernau source requirements. S7 requires a separate Lean v4.34.1 environment and dependency access. The current container is not suitable; see [docs/RESOURCE_AUDIT.md](RESOURCE_AUDIT.md). Do not launch a partial or misleading build merely to obtain a CI result.

Once an adequate runner is available, run one proof environment at a time, preserve full logs, and continue to S8 only with the exact source pins.

## Operating rules

- Keep external source trees read-only.
- No claim of local reproduction without pinned logs and successful theorem-specific checks.
- No claim of proof independence without the S8 dependency comparison.
- No transfer of unrelated RFT-SIRM results to zeta without a proved mathematical map.
- No placeholders, fake Lean files, or artificial CI targets.
- No DOI, Zenodo, or release metadata before a genuine result is ready.
- Keep the mathematical claims and proof status no stronger than the available evidence.


## S9 — Theorem A source reconstruction

The latest research deliverable is [proof_audit/THEOREM_A_RECONSTRUCTION.md](../proof_audit/THEOREM_A_RECONSTRUCTION.md). It reconstructs the exact `Data.short_forms` statement and its two parts (uniform all-conjugates size and p-adic index), fixes the admissible-data assumptions, and maps the Poincaré/seesaw, spanning, archimedean, and local-divisibility inputs. Seven classical obligation groups are itemized. S9 is complete under the plan's itemized-obligation acceptance gate, but Theorem A is not labelled HUMAN_RECONSTRUCTED.

**Next research gate:** S10 — reconstruct Theorem B (`Data.enough_forms`): recover its precise near-spanning/rank statement, finite-translate selection, and dimension estimates; distinguish the formal source proof from classical inputs it imports. Do not begin Theorem C until S10's acceptance gate is met.


## S10 — Theorem B source reconstruction

The second research deliverable is [proof_audit/THEOREM_B_RECONSTRUCTION.md](../proof_audit/THEOREM_B_RECONSTRUCTION.md). It records the near-spanning inequality, finite translate bound, exact `IsSpread` interface, the Poincaré/Petersson moment input, ramifying-operator correction, and the greedy potential argument. Six classical obligation groups are itemized. S10 is complete under the itemized-obligation gate; B is not labelled HUMAN_RECONSTRUCTED.

**Next research gate:** S11 — reconstruct Theorem C (`Data.integral_forms_long`): exact covolume lower bound, auxiliary basis completion, product-formula contribution, and the local-to-global height/index terms. Reuse the already reconstructed statements A and B without silently upgrading their classical proof status.


## S11 — Theorem C source reconstruction

The third research deliverable is [proof_audit/THEOREM_C_RECONSTRUCTION.md](../proof_audit/THEOREM_C_RECONSTRUCTION.md). It records the precise inequality $D_r(H-3L)\le V+2\delta$, the upper and lower height estimates for the same normalized lift-volume ratio, the `IsFitFamily` and `crude_rows` inputs, the full-chain volume factorization, the one-determinant argument, and the product-formula closure. Six classical obligation groups are itemized. S11 is complete under the itemized-obligation gate; C is not labelled HUMAN_RECONSTRUCTED.

**Next research gate:** S12 — close the prime-sum deduction. Reconstruct the exact `star_inequality`, error budget and cancellations from A/B/C; then follow `eventually_primeError_le_rpow`, `IsPolar.exists_window_sub_mul_le`, `entireL_ne_zero_of_primeError_le`, and the final `New.grh` implication, keeping constants and exceptional hypotheses explicit. Do not change the claim ledger or call this a complete classical proof until the analytic input and Landau step have been checked.


## S12 — Prime-sum deduction source reconstruction

The fourth classical-reconstruction deliverable is [proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](../proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md). It records the exact primeError normalization, the A/B/C-to-star_inequality algebra, the remainder identity, the one-sided estimate and second-scale choice, the polar residue formula, the Jutila quadratic-twist zero-density input, Landau's positive-residue step, the modulus change, and the zeta functional-equation conclusion. Eight groups of classical obligations remain open; A–C retain their own obligations. S12 is complete only at the itemized source-reconstruction level.

**Next research gate:** S14 — select one exact independent RFT-SIRM target. Reinspect the portfolio bridge audit, state a candidate invariant and its exact domain/normalization, and prove or identify a credible theorem-level bridge to one of the criteria. Reject spectral analogies without an explicit formula, determinant identity, or other proved map. Compare novelty and literature before calculations.

## Gate accounting

S0–S4 and S9–S12 have met their recorded session acceptance gates. S5–S7 remain blocked by the measured execution environment; S8 remains open. S13–S15 remain ahead. The completed-gate count is a project-plan measure only: it is not a percentage of the Riemann Hypothesis proved, and no RFT-SIRM RH theorem is claimed.


## S13 — Equivalent RH criteria audit

Six classical formulations now have exact source passports and a cross-criterion comparison:
- Li: derivative coefficients, multiplicities, and symmetric limit over zero ordinates; corrected DOI 10.1006/jnth.1997.2137.
- Weil/Bombieri: full complex test class, Mellin transform convention, strict positivity, and zero multiplicities.
- Nyman–Beurling: complex fractional-part span, coefficient constraint, Lebesgue $L^2(0,1)$, and indicator-closure formulation.
- Robin: strict inequality for $n\geq5041$; original journal attribution corrected to *Journal de Mathématiques Pures et Appliquées*.
- Lagarias: all-$n$ harmonic-number inequality with equality only at $n=1$.
- von Koch: exact prime-counting and Chebyshev-function error forms, with the logarithmic-integral normalization fixed.

The documents record the equivalences and sources; they do not independently reprove these theorems, do not supply an RH proof, and do not choose the independent RFT-SIRM target.

## Gate accounting

S0–S4 and S9–S13 have met their recorded session acceptance gates. S5–S7 remain blocked by the measured execution environment; S8 remains open; S14–S15 remain ahead. The count is a project-plan measure only, not a percentage of RH proved. No RFT-SIRM proof of RH is claimed.


## Latest mathematical continuation — 23 December 2026

The RFT-SIRM portfolio bridge audit now has a new derivation: [FIXED_MASS_SPECTRAL_LIMIT.md](../proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md). At the pinned GFT source, the all-order level recurrence applies to each operator trace separately. Compact spectral support then gives weak convergence of both empirical spectral measures. The limiting heat-trace difference is entire and starts at order t^4, and the normalized log-determinant difference has an exact heat-kernel representation for every mu>0, with a resolvent limit and an explicit centered-moment remainder bound.

Proof boundary: the all-order recurrence is a written argument in GFT, not yet a complete Lean theorem. The GFT CI run 50989296803 passed its exact finite-certificate and numerical-audit steps at the pinned commit. The relevant Python graph/operator source blobs were checked identical across the Lake and Python-workflow upstream revisions.

Next mathematical target: obtain quantitative large-t bounds for G_theta(t), equivalently low-energy control of the limiting signed spectral measure near zero; only then investigate mu down to zero. Keep S14 open until an exact theorem-level map to one fixed RH criterion is proved. Do not start a release or claim an RH bridge from this result.


## Latest mathematical continuation — 23 December 2026 (local spectral gap)

The unscaled fixed-angle small-mass problem is now closed at written-proof level. The elementary faces partition the graph edges: every edge lies in a face, and 3|F_m|=|E_m|. Each decorated face has a 6-by-6 local connection-Laplacian matrix whose exact minimum eigenvalue is

$$
\lambda_{\mathrm{face}}(\theta)=
2-2\cos\left(\frac{\arccos(\cos(\theta/2))}{3}\right).
$$

This is positive for theta outside 4πZ and independent of the Pauli axis. Summing face energies gives the same level-independent lower bound for both the non-commuting operator and its commuting control. At theta in 2πZ the two global operators coincide exactly. Consequently the normalized log-determinant difference has a finite mu-down-to-zero limit for every angle; the unshifted limiting zeta difference is entire (or zero). The proof and source boundaries are in [FIXED_MASS_SPECTRAL_LIMIT.md](../proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md), §7.

Next mathematical target: inspect a separately defined, level-rescaled operator and its normalization. Do not infer a Riemann-zeta connection from the unscaled entire transform. The all-order recurrence still lacks a complete Lean formalization; S14 remains open until a genuine map to an exact RH criterion is proved.


## Latest mathematical continuation — 23 December 2026 (continuum scaling)

The standard Sierpiński-gasket Laplacian scale is $(3/2)5^m$. The local gap proved in §7 implies that fixed nontrivial face holonomy makes the rescaled bottom diverge. A level-dependent face angle must approach trivial holonomy at least at the necessary scale $O(5^{-m/2})$ to avoid that obstruction. This is not sufficient for operator convergence, and no connection curvature/holonomy scaling is specified in the current source.

For the standard gasket, the spectral-zeta formula uses the polynomial $R_{SG}(z)=z(5-4z)$; the Riemann zeta corresponds in Teplyaev's theorem to the distinct interval polynomial $R_I(z)=2z(2-z)$. The standard gasket formula is not itself an RH bridge. See §8 of [FIXED_MASS_SPECTRAL_LIMIT.md](../proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md).

Next: formulate an admissible connection scaling on the resistance space and prove its discrete-to-continuum convergence before any further spectral-zeta calculation. Do not run CI or open a release until there is an actual source change; S14 remains open.


## Latest mathematical continuation — 23 December 2026 (magnetic flux orientation)

A source-level audit has been added at [MAGNETIC_DECIMATION_COMPATIBILITY.md](../proof_audit/MAGNETIC_DECIMATION_COMPATIBILITY.md). The commuting control is not the uniform-flux $(\alpha,\beta)$ magnetic gasket used by Chen–Guo: the edge phase is assigned after sorting vertex indices, so exactly $(3^{m-1}-1)/2$ upward-face fluxes are reversed. The non-commuting connection has a gauge-invariant based-loop commutator trace $2(1-2\sin^4(\theta/2))$, excluding an Abelian gauge reduction for $\theta\notin2\pi\mathbb Z$.

An exact SymPy finite check confirms that changing to a separately defined face-oriented Abelian reference changes the scalar fourth trace by $-16n_m\sin^2(\theta/2)$ for levels 1–5. The existing operator has not been modified.

Next mathematical task: derive a Schur-complement recursion for the actual index-oriented pattern, keeping the face sign and axis labels. The uniform-flux published decimation formula is not directly applicable. S14 remains open; no RH claim or release is made.


## Latest mathematical continuation — 23 December 2026 (boundary Schur recursion)

A matrix-valued recursion has been derived for the actual index-oriented SU(2) connection. It propagates the ordinary corner response $S_m(z)$ (6-by-6) together with the augmented response $\widehat S_m(z)$ (8-by-8), retaining the one flux-neighbour vertex needed to implement the exceptional copy-2 adjoint flip. The parent update is an exact three-copy Schur assembly with a $+zI_2$ correction at each glue vertex. The derivation and all embedding maps are in [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md).

The regression script imports the pinned Evgeny-Theorem sources and compares recursive 6-by-6 / 8-by-8 responses with direct full-matrix Schur complements. The local independent calculation covered both operator configurations, three angles, three negative values of z, and transitions through level 4; all errors were below $9\times10^{-16}$. The CI reruns this comparison.

Next: analyze the rational matrix recursion (fixed points, poles, characteristic determinant, and any possible scalar reduction) before attempting asymptotics. Keep the result at written-proof / numerical-check status until the algebraic derivation is independently formalized. It is not an RH bridge; S14 remains open.


## Latest mathematical continuation — 23 December 2026 (Dirichlet determinant recursion)

The boundary Schur state now carries two scalar Dirichlet log-determinants as well. Its exact updates are

$$
D_{m+1}=D_m^3\det G_m,\qquad
\widehat D_{m+1}=D_m^2\widehat D_m\det\widehat G_m,
$$

and the full graph determinant is reconstructed by $\det(H_m-zI)=D_m\det S_m(z)$. The edge flip leaves the child interior principal block unchanged because it only changes an edge from retained $c_1$ to interior $w_m$. See §8 of [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md).

The same source-pinned CI check compares the two response recursions, the two Dirichlet determinant recursions, and the full determinant against direct matrices. Next: run the constant-size state at high levels, compare normalized log-determinants against the moment expansion, and investigate the matrix recursion's fixed point. This is not an RH bridge; S14 remains open.


## Latest mathematical continuation — 23 December 2026 (fixed-size determinant series)

The boundary recursion now yields an exact series for the normalized log-determinant density at every positive mass:

$$
\mathcal L(\mu,\theta)=
\frac{\log D_1(-\mu)}9+
\sum_{j=1}^{\infty}\frac{\log\det G_j(-\mu)}{3^{j+2}}.
$$

The 6-by-6 glue blocks have spectrum in $[\mu,8+\mu]$, giving the explicit tail bound $C_\mu/3^{M+1}$ after M terms, with $C_\mu=\max(|\log\mu|,\log(8+\mu))$. The NC-minus-control difference has twice this bound. This representation is independent of the large-mass moment expansion and can be evaluated at small positive mass using only fixed-size matrices. Full proof: §9 of [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md).

Next: compare its finite-term values with the independent heat-kernel/moment representation at overlapping masses, then map how the fixed-size recursion behaves as $\mu\downarrow0$. The massless extension follows from the fixed-angle gap except at angles where the two operators coincide; separate individual determinants at zero modes are not claimed. No RH bridge is established.


## Latest mathematical continuation — 23 December 2026 (independent high-mass check)

The Schur determinant series is now compared directly with the separate GFT moment expansion at $\theta=\pi/2,\ \mu=100$. The regression uses exact normalized moment formulas $I_4,\ldots,I_8$, the rigorous tail $2(8/\mu)^9/[9(1-8/\mu)]$, the determinant-series remainder, and a stated roundoff allowance. It tests the two representations against one another rather than only testing each recursion against its own finite matrices. See §10 of [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md).

Next: use the fixed-size recursion at much smaller positive masses, study the $\mu\downarrow0$ regime with the established face gap, and derive a numerical/analytic fixed-point description. Do not claim a zeta/RH bridge from agreement of two determinant representations.


## Latest mathematical continuation — 23 December 2026 (direct massless determinant evaluation)

For fixed $\theta\notin4\pi\mathbb Z$, the local-face gap gives the lower spectral bound $\mu+\lambda_{\mathrm{face}}(\theta)$. Therefore the determinant-series tail estimate remains valid at $\mu=0$ after replacing $|\log\mu|$ by $|\log(\mu+\lambda_{\mathrm{face}}(\theta))|$. The source-pinned CI script now evaluates $\theta=\pi/2$ at $\mu=0.1,\ 0.001,\ 0$, alongside the high-mass moment comparison. At angles in $2\pi\mathbb Z$ the difference is identically zero; separate individual massless determinants at $4\pi\mathbb Z$ are not asserted.

Next: use the fixed-size series and its analytic tail to map the full $\mu\in[0,100]$ profile at fixed angles, then inspect whether the matrix recursion has a limiting fixed point. This still does not produce a zeta or RH identity.


## Latest mathematical continuation — 23 December 2026 (full-period massless angle scan)

The fixed-size determinant series is now evaluated at $\mu=0$ on the grid $\theta=k\pi/6$, $k=1,\ldots,23$, spanning one $4\pi$ SU(2) period except for the two gap-closing endpoints. The exact equality of both connections at $\theta=2\pi$ is checked numerically, and the scan reports the range of the density difference and its $\theta\leftrightarrow4\pi-\theta$ reflection diagnostic. The grid is not a universal positivity or symmetry proof.

Next: inspect those data, formulate only conjectures supported by the scan, and then seek an analytic inequality or exact symmetry from the operator recursion. Do not label a sampled pattern as a theorem.


## Latest mathematical continuation — 23 December 2026 (angle dependence and asymmetry)

The $\mu=0$ grid $\theta=k\pi/6,\ k=1,\ldots,23$, is recorded in §11 of [BOUNDARY_SCHUR_RECURSION.md](../proof_audit/BOUNDARY_SCHUR_RECURSION.md). All sampled values except the exact zero at $2\pi$ are positive; the grid does not prove universal positivity. The function is not symmetric under $\theta\mapsto4\pi-\theta$.

That asymmetry is now derived analytically for large mass from the pinned exact moments:
$$
\mathcal F(\mu,\theta)-\mathcal F(\mu,4\pi-\theta)
=\frac{16\sin^3(\theta/2)}{27\mu^7}
-\frac{(3584-384\cos(\theta/2))\sin^3(\theta/2)}{216\mu^8}
+R_9,
$$
with $|R_9|\leq\frac49(8/\mu)^9/(1-8/\mu)$ for $\mu>8$. This proves non-evenness and the eventual sign of the reflected difference at each fixed nonexceptional angle. See §12 of the boundary Schur note.

Next: investigate whether the positive massless values can be proved globally, perhaps by a determinant comparison or an operator inequality. Do not promote the finite grid to a theorem. No RH bridge or release claim is made.


## Latest mathematical continuation — 23 December 2026 (small-angle massless limit)

The massless fixed-size series is now sampled for $\theta=0.2,0.1,0.05,0.02,0.01$. Since $\lambda_{\rm face}(\theta)=\theta^2/36+O(\theta^4)$, the analytic tail constant grows only logarithmically as $\theta\downarrow0$, but the limit at the exactly trivial connection is singular because of zero modes. The purpose is to determine numerically whether the limiting density difference tends to zero or to a nonzero boundary value; no exchange of limits is assumed.

Next: inspect the small-angle trend, then use the finite-graph infinitesimal-connection expansion if the boundary value appears nonzero. Keep every limiting argument explicit.


## Latest mathematical continuation — 23 December 2026 (spectral-dimension scaling test)

The small-angle density difference decreases with an empirical local exponent moving from about 1.267 to 1.346 on the current $0.2,\ldots,0.01$ sample. This approaches the Sierpiński-gasket spectral dimension $d_s=\log9/\log5\approx1.36521$. A targeted scan now uses the self-similar sequence $\theta_j=0.2\,5^{-j/2}$ and reports $\mathcal F(0,\theta_j)/\theta_j^{d_s}$. This tests, but does not establish, a possible $\theta^{d_s}$ law. Log-periodic modulation and nonuniform limit issues remain open.

Next: interpret the self-similar scan, then attempt to derive the small-angle exponent from the fixed-point structure of the boundary Schur recursion or a spectral-measure scaling theorem.


## Additional small-angle phase test

The self-similar scan now uses two initial angles, $0.2$ and $0.1$, with the same geometric ratio $5^{-1/2}$ and seven points each. The scaled ratios $\mathcal F(0,\theta)/\theta^{d_s}$ can now be compared at two phases of the possible log-periodic modulation. This should clarify whether the apparent approach to $d_s$ carries a periodic amplitude. No exponent or amplitude is yet proved.


## Latest mathematical continuation — 23 December 2026 (50-digit small-angle scan)

The new [high-precision small-angle script](../proof_audit/high_precision_small_angle.py) evaluates nine points in each of the two self-similar phases using 50 decimal digits. It cross-checks the large-angle edge of each phase against the numpy implementation and reports the scaled ratio $\mathcal F(0,\theta)/\theta^{d_s}$, local exponents, and analytic tail bounds. This is intended to settle whether the drift toward $d_s$ is a floating-point artefact and whether the scaled amplitude depends on the phase.

Next: read the high-precision output before deciding whether to pursue a $\theta^{d_s}$ theorem, a log-periodic amplitude, or another low-angle scaling.


## Latest continuation — extended small-angle precision

The high-precision scan is extended to 80 digits, 45 terms, and 16 scales in each phase. The smallest angles are below $10^{-7}$. Next: inspect the two scaled-amplitude sequences, estimate their common limit and first correction with an explicit fit residual, and then derive or disprove that correction from the linearization of the boundary recursion.


## Latest continuation — two-term asymptotic test

The high-precision scan is now 90 digits, 55 terms, and 25 scales per phase. It tests the candidate expansion $\mathcal F(0,\theta)=C\theta^{d_s}+A\theta^2+o(\theta^2)$. The exact ratio $5^{-(2-d_s)/2}=3/5$ is checked in the script, and the output includes observed increment ratios, Richardson/Aitken estimates of $C$, and estimates of $A$. These are numerical diagnostics to guide a later renormalization proof.


## Latest continuation — eight-phase amplitude scan

Two small-angle phases give limiting-amplitude estimates separated by about $10^{-8}$, while their finite-scale values approach each other at the predicted $3/5$ rate. The new eight-phase scan samples one full logarithmic period and extrapolates each phase independently. Its purpose is to distinguish a tiny log-periodic amplitude from residual finite-angle corrections. Do not claim a constant coefficient until the phase spread is resolved.


## Latest continuation — finite-level infinitesimal determinant

A general SU(2)-compatible theorem has now been matched exactly to the pinned graph. Kassel--Lévy's DLSF expansion reduces the leading $\theta^4$ coefficient of each finite graph determinant to a cycle-space Gram determinant of the two columns of the infinitesimal connection. The spanning-tree factor is the same in both configurations and cancels in their determinant ratio. A new script computes this ratio through level 6 and checks its convergence against direct finite-$\theta$ determinants through level 3.

This isolates a concrete sequence $\log(\Gamma_m^{NC}/\Gamma_m^C)/N_m$. Its refinement behaviour is the next task; the fixed-graph theorem does not justify interchanging $m\to\infty$ and $\theta\downarrow0$.


## Latest continuation — 24 December 2026: all-level finite-graph theorem

The Green-pair recursion is now proved for every level in [CYCLE_GREEN_PAIR_RECURSION.md](../proof_audit/CYCLE_GREEN_PAIR_RECURSION.md). It establishes
$$
E_{m,01}=-\frac1{18},\qquad
E_{m,02}=3^{m-3},\qquad
E_{m,12}=\frac19,
\qquad
\lambda_m^{NC}-\lambda_m^C=\frac{2\cdot3^{m-1}+1}{36}.
$$
The proof uses the unique colour-1 edge reversal in copy 2, two invariant local Green drops, and the one-dimensional macro-cycle created by three-copy gluing. Exact rational regressions cover levels 1--4; independent floating-point regressions cover levels 5--6 and the local edge-transfer constants.

The DLSF normalization is calibrated against both its fixed-graph expansion and a direct one-flux triangle determinant. In the raw-column Gram convention used by the source-pinned script, the leading coefficient is $T_m^2\Gamma_m(A)$. The finite-angle determinant checks converge to the fixed-level Gram prediction as the angle is halved.

**Next mathematical gate:** determine the refinement behaviour of the commuting control scalar $\lambda_m^C$ and prove a remainder estimate uniform in $m$ for the finite-angle determinant. The fixed-level DLSF theorem and the all-level infinitesimal coefficient difference do not justify exchanging $m\to\infty$ and $\theta\downarrow0$. S14 remains open: no map to a zeta function, an $L$-function, or an RH-equivalent criterion has been established.
