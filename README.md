<h1 align="center">RFT–Riemann Hypothesis</h1>
<p align="center">
  <sub>INDEPENDENT VERIFICATION / CLASSICAL RECONSTRUCTION / NEW RESEARCH</sub>
</p>

<p align="center">
  <a href="RH_STATEMENT.md"><img src="docs/badges/rh-target.svg?v=20261226-light" width="151" height="31" alt="EXACT RH TARGET: Statement and conventions"></a>&nbsp;&nbsp;
  <a href="proof_audit/FIVE_THEOREMS.md"><img src="docs/badges/alpoge-sernau.svg?v=20261226-light" width="151" height="31" alt="ALPÖGE / SERNAU: Five declarations mapped"></a>&nbsp;&nbsp;
  <a href="proof_audit/OPENAI_ERH.md"><img src="docs/badges/openai-extended-rh.svg?v=20261226-light" width="151" height="31" alt="OPENAI EXTENDED RH: Dedekind-zeta audit"></a>&nbsp;&nbsp;
  <a href="proof_audit/RECONSTRUCTION_STATUS.md"><img src="docs/badges/classical-reconstruction.svg?v=20261226-light" width="151" height="31" alt="CLASSICAL PROOF: Open obligations tracked"></a>&nbsp;&nbsp;
  <a href="criteria/README.md"><img src="docs/badges/equivalent-criteria.svg?v=20261226-light" width="151" height="31" alt="RH CRITERIA: Six formulations mapped"></a>
</p>

<p align="center">
  <a href="proof_audit/CYCLE_GREEN_PAIR_RECURSION.md"><img src="docs/badges/finite-graph-theorem.svg?v=20261226-light" width="151" height="31" alt="FINITE-GRAPH RESULT: All-level written proof"></a>&nbsp;&nbsp;
  <a href="proof_audit/BOUNDARY_SCHUR_RECURSION.md"><img src="docs/badges/boundary-schur.svg?v=20261226-light" width="151" height="31" alt="BOUNDARY SCHUR: Exact block recursion"></a>&nbsp;&nbsp;
  <a href="CLAIMS_AND_EVIDENCE.md"><img src="docs/badges/claims-evidence.svg?v=20261226-light" width="151" height="31" alt="CLAIMS &amp; EVIDENCE: Scope and status ledger"></a>&nbsp;&nbsp;
  <a href=".github/workflows/ci.yml"><img src="docs/badges/project-integrity.svg?v=20261226-light" width="151" height="31" alt="PROJECT INTEGRITY: Tests and regressions"></a>&nbsp;&nbsp;
  <a href="https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis/releases/tag/v0.2.0"><img src="docs/badges/release-0.2.0.svg?v=20261226-light" width="151" height="31" alt="RELEASE 0.2.0: Graph-Artin milestone"></a>
</p>

<p align="center"><strong>RFT-SIRM Research</strong></p>

This repository is an evidence-first research programme for the Riemann Hypothesis (RH). It has three connected objectives:

1. Independently reproduce and audit the published Lean formalizations.
2. Reconstruct their mathematical arguments in a transparent, classical form, with every dependency and proof obligation exposed.
3. Develop an independent RFT-SIRM line of research through exact invariants, equivalent RH criteria, and formally justified bridges to the zeta function or prime-counting functions.

The project does **not** claim to have proved RH. A computational pattern, spectral analogy, finite certificate, or result about a different operator family is not an RH proof.

## Computational platform and research provenance

