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

```math
\text{short + enough + integral forms}
\Longrightarrow \text{star inequality}
\Longrightarrow \text{one-sided prime-error bound}
\Longrightarrow \text{Landau non-vanishing}
\Longrightarrow \text{RH}.
```

### OpenAI

The pinned root is [OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean). Its six core imports are Rational, Comparison.CriticalLine, Primes.Theorem, Primes.Digit.Exists, Activation.Theorem, and Comparison.UnboundedGain. LFunction.CriticalStrip is an additional import for Hecke and Artin results.

The route is:

```math
\begin{aligned}
\text{off-line Dedekind-zeta zero}
&\Longrightarrow \text{Frobenius-weighted prime excess}\\
&\Longrightarrow \text{digit-prime input}\\
&\Longrightarrow \text{arithmetic upper bound and geometric unbounded gain}\\
&\Longrightarrow \text{finite-comparison contradiction}\\
&\Longrightarrow \text{Dedekind critical-line theorem}\\
&\Longrightarrow \text{RH over }\mathbb Q.
\end{aligned}
```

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

## Target-import path and Mathlib source-overlap check

**Pins used:** the immutable Sernau commit and Mathlib revision in the table above, and the immutable OpenAI commit and Mathlib revision in the same table. The checks below are source-level comparisons, not local builds.

### Target path versus project build scope

For Alpöge/Sernau, the compact root grh-compact/src/Main.lean imports New.Main; New.Main imports Statements; and Statements.lean imports the aggregate module Mathlib. The pinned lakefile.toml also declares Lib, New, and Main as default targets, with Lib and New globs covering their local source trees. Thus the standard project build scope is broader than the single root theorem path, while the theorem path itself also reaches the broad Mathlib umbrella.

For OpenAI, the pinned RH root imports the OAI proof modules Rational, Comparison.CriticalLine, Primes.Theorem, Primes.Digit.Exists, Activation.Theorem, Comparison.UnboundedGain, and LFunction.CriticalStrip. The inspected branch through Rational imports DedekindZeta and Mathlib.NumberTheory.LSeries.Nonvanishing; DedekindZeta imports Mathlib.Analysis.CStarAlgebra.Classes, Mathlib.Analysis.Meromorphic.NormalForm, and Mathlib.NumberTheory.NumberField.DedekindZeta. Primes.Digit.Exists imports Mathlib.NumberTheory.RamificationInertia.Valuation. The OpenAI Lake project declares many separate libraries, including OAI.NumberTheory; its 59-entry manifest is project-wide and must not be read as the RH target's dependency closure.

### Expanded OpenAI root import map (bounded source pass)

The seven root imports were followed into their direct child modules and selected subsequent layers at the exact OpenAI commit above. This table records the source-level structure observed; it is not a completed transitive closure.

