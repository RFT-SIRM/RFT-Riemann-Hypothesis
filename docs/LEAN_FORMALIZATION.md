# Lean formalization of the graph-Artin results

## Status

**Initial algebraic tranche: LEAN_CHECKED_LOCAL.** The root Lake project and all declarations listed below built successfully with Lean's kernel on commit `8facb7809c76f517a2508438f0a9a0178d633d81`. The theorem-specific axiom audit completed in the same workflow.

This is a partial formalization. It does **not** close the full graph-Artin or weak-limit proof stage.

## Pinned environment

- Lean toolchain: `leanprover/lean4:v4.37.1`
- Mathlib tag: `v4.37.1`
- Mathlib commit: `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`
- Dependency lock: `lake-manifest.json`
- Build target: `lake build GraphArtin`
- Axiom report: `lake env lean GraphArtin/AxiomAudit.lean`

The local project is separate from the read-only external RH proof artifacts audited in this repository. It does not import or use either external RH proof.

## Kernel-checked declarations

### Scalar recurrence consequences

`GraphArtin/FourCycle.lean` defines a rational sequence by
$$
T_0=-\frac{2}{27},\qquad T_{k+1}=3T_k+\frac{10}{81},
$$
and proves its closed form
$$
T_k=-\frac{3^k+5}{81}.
$$
The level-indexed version is defined by \(T_m^{\mathrm{level}}=T_{m-1}\). Lean proves the corresponding closed form and recurrence, and proves the exact rational simplification of the expression
$$
\Delta_m^{(4)}
=\frac{8T_m^{\mathrm{level}}}{3(3^m+1)}
=-\frac{8(3^{m-1}+5)}{243(3^m+1)}.
$$

**Boundary:** the Lean source currently takes the scalar recurrence as its definition. It does not yet formalize the graph-theoretic enumeration and boundary-gluing argument that derives this recurrence from the actual weighted simple four-cycles. Nor does it yet prove that the defined expression \(\Delta_m^{(4)}\) equals the fourth-moment difference of the finite graph-Artin determinant-root measures.

### Pointwise Stieltjes-kernel algebra

`GraphArtin/Stieltjes.lean` proves:

- a nonzero root of \(3r^2-\lambda r+1=0\) satisfies \(3r+r^{-1}=\lambda\);
- given \(r_1+r_2=\lambda/3\) and \(r_1r_2=1/3\), the symmetric resolvent reduces to one quadratic denominator;
- the pointwise rational identity
$$
\frac12\left(\frac1{z-r_1}+\frac1{z-r_2}\right)
=
\frac1{2z}
+\frac{3-z^{-2}}2\frac1{3z+z^{-1}-\lambda}.
$$

**Boundary:** this is a pointwise identity for complex numbers under explicit nonzero-denominator hypotheses. It is not yet a theorem about integrating against the limiting spectral measure. It does not prove weak convergence, analytic boundary values, or the actual support.

## Axiom audit

`GraphArtin/AxiomAudit.lean` prints the dependencies of all eight declarations. Each reports exactly the same standard Lean/Mathlib axiom set:

`[propext, Classical.choice, Quot.sound]`

No `sorryAx` appears in any of the eight reports. The proofs are accepted by the Lean kernel. This is a local axiom report, not a claim that every mathematical input used by the wider graph-Artin project has been formalized.

## Still outside Lean

The following parts remain written proofs with source-pinned numerical regressions; they are **not** claimed as Lean theorems:

1. The finite Sierpiński graph construction, face/edge partition, Q8/C4 voltage assignments, and connected-cover proofs.
2. The combinatorial four-cycle classification, boundary-cycle weights, exceptional orientation flip, and derivation of the recurrence \(T_{m+1}=3T_m+10/81\) from graph gluing.
3. The identification of the fourth-moment expression with actual finite determinant-root moments.
4. The Bass–Stark–Terras determinant specialization and exact finite-level universal pole orders.
5. The two local face-gap inequalities, rank-six spectral comparison, and sharpened support enclosure.
6. Local weak convergence, the limiting quadratic-root push-forward, and the measure-level Stieltjes transform.
7. The matrix-valued Schur/Dirichlet recursion, complex half-plane estimate, derivative series, and geometric tail bound.

## Next formalization sequence

1. Define each finite Sierpiński graph and its face/edge data in Lean; prove the edge partition and three-copy gluing identities.
2. Define the exact Q8/C4 edge labels and prove the voltage-cover group, connectedness, and representation statements.
3. Prove the simple four-cycle classification and weighted boundary update; derive the scalar recurrence from the graph rather than postulating it.
4. Define the finite twisted adjacency/Laplacian matrices and prove the fourth-moment trace identity, including the cycle-holonomy sum.
5. Formalize the Bass determinant identity and universal pole multiplicities.
6. Prove the local face gap for both signs and the rank-six empirical spectral comparison.
7. Formalize the weak-limit/push-forward argument and lift the pointwise Stieltjes identity to measures.
8. Formalize the complex Schur complement, differentiated recursion, and explicit tails.

The full formalization gate remains open until these graph, operator, spectral, measure, and analytic statements are kernel-checked at the pinned revisions, with theorem-specific axiom reports. The graph-Artin results do not establish a classical zeta/RH bridge, and no proof of RH is claimed.
