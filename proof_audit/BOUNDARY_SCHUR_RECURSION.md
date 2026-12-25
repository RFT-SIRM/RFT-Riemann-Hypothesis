# Boundary Schur recursion for the actual index-oriented SU(2) connection

**Status:** exact finite-dimensional block-algebra derivation, with a floating-point comparison against direct parent matrices through refinement level 4. The recursion is written for the actual pinned operator; it does not replace the source connection by a uniform-flux model. This is not yet a Lean theorem, a scalar spectral-decimation formula, or an RH bridge.

## 1. Frozen operator and boundary data

Use the source operator at Evgeny-Theorem revision [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687), with graph and operator blobs listed in [MAGNETIC_DECIMATION_COMPATIBILITY.md](MAGNETIC_DECIMATION_COMPATIBILITY.md). Write

```math
K_m(z)=H_m(\theta)-zI,\qquad z<0.
```

Since Hₘ(θ) is positive semidefinite, Kₘ(z) is positive definite for negative real z. Every principal block used below is therefore invertible, and every Schur complement is well-defined.

The ordered outer corners are

```math
c_0=(0,0),\qquad c_1=(1,0),\qquad c_2=(0,1).
```

Let

```math
w_m=(1-2^{-m},0)
```

be the other endpoint of the unique flux edge incident to the right corner c₁. It is an interior vertex. Define the six-dimensional corner response and the eight-dimensional augmented response by

```math
S_m(z)=\mathrm{Schur}_{\{c_0,c_1,c_2\}}K_m(z),
\qquad
\widehat S_m(z)=\mathrm{Schur}_{\{c_0,c_1,c_2,w_m\}}K_m(z).
```

Each vertex carries a two-dimensional spin space, so these responses are 6×6 and 8×8 matrices, respectively. Boundary coordinates are always ordered as displayed.

## 2. The unique copy-2 edge flip

The graph at level m+1 is the union of the three affine copies

```math
\phi_0(x,y)=(x/2,y/2),\quad
\phi_1(x,y)=(x/2+1/2,y/2),\quad
\phi_2(x,y)=(x/2,y/2+1/2).
```

The child face incident to c₁ has index

```math
r_m=\frac{3^m-1}{2}\equiv1\pmod3.
```

Its flux edge is {wₘ,c₁}. In the child, wₘ precedes c₁ in vertex-index order. In copy 2, φ₂(c₁) is an old glue vertex while φ₂(wₘ) is new, so the order is reversed. This is exactly the exceptional edge in the copy-order lemma of GFT, LEVEL_RECURRENCE.md, Lemma 2. No other edge matrix changes.

Let Uₘ be the SU(2) matrix on this edge. For the non-commuting connection its Pauli axis is y, since rₘ≡1 mod 3; for the commuting control it is z. In child coordinates the original edge blocks are

```math
K_m[w_m,c_1]=-U_m,\qquad K_m[c_1,w_m]=-U_m^\dagger.
```

After the copy-2 order reversal they are exchanged. The resulting perturbation, in the augmented boundary order [c₀,c₁,c₂,wₘ], has only two nonzero 2×2 blocks:

```math
\Delta_m[w_m,c_1]=U_m-U_m^\dagger,\qquad
\Delta_m[c_1,w_m]=U_m^\dagger-U_m.
```

Define the flipped corner response by

```math
S_m^{\mathrm{flip}}(z)=
\mathrm{Schur}_{\{c_0,c_1,c_2\}}
\bigl(\widehat S_m(z)+\Delta_m\bigr).
```

This step is essential: Sₘ alone has already eliminated wₘ, so it does not retain enough information to implement the exceptional edge flip.

## 3. Parent gluing skeleton

Name the three parent outer corners p₀,p₁,p₂, and the three glue vertices

```math
g_{01}=\phi_0(c_1)=\phi_1(c_0),\quad
g_{12}=\phi_1(c_2)=\phi_2(c_1),\quad
g_{20}=\phi_2(c_0)=\phi_0(c_2).
```

In the six-node parent skeleton ordered as

```math
[p_0,p_1,p_2,g_{01},g_{12},g_{20}],
```

the three child corner maps are

```math
\phi_0:\ [c_0,c_1,c_2]\mapsto[p_0,g_{01},g_{20}],
```
```math
\phi_1:\ [c_0,c_1,c_2]\mapsto[g_{01},p_1,g_{12}],
```
```math
\phi_2:\ [c_0,c_1,c_2]\mapsto[g_{20},g_{12},p_2].
```

The children are edge-disjoint. At a glue vertex, the parent degree is the sum of the two child-corner degrees; hence the unshifted graph Laplacian blocks add without a correction. But Kₘ(z)=Hₘ−zI contains a shift −zI₂ in each child. The two children therefore count −2zI₂ at a glue vertex, whereas the parent contains −zI₂. The parent skeleton is corrected by adding +zI₂ at each of g₀₁,g₁₂,g₂₀.

For any ordered node map M, let E<sub>M</sub>(R) denote the matrix obtained by placing every 2×2 block of a child response R into the corresponding pair of parent skeleton slots, with zeros elsewhere. Let J<sub>G</sub>(z) denote the matrix supported on the three glue diagonal blocks, with zI₂ at each glue and zero elsewhere.

