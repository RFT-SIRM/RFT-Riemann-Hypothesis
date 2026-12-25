# Weak convergence of the non-universal Q8/C4 graph-Artin pole measures

**Status: WRITTEN PROOF for the pinned finite Sierpiński family.** The proof identifies the unique limiting pole measure as the quadratic-root push-forward of a limiting local spectral measure of the twisted adjacency operators. It does not give a closed-form density for that local spectral measure and does not establish an arithmetic or classical Riemann-zeta interpretation.

## 1. The pinned matrix family

Fix one of the representations in the finite graph-Artin construction:

- the two-dimensional faithful representation ρ of Q₈, with d=2; or
- either one-dimensional character ρ of C₄, with d=1.

Let Gₘ=(Vₘ,Eₘ) be the level-m Sierpiński graph from the pinned source **RFT-SIRM/Evgeny-Theorem** at commit [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687). Write vₘ:=|Vₘ|=(3<sup>m+1</sup>+3)/2. Let Mₘ=M<sub>ρ,m</sub> be the Hermitian twisted adjacency matrix on ℂ<sup>vₘ</sup>⊗ℂ<sup>d</sup>, and let Dₘ be the degree matrix tensored with I<sub>d</sub>.

The pinned graph has degree two at its three outer corners and degree four at every other vertex. If Πₘ is the orthogonal projection onto the 3d-dimensional spin space at the outer corners, then
```math
D_m=4I-2\Pi_m.
```
Consequently the Bass polynomial is
```math
P_m(u)=I-uM_m+u^2(D_m-I)
      =I-uM_m+3u^2I-2u^2\Pi_m.
\tag{1}
```
The boundary term in (1) has rank at most 3d, independently of m.

The unitary edge blocks and maximum degree give
```math
\begin{aligned}
|\langle x,M_mx\rangle|
&\le 2\sum_{\{v,w\}\in E_m}\|x_v\|\,\|x_w\|\\
&\le \sum_{v\in V_m}\deg(v)\|x_v\|^2
 \le 4\|x\|^2.
\end{aligned}
```
Since Mₘ is Hermitian,
```math
\|M_m\|\le4,\qquad
\operatorname{spec}(M_m)\subset[-4,4].
\tag{2}
```

## 2. Local weak limit of the twisted adjacency operators

The recursive graph construction writes Gₘ₊₁ as three copies of Gₘ, with pairwise identifications at the three glue vertices. The copy maps are the three affine maps in the existing boundary-Schur recursion, Sections 2–3. The source-level orientation audit and the all-level Green-pair induction establish the precise label comparison:

1. the face-index blocks of the three copies have offsets 0,3<sup>m</sup>,2·3<sup>m</sup>, so the face-colour labels modulo three are unchanged;
2. copies zero and one retain the child edge transports;
3. in copy two, exactly one flux edge, the distinguished edge incident to the child corner c₁, has its orientation reversed; all other edge transports are unchanged.

Thus, away from a fixed-radius neighbourhood of the six child-corner appearances and of that one exceptional edge, the rooted radius-R voltage-labelled neighbourhood in the parent is identical to the corresponding child neighbourhood. The degree is at most four, so the number of roots in these exceptional neighbourhoods is bounded by a constant C<sub>R</sub> depending only on R, not on m. Identifying the six glue-corner appearances changes only finitely many sample entries, while the normalization changes each remaining vertex weight by a relative O(vₘ<sup>−1</sup>); the combined total variation cost is O(vₘ<sup>−1</sup>).

Let ν<sub>m,R</sub> be the law of the rooted radius-R voltage-labelled neighbourhood of a uniformly chosen vertex of Gₘ. The preceding coupling gives
```math
\|\nu_{m+1,R}-\nu_{m,R}\|_{\mathrm{TV}}
\le \frac{C_R}{v_m}.
\tag{3}
```
The vertex counts satisfy vₘ₊₁=3vₘ−3, so vₘ≍3<sup>m</sup> and the series ∑ₘvₘ<sup>−1</sup> converges. Hence ν<sub>m,R</sub> converges in total variation for every fixed R. The limits are consistent under restriction of radius, and define a limiting rooted voltage-labelled graph law.

