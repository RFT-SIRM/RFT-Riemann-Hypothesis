# Current status

**Snapshot date: 25 December 2026**

This is a dated status record. When a primary source changes, update this file and the corresponding claim-ledger entry with the new date and source revision.

## 1. Alpöge formal proof

Levent Alpöge announced a Lean formal proof of RH on 20 November 2026. The joint Lean FRO / Mathlib Initiative statement dated 21 November 2026 reports checks of the theorem statement, compilation, correspondence with Mathlib's RH statement, and exported proof validity using Lean's kernel and multiple independent proof checkers.

Primary source: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/

## 2. Shorter Lean artifact

Luke Sernau and collaborators published a shorter rewrite on 25 November 2026:

- Repository: https://github.com/lsernau/grh-lean
- Pinned commit: 72fead102f663d5c7a407964a13dc0cf9d977207
- Project: grh-compact/
- Lean: leanprover/lean4:v4.35.0
- Mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679

The upstream repository describes it as a research artifact that is not maintained and does not accept contributions. Its compact edition is about 76,000 lines. It reports that the five theorem declarations use propext, Classical.choice, and Quot.sound. Its build and checker resource figures are recorded in references/PINNED_SOURCES.md.

The exact five theorem statements are mapped in proof_audit/FIVE_THEOREMS.md. They are not five separate RH conjectures.

## 3. Community maintenance lineage

The community repository https://github.com/leanprover-community/riemann-hypothesis describes itself as a cleanup and maintenance effort for the 2026 Alpöge proof. The pinned commit recorded in references/PINNED_SOURCES.md states that its main branch is based on the readable Sernau edition at the exact source SHA above. It uses Lean v4.38.0-rc2.

This is a maintenance lineage of the same proof, not a third independent proof. The repository is treated as a read-only reference.

## 4. OpenAI extended formalization

The OpenAI Math repository snapshot committed on 12 December 2026 includes a Lean development and manuscript titled The extended Riemann hypothesis for Dedekind zeta functions.

- Repository: https://github.com/openai/math
- Snapshot: 0a7d702ba75db81ba09de7600adeefcd637588c1
- Lean project: lean/
- Lean: leanprover/lean4:v4.34.1
- Mathlib: d13f23b723b8a846827a245b89c10fc7d3f11612
- Scope document: lean/docs/384.md
- Independent checker record: https://mrubinst.github.io/openai-erh-lean-check/

The pinned scope document includes RH, GRH for primitive Dirichlet characters, extended statements for Dedekind zeta functions of number fields, and related Hecke and Artin L-function statements. Exact theorem types and assumptions must be inspected directly. This project does not assume that this development is independent of the Alpöge/Sernau line.

**Local status:** not built or replayed by this repository.

## 5. Human-readable reconstruction

Michael Rubinstein's public study materials give a 15-step outline of the shortened proof. It reduces RH to a one-sided bound for a sum over primes inert in a suitable imaginary quadratic field, then explains the deduction from three central theorems A, B, and C. The outline states and sketches A, B, and C but does not supply complete classical proofs of them.

The longer zeta-only exposition remains a working draft and does not prove its main inequality there.

Source: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/

The source-level proof spine is mapped in proof_audit/PROOF_SPINE.md; the classical gaps are tracked in proof_audit/RECONSTRUCTION_STATUS.md.

## 6. Clay Mathematics Institute

The Clay RH page continues to list the problem as **Active**:
https://www.claymath.org/millennium/riemann-hypothesis/

Its update dated 23 December 2026 calls the formal-proof announcement historically significant and says that establishing rigorous human understanding remains a substantial task:
https://www.claymath.org/news/millennium-prize-problems-update-2/

This project separates machine-checked formal validity, full human-readable reconstruction, and the Clay prize process. It does not adjudicate any of these on behalf of the Institute.

## 7. RFT-SIRM status