The exact six-corner recursion is

```math
\boxed{
S_{m+1}(z)=
\mathrm{Schur}_{\{p_0,p_1,p_2\}}
\left(
E_{[p_0,g_{01},g_{20}]}(S_m)
+E_{[g_{01},p_1,g_{12}]}(S_m)
+E_{[g_{20},g_{12},p_2]}(S_m^{\mathrm{flip}})
+J_G(z)
\right).
}
```

Here the Schur complement eliminates the three glue spin spaces.

## 4. Augmented recursion

The right-corner flux neighbour is inherited through copy 1:

```math
\phi_1(w_m)=w_{m+1}.
```

Therefore, to retain wₘ₊₁ in the parent boundary, the second child must contribute its augmented response Ŝₘ. The seven-node skeleton is ordered as

```math
[p_0,p_1,p_2,g_{01},g_{12},g_{20},w_{m+1}].
```

The child maps are now

```math
\phi_0:\ [c_0,c_1,c_2]\mapsto[p_0,g_{01},g_{20}],
```
```math
\phi_1:\ [c_0,c_1,c_2,w_m]\mapsto[g_{01},p_1,g_{12},w_{m+1}],
```
```math
\phi_2:\ [c_0,c_1,c_2]\mapsto[g_{20},g_{12},p_2].
```

Eliminating only the three glue vertices gives

```math
\boxed{
\widehat S_{m+1}(z)=
\mathrm{Schur}_{\{p_0,p_1,p_2,w_{m+1}\}}
\left(
E_{[p_0,g_{01},g_{20}]}(S_m)
+E_{[g_{01},p_1,g_{12},w_{m+1}]}(\widehat S_m)
+E_{[g_{20},g_{12},p_2]}(S_m^{\mathrm{flip}})
+J_G(z)
\right).
}
```

The two boxed formulas and the definition of Sₘ<sup>flip</sup> form a closed matrix-valued recursion on the pair (Sₘ,Ŝₘ), initialized by the direct responses at level 1. The recursion is rational in z wherever the intermediate Schur blocks are invertible. It is not a one-variable scalar decimation polynomial.

## 5. Why the block recursion is exact

The full level-m+1 matrix is assembled from three edge-disjoint copies of the level-m graph. By the copy-order lemma, copies 0 and 1 have the ordinary child connection, while copy 2 has exactly the single adjoint replacement described in Section 2. Summing the three embedded child matrices therefore gives the full parent matrix on the union of child vertices, except that the spectral shift is counted twice at each glue. The correction J<sub>G</sub>(z) fixes precisely that discrepancy.

Schur elimination can be performed in stages: first eliminate the interior vertices of each child, leaving its 3-corner or augmented response; then assemble the finite parent skeleton and eliminate the glue vertices. The associativity of block Gaussian elimination yields the two displayed recursions. Since z<0, all full and principal matrices are positive definite, so the eliminations are legitimate at every level. No approximation enters these identities.

The derivation uses only the exact graph gluing, the unique copy-2 edge flip, and the finite-dimensional Schur-complement identity. It does not require commutativity of the SU(2) matrices. Consequently it applies to both the non-commuting connection and its commuting control.

## 6. Numerical source-to-source check

The reproducible script [check_boundary_schur_recursion.py](check_boundary_schur_recursion.py) imports the exact pinned graph and operator builders, computes the direct parent responses, and compares them with the recursively assembled 6×6 and 8×8 responses. It checks both connection configurations, three nonzero angles, and three negative spectral parameters, through the transitions 1→2, 2→3, and 3→4. The negative spectral parameters ensure positive-definite matrices and avoid Schur poles.

The local independent calculation gave maximum absolute errors below 9×10<sup>−16</sup> for both responses in all six angle/parameter/configuration combinations. The CI step reruns the same source-based comparison at the pinned upstream commit. This is floating-point evidence for the written recursion, not a proof of the identities; the proof is the block-assembly argument in Sections 2–5.

## 7. What this result does and does not give

Established at written-proof level:

- a finite-dimensional state (Sₘ,Ŝₘ) sufficient to propagate the actual nonuniform-flux SU(2) operator;
- the precise rank-at-most-four edge perturbation that carries the orientation reversal;
- exact parent gluing formulas for the corner and augmented responses;
- invertibility of all Schur steps for real z<0.

Not established:

- a closed scalar rational map for an eigenvalue or a characteristic function;
- a description of poles and cancellations after meromorphic continuation in z;
- an asymptotic fixed point or a continuum limit of this matrix recursion;
- an identity with any zeta/L-function, explicit formula, or equivalent RH criterion.

This is a concrete spectral recursion for the existing model. It advances the operator analysis but does not close S14 or establish an RH bridge.


## 8. Dirichlet determinant recursion

The same skeleton assembly gives a scalar recursion for the determinants of the interior Dirichlet blocks. Let

```math
I_m=V_m\setminus\{c_0,c_1,c_2\},\qquad
J_m=V_m\setminus\{c_0,c_1,c_2,w_m\},
```

and define, for real z<0,

```math
D_m(z)=\det K_m(z)[I_m,I_m],\qquad
\widehat D_m(z)=\det K_m(z)[J_m,J_m].
```

