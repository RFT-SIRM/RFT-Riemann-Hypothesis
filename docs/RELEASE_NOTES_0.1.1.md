# RFT–Riemann Hypothesis 0.1.1

**Release date:** 24 December 2026  
**Release type:** documentation, provenance, and archive-metadata patch  
**License:** Apache-2.0 for original repository material

## Purpose of this revision

Version 0.1.1 makes the research provenance and computational-platform relationship explicit. It adds a dedicated account of ARITHION, distinguishes the external RH formalizations from original RFT-SIRM work, records the current verification evidence, and provides Zenodo metadata aligned with the citation file.

This is a documentation and metadata revision. It does not change the mathematical statement, numerical algorithms, or proof status of the v0.1.0 research result.

## Computational platform

The wider RFT-SIRM programme includes [ARITHION v0.2.1](https://github.com/RFT-SIRM/ARITHION/releases/tag/v0.2.1), a typed source-language and exact mathematical-computing toolkit. Its implemented scope includes exact Q and Q(i) arithmetic, typed finite-dimensional linear algebra, recursive tensor structures, proof-carrying rational-equality certificates, independent certificate verification, selected Lean 4 models, exact rational intervals, an explicit finite binary floating-point model, finite graph and simplicial libraries, SU(2) connections, Schur complements, boundary response, and recursive operator gluing.

The inspected ARITHION `main` revision is `2e835b2bcf941ed629d68df189263b55a77d8739`; the v0.2.1 release tag points to `57f6454d4caecd32f795beae703561c881d8bdf8`. The inspected main revision is two documentation commits ahead of the tag. Its successful CI run completed Python 3.11 and 3.13 jobs with 433 tests each, plus a Lean build, generated certificate-fixture checks, and AxiomAudit.

The Riemann-Hypothesis repository is a related RFT-SIRM research application, not an ARITHION runtime-dependent package in this snapshot. Its scripts use pinned graph/operator sources and their own reproducible Python workflow. No claim is made that ARITHION executed or formally certified the Riemann-specific computations. A direct engine integration is a future engineering task and is recorded as such.

## External formalization provenance

The repository audits, but does not claim authorship of, external work:

- the Alpöge Lean proof announcement and the Lean FRO/Mathlib Initiative checking statement from November 2026;
- the pinned shorter [lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) source;
- the community maintenance line based on the same Alpöge/Sernau proof;
- the separate [OpenAI Math snapshot](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) from 12 December 2026.

The exact source revisions, Lean toolchains, Mathlib pins, and evidence boundaries remain in `data/source-pins.json` and `proof_audit/`. The external source trees have not been rebuilt by this repository's ordinary CI.

## Original RFT-SIRM finite-graph result

For the pinned index-oriented Sierpiński graph family, the written all-level Green-pair induction establishes:

```math
\boxed{\lambda_m^{NC}-\lambda_m^C=\frac{2\cdot3^{m-1}+1}{36},\qquad m\ge1.}
```

The proof accounts for the unique colour-1 edge-orientation reversal in the third copy and the additional one-dimensional macro-cycle created by recursive three-copy gluing. The graph and SU(2) conventions are pinned to Evgeny-Theorem commit `f3f0442c2070d938d72a7487260d1a50784ab687`; the three-copy gluing and orientation argument are pinned to General-Field-Theory commit `cb553d701feac8cbeab3ddbe49dc77fb6f0be82b`.

The induction is classified as **WRITTEN_PROOF**. The regression checks use exact rational arithmetic through level 4 and independent floating-point calculations through level 6. The theorem has not yet been Lean-checked or independently peer-reviewed. It does not establish an infinite-refinement/zero-angle interchange, a zeta or L-function identity, or an RH-equivalent criterion.

## Verification of this repository

The v0.1.0 repository workflow passed at commit `eb78ae387083e1f53dbea2c9952c1e590fae4701` in run [51453357404](https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis/actions/runs/51453357404). It validated the claims registry, source pins and links, ran the Python unit tests, checked the pinned graph/operator source, and completed the boundary Schur, high-precision small-angle, DLSF determinant, and Green-pair regression steps.

Version 0.1.1 changes documentation and metadata only; the workflow is run again on the new commit before the v0.1.1 tag is prepared.

## Performance and energy boundary

ARITHION's current benchmark harness times exact rational, rational-interval, and binary-floating workloads separately. It does not yet provide a controlled comparison against another engine, a published speed-up factor, peak-memory comparison, or measured wattage/energy. No speed or power-efficiency claim is made. A reproducible, same-machine benchmark protocol is required before such figures can be published.

## Scope statement

This release does not claim to prove the Riemann Hypothesis. It distinguishes external formally checked work, original RFT-SIRM written proofs, exact finite certificates, numerical diagnostics, and open mathematical obligations.
