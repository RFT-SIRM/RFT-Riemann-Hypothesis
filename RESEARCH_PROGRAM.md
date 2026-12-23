# Research programme

## Two complementary tracks

### Track A — External proof audit and human reconstruction

The published proof is the baseline to understand. The objective is not to repackage it, but to determine:

- exactly what the five formal theorem declarations assert;
- which definitions and imported Mathlib results are used;
- which axioms the final theorems depend on;
- how the Lean proof reduces RH to the prime-sum inequality;
- which central steps have a classical proof and which currently rely on formal developments;
- whether a clean independent reproduction can be run from a pinned revision.

### Track B — Independent RFT-SIRM mathematics

The independent route begins with the exact RH statement and a selected equivalent criterion. It asks whether a new invariant, exact recurrence, positivity statement, or arithmetic estimate can prove a new lemma that is genuinely useful to RH.

No candidate mechanism is promoted until its mathematical bridge is proved. Existing graph and spectral results can suggest objects to investigate, but are not evidence about zeta zeros.

## First research questions

1. Can the short proof be reduced to a small number of mathematically transparent lemmas with all constants and exceptional cases explicit?
2. Can theorems A, B, and C be reconstructed independently in classical analytic number theory?
3. Which equivalent criterion has the cleanest exact bridge to an invariant that RFT-SIRM can define and verify?
4. Can an arithmetic or spectral construction be shown to produce the precise positivity or prime-sum estimate required by that criterion?
5. Can any newly discovered statement be separated from finite numerical evidence and formalized with a minimal, pinned dependency set?

## Selection rule for the first independent target

After R1 and R2, score candidate targets on:

- exactness of the statement;
- size and clarity of the proof obligation;
- availability of primary literature;
- feasibility of exact arithmetic or symbolic certificates;
- formalizability in the pinned Lean/Mathlib environment;
- directness of the implication to RH;
- independence from the published proof's central human-reconstruction gap.

Choose one target with the strongest combined case. Do not run multiple speculative branches in parallel before a baseline is understood.

## Expected deliverables

- a reproducible external proof audit;
- a theorem-by-theorem dependency and axiom map;
- a classical reconstruction with explicit gaps;
- a corrected equivalence-criterion dossier;
- one sharply stated independent lemma or a documented reason why a proposed route fails;
- Lean formalization and an independent verification report for any new theorem;
- an updated claim ledger and research snapshot.