The wider RFT-SIRM programme includes [ARITHION v0.2.1](https://github.com/RFT-SIRM/ARITHION/releases/tag/v0.2.1), a typed source-language and exact mathematical-computing toolkit. Its implemented components include exact rational and Gaussian-rational arithmetic, typed finite-dimensional algebra, proof-carrying rational-equality certificates, independent verification, selected Lean 4 formal models, explicit numerical semantics, and finite graph and operator libraries.

For this Riemann-Hypothesis snapshot, ARITHION is documented as related research infrastructure, not as a direct runtime dependency. The Riemann-specific scripts use pinned graph/operator sources and a separately tested Python workflow. The distinction, engine verification record, research chronology, and performance-measurement boundary are documented in [ENGINE_AND_RESEARCH_PROVENANCE.md](ENGINE_AND_RESEARCH_PROVENANCE.md).

## Exact finite-graph result — 24 December 2026

For the pinned index-oriented Sierpiński graph family, an all-level induction proves the following exact difference between the scalar cycle-space Gram eigenvalues of the non-commuting rank-two SU(2) connection and its commuting control:

```math
\lambda_m^{NC}-\lambda_m^{C}=\frac{2\cdot3^{m-1}+1}{36},\qquad m\ge1.
```

The proof reduces the result to three Green pairings of the graph Laplacian and accounts for the single copy-2 edge-orientation reversal. See [the complete Green-pair recursion](proof_audit/CYCLE_GREEN_PAIR_RECURSION.md) and the source-pinned [finite-level determinant audit](proof_audit/BOUNDARY_SCHUR_RECURSION.md).

This is a theorem about the infinitesimal coefficient on each finite graph in the specified family. Its status is **WRITTEN_PROOF**: it has not yet been checked by Lean or independently peer-reviewed. It does not establish a continuum limit, an identity with the Riemann zeta function, or the Riemann Hypothesis.

## Finite graph–Artin connection — 25 December 2026

At angle θ = π, the pinned non-commuting edge transports give the two-dimensional representation of the quaternion group Q₈. The commuting control is the direct sum of the two one-dimensional characters of C₄. These assignments define connected voltage covers of each finite Sierpiński graph.

For each finite level m, the twisted adjacency matrix gives the connection Laplacian

<p align="center">
  <strong>H<sub>m</sub>(π) = D<sub>m</sub> ⊗ I₂ − M<sub>ρ,m</sub>.</strong>
</p>

At u = 1, the Bass–Stark–Terras formula gives the graph-Artin determinant as the determinant of this finite-level connection Laplacian. The local-face spectral gap makes the determinant nonzero and fixes the leading Laurent coefficient.

The derivation is in [the finite graph-Artin bridge note](proof_audit/TWISTED_IHARA_ARTIN_BRIDGE.md). The [integer-quaternion verifier](computational/check_quaternion_voltage_cover.py) checks both voltage-cover groups and their connectedness through level 4.

This is a finite graph-theoretic L-function identity, not a number-field L-function or the Riemann zeta function. Its Euler factors are indexed by primitive graph cycles, not rational primes. The result does not prove RH.

## Graph-Artin poles under refinement

For every finite graph level:

- The Q₈ factor has a pole of order 3<sup>m+1</sup> − 3 at each of u = +1 and u = −1.
- Each individual C₄ character has pole order (3<sup>m+1</sup> − 3) / 2 at each of those points.
- Every other pole remains at distance at least 1/7 from both +1 and −1, uniformly in the graph level.

The normalized measures of the remaining poles converge weakly. Their limit is the quadratic-root push-forward of the unique limiting local spectral measure of the twisted adjacency operators. The root relation is

<p align="center">
  <strong>3u² − λu + 1 = 0.</strong>
</p>

The sharper certified enclosure for the limiting adjacency measure is

<p align="center">
  <strong>σ<sub>ρ</sub> ⊆ [−2 − √3, 2 + √3].</strong>
</p>

Consequently, the supports of the limiting non-universal pole measures are contained in

<p align="center">
  <strong>{u : |u| = 1/√3} ∪ [−a<sub>+</sub>, −a<sub>−</sub>] ∪ [a<sub>−</sub>, a<sub>+</sub>],</strong>
</p>

where

<p align="center">
  <strong>a<sub>±</sub> = (2 + √3 ± √(4√3 − 5)) / 6.</strong>
</p>

This is a containing set, not a claim that every point in it belongs to the support. The exact support components and an explicit density remain unknown.

The limiting measures also have the following moment data: their first and third complex moments are zero; their second moment tends to −1/9; and their mean logarithmic modulus tends to −½ log 3. The Q₈/C₄ fourth-moment difference is

<p align="center">
  <strong>−8(3<sup>m−1</sup> + 5) / (243(3<sup>m</sup> + 1)) → −8/729.</strong>
</p>

The adjacency Stieltjes transform is represented by the differentiated finite-dimensional Schur series for real w > 2 + √3 and for every non-real w, with explicit geometric remainder bounds. The pole-measure transform is

<p align="center">
  <strong>m<sub>μ</sub>(z) = 1/(2z) + ((3 − z<sup>−2</sup>) / 2) m<sub>σ</sub>(3z + 1/z).</strong>
</p>

See the [pole-distribution proof](proof_audit/GRAPH_ARTIN_POLE_DISTRIBUTION.md), [weak-limit proof](proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md), and [Stieltjes-transform derivation](proof_audit/GRAPH_ARTIN_STIELTJES.md).

The local Lean development currently checks algebraic identities and several exact graph-geometry slices. It proves child-map injectivity and level preservation, forces pairwise child-image collisions to their designated midpoint, and establishes exact edge coverage plus nondegeneracy of each ordered leaf face. It does not yet prove correspondence with the pinned index-ordered graph, uniqueness of edge ownership, the complete face-edge partition, exact global counts, or flux orientation. The graph-derived four-cycle recurrence, determinant-root moment identification, measure-level transform, and full graph-Artin/weak-limit/Schur arguments remain outside the current Lean formalization. See [LEAN_FORMALIZATION.md](docs/LEAN_FORMALIZATION.md).

## The mathematical target

For the meromorphic continuation of the Riemann zeta function, RH states that every nontrivial zero lies on the critical line:

<p align="center">
  <strong>ζ(ρ) = 0,&nbsp; 0 &lt; Re(ρ) &lt; 1</strong><br>
  <strong>⟹ Re(ρ) = ½</strong>
</p>

The exact statement, conventions, and the separate scope of Dirichlet (L)-function results are recorded in [RH_STATEMENT.md](RH_STATEMENT.md).

## Current mathematical context — 24 December 2026

A formal Lean proof of RH was announced by Levent Alpöge on 20 November 2026. On 21 November, the Lean FRO and Mathlib Initiative published a joint statement saying that they had checked the theorem statement, compilation, correspondence with Mathlib's RH statement, and the validity of the exported proof using multiple checkers. A shorter rewrite of the same five theorem statements was published on 25 November.

The short source is [lsernau/grh-lean](https://github.com/lsernau/grh-lean), pinned at commit [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207). Its compact edition specifies Lean v4.35.0 and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679`. It is treated as a read-only research artifact; its source files are not copied or modified here.

A community-maintained cleanup project, [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis), follows the same proof lineage. Its pinned December 21 snapshot is based on the readable edition at the exact Sernau commit above and uses Lean v4.38.0-rc2. This is maintenance of the Alpöge/Sernau proof, **not a third independent proof**.

The five declarations in that artifact are not five different RH conjectures. They are the RH statement, a zeta-zero formulation, and three Dirichlet (L)-function statements. Their exact types are mapped in [proof_audit/FIVE_THEOREMS.md](proof_audit/FIVE_THEOREMS.md).

A second public formalization line is pinned separately: the [OpenAI Math December 12, 2026 snapshot](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). Its scope includes RH, GRH for primitive Dirichlet characters, the extended RH for Dedekind zeta functions of number fields, and related Hecke and Artin L-function statements. It uses Lean v4.34.1 and Mathlib commit `d13f23b723b8a846827a245b89c10fc7d3f11612`, not the Alpöge/Sernau environment. An independent checking record is published [here](https://mrubinst.github.io/openai-erh-lean-check/). We do not assume that the two proof lines are mathematically independent; their dependency structures must be compared. See [proof_audit/OPENAI_ERH.md](proof_audit/OPENAI_ERH.md).

Its central route is a finite comparison: an off-line zero forces persistent excess in a Frobenius-weighted prime count; an arithmetic estimate bounds the normalized gain for every admissible family; a geometric construction makes the gain arbitrarily large for the same family. The contradiction establishes the critical-line statement. This is not the A/B/C proof spine of the Alpöge/Sernau source. The pinned theorem map, definitions, and Lean module links are in [the OpenAI proof audit](proof_audit/OPENAI_ERH.md).

The two public source trees are read-only references. Neither has been rebuilt by this repository at this checkpoint.

The Clay Mathematics Institute's RH page still lists the problem as **Active**. Its update dated 23 December 2026 describes the formal-proof announcement as historically significant and says that establishing rigorous human understanding remains a substantial task. Accordingly, this project distinguishes machine-checked formal validity from a complete human-readable reconstruction and from any recognition under the Millennium Prize process. See [CURRENT_STATUS.md](CURRENT_STATUS.md).

## Research architecture

| Area | Purpose |
|---|---|
| [Proof audit](proof_audit/README.md) | Reproduce the pinned source, map the five theorem declarations, audit axioms and dependencies. |
| [Classical reconstruction](proof_audit/RECONSTRUCTION_STATUS.md) | Rebuild the argument step by step, including the reduction to prime sums and the central theorems A, B and C. |
| [Equivalent criteria](criteria/README.md) | Compare Li, Weil, Nyman–Beurling, Robin/Lagarias, and prime-counting formulations with exact hypotheses. |
| [RFT-SIRM methodology](METHODOLOGY.md) | Define objects first, derive exact invariants, prove bridges, then formalize and independently verify. |
| [Computational platform and provenance](ENGINE_AND_RESEARCH_PROVENANCE.md) | ARITHION architecture, verification record, research lineage, direct-dependency boundary, and performance/energy status. |
| [Claims and evidence](CLAIMS_AND_EVIDENCE.md) | Maintain a claim-by-claim record with evidence status, source revision, and open obligations. |
| [Open problems](OPEN_PROBLEMS.md) | Keep unresolved mathematical and engineering questions explicit. |
| [Roadmap](ROADMAP.md) | Work through acceptance-gated research stages. |
| [Session plan](docs/SESSION_PLAN.md) | Small, sequential sessions with one measurable deliverable per session. |
| [Build readiness](docs/RESOURCE_AUDIT.md) | Actual execution limits and go/no-go decisions for the pinned Lean projects. |
| [Dependency comparison](proof_audit/DEPENDENCY_COMPARISON.md) | Static comparison of theorem targets, proof architectures, and pinned libraries; independence not yet established. |
| [RFT portfolio bridge audit](proof_audit/RFT_PORTFOLIO_BRIDGE_AUDIT.md) | Exact portfolio results, missing RH bridges, and a cautious spectral-zeta research candidate. |

## Evidence rules

- A theorem about one graph, operator, or model does not transfer to another without a proved map.
- Imported results retain their source repository, exact commit, declaration name, and assumptions.
- Exact finite computations are certificates for finite claims only; numerical experiments are not universal proofs.
- Every conjecture, failed approach, and negative result remains traceable in the claim ledger.
- No new result is called a proof until its complete logical chain is stated, checked, and reproducible.

The research rules are set out in [CHARTER.md](CHARTER.md) and the operating protocol in [METHODOLOGY.md](METHODOLOGY.md).

## RFT-SIRM research programme

RFT means **Resonant Field Theory**; SIRM means **Synthetic Intelligence Reasoning Model**. These names identify the wider research programme. They are not assumptions in RH and do not create a mathematical connection to zeta by themselves.

This project uses the wider RFT-SIRM portfolio as methodological context, not as a source of RH conclusions:

- [Evgeny-Theorem](https://github.com/RFT-SIRM/Evgeny-Theorem) — exact trace-moment identities for specified SU(2)-connected Sierpiński operators, including Lean-checked results.
- [Phi-Genesis](https://github.com/RFT-SIRM/Phi-Genesis) — Schur recursion and formal spectral convergence results for a distinct signed-graph operator family.
- [RFT-Cosmology-Genesis](https://github.com/RFT-SIRM/RFT-Cosmology-Genesis) — exact scalar spectral invariant and separately scoped phenomenological research.
- [General-Field-Theory](https://github.com/RFT-SIRM/General-Field-Theory) — graph field models and effective-action trace defects, with distinct local Lean, written-proof, and exact-certificate boundaries.
- [ARITHION v0.2.1](https://github.com/RFT-SIRM/ARITHION/releases/tag/v0.2.1) — the programme's typed source-language and exact mathematical-computing platform, with proof-carrying certificates, independent verification, selected Lean formalizations, numerical semantics, and finite operator libraries.
- [Evgeny's Theory of Everything](https://github.com/RFT-SIRM/Evgeny-s-Theory-of-Everything) — synthesis and claim/evidence ledger.
- [UltraCore-RFT](https://github.com/RFT-SIRM/UltraCore-RFT) — portfolio navigation and research evidence hub.

The exact contextual revisions inspected for this project are recorded in [references/PROGRAMME_SOURCE_PINS.md](references/PROGRAMME_SOURCE_PINS.md). None of these projects is treated as proving RH.

## Getting started

Start each new work session with [docs/NEXT_SESSION.md](docs/NEXT_SESSION.md) and follow the [session plan](docs/SESSION_PLAN.md), then:

1. Read [CURRENT_STATUS.md](CURRENT_STATUS.md) and [CHARTER.md](CHARTER.md).
2. Read the precise target in [RH_STATEMENT.md](RH_STATEMENT.md).
3. Follow the pinned source and reproduction plan in [references/PINNED_SOURCES.md](references/PINNED_SOURCES.md) and [proof_audit/README.md](proof_audit/README.md).
4. Consult [ROADMAP.md](ROADMAP.md) before starting a new proof or computation.

The external Lean reproductions are deliberately not part of ordinary CI: the pinned Alpöge/Sernau compact build reports a requirement of roughly 24 GB RAM, and its Comparator run requires substantially more; the pinned OpenAI Math environment also requires its own separately provisioned Lean/Lake setup. Standard hosted runners must not be used to imply either external reproduction passed. The current CI validates the claims registry and local links, runs the project tests, checks the pinned Sierpiński operator source, and executes the Schur, high-precision small-angle, DLSF, and Green-pair regression scripts. These checks do not certify RH or a continuum zero-angle/refinement limit.

## Authorship and license

**Evgeny Zaprudnov** · RFT-SIRM Research  
ORCID: [0009-0007-8052-390X](https://orcid.org/0009-0007-8052-390X)

Original material in this repository is licensed under the [Apache License 2.0](LICENSE). This license does not relicense external repositories, cited papers, Mathlib, or the pinned Lean proof artifact. See [NOTICE](NOTICE) for provenance boundaries.
