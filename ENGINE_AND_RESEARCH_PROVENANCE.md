# RFT-SIRM Computational Platform and Research Provenance

**Snapshot:** 24 December 2026  
**Research repository:** [RFT-SIRM/RFT-Riemann-Hypothesis](https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis)  
**Associated computational platform:** [ARITHION v0.2.1](https://github.com/RFT-SIRM/ARITHION/releases/tag/v0.2.1)

## 1. Purpose and scope

This document records how the Riemann-Hypothesis research repository fits into the wider RFT-SIRM research programme, what the ARITHION computational platform actually implements, which parts have been checked, and where the current evidence stops.

The programme has two related but distinct outputs:

1. **ARITHION** is the general-purpose typed source-language and exact mathematical-computing project. It supplies a reusable computational architecture and selected proof-checking and Lean formalization components.
2. **RFT–Riemann Hypothesis** is a mathematical research repository. It audits external formalizations, reconstructs their proof obligations, compares classical RH criteria, and develops a separate finite-graph spectral result.

The repositories share research provenance and methodology. This does not mean that every research calculation is executed by the ARITHION runtime, or that a theorem in one repository automatically transfers to another.

## 2. ARITHION: the computational platform

[ARITHION](https://github.com/RFT-SIRM/ARITHION) is described by its source repository as a typed source language and exact mathematical computing toolkit. The v0.2.1 release documents the M0–M5 implementation scope.

### Mathematical representation and exact computation

The implemented Python core includes:

- exact rational arithmetic over Q and Gaussian-rational arithmetic over Q(i);
- finite indices, dimension-checked vectors and matrices, block matrices, and matrix-backed linear maps;
- recursive tensor-factor structures, Kronecker products, and explicit associator, symmetry, and unitor maps;
- typed expressions, canonical serialization, and type checking before exact evaluation;
- finite graph and simplicial-complex models, finite-group checks, exact SU(2) matrices, graph gauge connections, path holonomy, and finite gauge-covariance checks;
- exact matrix inversion over Q or Q(i), Schur complements, graph-local operators, boundary response, and recursive additive operator gluing.

These are executable finite mathematical models. Their exactness concerns the finite operations and representations implemented; it does not turn every computed statement into a theorem about all graph levels or a continuum model.

### Proof artifacts and formal semantics

ARITHION contains two separately versioned rational-equality proof-checking fragments, portable proof-object formats, and an independently implemented Fraction-based verifier for the conditional v0.2 format. The v0.2 verifier retains the ordered assumption context: a result under non-empty assumptions is conditional, and the kernel does not prove those assumptions or establish that the context is consistent.

The Lean 4 development formalizes selected properties of the rational-equality systems, source parsing and resolution models, decoded certificate structures, typing, and source-to-core evaluation simulation. These are theorems about the specified Lean models and accepted decoded representations. They do not establish universal correctness of the complete Python parser, compiler, serializer, or runtime.

The trust boundary is deliberate:

- Q and Q(i) field laws are marked **ASSUMED** in the executable algebraic profiles.
- Exact finite tensor-coherence checks are **FINITE_TESTED**, not universal theorems for every tensor space.
- SHA-256 digests protect certificate contents against accidental alteration; they are not signatures and do not establish mathematical truth.
- The v0.2 proof kernel checks derivations relative to the supplied assumptions; it does not discharge those assumptions.
- AxiomAudit reports the actual dependencies of the selected Lean theorems. Some use `propext`, `Classical.choice`, and `Quot.sound`; others use subsets of these. The formalization is therefore not described as axiom-free.

### Numerical semantics and optimization

The numerical layer keeps different arithmetic models separate:

- rational intervals use exact rational endpoints and calculate enclosing interval bounds;
- a software binary floating-point model makes precision, exponent range, and rounding mode explicit, including subnormals and gradual underflow;
- certified constant folding is restricted to supported closed rational and Gaussian-rational additions and multiplications, with replayable local rewrite certificates.

The binary floating-point implementation is a finite software model, not a claim of complete IEEE 754 conformance. Approximate values are not silently coerced into the exact typed core.

### Runtime and implementation boundary

The current implementation is Python-based and CPU-only. The architecture and source code document no GPU or distributed backend, no native optimizing compiler, and no general PDE or continuum gauge-theory solver. These are outside the v0.2.1 implementation scope.

## 3. ARITHION verification record

The ARITHION v0.2.1 release is at tag commit:

`57f6454d4caecd32f795beae703561c881d8bdf8`.

The inspected `main` branch is now at:

`46788dfe7b46ef32c664b3f810aaae93aca19353`.

It is eight commits ahead of the v0.2.1 release. The release-to-main comparison reports changes only to `README.md`, `docs/NEXT_SESSION.md`, and the added documentation badge SVGs; the Python implementation and Lean formalization are unchanged from the pinned release. The historical CI run below is tied to commit `2e835b2bcf941ed629d68df189263b55a77d8739`, not the newer documentation-only main head.

**Successful CI run:** [ARITHION run 51291869845](https://github.com/RFT-SIRM/ARITHION/actions/runs/51291869845).

The run completed three successful jobs:

- Python 3.11: 433 unit tests passed; source/example compilation and exact examples completed.
- Python 3.13: 433 unit tests passed; source/example compilation and exact examples completed.
- Lean: the formalization build completed successfully across 16 build jobs; generated resolver, source-program, lexer, and parser certificate fixtures were checked; AxiomAudit completed.

The release changelog records eleven exact executable examples. The Lean job's AxiomAudit output is retained as part of the verification boundary and includes the declared classical and quotient-related dependencies. A green workflow means these specified checks passed at the pinned revision; it is not a universal proof of the Python implementation or of arbitrary mathematical claims.

## 4. How this Riemann-Hypothesis repository relates to ARITHION

The Riemann-Hypothesis project is part of the same RFT-SIRM research programme. Its earlier source snapshot recorded ARITHION as associated platform infrastructure, not as a direct package dependency. The current branch now adds a deliberately narrow, pinned CI integration while preserving that runtime distinction.

The Riemann-specific graph and SU(2) conventions remain frozen to [Evgeny-Theorem at commit f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/tree/f3f0442c2070d938d72a7487260d1a50784ab687). The three-copy gluing and copy-2 orientation argument remain pinned to [General-Field-Theory at commit cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/tree/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b). The finite-angle determinant expansion is checked against the cited work of Kassel and Lévy, [arXiv:2610.16963](https://arxiv.org/abs/2610.16963).

**New direct CI use:** `proof_audit/check_arithion_exact_schur.py` installs the immutable ARITHION v0.2.1 source release and independently reconstructs the finite graph operator over Q(i). It evaluates the six-dimensional corner and eight-dimensional augmented Schur responses directly at level 1, applies the written three-copy recursion including the single copy-2 edge flip and glue spectral-shift correction, and compares the exact level-2 responses entry by entry with a fresh full-matrix calculation. It runs for both the non-commuting face-axis connection and the fixed-axis commuting control, at `cos(theta/2)=3/5`, `sin(theta/2)=4/5`, and `z=-1`. It also checks exact gauge covariance and non-commutation of the x/y rotations. The mathematical and trust boundaries are in [ARITHION_INTEGRATION.md](docs/ARITHION_INTEGRATION.md).

The existing NumPy 1.26.4 / mpmath 1.3.0 scripts remain a separate floating-point regression layer. The ARITHION package is installed only in CI; no research script, financial application, or production runtime links to it. The new exact calculation is a finite regression of the written Schur recursion, not an all-level Lean theorem, a continuum limit, a spectral-zeta identity, or an RH proof. The integration is pinned to ARITHION v0.2.1 at `57f6454d4caecd32f795beae703561c881d8bdf8`.

## 5. External RH formalizations and original RFT-SIRM work

The repository keeps external mathematical work separate from its own contributions.

### External formalization line

- Levent Alpöge announced a Lean formal proof of RH on 20 November 2026. The Lean FRO and Mathlib Initiative published a joint checking statement on 21 November.
- The shorter [lsernau/grh-lean artifact](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) was pinned at commit `72fead102f663d5c7a407964a13dc0cf9d977207`, with Lean v4.35.0 and its own pinned Mathlib revision. It is treated as read-only.
- The [leanprover-community maintenance repository](https://github.com/leanprover-community/riemann-hypothesis/tree/cd181234705059a5719c24808d66945e79a23cab) follows the same Alpöge/Sernau proof lineage. It is not counted as an independent third proof.
- A separate [OpenAI Math snapshot](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1), committed on 12 December 2026, contains a distinct extended RH formalization scope and is pinned separately.

These are external sources. This repository maps their statements, dependencies, and reconstruction obligations; it does not claim authorship of those formal proofs. Neither external source tree is reported as rebuilt locally by the RFT-Riemann-Hypothesis CI.

### Original finite-graph result

For the pinned index-oriented Sierpiński graph family, the RFT-SIRM research line contains a written all-level Green-pair induction for the infinitesimal cycle-space Gram eigenvalue difference:

**λₘ(NC) − λₘ(C) = (2 × 3^(m−1) + 1) / 36, for every integer m ≥ 1.**

The proof accounts for the unique colour-1 edge-orientation reversal in the third copy and for the additional one-dimensional macro-cycle created by three-copy gluing. The exact proof is in [proof_audit/CYCLE_GREEN_PAIR_RECURSION.md](proof_audit/CYCLE_GREEN_PAIR_RECURSION.md).

The regression script checks exact rational data through level 4 and independent floating-point data through level 6. The finite-angle determinant work is separately recorded in [proof_audit/BOUNDARY_SCHUR_RECURSION.md](proof_audit/BOUNDARY_SCHUR_RECURSION.md).

The all-level identity is classified as **WRITTEN_PROOF**. It is not Lean-checked or independently peer-reviewed. The finite-graph result does not establish a continuum limit, a zeta or L-function identity, a prime-counting identity, or a bridge to an RH-equivalent criterion.

## 6. Performance and energy: what is and is not measured

ARITHION contains a benchmark harness in `benchmarks/arithmetic_models.py`. It times three separate workloads: exact rational arithmetic, exact rational-interval arithmetic, and the explicit binary floating-point model. The default workload is 1,000 iterations and the harness uses `perf_counter`.

This harness is a measurement utility, not a comparative performance study. The source repository does not publish a controlled baseline against another mathematical engine, a fixed cross-platform benchmark suite, peak-memory results, or measured CPU energy consumption. CI does not impose a timing threshold. No speed-up factor, wattage, energy saving, or power-efficiency claim is therefore made in this release.

A defensible performance report requires the same mathematical workload and correctness target on each implementation, pinned software versions, a named machine and operating system, warm-up and repeated runs, reported medians and dispersion, peak memory, and energy measurement from a documented hardware counter or external meter. Exact and approximate arithmetic must be compared under an explicit accuracy contract. Until such a report exists, performance and energy advantages remain **unmeasured**, not established.

## 7. Research status

This release records the current platform, its verified implementation scope, external source provenance, and an original finite-graph result. It is a research snapshot, not a claim that the Riemann Hypothesis has been solved by RFT-SIRM or by ARITHION.

The outstanding work remains explicit: reproduce the external Lean developments in their pinned environments; complete the classical reconstruction; independently review or formalize the finite-graph induction; establish a genuine theorem-level bridge to zeta or L-function data; and integrate ARITHION directly into the Riemann-specific computation pipeline before describing this repository as engine-executed.
