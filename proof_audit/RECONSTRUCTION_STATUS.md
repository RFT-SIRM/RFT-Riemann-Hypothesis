# Classical reconstruction status

Snapshot date: 23 December 2026.

## 1. Shortened proof outline

Michael Rubinstein's outline of the shortened proof uses 15 steps.

- Steps 1–4 reduce RH to a one-sided bound for a sum over primes inert in a suitable imaginary quadratic field. The outline proves the first three steps and outlines a zero-density estimate in the fourth.
- Steps 5–10 explain the mechanism that deduces the needed prime-sum bound from three central theorems, called A, B, and C in the Lean development.
- Steps 11–14 state and outline the three central theorems, but the outline does not provide complete classical proofs of them; it relies on the formal development.
- The appendix works small examples, including lattice lifts over a rank-two lattice over Q(sqrt(-23)).

The outline is version 1.5.15, revised 11 December 2026, and is described by its author as work in progress.

Source: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/

## 2. Longer zeta-only exposition

The longer working exposition reduces RH to a main inequality (M), an upper bound for a weighted sum over prime powers, together with estimates for Dirichlet characters. It lists thirteen hypotheses in classical terms and records which inputs are taken from the Lean development. Its author explicitly says that the main inequality itself is not proved in the exposition and that the document is a working draft.

This exposition is useful for identifying missing classical obligations; it is not evidence that those obligations have already been discharged in classical prose.

## 3. Reconstruction table

| Component | Current state in public exposition | Work required here |
|---|---|---|
| RH to inert-prime sum reduction | First steps proved in the 15-step outline. | Re-derive every implication with constants and hypotheses. |
| Zero-density estimate | Outlined in the fourth step. | Recover the full statement, proof, exceptional cases, and exact dependency. |
| Prime-sum mechanism | Exact source-level deduction from A/B/C through star_inequality, primeError, the one-sided estimate, Landau non-vanishing, and the final zeta statement is mapped in [PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](PRIME_SUM_DEDUCTION_RECONSTRUCTION.md). | Eight classical obligation groups remain; A–C prerequisites remain open. Not HUMAN_RECONSTRUCTED. |
| Theorem A | Exact pinned statement, assumptions, proof architecture, and seven groups of classical obligations reconstructed in [THEOREM_A_RECONSTRUCTION.md](THEOREM_A_RECONSTRUCTION.md). | Classical inputs still need derivations/source checks; not HUMAN_RECONSTRUCTED. |
| Theorem B | Exact near-spanning statement, spread interface, proof chain, and six classical obligation groups reconstructed in [THEOREM_B_RECONSTRUCTION.md](THEOREM_B_RECONSTRUCTION.md). | Classical inputs still need derivations/source checks; not HUMAN_RECONSTRUCTED. |
| Theorem C | Exact covolume lower bound, opposing height estimates, proof chain, and six classical obligation groups reconstructed in [THEOREM_C_RECONSTRUCTION.md](THEOREM_C_RECONSTRUCTION.md). | Classical automorphic/Selmer/product-formula inputs still need derivations/source checks; not HUMAN_RECONSTRUCTED. |
| Main inequality M in the longer exposition | Reduced to thirteen hypotheses; not proved there. | Reconcile with the shorter proof and close every classical obligation. |

## 4. Required reconstruction artefacts

The next pass should add:

- a dependency graph from RH to the target prime-sum estimate and back;
- exact mathematical statements for A, B, C and the main inequality;
- a symbol table for fields, primes, lattices, characters, weights, and constants;
- a theorem-to-Lean-declaration map;
- a table of imported literature results and exact assumptions;
- a record of every step that still relies on formal code rather than a classical proof.

No step may be labelled HUMAN_RECONSTRUCTED until the complete proof and cited prerequisites have been read and checked.


## 5. Theorem A: short forms

The source-level reconstruction and itemized obligation inventory are recorded in [THEOREM_A_RECONSTRUCTION.md](THEOREM_A_RECONSTRUCTION.md). It fixes the exact `Data.short_forms` conclusion, the admissible data, ramified and integral source spaces, Poincaré/seesaw maps, and the two outputs: a uniform all-conjugates norm bound and a finite-family p-adic index bound. It separates the formal sublemmas from the classical arguments still to be written. S9 has met its itemized-obligation acceptance gate; a complete classical proof of A is not claimed.


## 6. Theorem B: enough forms

The source-level reconstruction and itemized obligation inventory are recorded in [THEOREM_B_RECONSTRUCTION.md](THEOREM_B_RECONSTRUCTION.md). The exact theorem chooses a finite set of group translates whose projected Poincaré images span at least $1-4b^{-2}$ of the row dimension, with total translate cost at most $5\,\mathrm{rowDim}\log(1+b^2)$. The proof is split into the automorphic Poincaré/Petersson second-moment estimate, the ramifying-operator dimension correction, and the finite-dimensional greedy lemma `exists_few_translates`. S10 has met its itemized-obligation acceptance gate; a complete classical proof of B is not claimed.


## 7. Theorem C: integral forms are long

The source-level reconstruction and obligation inventory are recorded in [THEOREM_C_RECONSTRUCTION.md](THEOREM_C_RECONSTRUCTION.md). The exact `Data.integral_forms_long` conclusion is a lower bound for the covolume-height of an almost-spanning family with bounded local index. Its proof pairs two heights of the same normalized (m)-fold theta-lift volume ratio: one from the index/determinant and auxiliary-row construction, the other from factorization into single-lift volumes and their Selmer-controlled gains. The rational product formula forces the two bounds to meet and yields the coefficient (3) in the final loss term. Six classical obligation groups are itemized. S11 has met its itemized-obligation acceptance gate; a complete classical proof of C is not claimed.


## 8. Prime-sum deduction and final RH implication

The source-level reconstruction and classical obligation register are recorded in [PRIME_SUM_DEDUCTION_RECONSTRUCTION.md](PRIME_SUM_DEDUCTION_RECONSTRUCTION.md). It traces the formal route from the A/B/C covolume comparison to star_inequality, the exact primeError remainder identity, the second-scale window and one-sided bound, the quadratic-twist zero-free selection and Landau criterion, the modulus lift to (18480q), and the final functional-equation reduction to zeta. Eight classical obligation groups are itemized. S12 has met its itemized-obligation acceptance gate; the chain is not claimed as a complete classical proof.
