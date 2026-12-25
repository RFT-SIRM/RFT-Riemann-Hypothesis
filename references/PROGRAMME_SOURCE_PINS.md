# RFT-SIRM programme source snapshot

Snapshot date: 23 December 2026.

These revisions were inspected for methodological context. They are not mathematical dependencies of the RH project. No theorem is imported from them by this repository.

| Repository | Inspected main SHA | Role in this project | Boundary |
|---|---|---|---|
| Evgeny-Theorem | 847d87934af049717a5c7e8796087f7ef41ae3e1 | Exact theorem statements, definition-first formalization, proof provenance. | Results concern specified SU(2)-connected Sierpiński operators only. |
| Phi-Genesis | 917d29113462a162c7db4d243580bbecee68a589 | Exact Schur recursion, spectral root selection, asymptotic and Lean proof discipline. | A distinct signed-graph operator family; no zeta connection is claimed. |
| RFT-Cosmology-Genesis | 2c56fd1dc17b2f9da62e8eb46bc3683eecd09f09 | Separation of exact scalar invariants, imported results, numerical diagnostics, and phenomenological assumptions. | No cosmological model result transfers to RH. |
| General-Field-Theory | cb553d701feac8cbeab3ddbe49dc77fb6f0be82b | Claim ledger, local/imported Lean distinction, written proof and exact-certificate boundaries. | Its graph-field results do not establish RH. |
| ARITHION | main: 2e835b2bcf941ed629d68df189263b55a77d8739; release v0.2.1: 57f6454d4caecd32f795beae703561c881d8bdf8 | Typed source language, exact mathematical computing, proof certificates, independent verification, selected Lean formal models, numerical semantics, and finite graph/operator libraries. | Associated RFT-SIRM platform; not a runtime dependency of the Riemann-specific scripts in this snapshot. Not a general analytic-number-theory or complex-analysis library. |
| Evgeny's Theory of Everything | db6fcf66a6bc8c951a67d012e54357b19cafc4ae | Portfolio-level evidence synthesis and pinned proof revisions. | Synthesis does not replace authoritative theorem sources. |
| UltraCore-RFT | e60ee92593b49a9a1cebc8f7701998b53e6f6393 | Programme navigation and global evidence boundaries. | Hub pages are not proof dependencies. |

## Portfolio method transferred

- Exact definitions precede claims.
- Source revisions are pinned.
- Imported results retain their exact declaration and assumptions.
- Finite certificates are distinguished from Lean-kernel theorems.
- Numerical diagnostics are not universal proof.
- Negative results and open obligations remain visible.
- Different mathematical models remain separate until a map is proved.

The repository names and statuses above were read from their public source repositories. Re-check the authoritative repositories before relying on any status beyond this dated snapshot.


## ARITHION release and verification pin

The ARITHION v0.2.1 release tag resolves to commit `57f6454d4caecd32f795beae703561c881d8bdf8`. The inspected `main` branch is at `2e835b2bcf941ed629d68df189263b55a77d8739`, two commits ahead; the GitHub comparison reports documentation-only changes in `README.md` and `docs/NEXT_SESSION.md`. The latest inspected CI run for that main revision is [51291869845](https://github.com/RFT-SIRM/ARITHION/actions/runs/51291869845): both Python versions passed 433 tests, and the Lean build, generated certificate fixtures, and AxiomAudit completed successfully. The exact release/main distinction and relationship to this repository are machine-recorded in `data/source-pins.json`.


## Exact graph/operator source dependency for the finite graph-Artin result

The finite graph-Artin construction uses the following exact read-only source revision, which is distinct from the newer Evgeny-Theorem revision listed above for methodological context:

- Repository: [RFT-SIRM/Evgeny-Theorem](https://github.com/RFT-SIRM/Evgeny-Theorem)
- Commit: [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687)
- Files: `src/graph/sg_graph.py`, `src/operators/operators.py`, and `src/su2/su2_utils.py`.
- Role: exact face order, the designated flux edge, the (x/y/z) axis assignment, the increasing-index edge-block convention, and the SU(2) rotation matrices used to construct the (Q_8) and (C_4) voltage representations.
- Reproducibility: the `research-bridge` GitHub Actions job checks out this commit by SHA before running the finite voltage-cover certificate.

The source tree is read-only. The corresponding machine-readable pin is in `data/source-pins.json` under `research_dependencies`.


## Local Lean formalization dependency

The graph-Artin algebraic formalization is a separate repository-local Lake project:

- Lean toolchain: `leanprover/lean4:v4.37.1`
- Mathlib tag: `v4.37.1`
- Mathlib commit: `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`
- First successful kernel build and axiom-audit source revision: `8facb7809c76f517a2508438f0a9a0178d633d81`

This local environment is independent of the read-only external RH proof environments audited above. Current formalization scope and remaining gates are in [LEAN_FORMALIZATION.md](../docs/LEAN_FORMALIZATION.md).
