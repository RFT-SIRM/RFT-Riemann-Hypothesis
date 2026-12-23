# Pinned external sources

Snapshot date: 23 December 2026.

## 1. Alpöge/Sernau compact Lean proof

| Field | Pinned value |
|---|---|
| Repository | https://github.com/lsernau/grh-lean |
| Commit | 72fead102f663d5c7a407964a13dc0cf9d977207 |
| Commit URL | https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207 |
| Project | grh-compact |
| Lean toolchain | leanprover/lean4:v4.35.0 |
| Mathlib | 56a005855ea17e0b0958f73ec801ae140b0a1679 |
| License stated upstream | Apache-2.0 |
| Upstream notice | Copyright 2026 Anthropic, PBC |
| Local reproduction status | NOT RUN |

The upstream README calls this a research artifact, not maintained and not accepting contributions. Its reported build requirement is around 24 GB RAM and 12 cores; Comparator is reported around 64 GB. These are upstream estimates, not measurements made here.

## 2. Upstream build commands

From grh-compact/ after checking out the exact commit:

~~~bash
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
~~~

This repository has not run these commands. Do not use an ordinary GitHub-hosted runner if it cannot meet the reported requirements.

## 3. Audit order

1. Verify repository HEAD matches the pinned SHA.
2. Verify lean-toolchain and lake-manifest.json.
3. Inspect Challenge.lean, src/Statements.lean, and src/Main.lean.
4. Run the build.
5. Capture theorem-by-theorem axiom output.
6. Run Comparator and independent checker steps exactly as documented by the pinned source.
7. Preserve logs, checksums, elapsed time, and machine resources.

## 4. Community maintenance lineage

| Field | Pinned value |
|---|---|
| Repository | https://github.com/leanprover-community/riemann-hypothesis |
| Commit | cd181234705059a5719c24808d66945e79a23cab |
| Commit URL | https://github.com/leanprover-community/riemann-hypothesis/commit/cd181234705059a5719c24808d66945e79a23cab |
| Lean toolchain | leanprover/lean4:v4.38.0-rc2 |
| Based on | lsernau/grh-lean readable edition at 72fead102f663d5c7a407964a13dc0cf9d977207 |
| License | Apache-2.0 |
| Role | Community cleanup and maintenance of the Alpöge proof lineage |
| Local reproduction status | NOT RUN |

The pinned README describes accessibility, modularity, code organization, and reference work. It explicitly says its main branch is based on the readable Sernau edition. It is not a third independent proof. Treat it as read-only; do not send unrelated code or unrequested machine-build claims to that repository.

## 5. OpenAI Math extended formalization

| Field | Pinned value |
|---|---|
| Repository | https://github.com/openai/math |
| Commit | 0a7d702ba75db81ba09de7600adeefcd637588c1 |
| Commit URL | https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1 |
| Lean project | lean/ |
| Lean toolchain | leanprover/lean4:v4.34.1 |
| Mathlib | d13f23b723b8a846827a245b89c10fc7d3f11612 |
| Scope | lean/docs/384.md |
| Independent checker record | https://mrubinst.github.io/openai-erh-lean-check/ |
| License | Apache-2.0 |
| Local reproduction status | NOT RUN |

The upstream README recommends compiling selected portions of its large Lean library and notes Linux mmap constraints. Do not infer resource requirements from the Alpöge/Sernau artifact. Keep the toolchain and manifest separate.

## 6. Source handling

These external repositories are read-only references. Do not copy their source trees into this repository or imply that their authors contributed to RFT-SIRM. A new local formalization must be independently authored, precisely scoped, and separately pinned.
