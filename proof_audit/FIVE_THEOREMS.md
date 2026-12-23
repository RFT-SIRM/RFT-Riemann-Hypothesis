# The five theorem declarations in the compact Lean artifact

Source: lsernau/grh-lean, pinned commit 72fead102f663d5c7a407964a13dc0cf9d977207, compact edition.

The upstream compact README identifies five declarations in src/Main.lean and gives their types through src/Statements.lean. They are not five different versions of RH. One is RH, one is a zeta-zero restatement, and three concern Dirichlet L-functions.

| Declaration | Statement described by upstream | Scope notes |
|---|---|---|
| riemannHypothesis | Mathlib's RiemannHypothesis. | The central zeta-only target. |
| riemannZeta_eq_zero_re | Every zero of zeta other than the pole at s = 1 and the trivial zeros at negative even integers has real part 1/2. | The zeta-zero formulation. |
| LFunction_ne_zero_of_half_lt_re | A Dirichlet L-function L(s, chi) is nonzero for Re(s) > 1/2, except at s = 1 for the principal character, where the pole occurs. | Quantifies over moduli and characters, including imprimitive characters. |
| LFunction_eq_zero_re | Every zero of L(s, chi) in 0 < Re(s) < 1 has real part 1/2. | General Dirichlet-character statement in the stated critical strip. |
| LFunction_eq_zero_re_of_isPrimitive | The corresponding zero statement for primitive characters. | A separately exposed primitive-character theorem. |

## What must be checked directly in Lean

The table above is a reading guide, not a replacement for theorem types. During R1:

1. Inspect src/Statements.lean at the pinned source.
2. Inspect the declarations in src/Main.lean.
3. Expand all aliases such as RiemannZetaZerosOnLine and DirichletLZerosOnLine.
4. Record exact quantifiers, character conventions, nontrivial-zero conditions, and the pole exception.
5. Run the axiom audit for each theorem.
6. Compare the statement types with Mathlib and the upstream Challenge.lean file.

Do not refer to these as “five RH criteria”. The classical equivalence criteria are a separate collection and are documented under criteria/.
