# Weak convergence of the non-universal Q8/C4 graph-Artin pole measures

**Status: WRITTEN PROOF for the pinned finite Sierpiński family.** The proof identifies the unique limiting pole measure as the quadratic-root push-forward of a limiting local spectral measure of the twisted adjacency operators. It does not give a closed-form density for that local spectral measure and does not establish an arithmetic or classical Riemann-zeta interpretation.

## 1. The pinned matrix family

Fix one of the representations in the finite graph-Artin construction:

- the two-dimensional faithful representation $\rho$ of $Q_8$, with $d=2$; or
- either one-dimensional character $\rho$ of $C_4$, with $d=1$.

Let $G_m=(V_m,E_m)$ be the level-$m$ Sierpiński graph from the pinned source **RFT-SIRM/Evgeny-Theorem** at commit [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687). Write $v_m:=|V_m|=(3^{m+1}+3)/2$. Let $M_m=M_{\rho,m}$ be the Hermitian twisted adjacency matrix on $\mathbb C^{v_m}\otimes\mathbb C^d$, and let $D_m$ be the degree matrix tensored with $I_d$.

The pinned graph has degree two at its three outer corners and degree four at every other vertex. If $\Pi_m$ is the orthogonal projection onto the $3d$-dimensional spin space at the outer corners, then
$$
D_m=4I-2\Pi_m.
$$
Consequently the Bass polynomial is
$$
P_m(u)=I-uM_m+u^2(D_m-I)
      =I-uM_m+3u^2I-2u^2\Pi_m.
\tag{1}
$$
The boundary term in (1) has rank at most $3d$, independently of $m$.

The unitary edge blocks and maximum degree give
$$
\begin{aligned}
|\langle x,M_mx\rangle|
&\le 2\sum_{\{v,w\}\in E_m}\|x_v\|\,\|x_w\|\\
&\le \sum_{v\in V_m}\deg(v)\|x_v\|^2
 \le 4\|x\|^2.
\end{aligned}
$$
Since $M_m$ is Hermitian,
$$
\|M_m\|\le4,\qquad
\operatorname{spec}(M_m)\subset[-4,4].
\tag{2}
$$

## 2. Local weak limit of the twisted adjacency operators

The recursive graph construction writes $G_{m+1}$ as three copies of $G_m$, with pairwise identifications at the three glue vertices. The copy maps are the three affine maps in the existing boundary-Schur recursion, Sections 2–3. The source-level orientation audit and the all-level Green-pair induction establish the precise label comparison:

1. the face-index blocks of the three copies have offsets $0,3^m,2\cdot3^m$, so the face-colour labels modulo three are unchanged;
2. copies zero and one retain the child edge transports;
3. in copy two, exactly one flux edge, the distinguished edge incident to the child corner $c_1$, has its orientation reversed; all other edge transports are unchanged.

Thus, away from a fixed-radius neighbourhood of the six child-corner appearances and of that one exceptional edge, the rooted radius-$R$ voltage-labelled neighbourhood in the parent is identical to the corresponding child neighbourhood. The degree is at most four, so the number of roots in these exceptional neighbourhoods is bounded by a constant $C_R$ depending only on $R$, not on $m$. Identifying the six glue-corner appearances changes only finitely many sample entries, while the normalization changes each remaining vertex weight by a relative $O(v_m^{-1})$; the combined total variation cost is $O(v_m^{-1})$.

Let $\nu_{m,R}$ be the law of the rooted radius-$R$ voltage-labelled neighbourhood of a uniformly chosen vertex of $G_m$. The preceding coupling gives
$$
\|\nu_{m+1,R}-\nu_{m,R}\|_{\mathrm{TV}}
\le \frac{C_R}{v_m}.
\tag{3}
$$
The vertex counts satisfy $v_{m+1}=3v_m-3$, so $v_m\asymp3^m$ and the series $\sum_mv_m^{-1}$ converges. Hence $\nu_{m,R}$ converges in total variation for every fixed $R$. The limits are consistent under restriction of radius, and define a limiting rooted voltage-labelled graph law.

For each integer $k\ge0$, the normalized trace
$$
\frac{1}{dv_m}\operatorname{Tr}(M_m^k)
=\frac1{v_m}\sum_{v\in V_m}
  \frac1d\operatorname{tr}_d\bigl((M_m^k)_{vv}\bigr)
