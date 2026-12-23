# RFT-Riemann-Hypothesis — continuation handoff

**Snapshot date:** 23 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Riemann-Hypothesis  
**Owner:** RFT-SIRM  
**Research author:** Evgeny Zaprudnov  
**ORCID:** https://orcid.org/0009-0007-8052-390X

## Start here

Before doing any work, inspect the live repository state:

1. Read the current default branch and HEAD SHA from GitHub.
2. Check the latest Actions run against that exact HEAD.
3. Read README.md, CURRENT_STATUS.md, ROADMAP.md, CLAIMS_AND_EVIDENCE.md, and OPEN_PROBLEMS.md.
4. Check the exact pinned upstream source before making statements about its current contents.
5. Change only what is justified by the current source and an identified open problem.

Do not assume that this snapshot remains the latest state after a future session.

## Bootstrap state

The initial repository scaffold was committed on 23 December 2026.

- Initial README commit: 3093fc00a87ac1a31d06e979d91e62b16121cd6b.
- Main research-scaffold commit at handoff creation: cc61df735680126a795dc387f96697993f51a466.
- GitHub's default branch at handoff creation: Основной.
- Only one branch existed at handoff creation.
- GitHub Actions run 51364929859 completed successfully on the scaffold commit.
- That CI run checks repository integrity only: JSON registry, immutable SHA pins, required files, relative Markdown links, and five Python unit tests.
- It does not compile Lean, reproduce RH, or certify a mathematical theorem.

If the repository has advanced since this snapshot, use the live HEAD and latest Actions result rather than treating the hashes above as current.

## Research state

- Phase R0 in ROADMAP.md is complete: RH target, source status snapshot, external source pin, portfolio context pins, evidence ledger, criteria passports, and project integrity CI exist.
- Phase R1 has not been run. The external compact Lean source has not been independently built by this repository.
- No local Lean theorem about RH is claimed.
- No RFT-SIRM proof of RH is claimed.
- No theorem linking the current RFT-SIRM operator families to the nontrivial zeros of zeta is claimed.
- No numerical RH experiment has been claimed.
- No GitHub Release, DOI, or Zenodo record has been created.

## External proof source A: Alpöge/Sernau

The read-only external source is:

- Repository: lsernau/grh-lean
- Commit: 72fead102f663d5c7a407964a13dc0cf9d977207
- Directory: grh-compact
- Lean: leanprover/lean4:v4.35.0
- Mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679

Do not copy or modify the upstream proof tree. Its README reports approximately 24 GB RAM for the compact build and approximately 64 GB for Comparator. Do not dispatch the full build to an ordinary GitHub-hosted runner. R1 requires a suitably provisioned environment and a report containing exact commands, logs, resource use, theorem statements, and axiom audit.

## Second pinned external proof source

The OpenAI Math extended formalization is also tracked, separately from Alpöge/Sernau:

- Repository: openai/math
- Commit: 0a7d702ba75db81ba09de7600adeefcd637588c1
- Lean project: lean/
- Lean: leanprover/lean4:v4.34.1
- Mathlib: d13f23b723b8a846827a245b89c10fc7d3f11612
- Scope: lean/docs/384.md
- Independent checker record: https://mrubinst.github.io/openai-erh-lean-check/
- Upstream license: Apache-2.0
- Local reproduction status: NOT RUN

Keep this workspace separate from the Alpöge/Sernau project. Compare declarations and dependency graphs before claiming the proof lines are mathematically independent. The detailed audit map is proof_audit/OPENAI_ERH.md.

## RFT-SIRM portfolio context

The seven inspected repository revisions are recorded in references/PROGRAMME_SOURCE_PINS.md and data/source-pins.json. They are context-only pins, not mathematical dependencies.

The core method is:

- definitions before claims;
- explicit domains, quantifiers, normalizations, and assumptions;
- imported theorem plus exact SHA and declaration;
- no result transfer between unlike operator families without a proved bridge;
- exact finite certificate distinct from a universal theorem;
- numerical reproduction distinct from proof;
- negative results and open obligations remain recorded.

## Project architecture

- README.md — public overview and navigation.
- CHARTER.md — scope and research rules.
- RH_STATEMENT.md — mathematical target and conventions.
- CURRENT_STATUS.md — dated external and RFT-SIRM status.
- METHODOLOGY.md and RESEARCH_PROGRAM.md — research pipeline and two-track programme.
- proof_audit/ — external theorem map and classical reconstruction status.
- criteria/ — Li, Weil, Nyman–Beurling, Robin, Lagarias, and prime-counting criteria.
- CLAIMS_AND_EVIDENCE.md and data/claims.json — human and machine-readable evidence ledger.
- OPEN_PROBLEMS.md and ROADMAP.md — acceptance-gated work.
- references/ — primary literature and immutable source pins.
- formalization/ — deliberately uninitialized until the first valid local theorem is selected.
- computational/ — reserved; no RH computations claimed.
- scripts/ and tests/ — project integrity checks only.

## Rules for the next session

1. Do not start another workstream before the current acceptance gate is closed.
2. Do not start multiple expensive CI jobs simultaneously.
3. Do not create a PR or branch automatically. Work on the existing default branch unless a branch is justified and explicitly described.
4. Do not add fake Lean files, placeholders, speculative theorem declarations, or an empty Lake project merely to create a green badge.
5. Do not mark R1 complete unless the external source is built at the exact pinned SHA and the report is committed.
6. Do not mark a human reconstruction complete from a proof outline or a list of Lean declarations.
7. Do not turn the existing RFT-SIRM spectral results into zeta statements without a proved mathematical map.
8. Do not add Zenodo or DOI metadata until an actual release is prepared.
9. Keep the ORCID author record exactly as given in CITATION.cff.
10. Update CURRENT_STATUS.md, the claim ledger, and this handoff when evidence changes.

## Suggested GitHub About description

The repository metadata Description was still empty at handoff creation. Suggested value:

Evidence-first research programme for independent verification, mathematical reconstruction, and new research on the Riemann Hypothesis.

The GitHub repository metadata field was not changed by the GitHub file-editing connection; this sentence is ready to paste into About → Description.
