# Literature map and reading order

This is a research map, not an exhaustive bibliography. Primary sources and immutable source artefacts are listed in references/PRIMARY_SOURCES.md, references/PINNED_SOURCES.md, and references/bibliography.bib.

## A. The exact target

1. Read Clay's official RH page and the official problem description.
2. Fix the zeta-function conventions in RH_STATEMENT.md.
3. Inspect the Mathlib definition named RiemannHypothesis in the pinned external proof environment.

## B. The published formal proof

1. Read the joint Lean FRO / Mathlib Initiative statement dated 21 November 2026.
2. Read the pinned compact artifact README and Challenge.lean.
3. Read src/Statements.lean and src/Main.lean in the pinned compact source before inferring theorem content.
4. Reproduce the build and axiom audit.
5. Compare the output with the independent verification records.

## B2. Extended RH formalization

1. Inspect the December 12, 2026 OpenAI Math snapshot pinned in references/PINNED_SOURCES.md.
2. Read `lean/docs/384.md` before interpreting the theorem scope.
3. Read the accompanying Dedekind-zeta manuscript and map each stated result to its Lean declaration.
4. Compare its proof dependencies with the Alpöge/Sernau line; do not infer independence from different source repositories.
5. Inspect the independent checker report at https://mrubinst.github.io/openai-erh-lean-check/.

## C. Mathematical reconstruction

1. Read Michael Rubinstein's outline of the shorter proof, version 1.5.15 (revised 11 December 2026).
2. Follow its 15-step structure and write down every dependency.
3. Read the longer zeta-only working exposition and its list of classical hypotheses.
4. Compare both expositions with the exact declarations and dependencies in the Lean source.

## D. Alternative criteria

Read the individual passports under criteria/:

- Li coefficients and the completed xi-function.
- Weil's explicit-formula positivity and its admissible test functions.
- Nyman–Beurling density in L2(0,1).
- Robin's divisor-sum inequality and Lagarias's harmonic-number inequality.
- The von Koch prime-counting error term.

Do not select a criterion because its statement looks finite or computational. Its equivalence proof and analytic dependencies matter.

## E. RFT-SIRM context

Read the authoritative source repositories rather than a synthesis copy. The pinned revisions are in references/PROGRAMME_SOURCE_PINS.md.

The first task is to understand what each existing theorem actually proves. The second is to ask whether any of those mathematical objects admits a new, rigorously proved map to an RH criterion. The order must not be reversed.