\tag{4}
$$
is the average of a bounded observable of the rooted radius-$k$ neighbourhood. Its absolute value is at most $4^k$, by (2). Equation (3) therefore proves that every moment in (4) has a limit.

Let
$$
\sigma_{m,\rho}=\frac1{dv_m}
 \sum_{\lambda\in\operatorname{spec}(M_m)}\delta_\lambda
$$
with eigenvalues counted with multiplicity. These are probability measures supported in $[-4,4]$. Compactness gives weakly convergent subsequences, and (4) shows that every such subsequence has the same moments. Polynomials are dense in $C([-4,4])$, so a probability measure on this interval is uniquely determined by its moments. It follows that the full sequence converges weakly:
$$
\sigma_{m,\rho}\Longrightarrow\sigma_\rho.
\tag{5}
$$
This also characterizes the limit without a density formula: its $k$-th moment is the limiting expected normalized spin trace of the length-$k$ closed walks in the limiting rooted voltage-labelled graph law.

The two characters of $C_4$ give the same measure. Their twisted adjacency matrices are complex conjugates, and both are Hermitian, so they have the same real eigenvalue multiset.

## 3. Convergence of the boundary resolvent

Let $J_m:\mathbb C^{3d}\to\mathbb C^{v_m}\otimes\mathbb C^d$ be the coordinate inclusion of the three ordered outer-corner spin spaces, and set
$$
G_m(w)=J_m^*(wI-M_m)^{-1}J_m,
\qquad w\in\mathbb C\setminus[-4,4].
\tag{6}
$$

The graph distance between any two distinct outer corners of $G_m$ is $2^m$. This follows by induction from the three-copy gluing: a path between two parent corners either crosses their common glue, with two child-corner-to-corner segments of length $2^{m-1}$, or uses the other two copies and is no shorter.

For each fixed $k$, the diagonal corner blocks of $J_m^*M_m^kJ_m$ stabilize as $m$ increases. Indeed, each parent corner is inherited from one child corner; the new glue vertices are at child-corner distance $2^m$, and the one exceptional edge reversal in copy two is at graph distance at least $2^m-1$ from the copy-two outer corner. Thus a fixed-radius ball at an outer corner is eventually unchanged. The off-diagonal corner blocks of $J_m^*M_m^kJ_m$ vanish once $k<2^m$, by the corner-distance bound. Therefore
$$
J_m^*p(M_m)J_m
$$
converges for every fixed polynomial $p$.

For fixed $w\notin[-4,4]$, uniformly approximate $t\mapsto(w-t)^{-1}$ on $[-4,4]$ by polynomials. The uniform operator bound from (2) then proves that $G_m(w)$ converges. Moreover,
$$
\|G_m(w)\|\le\frac1{\operatorname{dist}(w,[-4,4])}.
$$
The functions $G_m$ are holomorphic and locally uniformly bounded on $\mathbb C\setminus[-4,4]$; their pointwise convergence therefore is locally uniform. Denote the holomorphic limit by $G_\infty(w)$. The Neumann expansion, uniform for $|w|>4$, gives
$$
G_\infty(w)=\frac1w I_{3d}+O(|w|^{-2})
\qquad (w\to\infty).
\tag{7}
$$

## 4. The finite-rank boundary correction vanishes after normalization

Define the bulk polynomial
$$
Q_m(u)=I-uM_m+3u^2I.
$$
For $u\ne0$, put
$$
w(u)=3u+\frac1u.
$$
Then $Q_m(u)=u(w(u)I-M_m)$.

Consider the full-measure open set
$$
\Omega=\left\{u\in\mathbb C:
 \operatorname{Im}u\ne0,\quad |u|\ne\frac1{\sqrt3}\right\}.
\tag{8}
$$
For $u\in\Omega$,
$$
\operatorname{Im}w(u)
=\operatorname{Im}u\left(3-\frac1{|u|^2}\right)\ne0,
$$
so $w(u)\notin[-4,4]$. The matrix determinant lemma applied to (1) yields
$$
\begin{aligned}
\det P_m(u)
&=\det Q_m(u)\,
 \det_{\mathbb C^{3d}}\!\left(
 I_{3d}-2u^2J_m^*Q_m(u)^{-1}J_m
 \right)\\
&=\det Q_m(u)\,
 \det_{\mathbb C^{3d}}\!\left(I_{3d}-2uG_m(w(u))\right).