- No RFT-SIRM proof of RH is claimed, and no theorem linking the Sierpiński/SU(2) operators to the nontrivial zeros of the classical Riemann zeta function is established.
- A finite graph-Artin identity is now established for the pinned connection at θ = π: the non-commuting operator corresponds to a connected Q₈ voltage cover, while the commuting control corresponds to the two characters of a connected C₄ cover. At u = 1, the Bass–Stark–Terras formula identifies the graph-Artin determinant with the determinant of the finite-level connection Laplacian.
- This graph L-function is indexed by primitive graph cycles and is rational in its graph variable. No graph cycle has been identified with a rational prime, and no map to the classical zeta function, a number-field L-function, an explicit formula, or a prime-counting object is established.
- The normalized non-universal Q₈/C₄ graph-Artin pole measures have a proved unique weak limit: the quadratic-root push-forward of the limiting local spectral measure of the twisted adjacency operators.
- **Certified support enclosure.** The limiting adjacency measure satisfies σ<sub>ρ</sub> ⊆ [−2 − √3, 2 + √3]. The supports of the limiting pole measures are contained in the circle |u| = 1/√3 and the two real intervals [−a₊, −a₋] and [a₋, a₊], where a<sub>±</sub> = (2 + √3 ± √(4√3 − 5)) / 6. This is a containing region; the exact support components are not established.
- **Moments and Stieltjes transform.** The first and third complex moments vanish, the second moment tends to −1/9, and the mean logarithmic modulus tends to −½ log 3. The Q₈/C₄ fourth-moment difference tends to −8/729. The adjacency Stieltjes transform is derived for real w > 2 + √3 and all non-real w, with explicit uniform tails; the pole-measure transform follows by the exact identity m<sub>μ</sub>(z) = 1/(2z) + ((3 − z<sup>−2</sup>) / 2) m<sub>σ</sub>(3z + 1/z). Exact support components, an explicit density, and any arithmetic interpretation remain open.
- The local `GraphArtin` Lean package now has 32 theorem-specific declarations in its kernel axiom audit. In addition to the scalar algebra, child-map geometry, and exact edge coverage, commit `96558e4403f235a62d16d912b5a3cf8225b6bf4f` proves that every ordered leaf face has three pairwise distinct vertices and that its own side Finset has cardinality exactly three (`RFT-GRAPH-ARTIN-LEAN-005`). The audit reports the standard axiom set for 26 declarations, only `propext` for the three child-map injectivity declarations, `[propext, Quot.sound]` for `sgFacesOrdered_nondegenerate`, and no axiomatic dependencies for `sgFaceAxis_lt_three` and `sgFaceVerticesDistinct_map`; no `sorryAx` appears. Cross-face side-set disjointness, unique edge ownership, global V/E/F counts, source-index correspondence, oriented transports, and the copy-2 reversal remain open. This is not a formalization of RH or an RH-equivalent criterion.
- No local Lean formalization of RH or an equivalent criterion is claimed.
- Neither external Lean proof line has been independently rebuilt by this repository.

R0 (research foundation), S1 (Alpöge/Sernau source map), S2 (community lineage classification), and S3 (static audit of the pinned OpenAI Math formalization) are complete. The S3 result is documented in [proof_audit/OPENAI_ERH.md](proof_audit/OPENAI_ERH.md): the Dedekind-zeta critical-line theorem is reduced to prime excess and then to a contradiction between an arithmetic upper bound and a geometric unbounded-gain construction. The Hecke and Artin extensions, including omitted finite Euler factors, are mapped there as well.

No local Lean build or checker replay has been performed for the OpenAI snapshot.

## 8. Build environment readiness

On 23 December 2026, the available execution container was measured as Debian 13 x86_64, 3 logical CPUs, 5.8 GiB RAM, no swap, and a 32 GiB root filesystem with about 30 GiB available. Lean and Lake were not installed. The Linux vm.max_map_count setting was 65530. A direct Git clone failed because the container could not resolve github.com; GitHub API inspection remained available through the connected repository integration.

This measurement describes only the temporary execution container, not the user's computer or GitHub Actions runner.

**Alpöge/Sernau:** NO-GO for the full compact build on this container. The pinned source reports approximately 24 GiB RAM and 12 cores for the build, and approximately 64 GiB for Comparator. The available environment is below those reported figures.

**OpenAI Math:** NO-GO for a Lean build on this container because Lean/Lake and dependency access are unavailable and the machine is resource-limited. Its own exact resource requirement has not been established; the Alpöge/Sernau estimate must not be reused for it.

No build was launched. S4 is complete as a readiness decision, not as a reproduction. Full measurements and limitations are in [docs/RESOURCE_AUDIT.md](docs/RESOURCE_AUDIT.md). The next plan remains sequential and acceptance-gated in [docs/SESSION_PLAN.md](docs/SESSION_PLAN.md).

## 9. Dependency and source-overlap comparison

S8 remains **in progress**. The pinned Alpöge/Sernau and OpenAI formalizations have different top-level proof architectures. Their exact theorem targets overlap at RH over Q, but the scopes are not identical: OpenAI's root theorem covers Dedekind zeta functions of number fields and also exports Hecke and Artin consequences with finite-Euler-factor qualifications.

The source audit distinguishes theorem paths from project build scopes. Sernau's compact root imports New.Main, which imports Statements, which imports the Mathlib umbrella. The compact Lake project also sets Lib, New, and Main as default targets. The OpenAI RH root imports seven modules: six in the RH comparison route and an additional LFunction.CriticalStrip module for Hecke/Artin results. Its 59-entry manifest and multiple Lake libraries are project-wide, not a theorem dependency list. A bounded source pass followed the seven root imports through their principal prime-excess/Frobenius, digit-prime, activation/pressure/price, and comparison/unbounded-gain branches. This is not yet the complete transitive closure, and an imported module is not automatically a dependency of the final proof term.