For each integer k≥0, the normalized trace
```math
\frac{1}{dv_m}\operatorname{Tr}(M_m^k)
=\frac1{v_m}\sum_{v\in V_m}
  \frac1d\operatorname{tr}_d\bigl((M_m^k)_{vv}\bigr)
\tag{4}
```
is the average of a bounded observable of the rooted radius-k neighbourhood. Its absolute value is at most 4<sup>k</sup>, by (2). Equation (3) therefore proves that every moment in (4) has a limit.

Let
```math
\sigma_{m,\rho}=\frac1{dv_m}
 \sum_{\lambda\in\operatorname{spec}(M_m)}\delta_\lambda
```
with eigenvalues counted with multiplicity. These are probability measures supported in [−4,4]. Compactness gives weakly convergent subsequences, and (4) shows that every such subsequence has the same moments. Polynomials are dense in C([−4,4]), so a probability measure on this interval is uniquely determined by its moments. It follows that the full sequence converges weakly:
```math
\sigma_{m,\rho}\Longrightarrow\sigma_\rho.
\tag{5}
```
This also characterizes the limit without a density formula: its k-th moment is the limiting expected normalized spin trace of the length-k closed walks in the limiting rooted voltage-labelled graph law.

The two characters of C₄ give the same measure. Their twisted adjacency matrices are complex conjugates, and both are Hermitian, so they have the same real eigenvalue multiset.

## 3. Convergence of the boundary resolvent

Let Jₘ:ℂ<sup>3d</sup>→ℂ<sup>vₘ</sup>⊗ℂ<sup>d</sup> be the coordinate inclusion of the three ordered outer-corner spin spaces, and set
```math
G_m(w)=J_m^*(wI-M_m)^{-1}J_m,
\qquad w\in\mathbb C\setminus[-4,4].
\tag{6}
```

The graph distance between any two distinct outer corners of Gₘ is 2<sup>m</sup>. This follows by induction from the three-copy gluing: a path between two parent corners either crosses their common glue, with two child-corner-to-corner segments of length 2<sup>m−1</sup>, or uses the other two copies and is no shorter.

For each fixed k, the diagonal corner blocks of Jₘ<sup>*</sup>Mₘ<sup>k</sup>Jₘ stabilize as m increases. Indeed, each parent corner is inherited from one child corner; the new glue vertices are at child-corner distance 2<sup>m</sup>, and the one exceptional edge reversal in copy two is at graph distance at least 2<sup>m</sup>−1 from the copy-two outer corner. Thus a fixed-radius ball at an outer corner is eventually unchanged. The off-diagonal corner blocks of Jₘ<sup>*</sup>Mₘ<sup>k</sup>Jₘ vanish once k<2<sup>m</sup>, by the corner-distance bound. Therefore
```math
J_m^*p(M_m)J_m
```
converges for every fixed polynomial p.

For fixed w∉[−4,4], uniformly approximate t↦(w−t)<sup>−1</sup> on [−4,4] by polynomials. The uniform operator bound from (2) then proves that Gₘ(w) converges. Moreover,
```math
\|G_m(w)\|\le\frac1{\operatorname{dist}(w,[-4,4])}.
```
The functions Gₘ are holomorphic and locally uniformly bounded on ℂ∖[−4,4]; their pointwise convergence therefore is locally uniform. Denote the holomorphic limit by G<sub>∞</sub>(w). The Neumann expansion, uniform for |w|>4, gives
```math
G_\infty(w)=\frac1w I_{3d}+O(|w|^{-2})
\qquad (w\to\infty).
\tag{7}
```

## 4. The finite-rank boundary correction vanishes after normalization

Define the bulk polynomial
```math
Q_m(u)=I-uM_m+3u^2I.
```
For u≠0, put
```math
w(u)=3u+\frac1u.
```
Then Qₘ(u)=u(w(u)I−Mₘ).

Consider the full-measure open set
```math
\Omega=\left\{u\in\mathbb C:
 \operatorname{Im}u\ne0,\quad |u|\ne\frac1{\sqrt3}\right\}.
\tag{8}
```
For u∈Ω,
```math
\operatorname{Im}w(u)
=\operatorname{Im}u\left(3-\frac1{|u|^2}\right)\ne0,
```
so w(u)∉[−4,4]. The matrix determinant lemma applied to (1) yields
```math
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
```
Write the last determinant as Fₘ(u). By the locally uniform convergence in (6),
```math
F_m(u)\longrightarrow
F_\infty(u):=
\det\!\left(I_{3d}-2uG_\infty(w(u))\right)
\tag{10}
```
locally uniformly on each of the four components of Ω.

