# Magnetic spectral-decimation compatibility audit

**Status:** exact source audit plus finite exact symbolic checks. No existing operator definition is changed. This note determines which published magnetic spectral-decimation theorem can and cannot be applied to the pinned SU(2) connection family.

## 1. Frozen source definitions

The graph and operator are taken from the exact GFT dependency at Evgeny-Theorem commit [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687):

- `src/graph/sg_graph.py`, blob `f0c19818bae4936a783edc0d01a7dd1b4745fa0f`;
- `src/operators/operators.py`, blob `1375dadf9c5dc2473cd77d1ededde88888252447`;
- `src/su2/su2_utils.py`, which defines `su2_rotation(axis, theta) = cos(theta/2) I - i sin(theta/2) sigma_axis`.

The relevant operator construction is precise:

1. `sg_tree_graph_with_faces` returns each elementary upward face as an ordered triple `(a,b,c)`. The order is inherited from the base face under orientation-preserving contractions, so it is counterclockwise in the planar embedding.
2. `build_su2_bundle` assigns the flux matrix to the **unordered** edge `tuple(sorted((a,b)))`.
3. The matrix is then placed in the increasing-vertex-index direction: the block from the smaller index to the larger index is `-U\), and the reverse block is `-U.conj().T`.
4. The non-commuting model uses axis `i mod 3`; the commuting control fixes the axis to \(z\).

This is a legitimate, definite connection convention. It is not silently replaced here by a face-oriented convention.

## 2. The commuting control has a nonuniform upward flux profile

Put \(\phi=\theta/2\). In the \(z\)-eigenbasis, the commuting SU(2) operator splits into two conjugate scalar magnetic channels. In one channel, the edge transport in the increasing-index direction is

$$
u=e^{-i\phi}.
$$

For an ordered, counterclockwise upward face \(f_i=(a_i,b_i,c_i)\), its scalar holonomy is therefore

$$
\operatorname{Hol}(f_i)=
\begin{cases}
e^{-i\phi},&a_i<b_i,\\
e^{+i\phi},&a_i>b_i.
\end{cases}
$$

The sign is not an arbitrary choice of cycle orientation: the geometric face order is fixed by the graph builder, while the connection matrix is attached to the edge after sorting its vertex indices.

Let \(n_m\) be the number of upward faces with \(a_i>b_i\) at level \(m\). The GFT copy-order argument in [LEVEL_RECURRENCE.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/LEVEL_RECURRENCE.md), Lemma 2, gives an exact induction once the corner-face index is made explicit.

Let \(r_m\) be the index of the unique upward face whose flux edge is incident to the right-hand outer corner \(c_1=(1,0)\) in the level-\(m\) graph. At level 1, \(r_1=1\). In the next level, \(c_1\) lies in copy 1, whose face block begins at index \(3^m\), so

$$
r_{m+1}=3^m+r_m,
\qquad
r_m=\frac{3^m-1}{2}.
$$

Now assemble level \(m+1\) from its three copies. Copies 0 and 1 preserve all vertex-pair orders. In copy 2, the only possible order reversal is for a pair containing the old corner \(c_1\). Its unique incident flux edge is precisely the corner edge indexed by \(r_m\). The face is counterclockwise and its horizontal flux edge runs from the newly introduced left endpoint to the old right-hand corner; because that corner was already created in copy 1, the increasing-index edge direction is the reverse of the face direction. Thus this one previously positive face becomes reversed in copy 2. No other flux edge changes orientation. Its global face index in the parent is

$$
j_{m+1}=2\cdot3^m+r_m
=\frac{5\cdot3^m-1}{2}.
$$

All previously reversed faces are copied into each of the three blocks without further changes. Therefore

$$
n_1=0,\qquad n_{m+1}=3n_m+1,
\qquad
\boxed{n_m=\frac{3^{m-1}-1}{2}}.
$$

Since \(r_m=(3^m-1)/2\equiv1\pmod3\) for every \(m\ge1\), and each parent copy-block offset is a multiple of three, every newly reversed face index \(j_{m+1}\) is also \(1\pmod3\). Hence all reversed faces have index \(1\pmod3\). In the non-commuting model the orientation reversals occur only among the \(y\)-axis faces; the \(x\)- and \(z\)-axis upward faces retain the positive sign.

A direct enumeration of the pinned graph builder for levels 1 through 6 independently gives:

| Level \(m\) | Upward faces | Positive sign | Reversed sign | Reversed fraction |
|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 | 0 |
| 2 | 9 | 8 | 1 | 1/9 |
| 3 | 27 | 23 | 4 | 4/27 |
| 4 | 81 | 68 | 13 | 13/81 |
| 5 | 243 | 203 | 40 | 40/243 |
| 6 | 729 | 608 | 121 | 121/729 |

The reversed fraction tends to \(1/6\). For the commuting control and generic \(\theta\notin2\pi\mathbb Z\), the upward triangle holonomies therefore take two distinct values. They are not a constant upward flux.

## 3. Why Chen–Guo magnetic spectral decimation does not apply directly

Chen and Guo define a magnetic Laplacian on the Sierpiński gasket by requiring **the same flux \(\alpha\) through every upward unit triangle and the same flux \(\beta\) through every downward unit triangle**. Their edge transports are unit complex numbers and their operator is the degree-normalized Laplacian

$$
(L_N^\omega f)(x)=\frac{1}{\deg(x)}
\sum_{y\sim x}\bigl(f(x)-\omega_{xy}f(y)\bigr),
$$

self-adjoint in the weighted space \(L^2(V_N,\deg)\). Their spectral-decimation theorem uses the resulting uniform \((\alpha,\beta)\) data and a three-parameter map. See Chen–Guo, [arXiv:1909.05662](https://arxiv.org/abs/1909.05662), especially Definition 1.2, equations (1.4), (3.23)–(3.31), and Proposition 3.3; the paper's text is also available at [this full-text page](https://www.researchgate.net/publication/335788181_Spectral_decimation_of_the_magnetic_Laplacian_on_the_Sierpinski_gasket_Solving_the_Hofstadter-Sierpinski_butterfly).

There are **two independent mismatches** with the current GFT control:

1. Its upward face flux is nonuniform, as shown in Section 2. The Chen–Guo theorem assumes one \(\alpha\) for all upward triangles.
2. GFT uses the combinatorial operator \(H=D-A_\omega\), whereas Chen–Guo use \(D^{-1}H\) (equivalently the similar symmetric normalized operator \(D^{-1/2}HD^{-1/2}\)). The degree matrix is not a scalar multiple of the identity on these gasket graphs, so the spectra are not related by a constant rescaling.

The flux-matching issue is present before the normalization issue. It is therefore incorrect to cite the Chen–Guo recursion as a theorem about the current commuting control.

### A separately defined uniform-face comparison

One can define a different scalar comparison connection by assigning the phase in the **oriented face direction**, rather than in the increasing-index direction. That makes every upward face holonomy \(e^{-i\phi}\). A finite enumeration through level 6 finds the downward unit triangles have the opposite holonomy \(e^{+i\phi}\), corresponding to the uniform pair

$$
\alpha=-\frac{\theta}{4\pi}\pmod1,\qquad
\beta=+\frac{\theta}{4\pi}\pmod1
$$

under Chen–Guo's convention \(\operatorname{Hol}(\gamma)=e^{2\pi i\alpha}\). This is a **different connection**, not a gauge rewriting of the current one. Moreover, to use the published spectral-decimation formula one must still replace or separately analyze the combinatorial operator normalization.

The distinction is visible in an exact finite calculation. For one scalar channel, let \(H_m^{\mathrm{index}}\) be the current commuting control and \(H_m^{\mathrm{face}}\) the separately defined face-oriented comparison. Exact symbolic matrix arithmetic gives, for \(m=1,\ldots,5\),

$$
\operatorname{Tr}\bigl((H_m^{\mathrm{index}})^4\bigr)
-\operatorname{Tr}\bigl((H_m^{\mathrm{face}})^4\bigr)
=-16n_m\sin^2(\theta/2).
$$

The values of \(n_m\) are \(0,1,4,13,40\). This is an **exact finite certificate for those five levels**, not an all-level theorem about the fourth trace. The reproducible calculation is [check_magnetic_flux_profile.py](check_magnetic_flux_profile.py).

## 4. The non-commuting connection is genuinely non-Abelian

At level 1 the first three ordered faces are

$$
(0,1,2),\qquad(1,3,4),\qquad(2,4,5).
$$

Their flux edges carry \(U_x,U_y,U_z\), respectively. Based at vertex 0, the corresponding three fundamental cycle holonomies can be chosen to be exactly these matrices: the connecting paths for the second and third cycles use only identity edges. The first-level subgraph and these three assignments persist in the first copy at every higher level.

Set

$$
U_x=cI-is\sigma_x,\qquad U_y=cI-is\sigma_y,
\qquad c=\cos(\theta/2),\quad s=\sin(\theta/2).
$$

A direct Pauli-matrix calculation gives the exact gauge-invariant commutator trace

$$
\boxed{
\operatorname{tr}(U_xU_yU_x^{-1}U_y^{-1})
=2\bigl(1-2s^4\bigr).
}
$$

For \(\theta\notin2\pi\mathbb Z\), this differs from \(2\), so these based holonomies do not commute. A vertex gauge transformation conjugates all loops based at vertex 0 by the same matrix; it cannot change the trace of their commutator. Consequently the current non-commuting connection is not gauge-equivalent to a connection whose holonomies all lie in one \(U(1)\) subgroup. The scalar Chen–Guo theorem cannot be applied to it by diagonalizing each face separately.

## 5. Scope and next mathematical step

This audit does not identify a zeta function or an RH criterion. It prevents a false transfer of a known magnetic spectral-decimation theorem to a different operator.

The next defensible task is to derive the Schur-complement recursion for the **actual** index-oriented flux pattern, retaining its deterministic sign and axis data. A second, separate task is to compare that recursion with the uniform-face Abelian reference. Neither connection is to be substituted for the other without an explicit definition and proof.

The existing operator is left unchanged. Whether the index-oriented pattern was chosen deliberately or is to be superseded by a different model is a modelling decision; this audit classifies the current mathematical object without declaring its convention an implementation error.

**Next operator-level result:** the actual index-oriented connection admits a closed 6-by-6 / 8-by-8 boundary Schur recursion, including its exceptional copy-2 edge flip. See [BOUNDARY_SCHUR_RECURSION.md](BOUNDARY_SCHUR_RECURSION.md). The recursion is written-proof level and checked numerically against the pinned source through level 4; it is not a scalar spectral-decimation formula.