At the two pinned Mathlib snapshots, Mathlib.lean contains 8,626 and 8,531 public imports, with 8,502 common module names. These percentages describe the overlap of the aggregate module inventories, **not** the number of declarations used by either RH proof. Five selected Mathlib modules on the inspected OpenAI RH path were compared at both pins. CStarAlgebra.Classes has an identical Git blob; DedekindZeta declaration code is identical after stripping comments, whitespace, and import lines (the complete blobs differ); both inspected non-vanishing theorem bodies are identical, although the OpenAI snapshot adds three imports and changes three auxiliary convert calls to convert!; NormalForm and Valuation show version drift. The exact findings and limits are documented in [proof_audit/DEPENDENCY_COMPARISON.md](proof_audit/DEPENDENCY_COMPARISON.md).

A limited textual scan of nine Sernau and eight OpenAI root/proof-spine modules found no explicit sorry token or top-level axiom declaration. This is not a transitive scan, a Lean #print axioms report, or a kernel replay. Neither source has been locally rebuilt here.

A further source inspection found six private-scope import edges across five OpenAI RH-path modules. The comments identify private proof helpers used in the prime analytic, Frobenius/Chebotarev, and Hecke layers. Lean's import all grants access to private declarations in the named module and its private-import closure; it is not a namespace-wide source wildcard. The OpenAI Rational source explicitly uses Mathlib's zeta non-vanishing lemma to obtain the open strip; the inspected Sernau New.Main source instead uses its prime-error/Landau route and does not name that lemma directly. These are source-level facts only; the exact declarations present in final proof terms remain unverified.

The finite-comparison interface was also checked at the level of source quantifiers. `PrimeTarget`, `HasDigitPrimes`, `ArithmeticBound`, and `GainLowerBound) feed the same field (K), digit prime (Q), parameters (sa), Frobenius element (g), price pair (H,J), size parameter (C), normalized gain, and `Scale.large Q.q sa` filter into `critical_line_of_comparison). The upper implementation gives (B=5); the proof chooses (R>B) and intersects the frequent excess set with the two eventual bounds. No source-level mismatch in these quantifiers was found.

The two prime inputs are constructed, not assumed: `primeTarget` derives frequent prime excess from an off-line zero using the normal closure, Frobenius analytic functions, explicit formula, smoothing, and a Tauberian/Chebotarev bound; `hasDigitPrimes` uses principal degree-one primes, balanced generators, and Hecke-character density. The inspected Hecke/Tate support modules provide continuation, Euler products, nonvanishing for `Re(s)>1`, and Landau's order-at-one result; they do not state a zero-free theorem across the critical strip. No direct RH-target or `CriticalLine` reference was found in the selected support modules. These remain source-level findings only, not a Lean replay or a complete import-DAG proof.

The analytic input chain has been checked at source level in more detail. The Dedekind-zeta continuation comes from the trivial Hecke L-function with its simple pole removed; zero reflection uses the Tate functional equation. The Hecke support proves nonvanishing on Re(s) ≥ 1 except for the trivial pole at s=1: a 3–4–1 residue inequality handles the boundary line, while the Euler product handles Re(s)>1. The Landau positive-cone argument fixes the order at s=1. Frobenius prime weights inherit meromorphic continuation from finite Hecke-character expansions and residue identities. The Chebotarev step uses a local Fourier-testing Tauberian proof, deriving the prime-weight mean from a boundary function rather than assuming an imported black-box theorem. The prime-ideal correction is bounded by 8p^(-3/2), which is summable. None of these checked support modules directly references the RH target; this remains a bounded source inspection, not a full graph or proof-term audit.

The audit does not establish the complete OAI transitive import closure, all target-reachable external package roots, complete theorem-term provenance, theorem-specific axiom sets, or mathematical independence of the two proof lines. S8 remains open; no stronger conclusion is justified.



## 10. RFT-SIRM portfolio bridge audit

The pinned portfolio sources were inspected for theorem-level connections to the Riemann zeta function and standard RH criteria. No such bridge is established in the inspected revisions. Evgeny-Theorem supplies exact finite-graph SU(2) trace moments; Phi-Genesis proves convergence of a selected graph-Laplacian eigenvalue; General-Field-Theory studies finite-graph effective actions and explicitly leaves the small-mass spectral-zeta / heat-kernel problem open; RFT-Cosmology-Genesis proves a separate scalar invariant; ARITHION supplies exact arithmetic and certificate infrastructure. None identifies a zeta zero, a prime explicit formula, or an equivalent RH quadratic form.

The closest testable substrate is General-Field-Theory FT-4. The finite-level spectral-zeta and heat-trace identities, plus the compact-spectrum obstruction at fixed positive mass, are set out in [proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md](proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md). This is a candidate for further mathematical work, **not** an RH bridge or a selected proof route.


## 11. Theorem A reconstruction