The holomorphic function F<sub>∞</sub> is not identically zero on any component. On either inner component, as u→0,
```math
w(u)\sim u^{-1},\qquad
2uG_\infty(w(u))\longrightarrow0,
```
so F<sub>∞</sub>(u)→1. On either outer component, as |u|→∞,
```math
w(u)\sim3u,\qquad
2uG_\infty(w(u))\longrightarrow\frac23I_{3d},
```
so F<sub>∞</sub>(u)→(1/3)<sup>3d</sup>≠0. Its zeros are therefore isolated on each component. In particular, F<sub>∞</sub>(u)≠0 for almost every u∈Ω. From (10),
```math
\frac1{2dv_m}\log|F_m(u)|\longrightarrow0
\quad\text{for almost every }u\in\mathbb C.
\tag{11}
```
The complement of Ω is just the real axis together with the circle |u|=1/√(3), a planar null set.

## 5. The bulk root measure

Let λ<sub>m,1</sub>,…,λ<sub>m,dvₘ</sub> be the eigenvalues of Mₘ, counted with multiplicity. Since Qₘ(u) is a polynomial in the Hermitian matrix Mₘ,
```math
\det Q_m(u)
=\prod_{j=1}^{dv_m}
  (1-\lambda_{m,j}u+3u^2).
\tag{12}
```
For λ∈[−4,4], let r₊(λ),r<sub>−</sub>(λ) be the two roots, counted with multiplicity, of
```math
3u^2-\lambda u+1=0,
\qquad
r_\pm(\lambda)=
\frac{\lambda\pm\sqrt{\lambda^2-12}}6.
\tag{13}
```
The unordered pair is independent of the square-root branch, and the average of any continuous test function over the two roots is continuous in λ, including at λ=±√(12).

The normalized zero measure of det Qₘ is therefore
```math
\mu^Q_{m,\rho}
=\frac12\int_{[-4,4]}
 \bigl(\delta_{r_+(\lambda)}+\delta_{r_-(\lambda)}\bigr)
 \,d\sigma_{m,\rho}(\lambda).
```
By (5) and the continuity just noted,
```math
\mu^Q_{m,\rho}\Longrightarrow
\mu_\rho:=
\frac12\int_{[-4,4]}
 \bigl(\delta_{r_+(\lambda)}+\delta_{r_-(\lambda)}\bigr)
 \,d\sigma_\rho(\lambda).
\tag{14}
```
The support has the exact implicit description
```math
\operatorname{supp}\mu_\rho
=\left\{u\in\mathbb C:
  3u^2-\lambda u+1=0
  \text{ for some }\lambda\in\operatorname{supp}\sigma_\rho
 \right\}.
\tag{15}
```
The same local-face gap argument applied to both H<sub>−</sub>=D⊗ I−M and H₊=D⊗ I+M shows that
```math
\operatorname{supp}\sigma_\rho\subset[-2-\sqrt3,2+\sqrt3].
```
Indeed M and −M each differ by rank at most six from a matrix whose spectrum is contained in [−4,2+√(3)]; the fixed-rank empirical spectral correction vanishes as the graph grows. Therefore, putting A=2+√(3) and a<sub>±</sub>=(A±√(A²−12))/6, the support is contained in the sharper set
```math
\Gamma_*=
\left\{|u|=\frac1{\sqrt3}\right\}
\cup[-a_+,-a_-]\cup[a_-,a_+].
\tag{16}
```
No assertion that the support fills all of Γ is made; that would require a separate description of supp σ<sub>ρ</sub>.

## 6. Transfer of the limit from Qₘ to the Bass polynomial Pₘ

Let nₘ=2dvₘ, and let μ<sup>P</sup><sub>m,ρ</sub> be the normalized zero measure of det Pₘ, with each zero counted with multiplicity and total mass one. Let cₘ<sup>P</sup>=3<sup>d(vₘ−3)</sup> and cₘ<sup>Q</sup>=3<sup>dvₘ</sup> be the leading coefficients of det Pₘ and det Qₘ, respectively. Define the centered logarithmic potentials
```math
U^P_m(u)=\frac1{n_m}\log|\det P_m(u)|
          -\frac1{n_m}\log c_m^P,\qquad
U^Q_m(u)=\frac1{n_m}\log|\det Q_m(u)|
          -\frac1{n_m}\log c_m^Q.
```
These are exactly the logarithmic potentials of their normalized zero measures.

