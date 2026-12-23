# Roadmap

The roadmap is acceptance-gated. Work proceeds in order unless a documented dependency justifies a parallel task.

## R0 — Research baseline and project integrity

**Status: completed at project bootstrap.**

- Fix the RH target and research charter.
- Record the official status snapshot and the published proof context.
- Pin the compact external Lean source and its toolchain/Mathlib revision.
- Record the RFT-SIRM contextual source revisions.
- Establish claim registry and lightweight project CI.

**Acceptance:** all core documents, source pins, registry tests, and relative links are consistent. The CI badge reports only project-integrity checks.

## R1 — Audit and independent reproduction of the external Lean proof lines

- Clone the pinned upstream repository into an external, non-committed working directory.
- Check out the exact source SHA.
- Build the compact edition with Lean v4.35.0 and the pinned Mathlib revision.
- Build the OpenAI extended artifact separately with Lean v4.34.1 and its pinned Mathlib revision.
- Compare the two proof dependency graphs without presuming mathematical independence.
- For Alpöge/Sernau, run PrintAxioms, Comparator, and the available independent kernel checks as documented by that upstream source.
- For OpenAI, run its documented theorem-specific axiom inspection and independent checker sequence; do not assume Alpöge's Comparator commands apply.
- Preserve commands, logs, checksums, resources, and any failures.

**Resource constraint:** the Alpöge/Sernau upstream README reports 24 GB RAM for its compact build and around 64 GB for its Comparator run. These figures apply to that artifact only. Do not infer the OpenAI artifact's resource requirements from them; measure and record its environment separately. Do not start the Alpöge/Sernau build on a standard GitHub-hosted runner or claim success from a workflow that cannot satisfy its requirements.

**Acceptance:** a reproducible report for the exact pinned source, with the status of every check explicit.

## R2 — Classical reconstruction

- Read the 15-step guide to the shortened proof.
- Reconstruct the reduction from RH to the one-sided inert-prime sum bound.
- Map every auxiliary definition and cited theorem.
- Reconstruct the main inequality and the central theorems A, B, and C.
- Compare the shorter argument against the longer zeta-only exposition and the original source.
- Maintain a dependency graph with all unresolved edges.

**Acceptance:** the full argument is navigable from RH to the central estimate and back. Any step still relying on a Lean proof is clearly identified.

## R3 — Equivalent-criterion comparison and target selection

- Complete the passports for Li, Weil, Nyman–Beurling, Robin, Lagarias, and prime counting.
- Compare the exact proof obligations and relevant existing literature.
- Identify one candidate target connected to an RFT-SIRM invariant by a plausible theorem-level bridge.
- Perform a novelty and dependency audit before beginning a long proof attempt.

**Acceptance:** one frozen target statement, a dependency map, a proof strategy, and explicit failure conditions.

## R4 — New theorem and formalization

- Write a complete classical proof first.
- Use exact symbolic/rational arithmetic for finite subclaims.
- Formalize the theorem with pinned Lean and Mathlib dependencies.
- Audit the theorem's axioms and imported assumptions.
- Add an independent certificate verifier if the proof includes generated finite data.

**Acceptance:** all proof obligations are closed; tests and formal checks pass; the claim ledger is updated with the exact theorem and revision.

## R5 — Independent mathematical assessment

- Produce a self-contained exposition.
- Compare the result with the published proof and relevant literature.
- Obtain independent mathematical scrutiny.
- Separate a new lemma, a partial RH-equivalent result, an alternative proof route, and a complete proof of RH.
- Only then decide whether a public research release is warranted.

**Acceptance:** the final statement does not exceed the theorem actually proved and independently checked.
