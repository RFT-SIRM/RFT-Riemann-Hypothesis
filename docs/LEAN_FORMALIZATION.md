# Lean formalization of the graph-Artin results

## Status

**Local status: LEAN_CHECKED_LOCAL for the algebraic, preliminary graph-geometry, exact face-edge-coverage, and individual-face nondegeneracy/cardinality slices.** The initial algebraic tranche was kernel-checked at `8facb7809c76f517a2508438f0a9a0178d633d81`; child-map geometry at `1bba785461801796b50a73522fd0b1b3c8198363`; edge coverage at `1f1adcedf7b50a30fd5ca054c385698e2977d25b`; and individual-face nondegeneracy/cardinality at `96558e4403f235a62d16d912b5a3cf8225b6bf4f`. On the latest revision, Lean 4.37.1 / Mathlib v4.37.1 passed `lake build GraphArtin` and the full 32-declaration theorem-specific axiom audit.

This remains a partial formalization. It does **not** close the full graph-Artin or weak-limit proof stage.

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
The level-indexed version is defined by $T_m^{\mathrm{level}}=T_{m-1}$. Lean proves the corresponding closed form and recurrence, and proves the exact rational simplification of the expression
$$
\Delta_m^{(4)}
=\frac{8T_m^{\mathrm{level}}}{3(3^m+1)}
=-\frac{8(3^{m-1}+5)}{243(3^m+1)}.
$$

**Boundary:** the Lean source currently takes the scalar recurrence as its definition. It does not yet formalize the graph-theoretic enumeration and boundary-gluing argument that derives this recurrence from the actual weighted simple four-cycles. Nor does it yet prove that the defined expression $\Delta_m^{(4)}$ equals the fourth-moment difference of the finite graph-Artin determinant-root measures.

### Pointwise Stieltjes-kernel algebra

`GraphArtin/Stieltjes.lean` proves:

- a nonzero root of $3r^2-\lambda r+1=0$ satisfies $3r+r^{-1}=\lambda$;
- given $r_1+r_2=\lambda/3$ and $r_1r_2=1/3$, the symmetric resolvent reduces to one quadratic denominator;
- the pointwise rational identity
$$
\frac12\left(\frac1{z-r_1}+\frac1{z-r_2}\right)
=
\frac1{2z}
+\frac{3-z^{-2}}2\frac1{3z+z^{-1}-\lambda}.
$$

**Boundary:** this is a pointwise identity for complex numbers under explicit nonzero-denominator hypotheses. It is not yet a theorem about integrating against the limiting spectral measure. It does not prove weak convergence, analytic boundary values, or the actual support.

### Preliminary exact barycentric graph geometry

`GraphArtin/Sierpinski.lean` introduces `SGVertex := Nat × Nat × Nat` with level weight equal to the sum of the three coordinates. The three child maps add (2^m) to, respectively, the first, second, or third coordinate:
[
(a,b,c)mapsto(2^m+a,b,c),quad
(a,b,c)mapsto(a,2^m+b,c),quad
(a,b,c)mapsto(a,b,2^m+c).
]
The file defines recursive finite vertex, edge, and face families using these maps.

The kernel-checked geometry declarations prove:
- all three child maps are injective;
- each map sends a level-(m) coordinate triple to coordinate sum (2^{m+1});
- if two different child maps send level-(m) triples to the same point, that point is forced to be their corresponding midpoint ((2^m,2^m,0)), ((2^m,0,2^m)), or ((0,2^m,2^m));
- every element of the recursively defined `sgVertices m` has coordinate sum (2^m).

**Boundary:** these are exact coordinate, child-map, face-list, and index-modulo-three lemmas, not yet a complete formalization of the pinned index-ordered graph builder. The source correspondence for vertex indices and face indices, exact cardinalities, duplicate-free edge/face ownership, the pairwise-disjoint face-edge partition, the source's oriented flux-edge convention, and the exceptional copy-2 orientation reversal are not yet formalized. The modulo-three axis rule is defined on the Lean face-list index and its inheritance across positive-depth child blocks is kernel-checked; matching that abstract indexing to the pinned Python traversal remains open.

### Exact recursive face-edge coverage

`GraphArtin/Sierpinski.lean` defines the three sides of an ordered face as an unordered finite set and recursively unions these side sets along a face list. Lean proves the exact identity

```lean
sgEdges m = sgFaceEdgesList (sgFacesOrdered m)
```

for every level `m`. The proof is by induction on the three-copy construction: mapping a child face maps precisely its three sides, and concatenating the child face lists corresponds to unioning their edge families. Lean also proves `sgFaceFluxEdge_mem_graph`, so the distinguished first side of every face in the ordered traversal is an element of the recursively defined graph edge set.

