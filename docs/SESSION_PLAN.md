# Research session plan

One session has one deliverable and one acceptance gate. Expensive Lean builds are never run concurrently.

## Completed

### S0 — Repository foundation
**COMPLETE:** project structure, charter, RH statement, status record, criteria directory, evidence ledger, source pins, Apache-2.0 license, author metadata, and integrity CI.

### S1 — Static audit of the short Lean proof
**COMPLETE:** pinned Statements.lean, Main.lean, New/Main.lean, ShortAndEnough.lean, LongForms.lean, and compact guide inspected. Exact theorem types and the A/B/C proof chain are documented in proof_audit/FIVE_THEOREMS.md and proof_audit/PROOF_SPINE.md.

### S2 — Community maintenance-lineage audit
**COMPLETE:** leanprover-community/riemann-hypothesis pinned at cd181234705059a5719c24808d66945e79a23cab. Its README identifies it as a cleanup based on the readable Sernau edition. It is not a third independent proof.

### S3 — Static audit of the OpenAI extended formalization
**COMPLETE:** inspected the immutable OpenAI Math snapshot, Lean v4.34.1 toolchain, 59-package manifest, and exact Mathlib pin. Mapped dedekindZeta_criticalLine → riemannHypothesis, the prime-excess reduction, digit-prime input, arithmetic upper bound, geometric unbounded-gain construction, and finite-comparison contradiction. Inspected Hecke and Artin declarations and their omitted finite Euler factors. Distinguished the actual OAI...Main proof modules from ComparatorChallenges templates. Full source map: [proof_audit/OPENAI_ERH.md](../proof_audit/OPENAI_ERH.md).

**Acceptance:** met for static inspection. A local build, axiom report, and external checker replay are explicitly not included in S3.

### S4 — Compute and environment readiness
**COMPLETE:** measured the available execution container on 23 December 2026: Debian 13 x86_64; 3 logical CPUs; 5.8 GiB RAM; no swap; 32 GiB root filesystem with approximately 30 GiB available; Lean and Lake absent; Linux vm.max_map_count = 65530. The container could not resolve github.com for a direct Git clone. This is the current session container, not the user's computer or the GitHub Actions runner.

**Decision:** NO-GO for the Alpöge/Sernau compact build and Comparator on this container: the source reports approximately 24 GiB RAM / 12 cores for the build and approximately 64 GiB for Comparator. NO-GO for the OpenAI Lean build on this container as well: Lean/Lake and dependency access are unavailable, and its own requirements must not be inferred from the Alpöge/Sernau figures. Full details: [docs/RESOURCE_AUDIT.md](RESOURCE_AUDIT.md).

**Acceptance:** resource report and separate source-specific go/no-go decisions recorded. No expensive build was launched.

## Remaining sessions

### S5 — Reproduce the Alpöge/Sernau compact build
**BLOCKED UNTIL AN ADEQUATE RUNNER IS AVAILABLE.** Use the exact source and manifest. Preserve logs, resource use, checksums, warnings, and failures.

**Acceptance:** clean build at pinned SHA or fully documented failure. Upstream reports roughly 24 GB RAM and 12 cores.

### S6 — Verify the Alpöge/Sernau proof artifact
**BLOCKED BY S5 AND THE COMPARATOR RESOURCE REQUIREMENT.** Only after S5 passes, run the pinned axiom report, Comparator, and the independent kernel checks documented upstream.

**Acceptance:** theorem-specific results, axiom list, and reproducible logs. Upstream reports around 64 GB RAM for Comparator.

### S7 — Reproduce the OpenAI Math formalization
**BLOCKED UNTIL A LEAN v4.34.1 ENVIRONMENT WITH DEPENDENCY ACCESS IS AVAILABLE.** Use its separate Lean v4.34.1 / Mathlib environment. Build only supported target modules first; its README recommends compiling portions of the large library and notes potential mmap limits.

**Acceptance:** reproducible build/check report. Measure this source's resources independently.

### S8 — Compare the two formalization lines
**IN PROGRESS — EXPANDED STATIC SOURCE AUDIT:** the pinned proof entry paths and their project build scopes have been distinguished. Sernau's Main.lean → New.Main → Statements → Mathlib path imports the Mathlib umbrella; its default Lake targets also include the full local Lib and New globs. The OpenAI RH root imports selected OAI modules and, through the inspected branches, selected Mathlib modules; its 59 manifest entries and multiple Lake libraries remain project-wide metadata.