| Root import | Direct child imports inspected | Role in the source architecture |
|---|---|---|
| `Rational` | `DedekindZeta`; `Mathlib.NumberTheory.LSeries.Nonvanishing` | Defines the rational specialization and imports the non-vanishing result used to place zeta zeros in the open critical strip. |
| `Comparison.CriticalLine` | `Primes.Target`; `Activation.Statement` | Connects the prime target and activation statement to the final critical-line comparison. |
| `Primes.Theorem` | `Primes.Target`, `Primes.ChebotarevProof`, `Primes.DirichletAPI`, `Primes.FrobHecke`, `Primes.FrobZeta`, `Primes.Gaussian.Proof`, `Primes.Round.Proof`, `Primes.Select.Proof`, `Primes.Zeta`, `Zeta.Continuation`, `Zeta.RiemannReal` | Arithmetic prime-excess and Frobenius/Chebotarev branch, with analytic and selection estimates. |
| `Primes.Digit.Exists` | `Primes.Digit.Defs`, `Primes.Digit.Coord`, `Primes.Digit.Balance`, `Zeta.Principal`, `Mathlib.NumberTheory.RamificationInertia.Valuation` | Number-field digit-prime existence and norm/embedding constraints. |
| `Activation.Theorem` | `Activation.Statement`, `Pressure.Theorem`, `Activation.Sensor.ProductFormula`, `Activation.Gain.Final`, `Activation.Transfer.Main`, `Activation.Low.Final`, `Activation.High.Bridge`, `Activation.Extraction.Final`, `Price.Residue`, `Price.Global`, `Primes.Digit.Basic`, `Primes.FrobAPI`, `Label.Restriction` | The activation/price/pressure chain used for the arithmetic upper-bound side. |
| `Comparison.UnboundedGain` | `Comparison.DigitCircuit`, `Comparison.Gain`, `DigitSum.UnboundedGain`, `Read.FreeCost`, `Clock.Digit`, `Resonance.Pulse`, `Reflection.Fan.Theorem` | Digit-circuit, finite-read, clock, resonance, and reflection chain for the geometric unbounded-gain side. |
| `LFunction.CriticalStrip` | `Rational`, `LFunction.Uniqueness`, `LFunction.Orders`, `LFunction.ClassFieldTheory`, `LFunction.Hecke`, `LFunction.Artin`, `Zeta.Trivial`, `Transcendence.Arith.Thesis.LTheory`, `Transcendence.Arith.Artin.AnalyticContinuation` | Additional Hecke/Artin and related L-function transport results exported alongside the Dedekind-zeta result. |

The root's six core imports belong to the RH comparison route; `LFunction.CriticalStrip` is an additional root import for the broader L-function results. The fact that a module is imported by the common root does not, by itself, establish that every declaration in it is a dependency of the RH theorem's proof term. The source inspection was expanded beyond the root files through these branches, but descendants remain unclosed and package reachability is not yet established.


### Mathlib aggregate inventory

At the two pinned Mathlib revisions, the aggregate Mathlib.lean files contain the following numbers of public import entries:

| Measure | Sernau Mathlib pin | OpenAI Mathlib pin |
|---|---:|---:|
| Public imports in Mathlib.lean | 8,626 | 8,531 |
| Common module names | 8,502 | 8,502 |
| Names present only in this aggregate | 124 | 29 |

The common names are 98.56% of the Sernau aggregate list and 99.66% of the OpenAI aggregate list. This is a comparison of the two umbrella module inventories. It is **not** a count of theorem-used declarations and does not show that OpenAI's RH target imports all those modules. The Sernau path through Statements does import the Mathlib umbrella; the OpenAI target instead imports selected Mathlib modules through its OAI modules.

### Five Mathlib modules checked at both pins

The five inspected Mathlib modules listed above are present in both pinned Mathlib.lean inventories. Their source comparison gives a more precise result:

| Module | Source comparison |
|---|---|
| Mathlib.Analysis.CStarAlgebra.Classes | Identical Git blob at both revisions. |
| Mathlib.Analysis.Meromorphic.NormalForm | Different source revisions. Sernau has one additional lemma, MeromorphicNFAt.isTheta_pow_sub; the inspected OpenAI DedekindZeta module uses the normal-form API but does not use this additional lemma. |
| Mathlib.NumberTheory.NumberField.DedekindZeta | Git blobs differ; after removing Lean comments, whitespace, and import lines, the remaining declaration code is identical. The same three imports occur in a different order, and module documentation differs. |
| Mathlib.NumberTheory.LSeries.Nonvanishing | Both snapshots expose the same 27 declaration names. The OpenAI snapshot adds three imports (`Mathlib.Analysis.SpecialFunctions.Complex.LogBounds`, `Mathlib.NumberTheory.LSeries.Dirichlet`, and `Mathlib.NumberTheory.LSeries.Positivity`). Three auxiliary tactic tokens change from `convert` to `convert!`. The declaration bodies of `LFunction_ne_zero_of_one_le_re` and `riemannZeta_ne_zero_of_one_le_re` are identical at the two pins. The OpenAI rational specialization calls the latter result directly when locating nontrivial zeros in the open strip. |
| Mathlib.NumberTheory.RamificationInertia.Valuation | Both snapshots expose the same three declaration names, but the ramification-index API is expressed differently: Sernau uses w.asIdeal.ramificationIdx A, while OpenAI uses v.asIdeal.ramificationIdx' w.asIdeal. The Sernau proof explicitly rewrites between the primed and unprimed forms. This is evidence of an API-level presentation change, not a demonstrated mathematical discrepancy; a separate cross-version theorem replay has not been run. |