The pinned Alpöge/Sernau short-forms declaration `Data.short_forms` has been reconstructed at source level. The exact assumptions on `Parameters` and `Data`, ramified/integral column spaces, Poincaré map, seesaw normalization, good-type projection, norm bound, and p-adic index bound are recorded in [proof_audit/THEOREM_A_RECONSTRUCTION.md](proof_audit/THEOREM_A_RECONSTRUCTION.md). Seven groups of classical obligations are itemized: admissible-data construction, spanning by short integral forms, Poincaré filling, seesaw identity, archimedean norm estimates, local p-adic index/divisibility, and global loss/height accounting.

S9 is complete at the session plan's permitted itemized-obligation level. This is a source-level reconstruction of the external formal argument, not a self-contained classical proof and not a local Lean result. The claims ledger is unchanged; no RH claim has been promoted.


## 12. Theorem B reconstruction

The pinned `Data.enough_forms` declaration has been reconstructed at source level in [proof_audit/THEOREM_B_RECONSTRUCTION.md](proof_audit/THEOREM_B_RECONSTRUCTION.md). It proves that a finite set of translates of the projected Poincaré map spans at least $1-4b^{-2}$ of the row dimension with translate cost at most $5\,\mathrm{rowDim}\log(1+b^2)$. Its proof is traced through the `IsSpread` estimate, the Poincaré/Petersson second-moment bound, the ramifying-operator correction, and the greedy `exists_few_translates` lemma. Six classical obligation groups are itemized.

S10 is complete at the plan's itemized-obligation level. No self-contained classical proof or local Lean replay is claimed, and no RH claim has been promoted.


## 13. Theorem C reconstruction

The pinned `Data.integral_forms_long` declaration is reconstructed at source level in [proof_audit/THEOREM_C_RECONSTRUCTION.md](proof_audit/THEOREM_C_RECONSTRUCTION.md). It proves $D_r(H-3L)\le V+2\delta$ for an almost-spanning independent row family with local index at most $\delta$ and all-conjugates squared covolume at most $e^V$. The proof is traced through the Selmer-fit twist family, crude-row spanning and period bounds, factorization of the full lift volume into $m$ single-lift volumes, compressed-Gram determinant bounds, and the height/product-formula closure. Six groups of classical inputs remain to be reconstructed and checked.

S11 is complete at the plan's itemized-obligation level. This is not a self-contained classical proof and does not promote Theorem C to `HUMAN_RECONSTRUCTED`. The external Lean source was not rebuilt locally, and no theorem-specific axiom or independent kernel report is claimed.


## 14. Prime-sum deduction and final RH implication

The source-level chain from Theorems A–C to the Riemann zeta statement is reconstructed in [proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md). The record fixes the exact primeError weight and normalization, the remainder identity, the algebra and constants in star_inequality, the polar/Laplace window argument, the one-sided estimate $R_{N_0}(x)\le x^{8\varepsilon-1/2}$, the quadratic-twist zero-free selection, the Landau criterion, the modulus $18480q$, and the functional-equation conclusion. Eight classical obligation groups remain open; Theorems A–C retain their own outstanding classical inputs.

S12 is complete at the session plan's itemized source-reconstruction level only. This does not constitute a self-contained classical proof or a local RFT-SIRM proof of RH. The external Lean source was not rebuilt locally, and no theorem-specific axiom or independent kernel report is claimed.


## 15. Equivalent RH criteria audit

The six classical criterion passports and their cross-comparison are recorded in [criteria/](criteria/README.md) and [criteria/COMPARISON.md](criteria/COMPARISON.md). The statements and conventions were fixed against the cited sources:

- Li coefficients use the derivative criterion for all $n\geq1$, with nontrivial zeros counted with multiplicity and the symmetric ordinate limit retained. The DOI was corrected to 10.1006/jnth.1997.2137.
- The Weil passport fixes Bombieri's strengthened formulation: $g$ is complex-valued, nonzero, and in $C_0^\infty((0,\infty))$; $\widetilde g(s)=\int_0^\infty g(x)x^{s-1}\,dx$; the zero-side functional is strictly positive.
- Nyman–Beurling uses the complex fractional-part span, the constraint $\sum c_k\theta_k=0$, and density in Lebesgue $L^2(0,1)$, equivalently approximation of the indicator.
- Robin's original journal attribution was corrected to *Journal de Mathématiques Pures et Appliquées* 63 (1984), fascicle 2, 187–213; the strict cutoff $n\geq5041$ is preserved.
- Lagarias's all-$n$ harmonic-number inequality retains equality only at $n=1$.
- von Koch's prime-counting estimate and the equivalent Chebyshev $\psi$-estimate are stated with fixed definitions and the logarithmic-integral convention.

S13 is complete at the exact-statement and source-passport level. This does not independently reprove the classical equivalences, select an RFT-SIRM route, or establish an RFT-SIRM result about RH. S14 remains open: a candidate needs a precise invariant and a theorem-level bridge to one exact criterion before calculations or formalization.