Here K[I,I] denotes the principal submatrix on the indicated vertex-spin coordinates.

Let Qₘ(z) be the six-node skeleton before eliminating the glue vertices in the ordinary response update of Section 3, and let Q̂ₘ(z) be the seven-node skeleton before eliminating the glue vertices in Section 4. Denote their principal blocks on the three glue spin spaces by Gₘ(z) and Ĝₘ(z), respectively. Both are 6×6 positive-definite matrices.

The exceptional edge flip does **not** change the child Dirichlet block Kₘ[Iₘ,Iₘ]: the flipped edge joins c₁, which is in the retained child boundary, to wₘ, which is interior. Thus all three children contribute the same factor Dₘ when the parent outer corners are retained. When the parent auxiliary vertex wₘ₊₁ is also retained, copy 1 contributes D̂ₘ, while copies 0 and 2 each contribute Dₘ. The remaining parent interior consists exactly of the three glue vertices. Block determinant factorization therefore gives

```math
\boxed{
D_{m+1}(z)=D_m(z)^3\det G_m(z),
\qquad
\widehat D_{m+1}(z)=D_m(z)^2\widehat D_m(z)\det\widehat G_m(z).
}
```

Equivalently, with dₘ=log Dₘ and d̂ₘ=logD̂ₘ,

```math
d_{m+1}=3d_m+\log\det G_m,\qquad
\widehat d_{m+1}=2d_m+\widehat d_m+\log\det\widehat G_m.
```

Finally, eliminating the child interiors and then the three outer-boundary blocks gives the full determinant identity

```math
\boxed{
\log\det(H_m-zI)=d_m(z)+\log\det S_m(z).
}
```

The boundary state (Sₘ,Ŝₘ) together with two scalar Dirichlet log-determinants is therefore sufficient to compute the full finite-graph determinant without constructing the exponentially larger matrix at every level. For the effective action, set z=−μ with μ>0.

The source-based script also checks these two scalar recurrences and the reconstructed full determinant against direct matrices. Across the same six angle/parameter/configuration cases and levels 1–4, the independent local calculation gave log-determinant errors below 1.2×10<sup>−13</sup>. The exact identities follow from the same staged block determinant factorization as the Schur responses; the numerical checks are regression evidence only.

This gives a constant-size recursion for the finite-graph log-determinant. It does not by itself establish an analytic continuation, a zeta identity, or an RH criterion.


## 9. A convergent series for the normalized log-determinant density

Fix μ>0 and set z=−μ. Write

```math
d_m=\log D_m(-\mu),\qquad
g_m=\log\det G_m(-\mu).
```

The determinant recursion of Section 8 gives

```math
d_{m+1}=3d_m+g_m.
```

Solving this affine recurrence,

```math
d_m=3^{m-1}d_1+
\sum_{j=1}^{m-1}3^{m-1-j}g_j.
```

The full determinant identity is

```math
\log\det(H_m+\mu I)=d_m+\log\det S_m(-\mu).
```

The matrix Sₘ(−μ) is a Schur complement of Hₘ+μ I onto six spin degrees of freedom. Since 0≤ Hₘ≤8I, its six eigenvalues lie in [μ,8+μ]. Consequently logdet Sₘ(−μ) is uniformly bounded in m, and its contribution divided by Nₘ=3<sup>m+1</sup>+3 tends to zero.

There is also a uniform bound on gₘ. The six-node skeleton Qₘ(−μ) is the Schur complement of the full parent matrix Hₘ₊₁+μ I onto its six skeleton vertices. For any positive-definite matrix with spectrum in [a,b], its Schur complement onto a coordinate subspace also has spectrum in [a,b]: the inverse Schur complement is the corresponding principal submatrix of the inverse, and principal compressions preserve these Rayleigh bounds. Hence the glue principal block Gₘ(−μ), which is 6×6, has spectrum in [μ,8+μ]. Put

```math
C_\mu=\max\{|\log\mu|,\log(8+\mu)\}.
```

Then |gₘ|≤6C<sub>μ</sub> for every level. The series below therefore converges absolutely, and division of the solved recurrence by Nₘ gives the exact limit

```math
\boxed{
\mathcal L(\mu,\theta):=
\lim_{m\to\infty}\frac{\log\det(H_m(\theta)+\mu I)}{N_m}
=
\frac{\log D_1(-\mu)}{9}
+\sum_{j=1}^{\infty}\frac{\log\det G_j(-\mu)}{3^{j+2}}.
}
```

Truncating after M glue updates has the rigorous analytic remainder estimate

```math
\boxed{
\left|
\mathcal L(\mu,\theta)
-\frac{\log D_1(-\mu)}9
-\sum_{j=1}^{M}\frac{\log\det G_j(-\mu)}{3^{j+2}}
\right|
\leq\frac{C_\mu}{3^{M+1}}.
}
```

For the difference between the non-commuting connection and its commuting control, the two series have the same bound, so the normalized effective-action difference has the representation

```math
\mathcal F(\mu,\theta)=
\frac{\log D_1^{\mathrm{NC}}-\log D_1^{\mathrm C}}9
+\sum_{j=1}^{\infty}
\frac{\log\det G_j^{\mathrm{NC}}-\log\det G_j^{\mathrm C}}{3^{j+2}},
```