This comparison establishes actual common source at the selected module level, including identical comment-free Dedekind-zeta declaration code and identical source bodies for the two inspected non-vanishing theorems. It also records limited version drift. It does **not** establish complete theorem-term overlap: imported source modules may contain declarations not used by the final proof term, and the OpenAI OAI import closure remains incomplete.

### Private-scope imports and direct shared-theorem references

A source scan of the inspected OpenAI RH branch found six explicit private-scope import edges in five modules:

| Importing module | Target imported with private scope | Source comment / stated purpose |
|---|---|---|
| Primes.ChebotarevProof | Transcendence.Arith.Prime.Tauberian | Uses the internal Wiener–Ikehara-style theorem for the prime-weight asymptotic. |
| Primes.FrobExpansion | Transcendence.PeriodRelations.Frobenius.Chebotarev.CyclicPreimages | Reuses the internal finite-level Frobenius argument. |
| Primes.Hecke | Transcendence.PeriodRelations.Frobenius.CharacterSums | Needs the internal explicit difference with the logarithmic derivative. |
| Primes.Hecke | Transcendence.Arith.Prime.PrimeIdeal | Private-scope import; source comment identifies internal data needed in this Hecke proof layer. |
| Transcendence.PeriodRelations.Frobenius.CharacterSums | Transcendence.Arith.Prime.PrimeIdeal | Explicitly says it uses private lemmas while extending PIT.Analytic. |
| Transcendence.PeriodRelations.Frobenius.Chebotarev.CyclicPreimages | Transcendence.Arith.Prime.CyclicDensity | Explicitly says it uses private lemmas about HasMean. |

These are **not** wildcard imports of every file below a namespace. In Lean's module system, import all adds the named module's private scope to the importing module; private scopes of private imports and nested import all edges are also propagated transitively. Thus these edges matter to proof-source provenance and private-helper visibility, while the module names remain the explicitly named imports. See the [Lean reference on source files and modules](https://lean-lang.org/doc/reference/latest/Source-Files-and-Modules/).

### Direct source use of the shared zeta non-vanishing result

The OpenAI Rational module explicitly calls Mathlib's riemannZeta_ne_zero_of_one_le_re result when establishing that a nontrivial zeta zero lies in the open critical strip. The inspected Sernau New.Main source instead derives its Dirichlet-L non-vanishing statement through entireL_ne_zero_of_primeError_le, with eventually_primeError_le_rpow supplying the prime-error bound; the zeta-zero conclusion then uses the functional equation and Gamma-zero facts. The exact theorem name riemannZeta_ne_zero_of_one_le_re does not occur as an explicit reference in that inspected Sernau root module.

This is only a source-level direct-reference comparison. Sernau's Statements imports the Mathlib umbrella, and tactic-generated proof terms can depend on imported declarations without spelling their names in the source. Therefore this finding does not establish that the Mathlib theorem is absent from the Sernau proof term.

### Finite-comparison interface and quantifier alignment

The inspected OpenAI source makes the finite comparison's shared parameters explicit. The main theorem calls `critical_line_of_comparison` with four proved inputs:

| Input | Quantifiers and role in the contradiction |
|---|---|
| `PrimeTarget` | Assuming the critical-line statement fails, supplies one Galois number field (K), qualitative `Chebotarev K), and, for each rational prime (q), a Frobenius element (g), scale parameters (sa), and a frequently occurring set of scales (s in mathrm{Scale.large} q sa) with `s.Excess g`. |
| `HasDigitPrimes` | For the same (K), supplies a `DigitPrime Q` with (1{,}000{,}000 < Q.q), meeting the threshold in `GainLowerBound`. |
| `ArithmeticBound` | For the same (K), `Chebotarev K`, and (Q), chooses one pair (H,J) of cold prices. For every fixed (sa,g,C), it gives a bound (B) that eventually applies to every admissible configuration whenever `s.Excess g` holds. |
| `GainLowerBound` | For the same (K,Q,sa,H,J), chooses (C) such that, for every real (R), eventually on the same `Scale.large Q.q sa` filter there is an admissible configuration with `R ≤ gain H J ...`. |

The body of `critical_line_of_comparison` uses exactly this alignment: it obtains (K) and the frequent excess from `PrimeTarget), selects (Q) above the one-million threshold, obtains (sa,g) from the frequent-excess statement, chooses (H,J) from `ArithmeticBound`, and passes those same prices and parameters to `GainLowerBound`. It then takes the arithmetic cap (B), chooses (R>B), intersects the frequent-excess set with the two eventual sets from the lower construction and upper cap, and applies the upper bound to the very configuration whose gain is at least (R). The source implementation of `ArithmeticBound` obtains the stronger numerical cap (B=5).