## 16. Fixed-mass spectral limit of the GFT family

At the pinned General-Field-Theory revision cb553d701feac8cbeab3ddbe49dc77fb6f0be82b, the all-order level-recurrence argument yields weak convergence of both normalized empirical spectral measures for the non-commuting SU(2) operator and its commuting control. The measures are probability measures supported on [0,8]; their signed difference has total variation at most two. This is a written-proof consequence of GFT LEVEL_RECURRENCE.md, not yet a complete Lean theorem.

The resulting limiting heat-trace difference G_theta(t) is entire, vanishes to order at least four at t=0, and satisfies the exact positive-mass representation

```math
F(\mu,\theta)=-\int_0^\infty e^{-\mu t}G_\theta(t)\,\frac{dt}{t},
\qquad \mu>0.
```

The normalized log-determinant difference and the normalized resolvent-trace difference therefore have limits for every strictly positive mass. A centered-moment expansion with an explicit tail bound is also derived. Full derivation, assumptions, dependency hashes, and limitations are in [proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md](proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md).

The fixed-angle small-mass limit is now also established at written-proof level. Every elementary face has exactly one flux edge; the face-edge incidence count equals the graph edge count, so the faces partition the edges. The 6-by-6 face operator has least eigenvalue $2-2\cos(\arccos(\cos(\theta/2))/3)$, positive for $\theta\notin4\pi\mathbb Z$. Summing the local quadratic-form bounds gives a level-independent global spectral gap for both connections. At $\theta\in2\pi\mathbb Z$ the two connections coincide exactly. Hence the normalized log-determinant difference has a finite $\mu\downarrow0$ limit at every angle. For nontrivial angles the unshifted limiting spectral-zeta difference is entire, not a direct source of the Riemann-zeta pole. Full derivation: [proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md](proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md), §7.

The all-order recurrence remains a written proof rather than a complete Lean theorem. This fixed-angle spectral-zeta route does not produce a classical zeta/RH bridge. Separately, the finite graph-Artin identity at θ = π is now established: the non-commuting connection gives a Q₈ voltage cover, the commuting control gives a C₄ cover, and the Bass determinant specializes to the finite-level connection Laplacian; see [TWISTED_IHARA_ARTIN_BRIDGE.md](proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md). Its non-universal pole measures now have a proved unique weak limit; the limiting local adjacency density and any arithmetic interpretation remain open. For S14, the next step remains a separately specified, level-rescaled operator and a proved arithmetic transform. The graph-Artin weak-limit theorem and the arithmetic bridge are distinct gates; no RFT-SIRM RH proof is claimed.


## 18. Continuum-scaling audit of the GFT connection family

The standard positive Sierpiński-gasket graph Laplacian scale is $(3/2)5^m$. Applied to the fixed-angle SU(2) family, the proved local-face gap gives

```math
\lambda_{\min}\!\left(\frac32 5^mH_m(\theta)\right)
\geq\frac32 5^m\lambda_{\mathrm{face}}(\theta)\to\infty
```

for every fixed $\theta\notin4\pi\mathbb Z$. Thus the present fixed-angle family is not a finite continuum connection-Laplacian limit under the standard scaling.

Write $d_{4\pi\mathbb Z}(\theta)=\min_{k\in\mathbb Z}|\theta-4\pi k|$. For a level-dependent angle $\theta_m$, the local obstruction is asymptotic to $5^m d_{4\pi\mathbb Z}(\theta_m)^2/24$. Keeping this bounded requires $d_{4\pi\mathbb Z}(\theta_m)=O(5^{-m/2})$; this is necessary, not sufficient. The repository source does not define the connection curvature or any canonical angle scaling on the resistance space. Numerical scaling scenarios and the distinction between the SG dynamical zeta polynomial $z(5-4z)$ and the interval polynomial $2z(2-z)$ are recorded in [proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md](proof_audit/FIXED_MASS_SPECTRAL_LIMIT.md), §8.

The standard SG spectral zeta therefore cannot be relabelled as the Riemann zeta. The fixed-angle FT-4 candidate does not supply a classical zeta/RH bridge; the finite Q₈/C₄ graph-Artin identity is a separate finite-graph result and does not resolve the continuum-scaling obstruction. S14 remains open. The next task is to define and prove a continuum gauge-field scaling, not to start a release.


## 19. Magnetic spectral-decimation compatibility audit

The current GFT operator uses the geometric ordering of each face but assigns its flux matrix to the edge after sorting vertex indices. These conventions differ on exactly $(3^{m-1}-1)/2$ upward faces at level $m$, with every reversed face carrying the y-axis label. Thus the commuting control has a nonuniform upward magnetic flux profile for generic angles. It is not the uniform $(\alpha,\beta)$ model in Chen–Guo's Sierpiński magnetic spectral-decimation theorem; that theorem also uses a degree-normalized Laplacian, while GFT uses the combinatorial Laplacian.

