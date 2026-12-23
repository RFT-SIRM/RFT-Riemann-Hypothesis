# All-level Green-pair recursion for the index-oriented Sierpiński connection

**Status: WRITTEN_PROOF.** This is a classical all-level induction for the pinned finite-graph family. It is not Lean-checked or independently peer-reviewed. It proves no continuum determinant asymptotic and supplies no Riemann-hypothesis bridge.

## 1. Definitions

Let $G_m=(V_m,E_m)$ be the level-$m$ graph from the pinned graph builder. Orient every edge from its smaller to its larger vertex index. Let $\partial_m$ be the full incidence matrix, with entries $-1$ at the lower endpoint and $+1$ at the higher endpoint. Let $B_m$ be $\partial_m$ with the row of $c_0=(0,0)$ deleted, and put
$$
L_m=B_mB_m^{\mathsf T},\qquad
P_m=I-B_m^{\mathsf T}L_m^{-1}B_m.
$$
Then $P_m$ is the orthogonal projection onto $Z_m=\ker\partial_m$, the graph cycle space.

For $a=0,1,2$, let $q_{m,a}\in\mathbb R^{E_m}$ be the indicator of the flux edges whose face-traversal index is $a\pmod3$, with value $+1$ in increasing-index orientation. The three supports are disjoint. Define
$$
b_{m,a}=B_mq_{m,a},\qquad
E_{m,ab}=b_{m,a}^{\mathsf T}L_m^{-1}b_{m,b}.
$$
The unique flux edge incident to the right corner is
$$
e_m=\{w_m,c_1\},\qquad
c_1=(1,0),\qquad w_m=(1-2^{-m},0).
$$
Its face index satisfies $r_1=1$ and $r_{m+1}=3^m+r_m$, because the right-corner edge is inherited through copy 1, whose face-index block begins at $3^m$. Hence $r_m=(3^m-1)/2\equiv1\pmod3$, so it always has colour 1. Let $\eta_m$ be its unit edge indicator and define
$$
E_{m,ae}=b_{m,a}^{\mathsf T}L_m^{-1}B_m\eta_m.
$$
For $a=0,2$, disjoint edge supports imply
$$
q_{m,a}^{\mathsf T}P_m\eta_m=-E_{m,ae}.
\tag{1}
$$

## 2. Reduction to three scalar Green pairings

The two infinitesimal connection forms are
$$
A_m^{NC}=\frac i2(q_{m,0}\sigma_x+q_{m,1}\sigma_y+q_{m,2}\sigma_z),
\qquad
A_m^C=\frac i2(q_{m,0}+q_{m,1}+q_{m,2})\sigma_z.
$$
The antiunitary $\mathcal J=i\sigma_yK$, with $\mathcal J^2=-I$, commutes with every element of $\mathfrak{su}(2)$. Since $P_m$ is real, it preserves the quaternionic relation between the two projected columns. Those columns are orthogonal and have equal norm, so their $2\times2$ Gram matrix is $\lambda_m I_2$; write $\Gamma_m=\lambda_m^2$.

For distinct colours, disjoint support gives
$$
\langle P_mq_{m,a},P_mq_{m,b}\rangle=-E_{m,ab}.
$$
Expanding the projected Frobenius norms of $A_m^{NC}$ and $A_m^C$ yields
$$
\boxed{\lambda_m^{NC}-\lambda_m^C
=\frac12(E_{m,01}+E_{m,02}+E_{m,12}).}
\tag{2}
$$

## 3. Exact level-one data

The source vertex order at level 1 is
$$
v_0=c_0=(0,0),\quad v_1=w_1=(1/2,0),\quad
v_2=(0,1/2),\quad v_3=c_1=(1,0),\quad
v_4=(1/2,1/2),\quad v_5=c_2=(0,1).
$$
The flux edges of colours 0, 1, 2 are respectively $(v_0,v_1)$, $(v_1,v_3)$, and $(v_2,v_4)$. Set $u_{1,a}(v_0)=0$ and solve
$$
\partial_1\partial_1^{\mathsf T}u_{1,a}=\partial_1q_{1,a}.
$$
The exact potential values are:

| Vertex | $u_{1,0}$ | $u_{1,1}$ | $u_{1,2}$ |
|---|---:|---:|---:|
| $v_0$ | $0$ | $0$ | $0$ |
| $v_1$ | $11/18$ | $-1/18$ | $1/9$ |
| $v_2$ | $7/18$ | $1/18$ | $-1/9$ |
| $v_3$ | $5/9$ | $5/9$ | $2/9$ |
| $v_4$ | $1/2$ | $1/6$ | $1/3$ |
| $v_5$ | $4/9$ | $1/9$ | $1/9$ |

Taking potential drops along the corresponding flux edges gives
$$
E_{1,01}=-\frac1{18},\qquad E_{1,02}=\frac19,\qquad E_{1,12}=\frac19.
$$
The distinguished edge is $e_1=(v_1,v_3)$. The same potentials give
$$
E_{1,0e}=u_{1,0}(v_3)-u_{1,0}(v_1)=-\frac1{18},
\qquad
E_{1,2e}=u_{1,2}(v_3)-u_{1,2}(v_1)=\frac19.
\tag{3}
$$

