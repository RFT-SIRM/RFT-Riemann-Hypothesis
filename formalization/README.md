# Formalization status

**Status: not initialized.**

No local Lean theorem about RH is claimed in this initial research snapshot. The external Lean proof is pinned and audited as a read-only source; it is not copied into this repository.

## Planned structure

When the first independent lemma is selected, this directory will contain:

- a fixed Lean toolchain;
- a fixed Mathlib revision;
- exact definitions imported from named Mathlib modules;
- local theorem statements with documented assumptions;
- a minimal dependency graph;
- theorem-specific axiom reports.

A Lean project must not be initialized with speculative theorem statements, placeholders, or imports that obscure the actual mathematical dependencies.

## Acceptance

The first local Lean milestone requires a complete paper proof, a precisely stated target, pinned dependencies, a successful build, an axiom audit, and an explanation of what the formal theorem does and does not establish.
