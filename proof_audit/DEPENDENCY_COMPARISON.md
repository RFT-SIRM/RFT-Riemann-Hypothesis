# Static comparison of the two RH formalization lines

**Snapshot:** 23 December 2026  
**Status:** preliminary static audit; S8 remains open.

## Source pins and theorem scope

| Property | Alpöge/Sernau compact | OpenAI extended formalization |
|---|---|---|
| Source | [lsernau/grh-lean](https://github.com/lsernau/grh-lean) | [openai/math](https://github.com/openai/math) |
| Commit | [72fead102f663d5c7a407964a13dc0cf9d977207](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207) | [0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) |
| Lean project | grh-compact | lean/ |
| Lean | v4.35.0 | v4.34.1 |
| Mathlib | [56a005855ea17e0b0958f73ec801ae140b0a1679](https://github.com/leanprover-community/mathlib4/commit/56a005855ea17e0b0958f73ec801ae140b0a1679) | [d13f23b723b8a846827a245b89c10fc7d3f11612](https://github.com/leanprover-community/mathlib4/commit/d13f23b723b8a846827a245b89c10fc7d3f11612) |
| Manifest entries | 9 | 59 |

The compact entry point exports the Riemann-zeta zero statement and Dirichlet L-function consequences. Its central route proves non-vanishing to the right of the critical line and uses the functional equation.

The OpenAI entry point proves a critical-line theorem for Dedekind zeta functions of all number fields; its rational specialization yields RH. The same root also exports Hecke and Artin L-function consequences, with finite-Euler-factor qualifications documented in [OPENAI_ERH.md](OPENAI_ERH.md). These targets overlap at the Riemann zeta function, but their theorem scopes are not identical.

## Proof architecture

### Alpöge/Sernau

The pinned [compact Main.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean) imports New.Main. The latter imports Statements, New.Data.DataExist, and New.Endgame.LongForms.

The key intermediate modules are [ShortAndEnough.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean), [LongForms.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean), and [OneSidedCriterion.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean).

The route is organized around short forms, enough forms, integral forms, and covolume/height estimates:

$$
\text{short + enough + integral forms}
\Longrightarrow \text{star inequality}
\Longrightarrow \text{one-sided prime-error bound}
\Longrightarrow \text{Landau non-vanishing}
\Longrightarrow \text{RH}.
$$

### OpenAI

The pinned root is [OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean). Its six core imports are Rational, Comparison.CriticalLine, Primes.Theorem, Primes.Digit.Exists, Activation.Theorem, and Comparison.UnboundedGain. LFunction.CriticalStrip is an additional import for Hecke and Artin results.

The route is:

$$
\begin{aligned}
\text{off-line Dedekind-zeta zero}
&\Longrightarrow \text{Frobenius-weighted prime excess}\\
&\Longrightarrow \text{digit-prime input}\\
&\Longrightarrow \text{arithmetic upper bound and geometric unbounded gain}\\
&\Longrightarrow \text{finite-comparison contradiction}\\
&\Longrightarrow \text{Dedekind critical-line theorem}\\
&\Longrightarrow \text{RH over }\mathbb Q.
\end{aligned}
$$

The arithmetic and geometric estimates concern the same admissible families and the same pair of functionals. The contradiction compares a uniform upper bound with an arbitrarily large lower bound. This is a different proof architecture from the forms/covolume route.

The direct imports of the root and the sampled intermediate modules are OAI modules or Mathlib modules. The inspected sample includes the prime-excess reduction, Frobenius/Chebotarev interface, arithmetic activation estimate, digit-circuit gain construction, and Hecke/Artin transport. This is not yet the complete transitive-import closure.

## Pinned package comparison

The Sernau compact manifest has nine entries: mathlib, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries, and Cli.

The OpenAI manifest has those same nine package names plus fifty more project-wide entries. The extra entries include class-field-theory, prime-number-theory, certificate, linear-algebra, and other libraries. Their presence in the root project manifest does not establish that each package is reachable from the RH theorem.

None of the nine common package names has an identical pinned revision:

| Package | Sernau | OpenAI |
|---|---|---|
| mathlib | 56a005855ea17e0b0958f73ec801ae140b0a1679 | d13f23b723b8a846827a245b89c10fc7d3f11612 |
| plausible | dfa4f38190d07c37e315953e08b90fe2d95b3c24 | 118aa17ee84656b8bd727fef7c458ee8c833385c |
| LeanSearchClient | d6b4c7be5be75ec4917c873ac50c756dc1436372 | ddf04cf3949fa556442341e87d47f9f6e6074707 |
| importGraph | a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93 | e928b72544873815af278d38681b31c0293588e3 |
| proofwidgets | df72b022e558978a1c50264cfc4d7fec86fa8e04 | 106ff4fafc74ef4ac99d81dbf3ab399118f497a5 |
| aesop | 4a174c490d8707121c4a9290800489f105d85e07 | 355695d523e41d0554926416cba2a2b3544fbbc9 |
| Qq | dce0ad79c486cb1fb504af04f953c3466b0c6db8 | 6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259 |
| batteries | 66e469188fe07963e5cf666c7d4433f45b8131c5 | f2effa3d803fda822b1f97b806c47cf2adfbcbc2 |
| Cli | c24fe6078c630e89b489bffe59b3e20ac30d12c8 | e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204 |

The two Mathlib pins share an ancestor but are different snapshots. GitHub's comparison reports diverged histories: one commit on the OpenAI side and 651 on the Sernau side relative to merge base 5ed2965256430c3649e86755f9576b54eca72435. See the [pinned Mathlib comparison](https://github.com/leanprover-community/mathlib4/compare/56a005855ea17e0b0958f73ec801ae140b0a1679...d13f23b723b8a846827a245b89c10fc7d3f11612).

This establishes shared formal-library ancestry and different pinned revisions. It does not establish identical imported declarations, nor mathematical independence.

## Limited textual scan of the core proof files

The following proof-spine files were read at the immutable pins and scanned for explicit \`sorry\` tokens and top-level \`axiom\` declarations:

- **Alpöge/Sernau:** \`src/Main.lean\`, \`src/New/Main.lean\`, \`src/Statements.lean\`, \`src/New/Endgame/ShortAndEnough.lean\`, \`src/New/Endgame/LongForms.lean\`, \`src/New/Data/DataExist.lean\`, \`src/New/Endgame/OneSidedCriterion.lean\`, \`src/New/Endgame/PrimeError.lean\`, and \`src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean\`.
- **OpenAI:** \`OAI.NumberTheory.ExtendedRiemannHypothesis.Main\`, \`Rational\`, \`Comparison.CriticalLine\`, \`Primes.Theorem\`, \`Primes.Digit.Exists\`, \`Activation.Theorem\`, \`Comparison.UnboundedGain\`, and \`LFunction.CriticalStrip\`.

No explicit \`sorry\` token or top-level \`axiom\` declaration was found in these 17 inspected files.

**Scope limitation:** this is a textual scan of selected root and proof-spine files only. It is not a complete transitive scan, does not inspect all imported Mathlib or OAI declarations, and does not replace Lean's theorem-specific \`#print axioms\` report or an independent kernel replay. No build was run.

The inspected direct imports of these OpenAI modules are OAI modules and Mathlib modules. The Sernau compact root ultimately imports Mathlib via \`Statements.lean\` and uses local \`New\` / \`Lib\` modules. These observations are limited to the named modules, not the complete import closure.

## Evidence limits

Established:
- the pinned theorem targets and their overlap at Riemann zeta;
- different top-level proof architectures;
- exact root imports and a sample of intermediate imports; a limited textual scan of 17 core files found no explicit `sorry` or top-level `axiom` declarations;
- nine common package names, zero identical revisions, and 50 additional OpenAI project-wide manifest entries;
- a shared Mathlib ancestor and diverged pinned snapshots.

Not established:
- complete transitive-import closure for either RH theorem;
- which third-party package roots are reachable from the target closures;
- theorem-by-theorem overlap in the two Mathlib revisions;
- complete proof-term provenance, theorem-specific axiom reports, or independent kernel replay;
- mathematical independence of the two proofs.

No local Lean build or axiom audit was run for either source in this repository. The current execution environment is unsuitable for both reproductions; see [RESOURCE_AUDIT.md](../docs/RESOURCE_AUDIT.md).

## S8 completion criteria

S8 remains **IN PROGRESS**. It requires:
1. complete transitive import closures at both immutable pins;
2. external package roots actually reachable from those closures, rather than all packages in each project manifest;
3. shared Mathlib declarations and relevant theorem dependencies;
4. theorem-specific axiom reports and source provenance after pinned builds become possible;
5. conclusions distinguishing common infrastructure, reused formal lemmas, common mathematical inputs, and proof-architecture overlap.

Until these checks are complete, neither "independent proof" nor "same proof" is a justified description.