with truncation error at most 2C<sub>μ</sub>/3<sup>M+1</sup>. Here every G<sub>j</sub> is obtained from the constant-size boundary state, without constructing the full level-j graph.

The regression script evaluates this series for 30 terms at each tested angle and mass and prints both the analytic truncation bound and the distinction that floating-point roundoff is additional. This is a new fixed-size representation of the normalized log-determinant density for all μ>0. It is independent of the large-μ trace-moment expansion and gives a practical route to evaluating the density at small positive mass.

For the massless limit, at any fixed θ∉4πℤ, Section 7 supplies a level-independent gap λ<sub>face</sub>(θ)>0. The same proof then applies with the lower spectral bound μ+λ<sub>face</sub>(θ), and remains valid at μ=0. At angles in 2πℤ, the two connections coincide exactly, so their normalized log-determinant difference is zero; at 4πℤ the individual operators have the ordinary gasket zero modes, and separate massless log-determinant densities are not asserted. The source-pinned numerical script now evaluates the fixed-size determinant series directly at θ=π/2,μ=0, as well as at μ=10<sup>−1</sup> and 10<sup>−3</sup>, using C<sub>μ,θ</sub>=max{|log(μ+λ<sub>face</sub>(θ))|,log(8+μ)} in the analytic tail bound.


## 10. Independent high-mass comparison with the trace-moment expansion

The fixed-size determinant series is independent of the trace-moment representation derived in [FIXED_MASS_SPECTRAL_LIMIT.md](FIXED_MASS_SPECTRAL_LIMIT.md). The two representations overlap when μ>8. For a reproducible cross-check, the script evaluates the determinant series for

```math
\theta=\frac{\pi}{2},\qquad \mu=100,
```

and compares its non-commuting-minus-control value with the exact normalized GFT moments I₄,…,I₈ from the pinned source file NORMALIZED_LIMITS.md:

```math
I_4=-\frac{16s^2}{9},\quad
I_5=-\frac{20s^2(16-c)}9,\quad
I_6=\frac{16s^2(30c-257)}9,
```

```math
I_7=\frac{s^2(-130368+22260c+56s)}{27},
```

```math
I_8=\frac{s^2(-1236736+282240c-2016c^2+s(1792-192c))}{27},
\qquad
s=\sin(\theta/2),\ c=\cos(\theta/2).
```

The independent partial sum is

```math
M_8(\mu,\theta)=
\sum_{k=4}^8\frac{(-1)^{k+1}I_k(\theta)}{k\mu^k}.
```

The all-order norm bound |Iₖ|≤2·8<sup>k</sup> gives

```math
|\mathcal F(\mu,\theta)-M_8(\mu,\theta)|
\leq
\frac{2(8/\mu)^9}{9(1-8/\mu)}.
```

The determinant-series truncation contributes the separate bound 2C<sub>μ</sub>/3<sup>M+1</sup>. The regression test checks that the numerical discrepancy between the two independent partial calculations is no larger than the sum of these two analytic bounds plus an explicit 10<sup>−12</sup> floating-point allowance. This does not turn floating-point arithmetic into an interval proof, but it is an independent consistency check of the block recursion against the already certified moment coefficients.


## 11. Full-period massless angle diagnostic

The fixed-size determinant series is now evaluated at μ=0 on the 23-point grid

```math
\theta_k=\frac{k\pi}{6},\qquad k=1,\ldots,23,
```

which covers one 4π-period of the SU(2) connection while omitting the two endpoints where the local-face gap closes. The point k=12, i.e. θ=2π, is included: there the flux matrices are all −I, so the non-commuting and commuting operators coincide and F(0,2π)=0.

The script reports the sampled range of F(0,θ) away from 2π and compares pairs θ and 4π−θ. These are numerical diagnostics only. In particular, a positive value at every sampled point would not prove strict positivity for every angle, and a small reflection discrepancy must be assessed against the separately reported analytic truncation tails and floating-point error. No reflection identity or sign theorem is claimed by this grid.


The pinned CI run on 23 December 2026 returned the following values (30 glue terms; the final column is the sum of the two analytic series-tail bounds):

