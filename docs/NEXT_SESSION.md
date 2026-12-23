# RFT-Riemann-Hypothesis — continuation handoff

Snapshot: 23 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis  
Default branch: Основной  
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

## Last verified project-integrity CI

Run 51381624263 completed with success for commit 05afead0242f182cbd4a24995e0558802aa513e3. The registry/source-pin/document-link validation and project-test steps completed successfully. This CI validates repository integrity; it does not compile either Lean project or prove RH. Inspect the live Actions status again at the beginning of the next session.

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

## S8 dependency audit — current result

The static comparison is in progress; read [proof_audit/DEPENDENCY_COMPARISON.md](../proof_audit/DEPENDENCY_COMPARISON.md) before continuing. The limited scan of nine Sernau and eight OpenAI proof-spine modules found no explicit `sorry` or top-level `axiom` declarations, but is not a transitive or kernel axiom audit. The two proof architectures differ at source level. Their Lake manifests have nine common package names and none has an identical pinned revision. The Mathlib pins share an ancestor but have diverged histories.

Do not describe the proofs as mathematically independent or as the same proof. The target transitive import closure, target-reachable third-party package roots, detailed Mathlib theorem overlap, and axiom/provenance reports remain to be established. The 59-entry OpenAI manifest is project-wide and is not a target dependency list.

Finish S8 using the exact immutable source pins. Do not repeat the completed manifest comparison or rerun successful project-integrity CI without a new commit. Record incomplete import paths explicitly.

## Current continuation point

- Last verified commit: \`05afead0242f182cbd4a24995e0558802aa513e3\`.
- Its project-integrity Actions run \`51381624263\` completed successfully, including document-link validation and project tests.
- The RH target in README.md and RH_STATEMENT.md is now displayed in Unicode notation with no visible TeX dollar delimiters.
- The portfolio bridge review is recorded in [proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md](../proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md). General-Field-Theory FT-4 is a research candidate, not an RH proof route.
- S8 remains open. The manifest comparison and source-level proof-architecture comparison are done; complete transitive import closures, theorem-level Mathlib overlap, and theorem-specific axiom/provenance audits remain open.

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