## 4. Local Green drops are invariant under refinement

The level-$m+1$ graph consists of three edge-disjoint copies, glued at
$$
g_{01}=\phi_0(c_1)=\phi_1(c_0),\quad
g_{12}=\phi_1(c_2)=\phi_2(c_1),\quad
g_{20}=\phi_2(c_0)=\phi_0(c_2).
$$
The traversal-index block offsets are \(0,3^m,2\cdot3^m\), so copied face colours are unchanged. We now prove that the exceptional copy-2 orientation reversal occurs at every level, rather than relying on the finite numerical checks.

At level 1, the source vertex order gives \(w_1=(1/2,0)\) index \(1\) and \(c_1=(1,0)\) index \(3\), hence \(w_1<c_1\). Suppose \(w_m<c_1\). Since
\[
w_{m+1}=\phi_1(w_m),\qquad c_1=\phi_1(c_1),
\]
and the pinned copy-order lemma proves that \(\phi_1\) preserves the order of all child vertex indices, it follows that \(w_{m+1}<c_1\). Thus \(w_m<c_1\) for every \(m\ge1\).

In copy 2, \(\phi_2(c_1)\) is an old glue vertex: it is the same point as \(\phi_1(c_2)\), already created in copy 1. In contrast, \(w_m\) is not a corner of the child graph, so \(\phi_2(w_m)\) is not a glue vertex and is first created among the new vertices of copy 2. The numbering-by-first-appearance rule therefore gives
\[
\operatorname{index}(\phi_2(c_1))
<
\operatorname{index}(\phi_2(w_m)).
\]
This is the reverse of the child edge orientation \(w_m\to c_1\) just proved. Hence the edge \(e_m=\{w_m,c_1\}\) is reversed in copy 2 at every level.

The same copy-order lemma says that copy 2 preserves the order of every pair not containing \(\phi_2(c_1)\). The corner \(c_1\) has degree two: one incident edge is the diagonal identity edge of its corner face, and the other is the horizontal flux edge \(e_m\). Therefore \(e_m\) is the **only flux edge** whose orientation is reversed. No other flux source changes sign.

The distinguished edge at the next level is inherited through copy 1:
$$
\phi_1(w_m)=w_{m+1},\qquad \phi_1(c_1)=c_1.
$$

Expressing parent edge vectors in child coordinates via the signed edge-coordinate isometry, only the copy-2 coordinate of $e_m$ changes sign. Thus the parent colour sources pull back as
$$
q_{m+1,a}|_{\phi_j(G_m)}=q_{m,a}\quad(a=0,2,\ j=0,1,2),
$$
while the colour-1 field pulls back to $q_{m,1}$ in copies 0 and 1 and to $q_{m,1}-2\eta_m$ in copy 2.

Fix $a=0$ or $2$, and let $u_{m,a}$ solve
$$
\partial_m\partial_m^{\mathsf T}u_{m,a}=\partial_mq_{m,a}.
$$
Define a parent potential on each child by
$$
U(\phi_j(x))=u_{m,a}(x)+\alpha_j,
$$
where
$$
\alpha_0=0,\quad
\alpha_1=u_{m,a}(c_1)-u_{m,a}(c_0),\quad
\alpha_2=u_{m,a}(c_2)-u_{m,a}(c_0).
$$
The constants make the values agree at all three glues. Since the scalar graph Laplacian is the sum of the edge-disjoint child Laplacians, $U$ solves the parent potential equation with source $\partial_{m+1}q_{m+1,a}$. The distinguished edge is inherited through copy 1 without reversing its orientation, so its potential drop is unchanged. Therefore
$$
E_{m+1,0e}=E_{m,0e},\qquad E_{m+1,2e}=E_{m,2e}.
$$
Using (3), for every $m\ge1$,
$$
E_{m,0e}=-\frac1{18},\qquad E_{m,2e}=\frac19.
$$
By (1), the projected edge pairings are constant:
$$
r_0:=\langle P_mq_{m,0},P_m\eta_m\rangle=\frac1{18},
\qquad
r_2:=\langle P_mq_{m,2},P_m\eta_m\rangle=-\frac19.
\tag{4}
$$

## 5. The parent cycle space has one additional macro-cycle

The graph counts are
$$
|V_m|=\frac{3^{m+1}+3}{2},\qquad |E_m|=3^{m+1},
$$
so
$$
\beta_m=|E_m|-|V_m|+1=\frac{3^{m+1}-1}{2},
\qquad \beta_{m+1}=3\beta_m+1.
$$
The three embedded child cycle spaces are mutually orthogonal because their edge sets are disjoint.