**Mathlib inventory and module-source check:** the two pinned Mathlib.lean aggregate inventories contain 8,626 and 8,531 public imports, with 8,502 common module names (98.56% of the Sernau list; 99.66% of the OpenAI list). This measures umbrella inventory overlap, not the OpenAI theorem's transitive import closure or used declarations. Of five selected Mathlib modules, CStarAlgebra.Classes has an identical Git blob; DedekindZeta has identical declaration code after comments, whitespace, and import lines are removed; the source bodies of both inspected non-vanishing declarations are identical; NormalForm and Valuation show version drift. In Nonvanishing, the OpenAI snapshot adds three imports and changes three auxiliary `convert` calls to `convert!`. Details and exact pins are in [proof_audit/DEPENDENCY_COMPARISON.md](../proof_audit/DEPENDENCY_COMPARISON.md).

**Expanded OpenAI import map:** the seven root modules were followed into their direct child modules and selected descendants. The source map separates the six modules in the RH comparison route from the additional `LFunction.CriticalStrip` import for Hecke/Artin results. The expanded inspection records the prime-excess/Frobenius branch, digit-prime branch, activation/pressure/price branch, and comparison/digit-circuit/unbounded-gain branch. It remains a bounded source map, not a closed transitive import graph; package reachability and proof-term dependencies remain open.

**Additional static check:** a textual scan of 9 Alpöge/Sernau and 8 OpenAI root/proof-spine modules found no explicit sorry or top-level axiom declarations. This does not inspect their full transitive closures and is not a Lean axiom report.

**Private-scope observation:** six import all edges were found across five OAI RH-path modules; source comments identify private helper use in the analytic, Frobenius/Chebotarev, and Hecke layers. Lean's import all exposes private scope of the named module and its private-import closure; it is not a namespace-wide file wildcard. The OpenAI Rational source directly calls Mathlib's zeta non-vanishing lemma, while the inspected Sernau New.Main source follows a prime-error/Landau route without naming that lemma explicitly. This is not proof-term provenance.

**Finite-comparison interface audit:** the source-level quantifiers of `PrimeTarget`, `HasDigitPrimes`, `ArithmeticBound`, and `GainLowerBound` were compared against `critical_line_of_comparison`. The same (K,Q,sa,g,H,J,C), normalized gain, and asymptotic filter are used on both sides; the arithmetic implementation supplies (B=5). This checks source-level parameter alignment, not a successful Lean replay.

**Prime-input provenance and expanded analytic support check:** `PrimeTarget` is derived from an off-line zero through a normal closure, Frobenius Dirichlet series, explicit formula, smoothing, and a Tauberian/Chebotarev estimate. `HasDigitPrimes` is constructed from principal degree-one primes and balanced generators, with prime existence obtained through Hecke-character density. The pole-removed Dedekind-zeta continuation is constructed from the trivial Hecke L-function and Euler-product uniqueness; strip-zero reflection is obtained from the Tate functional equation. Hecke L-functions are shown nonvanishing on `Re(s) ≥ 1` except for the trivial pole at (s=1): on the boundary line this uses an explicit 3–4–1 residue argument, while `Re(s)>1` uses Euler products. The order at (s=1) is obtained from Landau's positive-cone argument. Frobenius analytic continuation is assembled from finite Hecke-character expansions and residue identities. The Chebotarev input uses a locally implemented Fourier-testing Tauberian criterion, deriving theta asymptotics and a natural prime-weight mean; the prime-ideal correction is bounded by (8p^{-3/2}), a summable series. No direct RH-target reference was found in these inspected support modules. Details and exact source blobs are in [proof_audit/DEPENDENCY_COMPARISON.md](../proof_audit/DEPENDENCY_COMPARISON.md). This remains a bounded source audit, not a complete import-DAG or proof-term audit.

**Still required:** complete target import closures (especially the OAI closure), reachable external package roots, all private-helper declarations used in final proof terms, theorem-term dependency/provenance overlap, theorem-specific axiom reports, and pinned builds/checker replay. Full builds remain blocked by the measured execution environment.

**Acceptance:** an evidence-backed comparison separating umbrella inventory, imported module source, actual theorem dependencies, proof provenance, and theorem-specific axiom evidence. Do not infer mathematical independence from source-level architecture or module counts.

### S9 — Reconstruct theorem A
**COMPLETE — itemized source reconstruction.** The exact short-forms statement, admissible-data assumptions, source/target spaces, Poincaré and seesaw maps, simultaneous archimedean bound, p-adic index statement, rational normalization, and seven groups of outstanding classical inputs are mapped in [proof_audit/THEOREM_A_RECONSTRUCTION.md](../proof_audit/THEOREM_A_RECONSTRUCTION.md).

