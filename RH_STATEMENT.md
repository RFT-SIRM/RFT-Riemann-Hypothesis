# The Riemann Hypothesis: exact target

## 1. Zeta function and zeros

For complex \(s\) with real part greater than \(1\), the Riemann zeta function is initially defined by the absolutely convergent Dirichlet series

\[
\zeta(s)=\sum_{n=1}^{\infty} n^{-s}.
\]

The function has a meromorphic continuation to the complex plane with a simple pole at \(s=1\). Its trivial zeros occur at the negative even integers. A **nontrivial zero** is a zero in the open critical strip

\[
0<\Re(s)<1.
\]

## 2. Riemann Hypothesis

The target statement is

\[
\boxed{
\forall \rho\in\mathbb C,\quad
\bigl(\zeta(\rho)=0\ \land\ 0<\Re(\rho)<1\bigr)
\Longrightarrow \Re(\rho)=\frac12.
}
\]

Equivalently, every nontrivial zero of the meromorphic continuation of \(\zeta(s)\) lies on the critical line \(\Re(s)=1/2\).

This document fixes the mathematical target. It is not a proof and makes no claim that this repository has established the statement.

## 3. Conventions that must be fixed in formal work

Before a formal theorem or computational test is introduced, its source must state:

- whether the zeta function is represented as a holomorphic function after pole removal or as a meromorphic function;
- the exact definition of the critical strip and the exclusion of trivial zeros;
- whether zeros are counted with multiplicity;
- the normalization of the completed xi-function;
- the exact type and coercions used for complex real parts;
- whether a claim is RH for zeta only or a generalized statement for Dirichlet L-functions.

No theorem name alone is sufficient evidence that the intended statement has been formalized. Its type must be inspected.

## 4. Generalized Riemann Hypothesis scope

The pinned external Lean artifact proves additional statements for Dirichlet L-functions. Those statements are recorded separately in proof_audit/FIVE_THEOREMS.md.

The present project is named for RH. It audits the Dirichlet L-function results because they are part of the published external proof, but it will not silently identify the zeta-only statement with every possible formulation of GRH. Modulus, character, primitivity, pole, and critical-strip conventions must be recorded individually.

## 5. Notation

- \(\Re(s)\): real part of a complex number \(s\).
- \(\Im(s)\): imaginary part of \(s\).
- \(\zeta(s)\): meromorphic continuation of the Riemann zeta function.
- \(\rho\): a nontrivial zero of \(\zeta(s)\).
- \(\Lambda(n)\): von Mangoldt function.
- \(\psi(x)=\sum_{n\le x}\Lambda(n)\): second Chebyshev function.
- \(\pi(x)\): prime-counting function.
- \(\operatorname{Li}(x)\): logarithmic integral, with the convention stated by the cited source.

For every later document, a formula that depends on a convention must state that convention locally or point to a pinned definition.
