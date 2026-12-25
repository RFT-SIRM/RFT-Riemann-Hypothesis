# External Lean proof audit

This directory records the audit plan and the mapping of the published proof. The external proof sources are pinned, read-only artefacts; neither proof source is copied into this repository.

## Source and environment

See references/PINNED_SOURCES.md. The exact source is lsernau/grh-lean at commit 72fead102f663d5c7a407964a13dc0cf9d977207, in grh-compact, with Lean v4.35.0 and Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Two separate source environments

This project tracks two external source lines, pinned in [references/PINNED_SOURCES.md](../references/PINNED_SOURCES.md):

- Alpöge/Sernau compact artifact: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- OpenAI extended artifact: `openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Its scope is summarized in [OPENAI_ERH.md](OPENAI_ERH.md).

Do not combine their Lake projects or manifests. Do not assume that different repositories or theorem names make the proof lines mathematically independent. Compare definitions, imported theorems, and dependency graphs before making that claim.

## Reproduction procedure

Use a dedicated machine with the resources stated by the upstream README. Do not assume a normal hosted CI runner is adequate.

~~~bash
git clone https://github.com/lsernau/grh-lean.git external/grh-lean
git -C external/grh-lean checkout 72fead102f663d5c7a407964a13dc0cf9d977207
cd external/grh-lean/grh-compact
test "$(git -C ../ rev-parse HEAD)" = "72fead102f663d5c7a407964a13dc0cf9d977207"
cat lean-toolchain
grep -n "56a005855ea17e0b0958f73ec801ae140b0a1679" lake-manifest.json
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
~~~

The exact Comparator invocation and independent checker sequence must be copied from the pinned source's instructions and verification records when R1 is executed. Do not guess a command or claim a check ran when it did not.

## Audit checklist

- [ ] Confirm the repository HEAD matches the pinned SHA.
- [ ] Confirm the compact toolchain and Mathlib manifest match the pin.
- [ ] Read src/Statements.lean and verify that it imports only the stated Mathlib base.
- [ ] Read the declarations in src/Main.lean and map the five theorem declarations.
- [ ] Run a clean lake build.
- [ ] Capture the output of scripts/PrintAxioms.lean.
- [ ] Check that all local proof files compile and inspect any warnings or linter output.
- [ ] Run Comparator using the pinned supported configuration.
- [ ] Repeat the proof export through Lean's kernel and the available independent kernels.
- [ ] Preserve the complete logs and checksums.
- [ ] Record machine resources and elapsed time.
- [ ] Update the claims ledger only after all reports have been inspected.

## Audit boundary

A successful build confirms that Lean accepts the development in the pinned environment. It does not by itself supply a classical explanation of every imported theorem or a concise human-readable proof. Those are separate reconstruction tasks tracked in RECONSTRUCTION_STATUS.md.


## Classical reconstruction

- [Theorem A — short forms](THEOREM_A_RECONSTRUCTION.md): exact statement, admissible hypotheses, spanning/size/index proof architecture, and itemized classical obligations. S9 is complete at the itemized-obligation level; this is not a human-reconstructed proof.

- [Theorem B — enough forms](THEOREM_B_RECONSTRUCTION.md): exact near-spanning statement, spread/second-moment proof map, greedy selection, and itemized classical obligations. S10 is complete at the itemized-obligation level; this is not a human-reconstructed proof.

- [Theorem C — integral forms are long](THEOREM_C_RECONSTRUCTION.md): exact covolume inequality, opposing height bounds, Selmer/crude-row inputs, volume factorization, and itemized classical obligations. S11 is complete at the itemized-obligation level; this is not a human-reconstructed proof.

- [Prime-sum deduction and final RH implication](PRIME_SUM_DEDUCTION_RECONSTRUCTION.md): exact primeError normalization, main inequality, one-sided bound, Landau criterion, quadratic-twist input, and final zeta reduction. S12 is complete at the itemized-obligation level; classical inputs remain open.


- [Fixed-positive-mass spectral limit and heat-kernel representation](FIXED_MASS_SPECTRAL_LIMIT.md): weak convergence of the two empirical spectral measures and an all-mu-positive heat/log-determinant/resolvent limit derived from the pinned GFT all-order recurrence. Written-proof boundary and the still-open small-mass/RH bridge are explicit.


- [Magnetic spectral-decimation compatibility audit](MAGNETIC_DECIMATION_COMPATIBILITY.md): exact orientation profile of the current Abelian control, a gauge-invariant non-Abelian obstruction, and exact finite symbolic fourth-trace comparisons. Includes a reproducible SymPy script.


- [Boundary Schur recursion for the actual SU(2) connection](BOUNDARY_SCHUR_RECURSION.md): exact 6-by-6 / 8-by-8 response recursion with the copy-2 edge flip and glue spectral-shift correction; includes a source-pinned regression script.

- [All-level Green-pair recursion](CYCLE_GREEN_PAIR_RECURSION.md): exact classical induction for the infinitesimal Gram difference at every finite refinement level; written-proof status and RH boundary are explicit.

- [Weak limit of the Q8/C4 graph-Artin poles](GRAPH_ARTIN_WEAK_LIMIT.md): local weak convergence of the twisted adjacency spectral measures, finite-rank boundary-resolvent comparison, and a unique weak-limit theorem for the non-universal Bass-polynomial roots.

- [Stieltjes transform of the Q8/C4 graph-Artin limits](GRAPH_ARTIN_STIELTJES.md): the exact transform is obtained by differentiating the finite-dimensional Dirichlet/Schur log-determinant series; includes a uniform derivative-tail bound and the rational transform formula for the pole measure.

- [Lean formalization scope](../docs/LEAN_FORMALIZATION.md): current kernel-checked algebraic subresults and the remaining graph, spectral, measure, and Schur formalization gates.

- §8 now derives scalar interior Dirichlet-determinant recurrences and reconstructs the full finite-graph determinant from the 6-by-6 boundary response.