This is a coherent source-level quantifier match: the upper and lower estimates concern the same normalized gain, same price pair, same field, same digit prime, and same asymptotic filter. It removes a possible source-level concern about mismatched parameters. It is not a Lean build or independent replay of the theorem.

### Provenance of the two prime inputs and circularity check

The two prime inputs are proved in the pinned source, not postulated at the finite-comparison interface:

- `PrimeTarget` is proved in `Primes.Theorem`. A failure of the Dedekind critical-line statement gives a zero with real part to the right of (1/2) in the strip; the proof reflects the zero if necessary, passes to a normal closure, invokes `FrobAnalytic`, obtains a nonzero Frobenius Dirichlet-series residue from the zero, and uses the explicit formula, Gaussian smoothing, and band rounding to produce frequent prime excess. The qualitative Chebotarev input is derived in `Primes.ChebotarevProof` from the same `FrobAnalytic` data and a Wiener–Ikehara-style Tauberian boundary theorem.
- `HasDigitPrimes` is proved in `Primes.Digit.Exists`. It constructs a `DigitPrime` from arbitrarily large principal degree-one prime ideals and balanced generators, together with reduction maps and bounded-width representatives. The principal-prime existence result uses finite Hecke-character orthogonality via `PrimeDensity.orthogonality`, which depends on the package `Thesis.LTheory`.

The inspected Hecke support chain gives meromorphic continuation and Euler-product identities; it also proves nonvanishing on the full boundary half-plane Re(s) ≥ 1 except for the trivial pole at s=1. For Re(s)=1 this uses an explicit 3–4–1 residue inequality for the trivial Hecke character (PrimeIdeal.Analytic) and for finite-order characters (Frobenius.CharacterSums); for Re(s)>1 it follows from the Euler product. The order at s=1 is -1 for the trivial character and 0 for nontrivial characters, proved separately by a Landau positive-cone argument. This is boundary-line input, not a zero-free theorem in the open critical strip. The checked support modules (`Thesis.Positive`, `Thesis.Continuation`, `Thesis.Nonvanishing`, `Thesis.LTheory`, `Thesis.Standard`, `Thesis.Zeta`, `Thesis.Poisson`, `Thesis.Functional`, `Thesis.Mellin`, `Thesis.Fourier`, `Thesis.Spec`, and selected place/idele/Hecke modules) contain no direct reference to the RH target, `CriticalLine`, or `PrimeTarget`. No source-level circular dependency was found in this inspected support chain. This is a bounded source inspection, not a proof of acyclicity of the complete import graph or a theorem-term audit.