| k | θ=kπ/6 | F(0,θ) | Tail bound |
|---:|---:|---:|---:|
| 1 | π/6 | 0.00266341094111677 | 1.580·10<sup>−14</sup> |
| 2 | π/3 | 0.00509153454278310 | 1.131·10<sup>−14</sup> |
| 3 | π/2 | 0.00645469797563125 | 8.697·10<sup>−15</sup> |
| 4 | 2π/3 | 0.00676497951937627 | 6.849·10<sup>−15</sup> |
| 5 | 5π/6 | 0.00625518751018217 | 6.733·10<sup>−15</sup> |
| 6 | π | 0.00521764151531467 | 6.733·10<sup>−15</sup> |
| 7 | 7π/6 | 0.00393494148480711 | 6.733·10<sup>−15</sup> |
| 8 | 4π/3 | 0.00264630829390589 | 6.733·10<sup>−15</sup> |
| 9 | 3π/2 | 0.00152761185504802 | 6.733·10<sup>−15</sup> |
| 10 | 5π/3 | 0.000686132821672070 | 6.733·10<sup>−15</sup> |
| 11 | 11π/6 | 0.000171916545007367 | 6.733·10<sup>−15</sup> |
| 12 | 2π | 0 | 6.733·10<sup>−15</sup> |
| 13 | 13π/6 | 0.000171031314278203 | 6.733·10<sup>−15</sup> |
| 14 | 7π/3 | 0.000678048035354539 | 6.733·10<sup>−15</sup> |
| 15 | 5π/2 | 0.00149565343299485 | 6.733·10<sup>−15</sup> |
| 16 | 8π/3 | 0.00255965877159192 | 6.733·10<sup>−15</sup> |
| 17 | 17π/6 | 0.00375226620546343 | 6.733·10<sup>−15</sup> |
| 18 | 3π | 0.00490402150432701 | 6.733·10<sup>−15</sup> |
| 19 | 19π/6 | 0.00581060557067659 | 6.733·10<sup>−15</sup> |
| 20 | 10π/3 | 0.00624935195585774 | 6.849·10<sup>−15</sup> |
| 21 | 7π/2 | 0.00598260203997203 | 8.697·10<sup>−15</sup> |
| 22 | 11π/3 | 0.00477900335800796 | 1.131·10<sup>−14</sup> |
| 23 | 23π/6 | 0.00255452027766356 | 1.580·10<sup>−14</sup> |

Every one of the 22 non-2π sample values is positive. This is a numerical grid, not a proof of positivity for every angle. The largest discrepancy between reflected pairs θ and 4π−θ is 5.1562756351853·10<sup>−4</sup>, far above the combined analytic series-tail bound 3.159·10<sup>−14</sup>. Thus the sampled function is not reflection-symmetric; Section 12 identifies the exact moment responsible for this asymmetry.


## 12. Exact high-mass asymmetry under θ↦4π−θ

Let θ<sup>♯</sup>=4π−θ, s=sin(θ/2), and c=cos(θ/2). Then s<sup>♯</sup>=−s and c<sup>♯</sup>=c. The pinned exact normalized moments I₄,I₅,I₆ are even under this transformation, but the seventh moment is

```math
I_7(\theta)=\frac{s^2(-130368+22260c+56s)}{27},
```

so that

```math
I_7(\theta)-I_7(\theta^\sharp)=\frac{112s^3}{27}.
```

The eighth moment gives

```math
I_8(\theta)-I_8(\theta^\sharp)
=\frac{(3584-384c)s^3}{27}.
```

For μ>8, the normalized determinant density has the absolutely convergent moment expansion

```math
\mathcal F(\mu,\theta)
=\sum_{k=4}^{\infty}
\frac{(-1)^{k+1}I_k(\theta)}{k\mu^k}.
```

Subtracting the reflected expansion and using the exact I₇,I₈ formulas yields

```math
\boxed{
\mathcal F(\mu,\theta)-\mathcal F(\mu,\theta^\sharp)
=
\frac{16s^3}{27\mu^7}
-\frac{(3584-384c)s^3}{216\mu^8}
+R_9(\mu,\theta).
}
```

The all-order moment bound |Iₖ|≤2·8<sup>k</sup> implies the explicit remainder estimate

```math
\boxed{
|R_9(\mu,\theta)|
\leq
\frac{4}{9}\,
\frac{(8/\mu)^9}{1-8/\mu},
\qquad \mu>8.
}
```

In particular,

```math
\mathcal F(\mu,\theta)-\mathcal F(\mu,4\pi-\theta)
=\frac{16}{27}\sin^3(\theta/2)\,\mu^{-7}
+O(\mu^{-8}).
```

Therefore the density is not an even function under θ↦4π−θ. For each fixed θ with sin(θ/2)≠0, the leading coefficient proves a nonzero reflected difference for all sufficiently large μ; its sign is the sign of sin(θ/2). This is an analytic consequence of the exact seventh moment, not an inference from the finite angle grid.

The exact asymmetry is consistent with the source construction: the copy-order reversal always acts on the y-axis flux edge, while the x- and z-axis edges retain their original orientation. The continuum determinant density inherits that oriented axis-label structure.


## 13. Small-angle massless diagnostic

The same fixed-size series is evaluated at μ=0 for

```math
\theta\in\{0.2,\ 0.1,\ 0.05,\ 0.02,\ 0.01\}.
```

These points approach the gap-closing angle θ=0 from the right. The local lower bound behaves as

```math
\lambda_{\mathrm{face}}(\theta)
=2-2\cos(\theta/6)
=\frac{\theta^2}{36}+O(\theta^4),
\qquad \theta\downarrow0,
```

so the determinant-series tail constant grows like 2|logθ|, but remains finite at every sampled nonzero angle. The script prints the non-commuting-minus-control density and the explicit 30-term analytic tail bound at each point.

This scan is intended to distinguish two possible behaviours: F(0,θ)→0 or convergence to a nonzero boundary value as θ↓0. It does not interchange the limits m→∞ and θ↓0 without proof. At θ=0 itself both finite operators have zero modes and the separate massless determinants are not defined.


## 14. Self-similar small-angle scaling diagnostic

