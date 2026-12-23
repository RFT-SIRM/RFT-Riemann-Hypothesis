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

Immediately before this handoff update, run 51382639345 completed with success for commit 13443f3de0bc9620cc40a82c673a25232aeeb901. The source-pin/document-link validation and project-test steps completed successfully. This was not a Lean build. Inspect the live Actions status again at the beginning of the next session.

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

The source-level comparison is still in progress; read [proof_audit/DEPENDENCY_COMPARISON.md](../proof_audit/DEPENDENCY_COMPARISON.md). The Sernau target path is Main.lean → New.Main → Statements → Mathlib; its compact Lake project also sets the full local Lib and New globs as default targets. The OpenAI RH root imports selected OAI modules and selected Mathlib modules; the 59-entry manifest and multiple declared libraries are project-wide scope.

The pinned Mathlib umbrella inventories contain 8,626 and 8,531 public imports, with 8,502 common module names. This is broad library-inventory overlap, not proof-term overlap. Five Mathlib modules on the inspected OpenAI path were compared at both pins: CStarAlgebra.Classes is blob-identical; NumberField.DedekindZeta has identical non-import content; the inspected central non-vanishing proofs are identical, although three auxiliary tactics differ; Meromorphic.NormalForm and RamificationInertia.Valuation show version drift. These facts establish common source at selected module level, not the complete target dependency graph.

Six import all edges across five OpenAI RH-path modules expose private helper declarations; source comments identify their use in the prime analytic, Frobenius/Chebotarev, and Hecke layers. This is private-scope visibility, not wildcard import of a namespace. OpenAI Rational directly calls Mathlib's riemannZeta_ne_zero_of_one_le_re; inspected Sernau New.Main uses a prime-error/Landau route without naming it explicitly. The exact proof-term dependency remains unverified.

The earlier text scan of nine Sernau and eight OpenAI core modules found no explicit sorry or top-level axiom declarations, but is not a transitive or kernel axiom audit. No pinned Lean build has been performed here. Full OAI import closure, reachable package roots, theorem-term provenance, and theorem-specific axiom reports remain open. Do not describe the proofs as mathematically independent or as the same proof.

## Current continuation point

- Last verified baseline before this documentation update: \`13443f3de0bc9620cc40a82c673a25232aeeb901\`.
- Its project-integrity Actions run \`51382639345\` completed successfully, including source-pin/document-link validation and project tests. This was not a Lean build.
- The RH target in README.md and RH_STATEMENT.md is now displayed in Unicode notation with no visible TeX dollar delimiters.
- The portfolio bridge review is recorded in [proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md](../proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md). General-Field-Theory FT-4 is a research candidate, not an RH proof route.
- S8 remains open. The expanded Mathlib inventory and five-module comparison are recorded; the complete OAI target import closure, reachable package roots, theorem-term provenance, and theorem-specific axiom checks remain open.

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
