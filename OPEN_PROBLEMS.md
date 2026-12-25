# Open problems

These problems are intentionally narrow enough to be testable. Their numbering is stable; completed items will be marked solved rather than removed.

## RH-AUDIT-01 — Reproduce the pinned compact Lean proof

Build the compact project at the exact source revision, toolchain, and Mathlib manifest. Record full build output, resource use, theorem statements, and axioms. Then repeat the source-reported Comparator and independent-kernel checks where the environment permits.

**Acceptance:** a clean, reproducible report tied to the exact pinned SHA. A build at an unpinned later revision does not satisfy this item.

## RH-AUDIT-02 — Map the five theorem statements

Record the exact declaration types, their imported definitions, the modulus and character quantifiers, exceptional poles, and the relationship between the zeta-only and Dirichlet L-function statements.

**Acceptance:** a statement-by-statement table citing source paths and exact declarations, with no reliance on theorem names alone.

## RH-AUDIT-03 — Reproduce the OpenAI extended formalization

Reproduce the OpenAI Math snapshot at commit `0a7d702ba75db81ba09de7600adeefcd637588c1` in its separate Lean v4.34.1 / Mathlib environment. Record the exact Dedekind-zeta, Dirichlet, Hecke, and Artin declarations and their dependencies.

**Acceptance:** clean reproduction and a report of the exact theorem statements, assumptions, checker status, resource use, and all failures.

## RH-AUDIT-04 — Compare the two external proof lines

Compare the Alpöge/Sernau and OpenAI developments at the level of definitions, imported theorems, intermediate statements, and proof dependency graphs.

**Acceptance:** an evidence-backed classification of shared components and genuinely distinct proof inputs. Different repositories and toolchain versions alone are not evidence of independent proofs.

## RH-RECON-01 — Reconstruct the shortened proof

Rebuild the 15-step outline as a dependency graph. Identify the exact reduction to a one-sided bound for a prime sum, the imaginary quadratic field and inert-prime conditions, and the role of the main inequality.

**Acceptance:** each edge in the dependency graph is either proved in a classical source, proved in the Lean source, or explicitly marked open.

## RH-RECON-02 — Understand the central theorems A, B, and C

The public outline states and sketches these three central theorems but does not supply their complete classical proofs.

**Acceptance:** a complete human-readable derivation for each theorem, or a precise list of missing lemmas and dependencies.

## RH-CRIT-01 — Freeze exact definitions for the classical criteria

Audit the Li, Weil, Nyman–Beurling, Robin, Lagarias, and prime-counting formulations. Keep the Robin and Lagarias inequalities distinct, and fix the Weil test-function class and sign convention.

**Acceptance:** every criterion has a complete statement, exact hypotheses, a primary reference, and a verified equivalence source.

## RH-NEW-01 — Select one independent RFT-SIRM target

Choose one precise lemma or positivity estimate only after RH-AUDIT-01, RH-RECON-01, and RH-CRIT-01 have enough evidence to make an informed choice.

**Acceptance:** the target has a proved logical implication to a selected RH criterion and a credible novelty assessment.

## RH-BRIDGE-01 — Establish a genuine arithmetic bridge

Determine whether any RFT-SIRM invariant or operator admits a rigorous map to a zeta/L-function or prime-counting object. Candidate types include explicit formulae, trace identities, determinant identities, or proven transform relations.

**Acceptance:** a theorem with domains, codomains, assumptions, normalization, and proof. Analogies or numerical similarities do not satisfy the item.

## RH-FORMAL-01 — Formalize the first new theorem

Formalize a new result only after a complete paper proof and exact source dependencies exist.

**Acceptance:** pinned Lean/Mathlib build, no unapproved axioms or placeholders, successful theorem-specific axiom audit, and an independent verification report where feasible.


## RFT-SG-GREEN-01 — Independently review the all-level finite-graph theorem

Review the induction in proof_audit/CYCLE_GREEN_PAIR_RECURSION.md against the pinned graph and operator sources. Check the base Green potentials, the induction proving that the copy-2 reversal occurs at every level and affects exactly the distinguished flux edge, invariance of the two local Green drops, and the one-dimensional macro-cycle decomposition.

**Acceptance:** an independent line-by-line mathematical review or a Lean development at a pinned toolchain with theorem-specific axiom and dependency reports. This task does not close the separate RH bridge.


## RH-GRAPH-ARTIN-LEAN-01 — Complete the Lean formalization of the graph-Artin results

**Initial algebraic tranche passed:** at commit `8facb7809c76f517a2508438f0a9a0178d633d81`, the pinned Lean 4.37.1 / Mathlib v4.37.1 project built successfully and the theorem-specific axiom audit completed. The scalar recurrence consequences and pointwise quadratic-root Stieltjes-kernel identities are recorded as `LEAN_CHECKED_LOCAL` claims `RFT-GRAPH-ARTIN-LEAN-001` and `RFT-GRAPH-ARTIN-LEAN-002`.