For the standard Sierpiński gasket, the spectral dimension is

```math
d_s=\frac{\log 9}{\log5}\approx1.36521238897.
```

The continuum eigenvalue scale grows by 5 per refinement while the number of degrees of freedom grows by 3, so a low-energy contribution controlled by a gap of order θ² suggests the candidate nonanalytic scale

```math
\mathcal F(0,\theta)\asymp\theta^{d_s}.
```

To test this without selecting arbitrary angle spacings, the script evaluates the massless determinant density on the self-similar sequence

```math
\theta_j=0.2\,5^{-j/2},\qquad j=0,\ldots,5,
```

and reports both F(0,θ<sub>j</sub>) and F(0,θ<sub>j</sub>)/θ<sub>j</sub><sup>dₛ</sup>, together with the analytic series-tail estimate. Constancy or convergence of the scaled values would support the exponent but would not prove it: log-periodic modulation and the nonuniformity of the θ↓0 limit remain possible. The exact spectral dimension by itself does not force this determinant asymptotic.


The second run uses the same scale factor 5<sup>−1/2</sup> but starts at θ₀=0.1, rather than 0.2. Comparing the two scaled sequences tests whether the normalized amplitude has phase dependence in logθ. A persistent difference between limiting amplitudes would be evidence of log-periodic modulation; agreement would be evidence for a constant leading coefficient. Neither outcome alone proves an asymptotic law.


## 15. High-precision small-angle scaling

The double-precision angle scan suggests that

```math
\mathcal F(0,\theta)\sim C\,\theta^{d_s},
\qquad d_s=\frac{\log9}{\log5}.
```

A high-precision companion script now repeats the two self-similar sequences with 50 decimal digits and nine points per phase. It checks its first two points against the established NumPy calculations, reports the scaled ratios and local exponents, and retains the same rigorous analytic series-tail bound. The purpose is to separate the small-angle scaling trend from ill-conditioning and cancellation in double precision.

No asymptotic theorem is claimed. A constant limiting ratio, a phase-dependent log-periodic amplitude, or a different exponent must be distinguished from the finite scan before a proof is attempted.


## 16. Extended 80-digit small-angle scan

The high-precision calculation has been extended to 80 decimal digits, 45 determinant-series terms, and 16 scales in each of the two starting phases. This moves the smallest sampled angle below 10<sup>−7</sup>. The analytic series-tail bound remains explicit at every scale. The extended run is intended to resolve the limiting coefficient and the decay rate of the normalized-amplitude correction; any fitted subleading exponent remains conjectural unless derived from the matrix renormalization recursion.


## 17. Testing the first analytic correction

For dₛ=log9/log5,

```math
5^{-(2-d_s)/2}=\frac35
```

exactly. Thus the candidate two-term expansion

```math
\mathcal F(0,\theta)=C\theta^{d_s}+A\theta^2+o(\theta^2)
```

predicts that the normalized amplitude R(θ)=F(0,θ)/θ<sup>dₛ</sup> has first correction Aθ<sup>2−dₛ</sup>, contracting by exactly 3/5 under θ↦θ/√(5).

The high-precision script is extended to 90 digits, 55 determinant-series terms, and 25 scales in each phase. It now prints the local exponents, the observed ratio of consecutive increments, and two extrapolations of C: a fixed-3/5 Richardson estimate and an Aitken Δ² estimate. It also reports the corresponding estimate of A. These are numerical diagnostics for the proposed two-term asymptotic, not a proof of it.


## 18. Eight-phase scan for a log-periodic leading amplitude

The two long high-precision sequences give slightly different fixed-3/5 Richardson limits, even though the normalized amplitudes themselves continue to move by the predicted factor. This difference is much larger than the analytic truncation tails. It may indicate a small log-periodic modulation of the leading coefficient, which is natural for a discretely self-similar spectrum.

To test this, the script now samples eight starting phases

```math
\theta_{0,p}=0.2\,5^{-5}\,5^{-p/2},
\qquad p=0,\frac18,\ldots,\frac78,
```

and follows each for six further scale steps. It reports the fixed-3/5 Richardson estimate, Aitken estimate, first correction coefficient, and observed increment ratio for every phase. The spread between the phase estimates is the key diagnostic. This is not a proof of log-periodicity: residual higher-order corrections must be separated from a true nonconstant periodic amplitude.


## 19. Infinitesimal determinant coefficient from determinantal linear spanning forests

Kassel and Lévy, *Determinantal linear spanning forests* (arXiv:2610.16963, 12 October 2026), prove a general expansion for the determinant of a rank-N covariant Laplacian near the trivial connection. Their Theorem 7.1 gives

```math
\det\Delta_{h_t}
=t^{2N}\sum_{\underline K\in\mathcal C(G,N)}
|\det M_A(\underline K)|^2\,x^{\underline K}
+O(t^{2N+1}),
```

where C(G,N) consists of N-tuples of connected spanning subgraphs whose total first Betti number is N, and the columns of M<sub>A</sub> are obtained from the cycle integrals of the infinitesimal connection. Their Proposition 7.2 and Proposition 7.3 give an equivalent cycle-space projection formula. This theorem is for finite connected graphs and a fixed rank; it does not itself take a refinement limit.