By (12)–(14), the measures μ<sup>Q</sup><sub>m,ρ</sub> have common compact support and converge weakly to μ<sub>ρ</sub>. Their logarithmic potentials consequently converge in L¹<sub>loc</sub>(ℂ) to
```math
U_{\mu_\rho}(u)=\int\log|u-z|\,d\mu_\rho(z).
\tag{17}
```
This standard potential-theory fact follows from local integrability of log|u−z|, together with continuity of its translates as L¹-functions on compact subsets.

On Ω, (9) and (11) give
```math
U^P_m(u)-U^Q_m(u)
=\frac1{n_m}\log|F_m(u)|
 -\frac1{n_m}\log\frac{c_m^P}{c_m^Q}
\longrightarrow0
```
for almost every u, because
```math
\frac1{n_m}\log\frac{c_m^P}{c_m^Q}
=-\frac{3\log3}{2v_m}\longrightarrow0.
```
Thus U<sup>P</sup>ₘ(u)→ U<sub>μ&lt;sub&gt;ρ&lt;/sub&gt;</sub>(u) almost everywhere.

It remains to pass from almost-everywhere convergence to convergence of zero measures. The preceding finite-level pole bound in the pole-distribution proof places every zero of det Pₘ in the fixed compact annulus
```math
\frac{\sqrt7-2}{3}\le |u|\le2+\sqrt5.
\tag{18}
```
The centered-potential representation
```math
U^P_m(u)=\int\log|u-z|\,d\mu^P_{m,\rho}(z)
```
therefore gives a uniform upper bound for U<sup>P</sup>ₘ on every compact subset of the plane. The compactness theorem for subharmonic functions now applies: every subsequence of U<sup>P</sup>ₘ has a further subsequence converging in L¹<sub>loc</sub>, unless it tends locally to −∞. The latter alternative is excluded by the finite almost-everywhere limit on Ω. Any L¹<sub>loc</sub> subsequential limit must equal U<sub>μ&lt;sub&gt;ρ&lt;/sub&gt;</sub> almost everywhere, because an L¹<sub>loc</sub>-convergent sequence has a further almost-everywhere convergent subsequence and the original sequence already has the pointwise limit above. Hence the whole sequence converges:
```math
U^P_m\longrightarrow U_{\mu_\rho}
\quad\text{in }L^1_{\mathrm{loc}}(\mathbb C).
\tag{19}
```

For a polynomial, (2π)<sup>−1</sup>Δlog|p| is its zero divisor. Taking distributional Laplacians in (19) gives
```math
\mu^P_{m,\rho}\Longrightarrow\mu_\rho.
\tag{20}
```
The common compact support (18) upgrades vague convergence to weak convergence of probability measures.

Finally, the Bass-Stark-Terras identity is
```math
L_{\rho,m}(u)^{-1}
=(1-u^2)^{d(v_m-3)}\det P_m(u).
```
The earlier pole-distribution theorem proves det Pₘ(±1)≠0 and excludes every zero of det Pₘ from fixed 1/7-disks about ±1. Thus the zeros counted in μ<sup>P</sup><sub>m,ρ</sub> are exactly the non-universal graph-Artin poles, with multiplicity. Equation (20) is the desired weak convergence theorem.

## 7. Consequences and remaining boundary

For each pinned representation, the normalized non-universal graph-Artin pole measures converge to the unique measure (14). The limit is characterized by the local weak limit of the rooted voltage-labelled graphs and the quadratic map (13). Its support is described exactly by (15) and is contained in (16).

The fourth-moment computation in the pole-distribution proof passes to the limit:
```math
\int z^4\,d\mu_{Q_8}(z)
-\int z^4\,d\mu_{C_4}(z)
=-\frac8{729}.
```
Consequently the limiting Q8 and C4 pole measures are distinct.

The proof does **not** give a closed-form density or an explicit interval description of supp σ<sub>ρ</sub>. It does not identify any graph cycle with a rational prime, any graph-Artin pole with a zero of the classical zeta function, or any RH-equivalent criterion. Those are separate problems.
