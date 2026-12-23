# Five theorem declarations in the compact Lean artifact

**Pinned source:** lsernau/grh-lean  
**Commit:** 72fead102f663d5c7a407964a13dc0cf9d977207  
**Directory:** grh-compact/

The five declarations are not five different Riemann Hypotheses. The source contains one Mathlib RH theorem, an explicit zeta-zero formulation, and three Dirichlet L-function statements.

## Exact local statement definitions

Statements.lean imports only Mathlib and defines the aliases below.

### Zeta zeros

~~~lean
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 →
    (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) →
    s ≠ 1 →
    s.re = 1 / 2
~~~

This excludes the trivial zeros at negative even integers and the pole at s = 1; all remaining zeros in the statement must have real part 1/2.

### Dirichlet L-function non-vanishing

~~~lean
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re →
    (χ ≠ 1 ∨ s ≠ 1) →
    DirichletCharacter.LFunction χ s ≠ 0
~~~

The disjunction excludes exactly the case in which the character is principal and s = 1. The quantifier ranges over every positive modulus and every Dirichlet character, not only primitive characters.

### Zeros of general Dirichlet L-functions

~~~lean
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re →
    s.re < 1 →
    DirichletCharacter.LFunction χ s = 0 →
    s.re = 1 / 2
~~~

### Primitive Dirichlet characters

~~~lean
def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N),
    χ.IsPrimitive →
    ∀ s : ℂ,
      0 < s.re →
      s.re < 1 →
      DirichletCharacter.LFunction χ s = 0 →
      s.re = 1 / 2
~~~

The primitive-character result is a separately exposed specialization of the preceding general-character result.

## Five declarations in src/Main.lean

| Declaration | Exact return type | Role |
|---|---|---|
| riemannHypothesis | RiemannHypothesis | Mathlib's RH proposition. |
| riemannZeta_eq_zero_re | RiemannZetaZerosOnLine | Explicit zero-location formulation for zeta. |
| LFunction_ne_zero_of_half_lt_re | DirichletLNonvanishingRightOfHalf | Non-vanishing to the right of the critical line. |
| LFunction_eq_zero_re | DirichletLZerosOnLine | Zero-location statement in the open strip for all Dirichlet characters. |
| LFunction_eq_zero_re_of_isPrimitive | PrimitiveDirichletLZerosOnLine | Primitive-character specialization. |

The implementation connects them as follows:

~~~lean
theorem riemannHypothesis : RiemannHypothesis :=
  New.zeta_zeros_on_line New.grh

theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine :=
  riemannHypothesis

theorem LFunction_ne_zero_of_half_lt_re :
    DirichletLNonvanishingRightOfHalf :=
  New.grh

theorem LFunction_eq_zero_re : DirichletLZerosOnLine :=
  New.zeros_on_line New.grh

theorem LFunction_eq_zero_re_of_isPrimitive :
    PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
~~~

All five statements are consequences of the same central non-vanishing theorem New.grh; they are not five independent proof strategies.

## Scope and verification boundary

- The zeta statement explicitly excludes the pole and trivial zeros.
- The general Dirichlet L-function statements quantify over all positive moduli and characters; the primitive result is a specialization.
- Statements.lean states the target propositions. Main.lean supplies their proofs through the common argument.
- The upstream project reports the axiom set propext, Classical.choice, and Quot.sound. This repository has not yet replayed the pinned build or run its axiom report locally.
- The exact source is read-only. This file records a mathematical map; it does not copy the proof implementation.

The classical RH equivalence criteria (Li, Weil, Nyman–Beurling, Robin, Lagarias, and prime-counting) are separate mathematical formulations and are catalogued under criteria/.
