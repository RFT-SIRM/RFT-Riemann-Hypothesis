# OpenAI extended Riemann hypothesis formalization

## Pinned source

- Repository: [openai/math](https://github.com/openai/math)
- Commit: [0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1)
- Commit message: merge of the December 12, 2026 mathematics manuscripts and Lean formalizations
- Lean project: `lean/`
- Lean: `leanprover/lean4:v4.34.1`
- Mathlib: `d13f23b723b8a846827a245b89c10fc7d3f11612`
- Scope declaration: [lean/docs/384.md](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md)
- Manuscript: *The extended Riemann hypothesis for Dedekind zeta functions*, December 11, 2026
- Independent checking record: [Michael Rubinstein's checker page](https://mrubinst.github.io/openai-erh-lean-check/)
- Upstream license: Apache-2.0, verified from the pinned LICENSE.

## Stated scope

The pinned scope document says that the Lean development establishes:

1. For every number field (K), zeros of the analytically continued Dedekind zeta function (zeta_K(s)) in the open critical strip have real part (1/2).
2. The classical Riemann Hypothesis.
3. The generalized Riemann Hypothesis for primitive Dirichlet characters.
4. Meromorphic continuation, holomorphy in the open critical strip, and critical-line zero location for finite-order Hecke (L)-functions.
5. Meromorphic continuation and critical-strip zero/pole location for Artin (L)-functions attached to finite-dimensional complex representations of finite Galois groups.

The Hecke and Artin statements in the source allow omission of a finite set of Euler factors. The precise declarations and assumptions must be read from the pinned Lean source. This summary is a map, not a replacement for their types.

## Verification status

The independent checker page reports compilation and several proof-checking paths for the published artifact. These are external reports. **This repository has not yet built or replayed the pinned source.** Do not label it locally reproduced until a clean build and the declared checker sequence have been run and their logs archived.

## Relationship to the Alpöge/Sernau line

The OpenAI artifact is broader in its stated theorem envelope, notably including Dedekind zeta functions over number fields, Hecke (L)-functions, and Artin (L)-functions. It uses a distinct Lean and Mathlib environment.

No conclusion about mathematical independence follows merely from separate repositories, publication dates, authorship, or theorem names. The comparison task must inspect:

- definitions and normalization of the relevant zeta and (L)-functions;
- intermediate lemmas and imported Mathlib results;
- the exact dependency graph of the target theorems;
- common inputs and any proof material reused or reconstructed;
- the relation between classical RH and the generalized statements.

Until that comparison is complete, call these **two public formalization lines**, not two independent proofs.

## Reproduction checklist

- [ ] Checkout exactly commit `0a7d702ba75db81ba09de7600adeefcd637588c1`.
- [ ] Confirm `lean/lean-toolchain` is `leanprover/lean4:v4.34.1`.
- [ ] Confirm the manifest pins Mathlib to `d13f23b723b8a846827a245b89c10fc7d3f11612`.
- [ ] Read the target declarations and their dependency/import graph.
- [ ] Reproduce upstream build instructions in a suitably provisioned environment.
- [ ] Run theorem-specific axiom inspection and the documented independent checkers.
- [ ] Preserve logs, runtime, resource use, warnings, and checksums.
- [ ] Update the claim ledger only after the report is inspected.

Do not run this full build concurrently with the Alpöge/Sernau build. No source files are copied by this audit record.
