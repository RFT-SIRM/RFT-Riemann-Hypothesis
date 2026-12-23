# Build environment readiness audit

**Measurement date:** 23 December 2026  
**Scope:** the execution container available during this research session. This is not a measurement of the user's computer or of GitHub Actions.

## Measured environment

| Resource | Observed value |
|---|---|
| OS | Debian GNU/Linux 13 (trixie) |
| Kernel / architecture | Linux 6.18.64, x86_64 |
| CPU model reported by host | AMD EPYC 9V74 |
| Logical CPUs available to the container | 3 |
| Total RAM visible | 5.8 GiB |
| RAM available at measurement | approximately 4.7 GiB |
| Swap | none |
| Root filesystem | 32 GiB total; approximately 30 GiB available |
| Lean | not installed |
| Lake | not installed |
| Git / Python | installed |
| Linux vm.max_map_count | 65530 |
| Direct Git transport | unavailable: DNS resolution for github.com failed |

The connected GitHub integration could read pinned source files and update the repository. That does not make the shell a suitable Lean build host: the container itself had no Lean/Lake installation and could not resolve the Git host for a direct clone or dependency retrieval.

## Source-specific go/no-go

### Alpöge/Sernau compact proof

**Decision: NO-GO on this container.**

The pinned upstream source reports approximately 24 GiB RAM and 12 cores for its compact build, with a longer cache-miss build time. Its Comparator run is reported to require approximately 64 GiB RAM. The measured container has 5.8 GiB RAM and 3 logical CPUs. It is materially below those source-reported requirements. No build was attempted.

### OpenAI Math extended formalization

**Decision: NO-GO on this container.**

The pinned project uses Lean v4.34.1, a pinned Mathlib revision, and a 59-package Lake manifest. Its README recommends selective compilation of the large library and flags Linux memory-map constraints. The present container has neither Lean nor Lake and could not retrieve dependencies through direct Git transport. The available memory and CPU are limited. No exact RAM/core requirement is inferred from the Alpöge/Sernau project; the OpenAI build budget remains to be measured on a suitable host.

## Interpretation

This is an execution-environment limitation, not a failure of either formal proof and not a failure of this repository's project-integrity CI.

The verified GitHub Actions run associated with the preceding S3 audit commit, d85c70f859e58cb04334401a4e8c33ddbc045dc8, was run 51375727334 and completed with success. Its project-validation and unit-test steps passed. That workflow does not compile either external Lean project and does not establish RH.

## Next action

Provision or select a dedicated runner with the exact required Lean versions, sufficient RAM/CPU/disk, a suitable Linux memory-map setting, and dependency-cache/network access. Run only one external proof environment at a time. Re-measure the OpenAI environment independently; do not copy the Alpöge/Sernau resource estimate across projects.

No branch, pull request, or external source modification is required for this readiness record.
