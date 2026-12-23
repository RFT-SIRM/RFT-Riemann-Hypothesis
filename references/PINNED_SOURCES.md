# Pinned external sources

Snapshot date: 23 December 2026.

## 1. Short Lean proof

| Field | Pinned value |
|---|---|
| Repository | https://github.com/lsernau/grh-lean |
| Commit | 72fead102f663d5c7a407964a13dc0cf9d977207 |
| Commit URL | https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207 |
| Compact project | grh-compact |
| Lean toolchain | leanprover/lean4:v4.35.0 |
| Mathlib repository | https://github.com/leanprover-community/mathlib4 |
| Mathlib commit | 56a005855ea17e0b0958f73ec801ae140b0a1679 |
| License stated by upstream | Apache-2.0 |
| Upstream notice | Copyright 2026 Anthropic, PBC |
| Local reproduction status | NOT RUN |

The SHA was checked against the upstream repository's main commit on 23 December 2026. The repository README states that the compact directory is an approximately 76,000-line research artifact, is not maintained, and is not accepting contributions.

## 2. Build commands reported by upstream

Run from the compact project directory after checking out the pinned commit:

~~~bash
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
~~~

The upstream README reports that the build takes approximately one to two hours on 12 cores and 24 GB RAM, with a substantial cache-miss penalty. Its Comparator run is reported to require about 64 GB RAM and a few hours. This project has not run these commands yet.

## 3. Audit order

1. Verify the checked-out HEAD equals the pinned SHA.
2. Verify lean-toolchain and lake-manifest.json byte-for-byte against the pinned source.
3. Inspect Challenge.lean, src/Statements.lean, and src/Main.lean.
4. Run the build.
5. Run the axiom report and inspect every theorem declaration.
6. Run Comparator and independent kernel checks when adequate compute is available.
7. Store logs with checksums and record the exact machine resources.

## 4. Source handling

The upstream repository says it is not maintained and does not accept contributions. It is used as a read-only external artifact. Do not copy its source tree into this repository, modify its source, or imply that upstream authors contributed to RFT-SIRM.

A future local reconstruction may contain independently written definitions, lemmas, and proofs. Every such file must have its own provenance and cannot be copied from the external artifact without a separate licensing and attribution review.

## 5. Mutable references

No proof claim may depend on an unpinned main or master branch. A future source update requires:

- a new full SHA;
- a recorded reason for moving the pin;
- a comparison against the old source;
- a fresh reproduction report;
- a claim-ledger update.