**Acceptance:** met at the expressly permitted itemized-missing-lemmas level. This is not a self-contained classical proof and does not set the evidence status to HUMAN_RECONSTRUCTED. The seven classical obligation groups remain open.

### S10 — Reconstruct theorem B
**COMPLETE — itemized source reconstruction.** The exact near-spanning theorem, `IsSpread` interface, Poincaré/Petersson second-moment input, ramifying dimension correction, greedy finite-translate argument, and six groups of outstanding classical obligations are recorded in [proof_audit/THEOREM_B_RECONSTRUCTION.md](../proof_audit/THEOREM_B_RECONSTRUCTION.md).

**Acceptance:** met at the expressly permitted itemized-obligation level. This is not a self-contained classical proof and does not set the evidence status to HUMAN_RECONSTRUCTED. The six classical obligation groups remain open.

### S11 — Reconstruct theorem C
**COMPLETE — itemized source reconstruction.** The exact covolume lower bound, opposing height estimates, Selmer-fit twist family, crude-row spanning input, factorization of the full lift volume, determinant/index mechanism, product-formula closure, and six groups of outstanding classical inputs are recorded in [proof_audit/THEOREM_C_RECONSTRUCTION.md](../proof_audit/THEOREM_C_RECONSTRUCTION.md).

**Acceptance:** met at the expressly permitted itemized-obligation level. This is not a self-contained classical proof and does not set the evidence status to HUMAN_RECONSTRUCTED. The six classical obligation groups remain open.

### S12 — Close the prime-sum deduction
**COMPLETE — itemized source reconstruction.** The exact primeError normalization, A/B/C-to-main-inequality constants, second-scale window, one-sided Landau criterion, quadratic-twist zero-free input, modulus change, and functional-equation conclusion are recorded in [proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](../proof_audit/PRIME_SUM_DEDUCTION_RECONSTRUCTION.md).

**Acceptance:** met at the expressly permitted itemized-obligation level. Eight further classical obligation groups are itemized. This is not a self-contained classical proof and does not set the evidence status to HUMAN_RECONSTRUCTED. Theorems A–C retain their previously recorded open classical obligations.

### S13 — Audit equivalent RH criteria
**COMPLETE — source-passport audit.** Exact Li, Weil/Bombieri, Nyman–Beurling, Robin, Lagarias, and von Koch/prime-counting formulations are recorded in the criterion passports. Primary and stable references were checked; the Li DOI and Robin journal attribution were corrected. Quantifiers, conventions, exceptional cases, and the remaining classical reconstruction obligations are compared in [criteria/COMPARISON.md](../criteria/COMPARISON.md).

**Acceptance:** met at the exact-statement, source, and comparison level. This does not reprove the classical equivalences, claim formalization coverage, or select an independent RFT-SIRM route. That selection is S14.

### S14 — Select one independent RFT-SIRM target
Choose one exact target with a proved route to an RH criterion. Perform novelty and literature checks before calculations.

**Finite-graph result obtained:** the pinned index-oriented SU(2) gasket connections have an exact all-level infinitesimal cycle-space Gram difference, λ<sub>m</sub><sup>NC</sup> − λ<sub>m</sub><sup>C</sup> = (2 · 3<sup>m−1</sup> + 1) / 36, with a written Green-pair induction in [CYCLE_GREEN_PAIR_RECURSION.md](../proof_audit/CYCLE_GREEN_PAIR_RECURSION.md). This is a concrete graph-spectral theorem, but it does not determine the continuum zero-angle/refinement limit or give a theorem-level map to zeta or an RH criterion. The broader bridge audit remains in [RFT_PORTFOLIO_BRIDGE_AUDIT.md](../proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md).

**Acceptance:** precise theorem statement, legitimate bridge, assumptions, and proof plan.

### S15 — Prove and formalize the first new result
Write the classical proof first, use exact computation only for finite subclaims, then formalize with pinned dependencies and theorem-specific axiom audit.

**Acceptance:** no open proof obligations, reproducible checks, and claim-ledger status no stronger than the evidence.

## Operating limits

- One active research gate at a time.
- Never run both external proof environments concurrently.
- Do not use a runner that cannot meet the pinned source's stated resources.
- No placeholder Lean files, speculative theorems, or artificial CI targets.
- No branches or PRs by default.
- No DOI, Zenodo, or release metadata before a genuine result is ready.