**Boundary:** this is an equality of unions, hence exact edge coverage in both directions. It is **not yet a partition theorem**: pairwise disjointness of side sets belonging to distinct leaf faces, uniqueness of face ownership for each edge, and the exact edge/face counts remain open. It also concerns the recursive barycentric model; the exact vertex-index and orientation correspondence with the pinned Python builder remains a separate gate. The source revision containing the kernel-checked declarations is `1f1adcedf7b50a30fd5ca054c385698e2977d25b`.
### Nondegenerate ordered leaf faces

`GraphArtin/Sierpinski.lean` defines `sgFaceVerticesDistinct` and proves `sgFacesOrdered_nondegenerate`: every face in `sgFacesOrdered m` has three pairwise distinct vertices, for every level `m`. It then proves `sgFaceEdges_card_of_vertices_distinct` and `sgFacesOrdered_faceEdges_card`, so the finite set of unoriented sides of each individual ordered face has cardinality exactly three.

**Boundary:** these are per-face statements. They establish that a face is nondegenerate and has three distinct sides; they do **not** establish that face-edge sets from different faces are disjoint, that an edge has a unique face owner, or the global vertex/edge/face counts. Combined with `sgEdges_eq_sgFaceEdgesList`, the current library proves coverage by three-sided nondegenerate faces, but not yet a partition. The declarations were kernel-checked at `96558e4403f235a62d16d912b5a3cf8225b6bf4f`.
## Axiom audit

`GraphArtin/AxiomAudit.lean` audits all 32 declarations. Twenty-six report the standard Lean/Mathlib axiom set `[propext, Classical.choice, Quot.sound]`; the three child-map injectivity declarations report only `[propext]`; `sgFacesOrdered_nondegenerate` reports `[propext, Quot.sound]`; `sgFaceAxis_lt_three` and `sgFaceVerticesDistinct_map` report no axiomatic dependencies. No `sorryAx` appears in any report.

`[propext, Classical.choice, Quot.sound]`

The three child-map injectivity declarations report only `[propext]`, and `sgFaceAxis_lt_three` has no axiomatic dependencies. No `sorryAx` appears in any of the 28 reports. The proofs are accepted by the Lean kernel. This is a local axiom report, not a claim that every mathematical input used by the wider graph-Artin project has been formalized.

## Still outside Lean

The following parts remain written proofs with source-pinned numerical regressions; they are **not** claimed as Lean theorems:

1. Pairwise disjointness of side sets belonging to distinct ordered leaf faces, or the equivalent at-most-one-common-vertex theorem; unique edge ownership and the full face-edge partition; exact global vertex/edge/face cardinalities; and correspondence with the pinned index-ordered source graph.
2. The source-index correspondence for face and vertex order, the oriented flux-edge convention, Q8/C4 voltage assignments and connected-cover proofs, and the exceptional copy-2 orientation reversal. The modulo-three rule and child-block inheritance have been proved for the Lean face-list index, but the source-index identification remains open.
3. The combinatorial four-cycle classification, boundary-cycle weights, and derivation of the recurrence $T_{m+1}=3T_m+10/81$ from graph gluing.
4. The identification of the fourth-moment expression with actual finite determinant-root moments.
5. The Bass–Stark–Terras determinant specialization and exact finite-level universal pole orders.
6. The two local face-gap inequalities, rank-six spectral comparison, and sharpened support enclosure.
7. Local weak convergence, the limiting quadratic-root push-forward, and the measure-level Stieltjes transform.
8. The matrix-valued Schur/Dirichlet recursion, complex half-plane estimate, derivative series, and geometric tail bound.

## Next formalization sequence

1. Prove that distinct ordered leaf faces share at most one vertex, hence their three-side Finsets are pairwise disjoint; combine this with the already kernel-checked coverage identity to obtain unique edge ownership and a face-edge partition. Then prove exact vertex/edge/face counts and the bijection with the pinned source's vertex and face indices.
2. Complete the source-index and oriented-edge correspondence, then formalize the Q8/C4 transports and the unique copy-2 orientation reversal; prove the voltage-cover group, connectedness, and representation statements. The abstract modulo-three face-axis rule and child-block inheritance are already kernel-checked.
3. Prove the simple four-cycle classification and weighted boundary update; derive the scalar recurrence from the graph rather than postulating it.
4. Define the finite twisted adjacency/Laplacian matrices and prove the fourth-moment trace identity, including the cycle-holonomy sum.
5. Formalize the Bass determinant identity and universal pole multiplicities.
6. Prove the local face gap for both signs and the rank-six empirical spectral comparison.
7. Formalize the weak-limit/push-forward argument and lift the pointwise Stieltjes identity to measures.
8. Formalize the complex Schur complement, differentiated recursion, and explicit tails.

The full formalization gate remains open until these graph, operator, spectral, measure, and analytic statements are kernel-checked at the pinned revisions, with theorem-specific axiom reports. The graph-Artin results do not establish a classical zeta/RH bridge, and no proof of RH is claimed.
