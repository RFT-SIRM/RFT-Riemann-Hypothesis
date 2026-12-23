# OpenAI extended Riemann hypothesis formalization

## Pinned source and reproduction status

| Item | Audited value |
|---|---|
| Repository | [openai/math](https://github.com/openai/math) |
| Immutable commit | [0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) |
| Lean project | **lean/** |
| Lean toolchain | **leanprover/lean4:v4.34.1** |
| Mathlib | **d13f23b723b8a846827a245b89c10fc7d3f11612** |
| Lake manifest packages | 59 |
| Scope record | [lean/docs/384.md](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md) |
| Manuscript | [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) |
| External checking record | [Checker record](https://mrubinst.github.io/openai-erh-lean-check/) |
| Local build in this repository | **NOT RUN** |

The source pins are read-only. This audit inspects declarations and imports at the immutable commit; it does not claim a local Lean build or independent replay.

## 1. Exact theorem target

The main theorem is in [OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean).

For every number field \(K\), the file constructs an entire pole-removed function \(g_K\) such that

$$
g_K(1)\ne 0,\qquad
g_K(s)=(s-1)\zeta_K(s)\quad(\Re s>1),
$$

and

$$
0<\Re s<1,\quad g_K(s)=0
\quad\Longrightarrow\quad
\Re s=\frac12.
$$

The Lean declaration is **dedekindZeta_criticalLine**. Its output is the predicate **CriticalLine**, defined in [Rational.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Rational.lean).

The pole is removed in the entire function \(g_K\); the meromorphic continuation is recovered in the source's normal-form convention. The condition \(g_K(1)\ne0\) records the simple pole of \(\zeta_K\), rather than treating \(s=1\) as a zero.

For \(K=\mathbb Q\), the source proves that the Dedekind zeta Dirichlet series agrees with the Riemann zeta series in \(\Re s>1\), then uses uniqueness of analytic continuation to identify their meromorphic continuations away from the pole. **CriticalLine.riemannHypothesis** places the nontrivial zeros in the open strip and transfers the critical-line assertion to Mathlib's RiemannHypothesis.

## 2. The actual Lean proof spine

The root module imports the following proof modules:

| Role | Declaration / module |
|---|---|
| Number-field critical-line target | CriticalLine in Rational.lean |
| A zero off the line forces prime excess | Primes.primeTarget in Primes/Theorem.lean |
| Large digit primes | hasDigitPrimes in Primes/Digit/Exists.lean |
| Uniform arithmetic upper bound | arithmeticBound in Activation/Theorem.lean |
| Geometric unbounded-gain construction | gainLowerBound in Comparison/UnboundedGain.lean |
| Contradiction from the two bounds | critical_line_of_comparison in Comparison/CriticalLine.lean |
| RH specialization | riemannHypothesis in Main.lean |
| Hecke and Artin consequences | LFunction/CriticalStrip.lean |

The central Lean declaration is:

**dedekindZeta_criticalLine = critical_line_of_comparison Primes.primeTarget hasDigitPrimes arithmeticBound gainLowerBound.**

This is the decisive dependency chain. It is not the A/B/C chain of the Alpöge/Sernau compact proof.

### 2.1. From an off-line zero to prime excess

**Primes.primeTarget** proves the implication **not CriticalLine → PrimeTarget**.

Its proof in Primes/Theorem.lean has these steps:

1. Use functional-equation symmetry to move a zero off the line to a zero with real part greater than \(1/2\).
2. Embed the violating number field into its normal closure \(K/\mathbb Q\), so that Frobenius classes can be used.
3. Decompose the relevant Dedekind-zeta residue through Frobenius-indexed Dirichlet series. The residue identity forces at least one Frobenius component to have a pole at the off-line zero.
4. Use the explicit Gaussian formula, a selection argument, smoothing, and rounding to turn that pole into recurring prime excess at arbitrarily large regular scales.

The target **PrimeTarget** is quantified over every rational prime \(q\). For each \(q\), it supplies a Galois element and fixed scale parameters for which the prime-excess condition occurs frequently at arbitrarily large scales. Chebotarev is retained as a separate qualitative input.

The manuscript presents the same reduction in Part I, especially Lemma 3.3 and Proposition 3.4. The Lean implementation is the authoritative source for the formal declaration and its imports; the manuscript supplies the human mathematical exposition.

### 2.2. The arithmetic upper bound

**ArithmeticBound** fixes a pair of functionals \(H\) and \(J\) for a number field and a digit prime. For fixed scale parameters, a Galois element, and a size parameter, it gives a constant \(B\) such that every admissible family at sufficiently large prime-excess scales has normalized gain at most \(B\).

In Comparison/Gain.lean, the normalized gain is

$$
\operatorname{gain}(H,J;V,\mathrm{lows},y)
=
\frac{J(V_{\mathrm{final}})-H(V)-\operatorname{charge}(\mathrm{lows})}{n}.
$$

The admissibility hypotheses control low signals, output heights, and tag tests. The arithmetic theorem is assembled in Activation/Theorem.lean from product-formula, price, pressure, sensor, transfer, and extraction estimates.

### 2.3. The geometric lower bound

**GainLowerBound** uses the same fixed pair \(H,J\). For sufficiently large digit prime \(q\), it constructs admissible families whose gain exceeds any prescribed real number \(R\), at all sufficiently large regular scales.

The implementation obtains this from the digit-circuit and unbounded-gain construction. The supporting chain includes the existence of digit primes with a uniform constant, balanced generators, residue representatives, and the construction assembled in Comparison/UnboundedGain.lean.

### 2.4. The finite-comparison contradiction

**critical_line_of_comparison** assumes that CriticalLine fails. The prime-excess implication supplies a field, digit prime, Galois element, and recurring scales. The arithmetic bound supplies \(B\); the geometric lower bound is applied with some \(R>B\). At a common sufficiently large scale, the same admissible family must have gain both at most \(B\) and at least \(R\), which is impossible.

The manuscript states this as Theorems 5.5 and 5.6. In its notation, for \(A=\lfloor\sqrt{\log m}\rfloor\) and a fixed sufficiently large \(q\), the two estimates are

$$
e(T)\le o(1),
$$

and

$$
e(T)\ge
\frac{\Delta\log q}{100}A-o(A),
\qquad
\Delta=\frac12\int_2^3\frac{dt}{(1+t^2)^{3/2}}>0.
$$

As \(m\to\infty\), the second lower bound grows without bound while the first has nonpositive limiting upper bound. The same-family comparison yields the contradiction.

## 3. Hecke and Artin statements

The source also proves consequences for broader \(L\)-functions. The exact structures are declared in [LFunction/EulerFactors.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/EulerFactors.lean).

- **Hecke:** for every finite-order Hecke character over a number field, the source constructs the Euler factors and meromorphic continuation. For any finite set \(S\) of finite primes, the corresponding \(L\)-function is analytic throughout \(0<\Re s<1\) and nonzero off \(\Re s=1/2\).
- **Artin:** for every finite-dimensional complex representation of the Galois group of a finite Galois extension of number fields, the source constructs the Euler factors and meromorphic continuation. For any finite set \(S\) of omitted factors, the resulting function is analytic and nonzero off the critical line in the open strip. Equivalently, its zeros and poles in the strip can occur only on the critical line.

The source defines **HeckeNonvanishing** and **ArtinNonvanishing** internally, then transports those results to the external idèlic and representation-theoretic formulations. LFunction/Hecke.lean matches idèle and adèle conventions while preserving Euler factors. LFunction/Artin.lean matches Euler polynomials using inertia invariants and arithmetic Frobenius lifts. LFunction/CriticalStrip.lean assembles the Hecke and Artin conclusions from the number-field critical-line theorem, class field theory, and the declared L-theory interfaces.

The omission of a finite set of Euler factors is part of the formal statement, not an incidental implementation detail. The Artin conclusion concerns poles as well as zeros.

## 4. Dependency and scope boundaries

The pinned lean/lake-manifest.json resolves 59 packages. It pins Mathlib to the SHA recorded above; the Lake project also names additional libraries for class field theory, prime number theory, certificates, and other mathematical developments. The root Main.lean imports the OAI.NumberTheory.ExtendedRiemannHypothesis proof modules, not the files under ComparatorChallenges/.

The two ComparatorChallenges files contain sorry placeholders for challenge statements. Those placeholders are not the proof terms used by OAI.NumberTheory.ExtendedRiemannHypothesis.Main; they must not be confused with the theorem implementation. The actual root proof and its theorem chain are the modules listed in Section 2.

The manuscript describes its method as materially different from the Alpöge approach, including when specialized to \(\mathbb Q\). This is a description of the argument, not a completed dependency-independence audit. Both developments use formal libraries, and the full dependency graphs have not yet been compared. Do not call them mathematically independent until S8 is complete.

## 5. What has and has not been checked

**Completed in S3:** the immutable source revision, toolchain, Mathlib manifest, scope record, root theorem types, proof spine, finite-Euler-factor conventions, Hecke/Artin transport modules, and the distinction between proof modules and Comparator challenge templates have been inspected.

**Not completed:** no local checkout, Lean build, cache download, theorem-specific axiom report, or independent checker replay has been performed in this repository. The external checker record is not a local reproduction.

## 6. Next verification gate

S4 must measure the actual build environment and make a go/no-go decision before either full source is built. The OpenAI project has a separate Lean v4.34.1 / Mathlib environment; its resources must be measured independently of the Alpöge/Sernau project. Do not start parallel builds.

After S4, use S7 for a scoped build of the OpenAI target modules if the machine can support it, and S8 for the dependency comparison. The classical reconstruction of the OpenAI finite-comparison argument is separate from the A/B/C reconstruction of the Alpöge/Sernau argument.