### 19.1 Exact matching to the pinned SU(2) operator

For a flux edge with endpoints u<v, the pinned GFT builder sets

```math
H_m[u,v]=-U_e(\theta),\qquad
H_m[v,u]=-U_e(\theta)^\dagger,\qquad
U_e(\theta)=\exp(-i\theta\sigma_{a(e)}/2).
```

Orient the DLSF edge as e:u→ v and take the skew-Hermitian infinitesimal 1-form

```math
A_e=\frac{i}{2}\sigma_{a(e)},\qquad A_{e^{-1}}=-A_e,
```

with Aₑ=0 on non-flux edges. In the paper's half-edge convention, the forward transport is exp(θ Aₑ)=Uₑ(θ)<sup>†</sup>, and the reverse transport is exp(−θ Aₑ)=Uₑ(θ). Thus dₕ<sup>*</sup>dₕ reproduces exactly both GFT off-diagonal blocks, without changing the pinned edge orientation convention. The non-commuting model uses a(e)=i mod 3 for face index i; the commuting control uses a(e)=z. This is a rank-two unitary local system, so the theorem applies with N=2.

Let Bₘ be an oriented incidence matrix of the unweighted graph, with one vertex row deleted, and let

```math
P_m=I-B_m^\mathsf{T}(B_mB_m^\mathsf{T})^{-1}B_m
```

be the orthogonal projection on the cycle space ker Bₘ. Let A₁,A₂ denote the two columns of the matrix-valued 1-form A, each viewed as a vector in the edge-space with its two-dimensional fibre. Define

```math
\Gamma_m(A)=
\det\left[
\left\langle P_mA_i,P_mA_j\right\rangle_{\Omega^1}
\right]_{i,j=1}^{2}.
```

The edge inner product is the unit-weight inner product in the paper, equivalently the sum over unoriented edges. The determinant expansion then implies, for each fixed m,

```math
\det H_m(\theta)
=\theta^4\,T_m^2\,\Gamma_m(A)+O_m(\theta^5),
```

where Tₘ is the ordinary spanning-tree count of the level-m graph and Γₘ(A) is computed from the **raw edge columns** A₁,A₂ with the ordinary edge inner product. Therefore the spanning-tree factor cancels exactly between the two GFT connections:

```math
\boxed{
\lim_{\theta\downarrow0}
\left[\log\det H_m^{\rm NC}(\theta)
-\log\det H_m^{\rm C}(\theta)\right]
=
\log\frac{\Gamma_m(A^{\rm NC})}{\Gamma_m(A^{\rm C})}.
}
```

**Zero-mode normalization.** The DLSF paper's 0-form inner product is unnormalised:
```math
(f,g)_{\Omega^0}=\sum_{v\in V}\langle f(v),g(v)\rangle_v
\qquad\text{(Eq. 12),}
```
while its 1-form inner product is
```math
(\omega_1,\omega_2)_{\Omega^1}
=\frac12\sum_{e\in\vec E}x_e\langle\omega_1(e),\omega_2(e)\rangle_e
\qquad\text{(Eq. 13).}
```
For the trivial rank-two connection, H₀=ker d<sub>h₀</sub> consists of constant sections. Its orthonormal basis is therefore u<sub>j</sub>(v)=|Vₘ|<sup>−1/2</sup>e<sub>j</sub>, not the unnormalised constant sections v↦ e<sub>j</sub>. In the Schur-complement expansion (Section 7, Eqs. 50--58), the first-order map on H₀ has columns A<sub>j</sub>/√(|Vₘ|). Hence its 2×2 Gram determinant is |Vₘ|<sup>−2</sup>Γₘ(A), where Γₘ(A) is the determinant formed from the **raw edge columns** A₁,A₂ with the unit edge inner product. The nonzero-mode determinant contributes (|Vₘ|Tₘ)² by the matrix-tree theorem, so the product is
```math
\boxed{\det H_m(\theta)
=\theta^4\,T_m^2\,\Gamma_m(A)+O_m(\theta^5).}
```
This normalization is independently calibrated on the one-flux-edge triangle: the exact cycle-space Gram gives Γ=1/144, T=3, and the direct determinant has leading coefficient 1/16=T²Γ. The source-pinned CI script checks the calibration before the level-1--6 SU(2) Gram calculation.

### 19.2 Quaternionic scalarity of the rank-two Gram matrix

Let J=iσ<sub>y</sub>K on the fundamental spin space, where K is complex conjugation. Then J²=−I, and for every Aₑ∈su(2),
```math
\mathcal J A_e\mathcal J^{-1}=A_e.
```
Writing a₁,a₂ for the two columns of the edge-valued one-form, this gives a₂=−J a₁ edgewise. The projection Pₘ is real and acts only on the edge coordinate, so the same relation holds for the projected columns. An antiunitary with square −I maps each vector to an orthogonal vector of equal norm. Hence the projected column Gram matrix is exactly scalar:
```math
\mathrm{Gram}_m(A)=\lambda_m(A)I_2,\qquad
\Gamma_m(A)=\lambda_m(A)^2.
```
This proves the equality of its two eigenvalues for every level, rather than treating the observed degeneracy as a numerical pattern.