\end{aligned}
\tag{9}
$$
Write the last determinant as $F_m(u)$. By the locally uniform convergence in (6),
$$
F_m(u)\longrightarrow
F_\infty(u):=
\det\!\left(I_{3d}-2uG_\infty(w(u))\right)
\tag{10}
$$
locally uniformly on each of the four components of $\Omega$.

The holomorphic function $F_\infty$ is not identically zero on any component. On either inner component, as $u\to0$,
$$
w(u)\sim u^{-1},\qquad
2uG_\infty(w(u))\longrightarrow0,
$$
so $F_\infty(u)\to1$. On either outer component, as $|u|\to\infty$,
$$
w(u)\sim3u,\qquad
2uG_\infty(w(u))\longrightarrow\frac23I_{3d},
$$
so $F_\infty(u)\to(1/3)^{3d}\ne0$. Its zeros are therefore isolated on each component. In particular, $F_\infty(u)\ne0$ for almost every $u\in\Omega$. From (10),
$$
\frac1{2dv_m}\log|F_m(u)|\longrightarrow0
\quad\text{for almost every }u\in\mathbb C.
\tag{11}
$$
The complement of $\Omega$ is just the real axis together with the circle $|u|=1/\sqrt3$, a planar null set.

## 5. The bulk root measure

Let $\lambda_{m,1},\ldots,\lambda_{m,dv_m}$ be the eigenvalues of $M_m$, counted with multiplicity. Since $Q_m(u)$ is a polynomial in the Hermitian matrix $M_m$,
$$
\det Q_m(u)
=\prod_{j=1}^{dv_m}
  (1-\lambda_{m,j}u+3u^2).
\tag{12}
$$
For $\lambda\in[-4,4]$, let $r_+(\lambda),r_-(\lambda)$ be the two roots, counted with multiplicity, of
$$
3u^2-\lambda u+1=0,
\qquad
r_\pm(\lambda)=
\frac{\lambda\pm\sqrt{\lambda^2-12}}6.
\tag{13}
$$
The unordered pair is independent of the square-root branch, and the average of any continuous test function over the two roots is continuous in $\lambda$, including at $\lambda=\pm\sqrt{12}$.

The normalized zero measure of $\det Q_m$ is therefore
$$
\mu^Q_{m,\rho}
=\frac12\int_{[-4,4]}
 \bigl(\delta_{r_+(\lambda)}+\delta_{r_-(\lambda)}\bigr)
 \,d\sigma_{m,\rho}(\lambda).
$$
By (5) and the continuity just noted,
$$
\mu^Q_{m,\rho}\Longrightarrow
\mu_\rho:=
\frac12\int_{[-4,4]}
 \bigl(\delta_{r_+(\lambda)}+\delta_{r_-(\lambda)}\bigr)
 \,d\sigma_\rho(\lambda).
\tag{14}
$$
The support has the exact implicit description
$$
\operatorname{supp}\mu_\rho
=\left\{u\in\mathbb C:
  3u^2-\lambda u+1=0
  \text{ for some }\lambda\in\operatorname{supp}\sigma_\rho
 \right\}.
\tag{15}
$$
The same local-face gap argument applied to both $H_-=D\otimes I-M$ and $H_+=D\otimes I+M$ shows that
$$
\operatorname{supp}\sigma_\rho\subset[-2-\sqrt3,2+\sqrt3].
$$
Indeed $M$ and $-M$ each differ by rank at most six from a matrix whose spectrum is contained in $[-4,2+\sqrt3]$; the fixed-rank empirical spectral correction vanishes as the graph grows. Therefore, putting $A=2+\sqrt3$ and $a_\pm=(A\pm\sqrt{A^2-12})/6$, the support is contained in the sharper set
$$
\Gamma_*=
\left\{|u|=\frac1{\sqrt3}\right\}
\cup[-a_+,-a_-]\cup[a_-,a_+].
\tag{16}
$$
No assertion that the support fills all of $\Gamma$ is made; that would require a separate description of $\operatorname{supp}\sigma_\rho$.

## 6. Transfer of the limit from $Q_m$ to the Bass polynomial $P_m$

Let $n_m=2dv_m$, and let $\mu^P_{m,\rho}$ be the normalized zero measure of $\det P_m$, with each zero counted with multiplicity and total mass one. Let $c_m^P=3^{d(v_m-3)}$ and $c_m^Q=3^{dv_m}$ be the leading coefficients of $\det P_m$ and $\det Q_m$, respectively. Define the centered logarithmic potentials
$$
U^P_m(u)=\frac1{n_m}\log|\det P_m(u)|
          -\frac1{n_m}\log c_m^P,\qquad