For each ordered pair $(s,t)$, choose $\varphi_{s,t}$ solving
$$
\partial_m\partial_m^{\mathsf T}\varphi_{s,t}=\delta_s-\delta_t.
$$
Define an edge vector $h$ on the parent by using, on the three children and in their signed edge coordinates, the gradients $\partial_m^{\mathsf T}\varphi_{s,t}$ for
$$
\begin{array}{c|c}
\text{child}&(s,t)\\ \hline
0&(c_2,c_1)\\
1&(c_0,c_2)\\
2&(c_1,c_0).
\end{array}
$$
At each glue vertex the corresponding sources cancel, so the parent divergence of $h$ is zero. Thus $h$ is a nonzero parent cycle. Its restriction to each child is a gradient, hence is orthogonal to that child's cycle space. The cycle-rank identity then gives
$$
Z_{m+1}=Z_m^{(0)}\oplus Z_m^{(1)}\oplus Z_m^{(2)}
\oplus\operatorname{span}\{h\},
\tag{5}
$$
an orthogonal direct sum.

For $a=0,2$, the parent source $q_{m+1,a}$ pulls back to $q_{m,a}$ in all three children. Hence
$$
\begin{aligned}
\langle q_{m+1,a},h\rangle
&=\sum_{(s,t)}\langle q_{m,a},\partial_m^{\mathsf T}\varphi_{s,t}\rangle\\
&=\sum_{(s,t)}\langle \partial_mq_{m,a},\varphi_{s,t}\rangle\\
&=[u_{m,a}(c_2)-u_{m,a}(c_1)]
+[u_{m,a}(c_0)-u_{m,a}(c_2)]\\
&\quad+[u_{m,a}(c_1)-u_{m,a}(c_0)]=0.
\end{aligned}
\tag{6}
$$
Thus the macro-cycle projection coefficient vanishes for colours 0 and 2. Every off-diagonal colour pair contains at least one of these colours, so the macro-cycle term in all three off-diagonal projected inner products vanishes.

## 6. The exact Green-pair recurrences

Put
$$
M_{m,ab}=\langle P_mq_{m,a},P_mq_{m,b}\rangle=-E_{m,ab}
\quad(a\ne b).
$$
By (5)--(6), a parent off-diagonal inner product is the sum of the three child contributions. The only changed child field is $q_{m,1}-2\eta_m$ in copy 2. Using (4),
$$
\begin{aligned}
M_{m+1,01}&=3M_{m,01}-2r_0,\\
M_{m+1,12}&=3M_{m,12}-2r_2,\\
M_{m+1,02}&=3M_{m,02}.
\end{aligned}
$$
Equivalently,
$$
\boxed{
E_{m+1,01}=3E_{m,01}+\frac19,\qquad
E_{m+1,12}=3E_{m,12}-\frac29,\qquad
E_{m+1,02}=3E_{m,02}.
}
\tag{7}
$$
The level-one values (3) therefore imply, by induction,
$$
\boxed{
E_{m,01}=-\frac1{18},\qquad
E_{m,02}=3^{m-3},\qquad
E_{m,12}=\frac19
\quad\text{for all }m\ge1.
}
\tag{8}
$$
Substituting (8) into (2) proves
$$
\boxed{
\lambda_m^{NC}-\lambda_m^C
=\frac{2\cdot3^{m-1}+1}{36}
\quad\text{for every }m\ge1.
}
\tag{9}
$$
This is an all-level theorem for the infinitesimal cycle-space Gram coefficient of the pinned index-oriented connections.

The script [check_cycle_green_pairings.py](check_cycle_green_pairings.py) independently checks the three colour pairings and two local edge-transfer constants using exact fraction-free arithmetic through level 4 and a floating-point solve through level 6. These are regression checks of the base values and local transfer constants; the induction (3)--(7) supplies the all-level proof.

## 7. Evidence boundary

The DLSF theorem converts (9) into an exact difference of fixed-level leading determinant coefficients. It does not determine $\lambda_m^C$, prove convergence of the raw finite-level logarithmic determinant ratio, or provide estimates uniform in $m$ as $\theta\downarrow0$. It does not justify exchanging $m\to\infty$ and $\theta\downarrow0$. No identity with $\zeta(s)$, an $L$-function, a prime-counting function, or an RH-equivalent criterion is established here.


## 8. Frozen source revisions and scope

The graph, face order, vertex numbering, and connection matrices are frozen to [RFT-SIRM/Evgeny-Theorem at commit f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/tree/f3f0442c2070d938d72a7487260d1a50784ab687), specifically the graph builder, ordered face traversal, and SU(2) operator files. The source is read-only and is not copied into this repository.

The three-copy graph decomposition and the possible copy-2 edge-order reversal are stated in Lemma 2 of [General-Field-Theory LEVEL_RECURRENCE.md at commit cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/LEVEL_RECURRENCE.md).

The fixed-graph determinant interpretation uses Adrien Kassel and Thierry Lévy, [“Determinantal linear spanning forests,” arXiv:2610.16963](https://arxiv.org/abs/2610.16963), Section 7, Theorem 7.1 and Propositions 7.2--7.3. Its determinant expansion is fixed-graph and fixed-rank; it does not justify an infinite-refinement/zero-angle interchange.

The all-level identity proved above concerns the specified finite graph family and infinitesimal connection only. No zeta function, L-function, prime-counting function, or Riemann-hypothesis criterion is identified with this operator.
