# Current status

**Snapshot date: 23 December 2026**

This is a dated status record, not a permanent declaration. When a primary source changes, update this file and the corresponding claim-ledger entry with the new date and revision.

## 1. Published formal proof

Levent Alpöge announced a Lean formal proof of RH on 20 November 2026. The joint Lean FRO / Mathlib Initiative statement dated 21 November 2026 says that the RH statement, compilation, correspondence with Mathlib's RH statement, and exported proof validity were checked. The statement reports checks involving Lean's kernel and multiple independent proof checkers.

Primary source:
- Lean FRO / Mathlib Initiative, “Lean verification of the Riemann Hypothesis”, 21 November 2026: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/

## 2. Shorter Lean artifact

Luke Sernau and collaborators published a shorter rewrite on 25 November 2026:

- Repository: https://github.com/lsernau/grh-lean
- Pinned commit: 72fead102f663d5c7a407964a13dc0cf9d977207
- Audited compact directory: grh-compact
- Lean toolchain: leanprover/lean4:v4.35.0
- Mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679

The upstream repository describes the compact edition as approximately 76,000 lines of source and says the repository is a research artifact, not maintained and not accepting contributions. It also reports that the five theorem declarations use only Lean's three standard axioms: propext, Classical.choice, and Quot.sound. The source-specific checks and build commands are detailed in proof_audit/README.md.

The exact five statements are mapped in proof_audit/FIVE_THEOREMS.md. They are not five separate RH conjectures.

The shortened proof's own README says that its code is written to be short rather than easy to read. It gives a build budget of roughly one to two hours on 12 cores and 24 GB RAM; the Comparator check is reported to need about 64 GB RAM. These are upstream-reported resource figures, not measurements performed by this repository.

## 3. Second external formalization line: OpenAI extended RH

The OpenAI Math repository snapshot committed on 12 December 2026 includes a Lean development and manuscript titled *The extended Riemann hypothesis for Dedekind zeta functions*.

- Source repository: https://github.com/openai/math
- Immutable snapshot: `0a7d702ba75db81ba09de7600adeefcd637588c1`
- Lean project: `lean/`
- Lean toolchain: `leanprover/lean4:v4.34.1`
- Mathlib commit: `d13f23b723b8a846827a245b89c10fc7d3f11612`
- Scope document: `lean/docs/384.md`
- Independent checker record: https://mrubinst.github.io/openai-erh-lean-check/

The pinned scope document describes RH, GRH for primitive Dirichlet characters, the extended statement for Dedekind zeta functions over number fields, and zero/pole statements for finite-order Hecke and Artin L-functions. Exact hypotheses and theorem types must be read from the pinned declarations. The upstream LICENSE is Apache-2.0; no source files are copied into this repository.

**Local status:** not built or replayed by this repository. This source line is not assumed to be independent of the Alpöge/Sernau line until its proof dependencies have been compared.

## 4. Human-readable reconstruction

Michael Rubinstein's public study materials give a 15-step outline of the shortened proof. The outline explains the reduction to a one-sided bound for a sum over primes inert in a suitable imaginary quadratic field, and the subsequent use of three central theorems A, B, and C. The outline proves the reduction and deduction steps, but states and outlines A, B, and C rather than supplying complete classical proofs of those central results.

The longer exposition for the zeta-function case is explicitly a working draft. It reduces RH to a main inequality and a list of classical hypotheses, and records which inputs are taken from the Lean development. It is not a complete independent classical proof.

Source:
- Michael Rubinstein, “Alpöge/Claude proof of the Generalized Riemann Hypothesis”: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/

The project's human-reconstruction status is tracked in proof_audit/RECONSTRUCTION_STATUS.md.

## 5. Clay Mathematics Institute status

The Clay RH page currently labels the problem **Active**:
https://www.claymath.org/millennium/riemann-hypothesis/

The CMI update dated 23 December 2026 calls the formal-proof announcement historically significant and says that the journey to rigorous human understanding remains arduous. It does not state that the Millennium Prize process has been completed.

Source:
- Clay Mathematics Institute, “Millennium Prize Problems Update”, dated 23 December 2026: https://www.claymath.org/news/millennium-prize-problems-update-2/

The repository therefore reports three different facts separately:

1. A formal Lean proof has been published and subjected to substantial machine checking.
2. A complete and widely accessible human-readable reconstruction remains an active mathematical task.
3. The Clay RH problem page remains marked Active in this snapshot.

The project does not adjudicate the proof or the prize process on behalf of any institution.

## 6. RFT-SIRM status

As of this snapshot:

- No RFT-SIRM proof of RH is claimed.
- No theorem linking the existing Sierpiński/SU(2) operator families to the nontrivial zeros of zeta is established in this repository.
- No RFT-SIRM invariant is yet identified with a zeta, Dirichlet L-function, explicit-formula, or prime-counting object by a proved map.
- No local Lean formalization of RH or of one of the equivalent criteria has been added.
- No independent full reproduction of either external Lean proof line has been run by this repository.

Phase R0 (source and research-baseline setup) is complete at this bootstrap. The next acceptance-gated phase is R1: separate reproduction and audit of the two pinned external Lean proof lines. The acceptance criteria are in ROADMAP.md.

## 7. Update procedure

On every status update:

- compare publication dates with event dates;
- prefer primary sources and exact repository revisions;
- distinguish an announcement from an institutional decision;
- record the source commit and toolchain used;
- preserve earlier snapshots in the Git history rather than silently rewriting old evidence.