The non-commuting operator is genuinely non-Abelian: two based level-1 cycle holonomies have commutator trace $2(1-2\sin^4(\theta/2))$, different from 2 for $\theta\notin2\pi\mathbb Z$. The source convention is left unchanged. A separate exact finite symbolic check compares it with a separately defined face-oriented Abelian reference and finds the fourth-trace defect $-16n_m\sin^2(\theta/2)$ for levels 1–5. Full derivation and reproduction script: [proof_audit/MAGNETIC_DECIMATION_COMPATIBILITY.md](proof_audit/MAGNETIC_DECIMATION_COMPATIBILITY.md).

This is a model-compatibility result, not an RH bridge. The next candidate calculation is the Schur-complement recursion for the actual index-oriented flux pattern; no published uniform-flux formula is transferred without proof.


## 20. Boundary Schur recursion for the actual SU(2) connection

A closed finite-dimensional matrix-valued recursion has been derived for the actual index-oriented connection at the pinned Evgeny-Theorem source. The state consists of the 6-by-6 response on the three outer corners and the 8-by-8 response that additionally retains the unique flux neighbour of the right corner. The exceptional copy-2 orientation reversal is implemented as a rank-at-most-four edge-block perturbation before eliminating that auxiliary vertex. The three child responses are then embedded into the six- or seven-node parent skeleton; adding $zI_2$ at each glue vertex corrects the twice-counted spectral shift, and a final Schur complement gives the parent response.

For every real $z<0$, positivity of the connection Laplacian makes all Schur eliminations valid. The block-assembly derivation is in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md). The source-based regression script checks both the non-commuting and commuting configurations at three angles and three negative spectral parameters through level 4. This is a written matrix-recursion result with floating-point verification, not a Lean theorem or a scalar decimation formula. It establishes no connection to the Riemann zeta function; S14 remains open.


## 21. Dirichlet determinant recursion for the boundary Schur state

The same boundary skeleton yields exact scalar recurrences for the interior Dirichlet determinants. If $D_m(z)$ is the determinant of $H_m-zI$ with its three outer corners removed, and $\widehat D_m(z)$ is the determinant with the three corners and $w_m$ removed, then for real $z<0$:

```math
D_{m+1}=D_m^3\det G_m,\qquad
\widehat D_{m+1}=D_m^2\widehat D_m\det\widehat G_m.
```

Here $G_m,\widehat G_m$ are the $6\times6$ principal blocks on the glue spin spaces of the ordinary and augmented parent skeletons before glue elimination. The edge flip does not alter the child's interior Dirichlet block because it joins the retained corner $c_1$ to the auxiliary vertex $w_m$. The full determinant is recovered as

```math
\log\det(H_m-zI)=\log D_m(z)+\log\det S_m(z).
```

The formulas and source-pinned checks are in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md), §8. Together these updates permit fixed-size computation of the finite-graph log-determinant. They are written-proof level and not yet Lean-checked; no RH bridge is claimed.


## 22. Explicit series and error bound for the normalized log-determinant density

For every $\mu>0$, the boundary Schur and Dirichlet determinant recurrences give

```math
\mathcal L(\mu,\theta)
=\lim_{m\to\infty}\frac{\log\det(H_m(\theta)+\mu I)}{N_m}
=\frac{\log D_1(-\mu)}9+
\sum_{j=1}^{\infty}\frac{\log\det G_j(-\mu)}{3^{j+2}}.
```

The glue block $G_j$ is only 6-by-6. Positivity and the spectral bound $0\leq H_m\leq8I$ imply that its eigenvalues lie in $[\mu,8+\mu]$. Therefore the series tail after $M$ terms is at most

```math
\frac{C_\mu}{3^{M+1}},\qquad
C_\mu=\max\{|\log\mu|,\log(8+\mu)\}.
```

Subtracting the two connection configurations gives the effective-action density difference with tail at most $2C_\mu/3^{M+1}$. This formula holds for all positive masses, not merely $\mu>8$. It is derived in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md), §9. The current numerical script evaluates 30 terms and reports the analytic truncation bound separately from floating-point roundoff. It now also evaluates the series at $\theta=\pi/2$ for $\mu=10^{-1},10^{-3},0$, using the local-face spectral gap to keep the same tail estimate valid at zero mass.


## 23. Independent determinant/moment cross-check

The source-pinned Schur script now checks a fourth parameter case at $\theta=\pi/2,\ \mu=100$. It compares the 30-term fixed-size determinant series for the non-commuting-minus-control density with the independently derived GFT moment partial sum $\sum_{k=4}^8(-1)^{k+1}I_k/(k\mu^k)$. The test uses the exact pinned $I_4,\ldots,I_8$ coefficients and the analytic all-order remainder $2(8/\mu)^9/[9(1-8/\mu)]$, together with the separate determinant-series tail and a $10^{-12}$ floating-point allowance. Full formulas and the check are in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md), §10. This is a cross-representation regression test, not an interval-arithmetic certificate or an RH bridge.


