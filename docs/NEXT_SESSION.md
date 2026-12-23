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

## Current repository baseline

- HEAD: <NEW_HEAD>
- Latest project-integrity CI: <NEW_RUN> — <NEW_CI_STATUS>.
- The CI validates repository integrity and documentation. It does not compile Lean or prove RH.
- The default branch remains Основной; do not assume other branches exist.

## Completed research gates

- **S0:** research foundation, exact RH target, claim ledger, source pins, criteria index, authorship and license boundaries.
- **S1:** pinned Alpöge/Sernau theorem types and A/B/C → star_inequality → prime-error bound → Landau non-vanishing → New.grh proof spine.
- **S2:** community cleanup classified as the same Alpöge/Sernau proof lineage, not a third independent proof.
- **S3:** static audit of the OpenAI extended formalization. Full map: [proof_audit/OPENAI_ERH.md](../proof_audit/OPENAI_ERH.md).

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

## Next gate: S4 — compute and environment readiness

Measure the actual runner before any build:
- OS / architecture, logical CPUs, available RAM, free disk;
- Lean and Lake availability and exact versions;
- cache state and Linux vm.max_map_count, where applicable;
- whether the runner can meet the pinned project's requirements.

Historical resource observation only: a previous shell had 3 CPU cores, approximately 5.8 GiB RAM, and no Lean/Lake installation. Treat this as stale until measured again. Do not infer that it describes the current runner or the user's computer.

S4 must end with an explicit go/no-go decision for each external project. Never run the two full builds concurrently. If the environment is insufficient, record the blocker and select an adequate runner before building.

## Operating rules

- Keep external source trees read-only.
- No claim of local reproduction without pinned logs and successful theorem-specific checks.
- No claim of proof independence without the S8 dependency comparison.
- No transfer of unrelated RFT-SIRM results to zeta without a proved mathematical map.
- No placeholders, fake Lean files, or artificial CI targets.
- No DOI, Zenodo, or release metadata before a genuine result is ready.
- Keep the mathematical claims and proof status no stronger than the available evidence.