U^Q_m(u)=\frac1{n_m}\log|\det Q_m(u)|
          -\frac1{n_m}\log c_m^Q.
$$
These are exactly the logarithmic potentials of their normalized zero measures.

By (12)–(14), the measures $\mu^Q_{m,\rho}$ have common compact support and converge weakly to $\mu_\rho$. Their logarithmic potentials consequently converge in $L^1_{\mathrm{loc}}(\mathbb C)$ to
$$
U_{\mu_\rho}(u)=\int\log|u-z|\,d\mu_\rho(z).
\tag{17}
$$
This standard potential-theory fact follows from local integrability of $\log|u-z|$, together with continuity of its translates as $L^1$-functions on compact subsets.

On $\Omega$, (9) and (11) give
$$
U^P_m(u)-U^Q_m(u)
=\frac1{n_m}\log|F_m(u)|
 -\frac1{n_m}\log\frac{c_m^P}{c_m^Q}
\longrightarrow0
$$
for almost every $u$, because
$$
\frac1{n_m}\log\frac{c_m^P}{c_m^Q}
=-\frac{3\log3}{2v_m}\longrightarrow0.
$$
Thus $U^P_m(u)\to U_{\mu_\rho}(u)$ almost everywhere.

It remains to pass from almost-everywhere convergence to convergence of zero measures. The preceding finite-level pole bound in the pole-distribution proof places every zero of $\det P_m$ in the fixed compact annulus
$$
\frac{\sqrt7-2}{3}\le |u|\le2+\sqrt5.
\tag{18}
$$
The centered-potential representation
$$
U^P_m(u)=\int\log|u-z|\,d\mu^P_{m,\rho}(z)
$$
therefore gives a uniform upper bound for $U^P_m$ on every compact subset of the plane. The compactness theorem for subharmonic functions now applies: every subsequence of $U^P_m$ has a further subsequence converging in $L^1_{\mathrm{loc}}$, unless it tends locally to $-\infty$. The latter alternative is excluded by the finite almost-everywhere limit on $\Omega$. Any $L^1_{\mathrm{loc}}$ subsequential limit must equal $U_{\mu_\rho}$ almost everywhere, because an $L^1_{\mathrm{loc}}$-convergent sequence has a further almost-everywhere convergent subsequence and the original sequence already has the pointwise limit above. Hence the whole sequence converges:
$$
U^P_m\longrightarrow U_{\mu_\rho}
\quad\text{in }L^1_{\mathrm{loc}}(\mathbb C).
\tag{19}
$$

For a polynomial, $(2\pi)^{-1}\Delta\log|p|$ is its zero divisor. Taking distributional Laplacians in (19) gives
$$
\mu^P_{m,\rho}\Longrightarrow\mu_\rho.
\tag{20}
$$
The common compact support (18) upgrades vague convergence to weak convergence of probability measures.

Finally, the Bass-Stark-Terras identity is
$$
L_{\rho,m}(u)^{-1}
=(1-u^2)^{d(v_m-3)}\det P_m(u).
$$
The earlier pole-distribution theorem proves $\det P_m(\pm1)\ne0$ and excludes every zero of $\det P_m$ from fixed $1/7$-disks about $\pm1$. Thus the zeros counted in $\mu^P_{m,\rho}$ are exactly the non-universal graph-Artin poles, with multiplicity. Equation (20) is the desired weak convergence theorem.

## 7. Consequences and remaining boundary

For each pinned representation, the normalized non-universal graph-Artin pole measures converge to the unique measure (14). The limit is characterized by the local weak limit of the rooted voltage-labelled graphs and the quadratic map (13). Its support is described exactly by (15) and is contained in (16).

The fourth-moment computation in the pole-distribution proof passes to the limit:
$$
\int z^4\,d\mu_{Q_8}(z)
-\int z^4\,d\mu_{C_4}(z)
=-\frac8{729}.
$$
Consequently the limiting Q8 and C4 pole measures are distinct.

The proof does **not** give a closed-form density or an explicit interval description of $\operatorname{supp}\sigma_\rho$. It does not identify any graph cycle with a rational prime, any graph-Artin pole with a zero of the classical zeta function, or any RH-equivalent criterion. Those are separate problems.
