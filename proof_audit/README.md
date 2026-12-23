# External Lean proof audit

This directory records the audit plan and the mapping of the published proof. The external proof source is a pinned, read-only artefact; it is not copied into this repository.

## Source and environment

See references/PINNED_SOURCES.md. The exact source is lsernau/grh-lean at commit 72fead102f663d5c7a407964a13dc0cf9d977207, in grh-compact, with Lean v4.35.0 and Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679.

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