**Preliminary graph-geometry slice passed:** at commit `1bba785461801796b50a73522fd0b1b3c8198363`, `GraphArtin/Sierpinski.lean` defines the exact integer-barycentric child maps and recursive finite vertex, edge, and face families. The local kernel proves child-map injectivity, level-weight preservation, forced pairwise midpoint collisions, and the level-weight invariant for every recursively defined vertex. The expanded `AxiomAudit` covers 18 declarations; no `sorryAx` is reported. The exact scope and limitations are recorded in [LEAN_FORMALIZATION.md](docs/LEAN_FORMALIZATION.md).

**Remaining work before this formalization gate can be closed:**
1. Prove correspondence with the pinned index-ordered graph builder, including vertex/face ordering, vertex/edge/face counts, duplicate-free edge and face families, the exact pairwise intersections on generated vertex sets, and the face-edge partition.
2. Formalize the source's index-oriented flux-edge convention, modulo-three face-axis assignment, the unique copy-2 orientation reversal, and the Q8/C4 voltage-cover groups and connectedness.
3. Derive the weighted simple four-cycle recurrence from the graph gluing instead of taking it as an input definition.
4. Prove the finite fourth-moment trace identity for the Q8/C4 determinant-root measures.
5. Formalize the Bass determinant specialization and universal pole multiplicities.
6. Formalize local face gaps, rank-six spectral comparison, and the sharpened support enclosure.
7. Formalize weak convergence, the limiting quadratic-root push-forward, and the measure-level Stieltjes identity.
8. Formalize the complex Schur/Dirichlet recursion, half-plane positivity, differentiated series, and geometric tails.

**Acceptance:** all of the above are proved by the local Lean kernel with pinned toolchain and Mathlib revisions, theorem-specific axiom reports, no `sorryAx`, and explicit source/dependency boundaries. Python numerical regressions remain independent diagnostics, not proofs.

## RH-GRAPH-ARTIN-01 — Determine the limiting Q8/C4 graph-Artin pole distribution (WEAK-LIMIT THEOREM SOLVED — 25 December 2026)

**Solved result:** [GRAPH_ARTIN_WEAK_LIMIT.md](proof_audit/GRAPH_ARTIN_WEAK_LIMIT.md) proves weak convergence of the normalized non-universal pole measures for the Q8 representation and for either C4 character. The limit is the quadratic-root push-forward of the unique limiting local spectral measure of the twisted adjacency operators. The proof uses local weak convergence of the voltage-labelled graphs, convergence of the three-corner boundary resolvent, and a finite-rank determinant comparison followed by logarithmic-potential compactness.

**Exact characterization:** if $\sigma_\rho$ is the limiting adjacency spectral measure, then
$$
\mu_\rho=\frac12\int\left(\delta_{r_+(\lambda)}+\delta_{r_-(\lambda)}\right)d\sigma_\rho(\lambda),
\qquad
3r_\pm(\lambda)^2-\lambda r_\pm(\lambda)+1=0.
$$
Its support is characterized by the same quadratic relation over $\operatorname{supp}\sigma_\rho$ and is contained in $\{|u|=1/\sqrt3\}\cup[-1,-1/3]\cup[1/3,1]$. The Q8 and C4 limits are distinct, with fourth-moment difference $-8/729$.

**New analytic tool:** [GRAPH_ARTIN_STIELTJES.md](proof_audit/GRAPH_ARTIN_STIELTJES.md) gives the adjacency Stieltjes transform for real $w>2+\sqrt3$, with tail $(1+64/\delta^2)/(\delta\,3^{M+1})$, $\delta=w-(2+\sqrt3)$, and for every nonreal $w$, with tail $(1+64/\eta^2)/(\eta\,3^{M+1})$, $\eta=|\operatorname{Im}w|$. The latter follows from the sign-definite imaginary part of the Schur complement and provides the analytic transform throughout both half-planes. The pole-measure Stieltjes transform follows from $m_\mu(z)=1/(2z)+(3-z^{-2})m_\sigma(3z+1/z)/2$.

**Sharper support bound:** the two local-face gaps for $H_-$ and $H_+$, combined with the rank-six corner correction, give $\operatorname{supp}\sigma_\rho\subset[-2-\sqrt3,2+\sqrt3]$. Therefore the limiting non-universal poles lie in the inverse image of this shorter interval under $z\mapsto3z+1/z$, contained in the circle $|z|=1/\sqrt3$ and the two real intervals $[-a_+,-a_-]$ and $[a_-,a_+]$, with $a_\pm=(2+\sqrt3\pm\sqrt{4\sqrt3-5})/6$.

**Numerical reconnaissance:** CI now samples the Poisson-smoothed values $-\pi^{-1}\operatorname{Im}m_\sigma(x+i\eta)$ for two small positive $\eta$ values across the sharper enclosure. These finite-$\eta$ profiles help identify candidate support components but are not an exact support theorem.
**Remaining refinements:** the actual support components or an explicit density of $\sigma_\rho$ are not established; they require analysis of the Stieltjes boundary values. Any arithmetic interpretation still requires a separate theorem. The graph-Artin result is not a classical Riemann-Hypothesis proof and does not close RH-BRIDGE-01.