## 24. One-period massless angle sweep

The CI script now evaluates the normalized effective-action density difference at $\mu=0$ for $\theta=k\pi/6,\ k=1,\ldots,23$, covering one $4\pi$-period without the gap-closing endpoints. It checks the exact zero at $\theta=2\pi$, reports the sampled sign/range away from that angle, and compares the pairs $\theta$ and $4\pi-\theta$. This is an exploratory finite grid, not a proof of positivity or reflection symmetry. The fixed-size determinant-series tail is printed at each point.


## 25. Massless angle scan and exact high-mass asymmetry

The 23-point massless scan for $\theta=k\pi/6$, $k=1,\ldots,23$, is recorded in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md), §11. All 22 non-$2\pi$ samples are positive; the value at $2\pi$ is exactly zero. The sampled function is not symmetric under $\theta\mapsto4\pi-\theta$: its largest reflected discrepancy is $5.1563\times10^{-4}$, compared with combined analytic tails below $3.2\times10^{-14}$. Positivity away from $2\pi$ remains unproved.

A stronger analytic statement is available at high mass. From the exact pinned seventh and eighth normalized moments,

```math
\mathcal F(\mu,\theta)-\mathcal F(\mu,4\pi-\theta)
=\frac{16\sin^3(\theta/2)}{27\mu^7}
-\frac{(3584-384\cos(\theta/2))\sin^3(\theta/2)}{216\mu^8}
+R_9,
```

with $|R_9|\leq\frac49(8/\mu)^9/(1-8/\mu)$ for $\mu>8$. Thus the reflected asymmetry is rigorously nonzero for all sufficiently large masses whenever $\sin(\theta/2)\ne0$. It comes from the exact odd-in-$s$ term in $I_7$. This is not an RH criterion or a positivity theorem.


## 26. Small-angle massless diagnostic

The fixed-size determinant series is additionally evaluated at $\mu=0$ for $\theta=0.2,0.1,0.05,0.02,0.01$, approaching the gap-closing trivial connection at zero from the right. The exact local gap behaves as $\theta^2/36+O(\theta^4)$; the analytic tail constant therefore grows logarithmically as the angle shrinks. These data are exploratory and do not justify interchanging the infinite-level and zero-angle limits. The script reports its analytic series tail at each sample.


## 27. Self-similar small-angle scaling diagnostic

The massless determinant series is evaluated on $\theta_j=0.2\,5^{-j/2}$, $j=0,\ldots,5$, and the scaled ratio $\mathcal F(0,\theta_j)/\theta_j^{d_s}$ is reported for $d_s=\log9/\log5$. This tests a candidate spectral-dimension exponent motivated by the gasket's eigenvalue and volume renormalization factors. The scaling is a conjectural diagnostic; neither convergence to a constant nor absence of log-periodic oscillation is assumed.


## 28. Second phase in the spectral-dimension scaling scan

The self-similar scan now runs two starting phases, $\theta_0=0.2$ and $\theta_0=0.1$, each with seven points $\theta_j=\theta_0 5^{-j/2}$. Comparing $\mathcal F(0,\theta_j)/\theta_j^{d_s}$ across the two sequences is intended to detect possible log-periodic phase dependence, not to assume a constant amplitude.


## 29. High-precision small-angle computation

A separate mpmath implementation at 50 decimal digits now evaluates nine points for each of the two self-similar phases $\theta_j=\theta_0 5^{-j/2}$, $\theta_0=0.2,0.1$. It cross-checks the first point of each phase against the double-precision script, then reports $\mathcal F(0,\theta)/\theta^{d_s}$, local exponents, and the analytic series-tail bounds. This reduces numerical-conditioning concerns but remains numerical evidence; the candidate $\theta^{d_s}$ asymptotic is unproved.


## 30. Extended 80-digit small-angle scan

The mpmath calculation now uses $80$ decimal digits, $45$ determinant-series terms, and $16$ self-similar scales for each of $\theta_0=0.2,0.1$. The smaller angles test convergence of the normalized amplitude and the subleading correction beyond the earlier 50-digit range. Numerical fitting does not itself prove an asymptotic coefficient.


## 31. Two-term small-angle asymptotic diagnostic

The high-precision scan now uses 90 decimal digits, 55 series terms, and 25 scales per phase. In addition to the local exponent, it tests the exact contraction $5^{-(2-d_s)/2}=3/5$, implied by $d_s=\log9/\log5$. Under the conjectural expansion $\mathcal F(0,\theta)=C\theta^{d_s}+A\theta^2+o(\theta^2)$, the script computes fixed-ratio Richardson and Aitken extrapolations for $C$, plus the corresponding $A$ estimates. These diagnostics do not establish the expansion.