### 19.3 Refinement data for the finite-level Gram coefficients

The successful pinned CI run on 23 December 2026 gives:

| Level m | logΓₘ<sup>NC</sup> | logΓₘ<sup>C</sup> | log(Γₘ<sup>NC</sup>/Γₘ<sup>C</sup>) | Ratio divided by 2|Vₘ| |
|---:|---:|---:|---:|---:|
| 1 | -2.19722457733622 | -2.77258872223978 | 0.575364144903562 | 0.0479470120752968 |
| 2 | 0.177106794682890 | -0.214840497241674 | 0.391947291924564 | 0.0130649097308188 |
| 3 | 2.38350052866009 | 2.03412591928388 | 0.349374609376209 | 0.00415922154019296 |
| 4 | 4.57822737955285 | 4.24174546663578 | 0.336481912917069 | 0.00136781265413443 |
| 5 | 6.77376199071265 | 6.44141153083484 | 0.332350459877810 | 0.000454030682893182 |
| 6 | 8.97026838090831 | 8.63926691285483 | 0.331001468053481 | 0.000151142222855471 |

For levels 1--3, the direct finite-θ determinant ratios converge toward the cycle-space prediction as θ is halved from 0.02 to 0.005; the worst observed absolute error is 1.129×10<sup>−3</sup> at level 1 and θ=0.02. The two Gram eigenvalues coincide exactly by the quaternionic antiunitary symmetry proved in §19.2.

The raw log-Gram ratio decreases toward approximately 0.33 across these six levels, while its per-spin-degree normalization decreases by approximately a factor of three per refinement. This is a finite-level numerical trend only: the data do not prove convergence of the raw sequence, identify its limiting constant, or justify exchanging the graph-level limit with the infinitesimal-angle limit.

The projection formula is computationally preferable to enumerating the subgraphs underline K: it needs only a reduced graph Laplacian solve and a 2×2 Gram determinant. The new source-pinned script [check_dlsf_infinitesimal.py](check_dlsf_infinitesimal.py) evaluates this ratio through level 6 and compares it against direct finite-angle determinants at levels 1--3.

This is a fixed-graph infinitesimal theorem applied to the actual SU(2) connection. It does **not** justify exchanging the limits θ↓0 and m→∞; the refinement asymptotics of Γₘ(A<sup>NC</sup>)/Γₘ(A<sup>C</sup>) are precisely what the new calculation is meant to investigate.


The finite-level coefficient identity is therefore expressed in terms of the unnormalised edge-column Gram as Tₘ²Γₘ(A). The common factor Tₘ² cancels from the non-commuting/control ratio, exactly as used in the table. No vertex-count factor remains in this raw-Gram convention.


## 19.4 Green-pair reduction of the scalar Gram difference

Let q<sub>m,a</sub>∈ℝ<sup>Eₘ</sup>, a=0,1,2, be the indicator of the flux edges whose face index is congruent to a mod 3, with each edge oriented in increasing vertex-index order. These three vectors have disjoint supports. The matrix-valued infinitesimal connections are
```math
A_m^{NC}=\frac{i}{2}\left(q_{m,0}\sigma_x+q_{m,1}\sigma_y+q_{m,2}\sigma_z\right),
\qquad
A_m^C=\frac{i}{2}(q_{m,0}+q_{m,1}+q_{m,2})\sigma_z.
```
Let Bₘ be the reduced incidence matrix, Lₘ=BₘBₘ<sup>T</sup>, and b<sub>m,a</sub>=Bₘq<sub>m,a</sub>. Define
```math
E_{m,ab}=b_{m,a}^{\mathsf T}L_m^{-1}b_{m,b}.
```
Since Pₘ=I−Bₘ<sup>T</sup>Lₘ<sup>−1</sup>Bₘ and the colour supports are disjoint,
```math
q_{m,a}^{\mathsf T}P_mq_{m,b}=-E_{m,ab}\quad(a\ne b).
```
The quaternionic Gram scalar therefore satisfies
```math
\boxed{\lambda_m^{NC}-\lambda_m^C
=\frac12(E_{m,01}+E_{m,02}+E_{m,12}).}
```

The exact Green-pair recurrences are proved for every level in [CYCLE_GREEN_PAIR_RECURSION.md](CYCLE_GREEN_PAIR_RECURSION.md), using the three-copy gluing and the unique copy-2 orientation reversal. In particular,
```math
\boxed{
E_{m,01}=-\frac1{18},\qquad
E_{m,02}=3^{m-3},\qquad
E_{m,12}=\frac19,\qquad
\lambda_m^{NC}-\lambda_m^C=\frac{2\cdot3^{m-1}+1}{36}
}
\quad(m\ge1).
```
This is an all-level theorem for the infinitesimal finite-graph Gram coefficient, not merely a numerical fit.

The source-pinned regression script [check_cycle_green_pairings.py](check_cycle_green_pairings.py) independently checks the three colour pairings and the two local edge-transfer constants. Fraction-free Bareiss elimination gives exact rational values through level 4; a floating-point reduced-Laplacian solve extends the regression through level 6. These finite checks audit the base data and local transfer constants used by the induction; they are not the proof of the all-level statement.

