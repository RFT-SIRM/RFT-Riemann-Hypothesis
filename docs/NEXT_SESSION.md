# RFT-Riemann-Hypothesis — continuation handoff

Snapshot: 23 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis  
Default branch: Основной  
Research author: Evgeny Zaprudnov · RFT-SIRM Research  
ORCID: https://orcid.org/0009-0007-8052-390X

## Start each session

1. Inspect the live default branch, HEAD SHA, and latest CI.
2. Read README.md, docs/SESSION_PLAN.md, CURRENT_STATUS.md, and ROADMAP.md.
3. Open the pinned source files before making mathematical claims.
4. Work only on the current acceptance gate. Do not create branches/PRs by default.

## Reviewed baseline

- HEAD at the start of this maintenance pass: 68b50b444240a880cc6b839b6068bb4c25565310.
- Latest CI on that HEAD: 51366746229, success.
- CI validates repository integrity only; it does not compile Lean or prove RH.

## Completed

- R0: project foundation, mathematical target, charter, evidence ledger, source pins, criteria, author metadata, Apache-2.0 license, and integrity CI.
- S1: exact five theorem statements in proof_audit/FIVE_THEOREMS.md; A/B/C proof spine in proof_audit/PROOF_SPINE.md.
- S2: community cleanup source pinned as maintenance of the Alpöge/Sernau line, not an independent third proof.

## External source pins

Alpöge/Sernau compact:
- lsernau/grh-lean @ 72fead102f663d5c7a407964a13dc0cf9d977207
- grh-compact/
- Lean v4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679
- Local build/replay NOT RUN.

Community maintenance:
- leanprover-community/riemann-hypothesis @ cd181234705059a5719c24808d66945e79a23cab
- Lean v4.38.0-rc2
- Based on readable Sernau edition at the pin above; same proof lineage.
- Local build NOT RUN; read-only.

OpenAI Math extended formalization:
- openai/math @ 0a7d702ba75db81ba09de7600adeefcd637588c1
- Lean project lean/; Lean v4.34.1
- Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612
- Scope lean/docs/384.md
- Local build/replay NOT RUN; separate environment.

## Current static result

The compact source defines RiemannZetaZerosOnLine, DirichletLNonvanishingRightOfHalf, DirichletLZerosOnLine, and PrimitiveDirichletLZerosOnLine. Main.lean proves five declarations: riemannHypothesis, riemannZeta_eq_zero_re, LFunction_ne_zero_of_half_lt_re, LFunction_eq_zero_re, and LFunction_eq_zero_re_of_isPrimitive. Full types and the A/B/C → star_inequality → prime-error bound → New.grh chain are documented in proof_audit/.

## Execution limits seen in the previous shell

That shell had 3 CPU cores, approximately 5.8 GiB RAM, and no Lean/Lake installation. This is insufficient for the Alpöge/Sernau compact build (upstream reports about 24 GB RAM / 12 cores) and Comparator (about 64 GB). No heavy build was attempted. Do not use an ordinary hosted runner to manufacture green checks for it. Measure OpenAI Math separately.

## Rules

- One acceptance gate per session; no concurrent heavy builds.
- Do not claim a build/check ran without logs and pinned SHA.
- Do not claim independence without comparing dependency graphs.
- No placeholders, sorry, fake Lean files, or artificial CI.
- No transfer of unrelated RFT-SIRM results to zeta without a proved map.
- No DOI/Zenodo/release until an actual result is ready.
- Keep Evgeny Zaprudnov, RFT-SIRM Research, and ORCID 0009-0007-8052-390X aligned.
- No model/chat tooling references in research documents.

Next session: **S3 — static theorem and dependency audit of the pinned OpenAI Math formalization**. No large build before S3 is documented and S4 gives a resource go/no-go.