## 32. Eight-phase test for log-periodic modulation

The 90-digit script now samples eight phases $p=0,1/8,\ldots,7/8$ within one period of the scaling $\theta\mapsto\theta/\sqrt5$. Each phase is followed for six additional refinement scales, with Richardson and Aitken extrapolation of the normalized amplitude. A nonzero phase spread that persists under further refinement would indicate log-periodic modulation; the current test is diagnostic only.


## 33. Finite-level infinitesimal determinant from DLSF

Kassel--Lévy's 2026 DLSF theorem is now applied to the actual rank-two GFT connection. The infinitesimal edge field is $A_e=i\sigma_{a(e)}/2$ in increasing-index orientation, so $U_e(\theta)=\exp(-\theta A_e)$ matches the pinned edge matrices. For each finite level, the determinant's leading $\theta^4$ coefficient is $ T_m^2$ times the two-column cycle-space Gram determinant $\Gamma_m(A)$. The common tree factor cancels between the non-commuting and commuting models, yielding the exact finite-level identity

```math
\lim_{\theta\downarrow0}
\left(\log\det H_m^{\rm NC}(\theta)-\log\det H_m^{\rm C}(\theta)\right)
=\log\frac{\Gamma_m(A^{\rm NC})}{\Gamma_m(A^{\rm C})}.
```

The projection formula and independent finite-angle comparison are in [proof_audit/check_dlsf_infinitesimal.py](proof_audit/check_dlsf_infinitesimal.py), with the theoretical matching in §19 of [BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md). This controls the small-angle limit at each fixed graph only; the level dependence of the Gram ratio and the interchange of limits remain open.


The green CI run 51431143712 computed $\log(\Gamma_m^{NC}/\Gamma_m^C)$ at levels 1--6 as $0.5753641,0.3919473,0.3493746,0.3364819,0.3323505,0.3310015$. After division by the spin dimension $2|V_m|$, the values are $0.0479470,0.0130649,0.00415922,0.00136781,0.000454031,0.000151142$. These support a decreasing normalized trend but do not establish either limit. The finite-angle check confirms convergence to the Gram ratio at levels 1--3, with error decreasing under angle halving.


## 35. DLSF zero-mode normalization calibrated

The raw-column Gram convention is now explicit: for rank two, the determinant coefficient is $T_m^2\Gamma_m(A)$, not $|V_m|^2T_m^2\Gamma_m(A)$. The $|V_m|^2$ appearing in the orthonormal-zero-mode form of the Schur expansion cancels against the $1/\sqrt{|V_m|}$ normalization of each of the two constant spin sections. A direct three-cycle with one twisted edge independently gives $\Gamma=1/144$, $T=3$, and $\lim_{	heta	o0}\det H(	heta)/	heta^4=1/16=T^2\Gamma$. This calibration is now part of the DLSF CI script. The NC/control Gram-ratio data are unaffected.


## 36. All-level Green-pair theorem for the infinitesimal SU(2) coefficient

The three scalar Green-pair identities are now proved for every refinement level in [the all-level Green-pair proof](proof_audit/CYCLE_GREEN_PAIR_RECURSION.md). The induction uses the single colour-1 orientation reversal in copy 2, invariant local Green drops across the distinguished edge, and the one-dimensional macro-cycle complement in the parent cycle space.

For every $m\ge1$,

```math
E_{m,01}=-\frac1{18},\qquad
E_{m,02}=3^{m-3},\qquad
E_{m,12}=\frac19,
```

and hence

```math
\boxed{\lambda_m^{NC}-\lambda_m^C
=\frac{2\cdot3^{m-1}+1}{36}.}
```

This is an exact classical theorem about the infinitesimal cycle-space Gram coefficient of the pinned finite-graph SU(2) connections. It is recorded as WRITTEN_PROOF: the proof is not yet Lean-checked or independently peer-reviewed.

The source-pinned regression uses fraction-free exact arithmetic through level 4 and an independent floating-point solve through level 6. The maximum observed floating-point discrepancy for the three colour pairings and two local transfer pairings is $3.755\times10^{-13}$ in run 51440995064. The independent triangle calibration gives $\Gamma=1/144$, $T=3$, and direct leading determinant coefficient $1/16=T^2\Gamma$.

The DLSF application and fixed-level finite-angle determinant checks are recorded in §19 of [the DLSF and finite-angle determinant audit](proof_audit/BOUNDARY_SCHUR_RECURSION.md). They do not determine the commuting control scalar, give estimates uniform in graph level, or justify exchanging $m\to\infty$ and $\theta\downarrow0$. This DLSF route does not yield a zeta/L-function identity. Separately, the finite graph-Artin identity in [TWISTED_IHARA_ARTIN_BRIDGE.md](proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md) gives a graph-theoretic L-function determinant formula, but neither result establishes a number-field zeta identity or an RH-equivalent criterion.