### Analytic continuation, boundary nonvanishing, and the Chebotarev Tauberian input

This pass follows the analytic support used by both `PrimeTarget` and `HasDigitPrimes` to explicit source lemmas. All files below are read at the OpenAI pin listed above; this is source inspection, not a Lean replay.

#### Dedekind-zeta continuation and reflection

The continuation is constructed, not supplied as an RH assumption:

- `Zeta.Trivial.exists_of_trivialL` defines the pole-removed function from the trivial Hecke L-function, g(s) = (s − 1)L₁(s). The proof uses the proved order −1 of the trivial Hecke L-function at s = 1 to show that g is analytic there and g(1) ≠ 0. On Re(s) > 1, `trivialL_eq_dedekindZeta` identifies the Hecke L-function with Dedekind zeta by uniqueness of their Euler products.
- `Zeta.Reflection.hecke_reflect` uses the Tate zeta functional equation to prove that a zero of a primitive Hecke L-function at s in the open strip gives a zero of the inverse character at 1 − s.
- `Zeta.Continuation.existsContinuation` assembles the pole-removed Dedekind-zeta continuation and zero-reflection statement. It invokes `Thesis.assemblyStepLTheory`, `exists_of_trivialL`, and `hecke_reflect`; it does not invoke `CriticalLine` or assume RH.

Checked source blobs: `Zeta.Trivial` `beb2d62ae7d1e53215d533131a55264bcca33b05`; `Zeta.Reflection` `8e2b441a9e94adf37ed6d84e383e66f3e590a853`; `Zeta.Continuation` `38d2ec12f07d7a31703a6b8e23204f201d5a601c`.

#### Hecke nonvanishing on the boundary line

The earlier summary of the Hecke support chain needed one refinement: the source proves more than nonvanishing for Re(s) > 1.

- In `PrimeIdeal.Analytic`, `combo` proves the nonnegative 3–4–1 combination
  3F(1+r) + 4F(s+r) + F(2s−1+r) ≥ 0
  for Re(s) = 1 and r > 0. Passing to residues gives `edge`, and then `nonvanishing` proves the trivial Hecke L-function has no zero for Re(s) ≥ 1, except for its pole at s = 1.
- In `Frobenius.CharacterSums`, `local_nonneg` proves the pointwise inequality
  3 + 4 Re(w) + Re(w²) ≥ 0
  for the relevant normalized Euler value w, using |w| ≤ 1. Its `combo` and `edge` repeat the 3–4–1 residue argument for a general finite-order Hecke character and its square. The resulting `nonvanishing` gives the same boundary-line conclusion for every nontrivial character.
- For Re(s) > 1, nonvanishing follows directly from the Euler product. The order-at-one calculation is separate: `Thesis.L_order_proof` uses the Landau positive-cone argument to obtain order −1 for the trivial character and 0 for a nontrivial character.

Thus the checked support gives zero-freeness on Re(s) ≥ 1, apart from the trivial pole at 1. It does **not** establish zero-freeness in the open critical strip; that is the theorem being reduced to a contradiction. This distinction prevents confusing the classical boundary-line input with the desired RH conclusion.

Checked source blobs: `PrimeIdeal` `383a5329265a300c1fe6cbd9c55209501e12797f`; `CharacterSums` `397f478acd93eb61f6468e0da005e26239036f46`; `Thesis.Nonvanishing` `7ea8eeca511f0aa12541394c64f305726acba5ae`.

#### Frobenius analytic continuation and the local Tauberian theorem

The source route to qualitative Chebotarev is also explicit:

