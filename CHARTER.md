# Research charter

## Purpose

Build a rigorous, reproducible research programme around the Riemann Hypothesis. The programme has two distinct tracks:

1. Audit and understand the strongest published formal proof available at the pinned source revision.
2. Develop independent mathematics under the RFT-SIRM methodology, without borrowing conclusions from unrelated operator models.

This repository does not claim that RFT-SIRM has proved RH.

## Scope

In scope:

- The Riemann zeta function and its nontrivial zeros.
- The five theorem declarations in the pinned short Lean development, including the associated Dirichlet L-function statements.
- Classical mathematical reconstruction of the published proof.
- Equivalent criteria for RH, with precise domains, normalizations, and quantifiers.
- Exact arithmetic, finite certificates, numerical diagnostics, and Lean formalization, each with an explicit evidence boundary.
- Possible RFT-SIRM invariants only when a theorem-level map to a zeta, L-function, or prime-counting object is supplied.

Out of scope until a derivation exists:

- Claims that a Sierpiński-graph spectrum is the zeta-zero spectrum.
- Claims that a graph trace identity, a cosmological invariant, or a field-theory result implies RH.
- Any physical or metaphysical interpretation of RH.
- Repackaging the external Lean proof as an original RFT-SIRM result.

## Rules

1. **Definitions before results.** Every object is defined with its domain, codomain, normalization, conventions, and assumptions before claims are made about it.
2. **Every claim has a status.** Use the vocabulary in CLAIMS_AND_EVIDENCE.md. Never promote a numerical or finite result to a universal theorem.
3. **Imports are pinned.** Every imported theorem records repository, full commit SHA, declaration name, source assumptions, and the local use made of it.
4. **No transfer without a bridge.** Results from different operator families are not interchangeable. A transfer requires a separately stated and proved map preserving the relevant quantity.
5. **Proof obligations are explicit.** A proof outline, paper sketch, Lean declaration, kernel-checked theorem, and human-readable proof are different artefacts.
6. **Independent reproduction is recorded.** Record exact commands, toolchains, manifests, resources, outputs, and failed attempts.
7. **Negative results remain visible.** A failed conjecture is retained with the counterexample or diagnostic that refuted it.
8. **Numerics are bounded.** Every numerical result states finite range, precision, algorithm, error control, and what it does not establish.
9. **No post-hoc prediction.** For empirical searches, define the protocol and holdout data before inspecting the results. Corrections create a new protocol revision.
10. **No silent dependency drift.** Lean, Mathlib, Python, and all external source revisions are fixed for a reproducibility run.

## What counts as a result

A result must have:

- a precise mathematical statement;
- a complete list of assumptions;
- a proof, or an exact reproducible finite certificate for a finite claim;
- a source and dependency record;
- an independent check appropriate to the claim;
- a claim-ledger entry whose status does not exceed the evidence.

## Evidence boundary

The Lean kernel checks formal terms relative to the axioms and imported declarations of the environment. That is a strong formal guarantee, but it does not automatically provide a short classical exposition, establish the provenance of every imported mathematical result, or prove that a model in another repository represents the same mathematical object.

For this reason this project maintains separate records for formal validity, source provenance, classical reconstruction, independent reproduction, and any external institutional status.
