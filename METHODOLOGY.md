# RFT-SIRM methodology for RH research

## 1. Principle

The method is not “find a numerical pattern and call it a proof”. It is a disciplined chain from a precisely defined object to an invariant, from the invariant to a proved relation, and from that relation to the exact RH statement.

RFT means Resonant Field Theory. SIRM means Synthetic Intelligence Reasoning Model. These names identify the wider research programme; they do not replace mathematical definitions or proof obligations.

## 2. The research pipeline

### M1 — Freeze the target

Write down the exact proposition, quantifiers, domains, excluded cases, normalization, and source definition. For RH, the canonical target is in RH_STATEMENT.md.

A change of target creates a new claim or a separately versioned formulation. It must not be presented as a proof of the original statement.

### M2 — Define the mathematical object

For every proposed route, specify:

- the underlying set or space;
- all operators and their domains;
- boundary conditions and normalizations;
- parameters and admissible ranges;
- the object whose zeros, spectrum, trace, determinant, or positivity is being studied.

No spectral analogy is accepted as an identification.

### M3 — Choose an invariant

The candidate invariant must be exactly defined and computable or mathematically tractable. Examples of possible structures to investigate include:

- a trace or determinant identity;
- a positive-definite kernel or quadratic form;
- a recurrence with explicit boundary terms;
- a canonical product or logarithmic derivative;
- a prime sum obtained from an explicit formula;
- a spectral object whose characteristic function is rigorously identified with a zeta or L-function object.

These are possible research mechanisms, not established bridges.

### M4 — Prove the bridge

State the exact map connecting the candidate object to the RH target. Examples of acceptable bridge forms include a proved trace formula, determinant identity, explicit formula, transform identity, or an isomorphism with all hypotheses checked.

A numerical fit, shared symmetry, matching exponent, similar eigenvalue plot, or matching constant is not a bridge.

### M5 — Separate finite evidence from the universal argument

Finite calculations may:

- detect sign or normalization errors;
- test exact combinatorial identities on small cases;
- discover candidate recurrences;
- produce exact finite certificates;
- challenge a conjecture with a counterexample.

They do not prove a statement quantified over all integers, all zeros, all test functions, or all levels unless a separate theorem reduces the universal claim to those finite cases.

### M6 — Reconstruct and prove

Write the classical argument with every implication and dependency. For formal work, state the proposition before proving it and keep the imports minimal enough that its assumptions are auditable.

Every imported result records its exact revision and declaration name.

### M7 — Verify independently

Use verification appropriate to the artefact:

- Lean kernel build and axiom audit for formal theorems;
- a second kernel or proof checker where feasible;
- exact integer or rational certificates for finite calculations;
- independently implemented verifiers for generated certificates;
- preregistered holdouts for exploratory numerical work.

A green CI badge reports only the checks that the workflow actually runs.

### M8 — Record all outcomes

Every result, failed route, counterexample, and incomplete obligation enters CLAIMS_AND_EVIDENCE.md or OPEN_PROBLEMS.md. A status changes only when the cited evidence changes.

## 3. Use of the existing RFT-SIRM portfolio

The portfolio provides research practices, not automatic mathematical consequences:

- Evgeny-Theorem: exact definitions and theorem statements for a specified SU(2)-connected operator family.
- Phi-Genesis: exact Schur recursion, root selection, and proof boundaries for a different signed-graph operator family.
- RFT-Cosmology-Genesis: separation of exact scalar limits from phenomenological interpretation and numerical diagnostics.
- General-Field-Theory: separation of local Lean theorems, imported theorems, written proofs, and exact finite certificates.
- ARITHION v0.2.1: the programme's typed source-language and exact mathematical-computing platform, including proof-carrying rational-equality certificates, independent verification, selected Lean 4 models, explicit numerical semantics, and finite graph/operator libraries. Its current scope is not a general analytic-number-theory or complex-analysis library.
- Evgeny's Theory of Everything: pinned source revisions and claim-by-claim synthesis.
- UltraCore-RFT: portfolio-level navigation and evidence boundaries.

Current contextual source revisions are listed in references/PROGRAMME_SOURCE_PINS.md.

The relationship is not a blanket software dependency. In the RFT-Riemann-Hypothesis v0.1.1 source snapshot, the research calculations used pinned Evgeny-Theorem graph/operator modules and the repository's own Python checks. The current integration adds ARITHION v0.2.1 as a pinned CI verifier for one exact finite Schur-recursion regression; it remains separate from the research scripts' application/runtime path. See [ARITHION_INTEGRATION.md](docs/ARITHION_INTEGRATION.md) for the scope, and [ENGINE_AND_RESEARCH_PROVENANCE.md](ENGINE_AND_RESEARCH_PROVENANCE.md) for the broader verification boundaries.

## 4. Prohibited shortcuts

The following are not acceptable:

- inferring RH from a large finite computation of zeta zeros;
- treating the observed spectrum of a graph operator as zeta zeros;
- transferring a theorem between SU(2), signed-flux, field-theoretic, cosmological, or arithmetic objects without a proven map;
- treating a fitted recurrence as a theorem;
- hiding a finite exceptional range or an unproved boundary case;
- replacing a human proof gap with a list of Lean file names;
- claiming an independent proof when the central theorem is imported.

## 5. What a successful independent route looks like

A candidate route is promoted only after it has:

1. a precise mathematical object and target;
2. a theorem-level bridge to RH or a proved equivalent criterion;
3. a complete argument with explicit dependencies;
4. a Lean formalization or another verification method suited to the claim;
5. an independent reproducibility record;
6. an honest comparison against existing literature and the published proof.

The first own route will be selected after the external proof audit and the criterion comparison. The choice is not pre-decided by aesthetic similarity or by the availability of numerical data.
