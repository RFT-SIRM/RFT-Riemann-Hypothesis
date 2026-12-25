# Claims and evidence ledger

The machine-readable registry is data/claims.json. This document explains the evidence vocabulary and gives the current human-readable snapshot.

## Status vocabulary

| Status | Meaning |
|---|---|
| ESTABLISHED_DEFINITION | A mathematical target or definition is fixed. This is not a theorem proving that target. |
| EXTERNAL_FORMALIZATION | A theorem is formally proved in a named external source. The status does not transfer to this repository. |
| LEAN_CHECKED_LOCAL | A theorem is built by the Lean kernel in this repository at the recorded revision. |
| LEAN_CHECKED_IMPORTED | A local theorem uses a theorem proved upstream at an exact pinned revision. |
| HUMAN_RECONSTRUCTED | A complete classical proof has been written and independently checked against its dependencies. |
| WRITTEN_PROOF | A complete classical proof is present in the repository with stated sources and reproducible checks, but has not been Lean-checked or independently peer-reviewed. |
| EXACT_CERTIFICATE | An exact finite computation proves the stated finite claim. |
| NUMERICALLY_REPRODUCED | A finite numerical experiment is repeatable under stated settings. |
| PROPOSED | A precisely described candidate, not yet proved. |
| OPEN | The proof or decisive verification remains incomplete. |
| NOT_ESTABLISHED | Available evidence does not establish the stronger claim. |
| REFUTED | A stated claim has a verified counterexample or contradiction. |

## Current ledger

| ID | Claim | Status | Scope |
|---|---|---|---|
| RH-DEF-001 | The target RH statement is fixed in RH_STATEMENT.md. | ESTABLISHED_DEFINITION | Definition and conventions only. |
| EXT-LEAN-001 | A formal Lean proof of RH was published and checked by the Lean/Mathlib communities. | EXTERNAL_FORMALIZATION | External Alpöge artifact; not an RFT-SIRM result. |
| EXT-LEAN-002 | A shorter Lean artifact states five RH/GRH theorems at the pinned revision. | EXTERNAL_FORMALIZATION | lsernau/grh-lean at the immutable commit recorded in references/PINNED_SOURCES.md. |
| EXT-LEAN-003 | A pinned OpenAI Math Lean development formalizes extended RH statements for Dedekind zeta functions and related L-functions. | EXTERNAL_FORMALIZATION | openai/math at the December 12 snapshot, with a separate Lean 4.34.1 / Mathlib environment. |
| EXT-HUMAN-001 | A full human-readable reconstruction of all central proof obligations is complete. | OPEN | The public exposition remains a work in progress. |
| RFT-RH-001 | The RFT-SIRM portfolio currently supplies a proved bridge to the nontrivial zeros of zeta. | NOT_ESTABLISHED | No such bridge is claimed in this repository. |
| RFT-RH-002 | An independent RFT-SIRM proof of RH has been established. | NOT_ESTABLISHED | No proof is claimed. |
| RFT-SG-GREEN-001 | The infinitesimal cycle-space Gram eigenvalue difference for the pinned non-commuting SU(2) gasket connection and its commuting control is exactly $\frac{2\cdot3^{m-1}+1}{36}$ for every level m≥1. | WRITTEN_PROOF | Exact finite-graph induction; no continuum limit or RH bridge is established. |
| RFT-GRAPH-ARTIN-001 | At theta=pi, the pinned SU(2) connection is a Q8 voltage representation and its Artin graph L-function has Bass determinant factor H_m(pi). | WRITTEN_PROOF | Exact finite graph-Artin identity; no number-field zeta or classical RH connection is established. |
| RFT-GRAPH-ARTIN-LEAN-001 | The scalar weighted-four-cycle recurrence consequences and finite fourth-moment expression are checked by the local Lean kernel. | LEAN_CHECKED_LOCAL | The recurrence is currently defined as an input; its derivation from actual graph gluing and the identification with graph determinant-root moments remain open. Lean 4.37.1 / Mathlib 58f6e1a; axiom audit reports only propext, Classical.choice, Quot.sound. |
| RFT-GRAPH-ARTIN-LEAN-002 | The pointwise complex quadratic-root Stieltjes-kernel identity is checked by the local Lean kernel. | LEAN_CHECKED_LOCAL | Pointwise scalar identity under explicit hypotheses only; no measure-level integral, weak-limit, or Schur analytic theorem is formalized. Lean 4.37.1 / Mathlib 58f6e1a; axiom audit reports only propext, Classical.choice, Quot.sound. |
| RFT-GRAPH-ARTIN-LEAN-003 | The preliminary integer-barycentric Sierpiński vertex model has kernel-checked child-map and level invariants. | LEAN_CHECKED_LOCAL | Child maps are injective and level-preserving; any collision between two child images of level-m triples is forced to their named midpoint; every recursively defined level-m vertex has coordinate sum $2^m$. The source-index correspondence, edge/face uniqueness and partition, counts, and flux orientation remain open. Lean 4.37.1 / Mathlib 58f6e1a; source commit `1bba785`. |
| RFT-GRAPH-ARTIN-LEAN-004 | The recursive barycentric graph-edge family equals the union of all sides of its ordered leaf faces, and each face's distinguished flux edge belongs to the graph. | LEAN_CHECKED_LOCAL | Exact edge coverage only; pairwise disjoint face-edge sets, unique edge ownership, exact graph counts, source-index correspondence, and source edge orientation remain open. Lean 4.37.1 / Mathlib 58f6e1a; kernel-checked at `1f1adce`. |
| RFT-GRAPH-ARTIN-LEAN-005 | Every ordered leaf face in the recursive barycentric Sierpiński model has three pairwise distinct vertices and exactly three distinct sides. | LEAN_CHECKED_LOCAL | Per-face nondegeneracy and three-side cardinality only; cross-face disjointness, unique edge ownership, global V/E/F counts, and source-index/orientation correspondence remain open. Lean 4.37.1 / Mathlib 58f6e1a; kernel-checked at `96558e4`. |
| RFT-GRAPH-ARTIN-POLES-001 | The Q8/C4 graph-Artin pole measures converge weakly, have a sharpened support enclosure, and admit real/complex Schur-series Stieltjes transforms. | WRITTEN_PROOF | Exact pole orders and gap, weak-limit theorem, two-sided adjacency support bound, rational pole-transform formula, and differentiated Schur series for real $w>2+\sqrt3$ and all nonreal $w$, with explicit tails; exact support components and arithmetic interpretation remain open. |
| CRIT-001 | A criterion-by-criterion comparison has selected the first independent research target. | OPEN | Selection follows proof audit and reconstruction. |

## Required fields for every new claim

Every entry in data/claims.json must include:

- unique identifier;
- exact title;
- status from the vocabulary above;
- mathematical scope and assumptions;
- at least one source or a reason why no external source applies;
- immutable source revision for an external formalization;
- remaining obligations and next verification step.

Changing a status requires changing the source record and the evidence. A passing test of the registry is not a proof of a mathematical statement.