1. `FrobExpansion.frobExpansion` expresses each Frobenius prime-weight function, up to finitely many exceptional primes, as a finite linear combination of Hecke-character prime weights over a cyclic subextension.
2. `Primes.Hecke.hecke_hasResidues` gives each degree-one Hecke-character prime series a meromorphic continuation to Re(s) > 1/2, with residues determined by the orders of the corresponding Hecke L-functions. The correction from higher prime powers is represented by a shifted series and is analytic in that half-plane.
3. `FrobHecke.frobAnalytic` combines those finite continuations and residue identities to prove `FrobAnalytic`: for each Frobenius element, the prime-weight Dirichlet series has the required continuation and its only pole on Re(s) ≥ 1 is at s = 1, with residue 1/[K:ℚ].
4. `Tauberian` is a local Fourier-testing argument, not merely a call to an imported black-box theorem. It constructs a nonnegative integrable kernel with compactly supported Fourier transform, proves `tendsto_of_slowDecrease`, and derives `theta_tendsto` and `Boundary.hasMean`. `ChebotarevProof.ChebAux.densityOne` converts the analytic boundary data to natural-mean density; its interval and band lemmas then give the required positive weight in short logarithmic intervals. `ChebotarevProof.chebotarev` packages that conclusion as the qualitative Chebotarev input used by `PrimeTarget`.

The prime-ideal correction is explicitly bounded by R(p) = 8/p^(3/2), and the proof establishes Σₚ R(p) < ∞, since 3/2 > 1. This is the convergence estimate used to extend the boundary function continuously after subtracting the pole.

Checked source blobs: `FrobHecke` `ad289d22ade62cd54cfd44e884ca7a7929896cd0`; `Primes.Hecke` `a95e52d48932f01d2e1205c8d25eaa55d63ba58b`; `ChebotarevProof` `4fa87f735fd98ee64267123bc08f8939a3941e12`; `Tauberian` `1489547f5ad0f6a5bdcb14f0432be15a1cd6a007`.

This extends the bounded circularity check: the continuation/reflection, Hecke boundary zero-free input, and Tauberian/Chebotarev chain are present in the inspected support modules without a direct source reference back to the RH target. It still does not prove acyclicity of every imported module or identify every declaration in the final kernel proof term.

## Evidence limits

Established:
- the pinned theorem targets and their overlap at Riemann zeta;
- the Sernau target path through Statements.lean to the Mathlib umbrella and the distinct project-wide default build scope;
- a comparison of 8,626 versus 8,531 Mathlib umbrella imports, with 8,502 common module names (inventory overlap only, not theorem-term dependency overlap);
- five selected Mathlib modules on the inspected OpenAI RH source path, including one identical Git blob, one module with identical declaration code after comment/import normalization, identical source bodies for the two inspected non-vanishing theorems, and two version-drift cases;
- a bounded import map through the seven OpenAI root modules and selected descendants, with the core RH comparison chain distinguished from the additional Hecke/Artin transport import;
- a source-level quantifier audit of the finite-comparison contradiction, confirming that the arithmetic cap and geometric lower construction use the same field, digit prime, price pair, parameters, normalized gain, and asymptotic filter;
- source traces for both inputs to the finite comparison: prime excess and qualitative Chebotarev from Frobenius analytic/Tauberian input, and digit primes from principal degree-one primes via Hecke-character density;
- a bounded circularity check of the auxiliary Hecke/Tate support chain, finding no direct source references to the RH target or critical-line statement in the inspected support modules;
- different top-level proof architectures;
- exact root imports and a sample of intermediate imports; a limited textual scan of 17 core files found no explicit `sorry` or top-level `axiom` declarations;
- nine common package names, zero identical revisions, and 50 additional OpenAI project-wide manifest entries;
- a shared Mathlib ancestor and diverged pinned snapshots.

Not established:
- complete transitive-import closure for either RH theorem;
- which third-party package roots are reachable from the target closures;
- complete theorem-term overlap in the two Mathlib revisions or the entire OpenAI target import closure;
- complete acyclicity of all OAI dependencies, or exact proof-term provenance for every auxiliary Hecke/Tate declaration;
- the exact proof-term usage of shared non-vanishing results or all private helper declarations reachable through import all;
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
