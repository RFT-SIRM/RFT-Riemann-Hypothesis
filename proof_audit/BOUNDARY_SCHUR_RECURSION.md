# Boundary Schur recursion for the actual index-oriented SU(2) connection

**Status:** exact finite-dimensional block-algebra derivation, with a floating-point comparison against direct parent matrices through refinement level 4. The recursion is written for the actual pinned operator; it does not replace the source connection by a uniform-flux model. This is not yet a Lean theorem, a scalar spectral-decimation formula, or an RH bridge.

## 1. Frozen operator and boundary data

Use the source operator at Evgeny-Theorem revision [f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/commit/f3f0442c2070d938d72a7487260d1a50784ab687), with graph and operator blobs listed in [MAGNETIC_DECIMATION_COMPATIBILITY.md](MAGNETIC_DECIMATION_COMPATIBILITY.md). Write

$$
K_m(z)=H_m(\theta)-zI,\qquad z<0.
$$

Since \(H_m(\theta)\) is positive semidefinite, \(K_m(z)\) is positive definite for negative real \(z\). Every principal block used below is therefore invertible, and every Schur complement is well-defined.

The ordered outer corners are

$$
c_0=(0,0),\qquad c_1=(1,0),\qquad c_2=(0,1).
$$

Let

$$
w_m=(1-2^{-m},0)
$$

be the other endpoint of the unique flux edge incident to the right corner \(c_1\). It is an interior vertex. Define the six-dimensional corner response and the eight-dimensional augmented response by

$$
S_m(z)=\operatorname{Schur}_{\{c_0,c_1,c_2\}}K_m(z),
\qquad
\widehat S_m(z)=\operatorname{Schur}_{\{c_0,c_1,c_2,w_m\}}K_m(z).
$$

Each vertex carries a two-dimensional spin space, so these responses are \(6\times6\) and \(8\times8\) matrices, respectively. Boundary coordinates are always ordered as displayed.

## 2. The unique copy-2 edge flip

The graph at level \(m+1\) is the union of the three affine copies

$$
\phi_0(x,y)=(x/2,y/2),\quad
\phi_1(x,y)=(x/2+1/2,y/2),\quad
\phi_2(x,y)=(x/2,y/2+1/2).
$$

The child face incident to \(c_1\) has index

$$
r_m=\frac{3^m-1}{2}\equiv1\pmod3.
$$

Its flux edge is \(\{w_m,c_1\}\). In the child, \(w_m\) precedes \(c_1\) in vertex-index order. In copy 2, \(\phi_2(c_1)\) is an old glue vertex while \(\phi_2(w_m)\) is new, so the order is reversed. This is exactly the exceptional edge in the copy-order lemma of GFT, LEVEL_RECURRENCE.md, Lemma 2. No other edge matrix changes.

Let \(U_m\) be the SU(2) matrix on this edge. For the non-commuting connection its Pauli axis is \(y\), since \(r_m\equiv1\pmod3\); for the commuting control it is \(z\). In child coordinates the original edge blocks are

$$
K_m[w_m,c_1]=-U_m,\qquad K_m[c_1,w_m]=-U_m^\dagger.
$$

After the copy-2 order reversal they are exchanged. The resulting perturbation, in the augmented boundary order \([c_0,c_1,c_2,w_m]\), has only two nonzero \(2\times2\) blocks:

$$
\Delta_m[w_m,c_1]=U_m-U_m^\dagger,\qquad
\Delta_m[c_1,w_m]=U_m^\dagger-U_m.
$$

Define the flipped corner response by

$$
S_m^{\mathrm{flip}}(z)=
\operatorname{Schur}_{\{c_0,c_1,c_2\}}
\bigl(\widehat S_m(z)+\Delta_m\bigr).
$$

This step is essential: \(S_m\) alone has already eliminated \(w_m\), so it does not retain enough information to implement the exceptional edge flip.

## 3. Parent gluing skeleton

Name the three parent outer corners \(p_0,p_1,p_2\), and the three glue vertices

$$
g_{01}=\phi_0(c_1)=\phi_1(c_0),\quad
g_{12}=\phi_1(c_2)=\phi_2(c_1),\quad
g_{20}=\phi_2(c_0)=\phi_0(c_2).
$$

In the six-node parent skeleton ordered as

$$
[p_0,p_1,p_2,g_{01},g_{12},g_{20}],
$$

the three child corner maps are

$$
\phi_0:\ [c_0,c_1,c_2]\mapsto[p_0,g_{01},g_{20}],
$$
$$
\phi_1:\ [c_0,c_1,c_2]\mapsto[g_{01},p_1,g_{12}],
$$
$$
\phi_2:\ [c_0,c_1,c_2]\mapsto[g_{20},g_{12},p_2].
$$

The children are edge-disjoint. At a glue vertex, the parent degree is the sum of the two child-corner degrees; hence the unshifted graph Laplacian blocks add without a correction. But \(K_m(z)=H_m-zI\) contains a shift \(-zI_2\) in each child. The two children therefore count \(-2zI_2\) at a glue vertex, whereas the parent contains \(-zI_2\). The parent skeleton is corrected by adding \(+zI_2\) at each of \(g_{01},g_{12},g_{20}\).

For any ordered node map \(M\), let \(E_M(R)\) denote the matrix obtained by placing every \(2\times2\) block of a child response \(R\) into the corresponding pair of parent skeleton slots, with zeros elsewhere. Let \(J_G(z)\) denote the matrix supported on the three glue diagonal blocks, with \(zI_2\) at each glue and zero elsewhere.

The exact six-corner recursion is

$$
\boxed{
S_{m+1}(z)=
\operatorname{Schur}_{\{p_0,p_1,p_2\}}
\left(
E_{[p_0,g_{01},g_{20}]}(S_m)
+E_{[g_{01},p_1,g_{12}]}(S_m)
+E_{[g_{20},g_{12},p_2]}(S_m^{\mathrm{flip}})
+J_G(z)
\right).
}
$$

Here the Schur complement eliminates the three glue spin spaces.

## 4. Augmented recursion

The right-corner flux neighbour is inherited through copy 1:

$$
\phi_1(w_m)=w_{m+1}.
$$

Therefore, to retain \(w_{m+1}\) in the parent boundary, the second child must contribute its augmented response \(\widehat S_m\). The seven-node skeleton is ordered as

$$
[p_0,p_1,p_2,g_{01},g_{12},g_{20},w_{m+1}].
$$

The child maps are now

$$
\phi_0:\ [c_0,c_1,c_2]\mapsto[p_0,g_{01},g_{20}],
$$
$$
\phi_1:\ [c_0,c_1,c_2,w_m]\mapsto[g_{01},p_1,g_{12},w_{m+1}],
$$
$$
\phi_2:\ [c_0,c_1,c_2]\mapsto[g_{20},g_{12},p_2].
$$

Eliminating only the three glue vertices gives

$$
\boxed{
\widehat S_{m+1}(z)=
\operatorname{Schur}_{\{p_0,p_1,p_2,w_{m+1}\}}
\left(
E_{[p_0,g_{01},g_{20}]}(S_m)
+E_{[g_{01},p_1,g_{12},w_{m+1}]}(\widehat S_m)
+E_{[g_{20},g_{12},p_2]}(S_m^{\mathrm{flip}})
+J_G(z)
\right).
}
$$

The two boxed formulas and the definition of \(S_m^{\mathrm{flip}}\) form a closed matrix-valued recursion on the pair \((S_m,\widehat S_m)\), initialized by the direct responses at level 1. The recursion is rational in \(z\) wherever the intermediate Schur blocks are invertible. It is not a one-variable scalar decimation polynomial.

## 5. Why the block recursion is exact

The full level-\(m+1\) matrix is assembled from three edge-disjoint copies of the level-\(m\) graph. By the copy-order lemma, copies 0 and 1 have the ordinary child connection, while copy 2 has exactly the single adjoint replacement described in Section 2. Summing the three embedded child matrices therefore gives the full parent matrix on the union of child vertices, except that the spectral shift is counted twice at each glue. The correction \(J_G(z)\) fixes precisely that discrepancy.

Schur elimination can be performed in stages: first eliminate the interior vertices of each child, leaving its 3-corner or augmented response; then assemble the finite parent skeleton and eliminate the glue vertices. The associativity of block Gaussian elimination yields the two displayed recursions. Since \(z<0\), all full and principal matrices are positive definite, so the eliminations are legitimate at every level. No approximation enters these identities.

The derivation uses only the exact graph gluing, the unique copy-2 edge flip, and the finite-dimensional Schur-complement identity. It does not require commutativity of the SU(2) matrices. Consequently it applies to both the non-commuting connection and its commuting control.

## 6. Numerical source-to-source check

The reproducible script [check_boundary_schur_recursion.py](check_boundary_schur_recursion.py) imports the exact pinned graph and operator builders, computes the direct parent responses, and compares them with the recursively assembled \(6\times6\) and \(8\times8\) responses. It checks both connection configurations, three nonzero angles, and three negative spectral parameters, through the transitions \(1\to2\), \(2\to3\), and \(3\to4\). The negative spectral parameters ensure positive-definite matrices and avoid Schur poles.

The local independent calculation gave maximum absolute errors below \(9\times10^{-16}\) for both responses in all six angle/parameter/configuration combinations. The CI step reruns the same source-based comparison at the pinned upstream commit. This is floating-point evidence for the written recursion, not a proof of the identities; the proof is the block-assembly argument in Sections 2–5.

## 7. What this result does and does not give

Established at written-proof level:

- a finite-dimensional state \((S_m,\widehat S_m)\) sufficient to propagate the actual nonuniform-flux SU(2) operator;
- the precise rank-at-most-four edge perturbation that carries the orientation reversal;
- exact parent gluing formulas for the corner and augmented responses;
- invertibility of all Schur steps for real \(z<0\).

Not established:

- a closed scalar rational map for an eigenvalue or a characteristic function;
- a description of poles and cancellations after meromorphic continuation in \(z\);
- an asymptotic fixed point or a continuum limit of this matrix recursion;
- an identity with any zeta/L-function, explicit formula, or equivalent RH criterion.

This is a concrete spectral recursion for the existing model. It advances the operator analysis but does not close S14 or establish an RH bridge.


## 8. Dirichlet determinant recursion

The same skeleton assembly gives a scalar recursion for the determinants of the interior Dirichlet blocks. Let

$$
I_m=V_m\setminus\{c_0,c_1,c_2\},\qquad
J_m=V_m\setminus\{c_0,c_1,c_2,w_m\},
$$

and define, for real \(z<0\),

$$
D_m(z)=\det K_m(z)[I_m,I_m],\qquad
\widehat D_m(z)=\det K_m(z)[J_m,J_m].
$$

Here \(K[I,I]\) denotes the principal submatrix on the indicated vertex-spin coordinates.

Let \(Q_m(z)\) be the six-node skeleton before eliminating the glue vertices in the ordinary response update of Section 3, and let \(\widehat Q_m(z)\) be the seven-node skeleton before eliminating the glue vertices in Section 4. Denote their principal blocks on the three glue spin spaces by \(G_m(z)\) and \(\widehat G_m(z)\), respectively. Both are \(6\times6\) positive-definite matrices.

The exceptional edge flip does **not** change the child Dirichlet block \(K_m[I_m,I_m]\): the flipped edge joins \(c_1\), which is in the retained child boundary, to \(w_m\), which is interior. Thus all three children contribute the same factor \(D_m\) when the parent outer corners are retained. When the parent auxiliary vertex \(w_{m+1}\) is also retained, copy 1 contributes \(\widehat D_m\), while copies 0 and 2 each contribute \(D_m\). The remaining parent interior consists exactly of the three glue vertices. Block determinant factorization therefore gives

$$
\boxed{
D_{m+1}(z)=D_m(z)^3\det G_m(z),
\qquad
\widehat D_{m+1}(z)=D_m(z)^2\widehat D_m(z)\det\widehat G_m(z).
}
$$

Equivalently, with \(d_m=\log D_m\) and \(\widehat d_m=\log\widehat D_m\),

$$
d_{m+1}=3d_m+\log\det G_m,\qquad
\widehat d_{m+1}=2d_m+\widehat d_m+\log\det\widehat G_m.
$$

Finally, eliminating the child interiors and then the three outer-boundary blocks gives the full determinant identity

$$
\boxed{
\log\det(H_m-zI)=d_m(z)+\log\det S_m(z).
}
$$

The boundary state \((S_m,\widehat S_m)\) together with two scalar Dirichlet log-determinants is therefore sufficient to compute the full finite-graph determinant without constructing the exponentially larger matrix at every level. For the effective action, set \(z=-\mu\) with \(\mu>0\).

The source-based script also checks these two scalar recurrences and the reconstructed full determinant against direct matrices. Across the same six angle/parameter/configuration cases and levels 1–4, the independent local calculation gave log-determinant errors below \(1.2\times10^{-13}\). The exact identities follow from the same staged block determinant factorization as the Schur responses; the numerical checks are regression evidence only.

This gives a constant-size recursion for the finite-graph log-determinant. It does not by itself establish an analytic continuation, a zeta identity, or an RH criterion.


## 9. A convergent series for the normalized log-determinant density

Fix \(\mu>0\) and set \(z=-\mu\). Write

$$
d_m=\log D_m(-\mu),\qquad
g_m=\log\det G_m(-\mu).
$$

The determinant recursion of Section 8 gives

$$
d_{m+1}=3d_m+g_m.
$$

Solving this affine recurrence,

$$
d_m=3^{m-1}d_1+
\sum_{j=1}^{m-1}3^{m-1-j}g_j.
$$

The full determinant identity is

$$
\log\det(H_m+\mu I)=d_m+\log\det S_m(-\mu).
$$

The matrix \(S_m(-\mu)\) is a Schur complement of \(H_m+\mu I\) onto six spin degrees of freedom. Since \(0\leq H_m\leq8I\), its six eigenvalues lie in \([\mu,8+\mu]\). Consequently \(\log\det S_m(-\mu)\) is uniformly bounded in \(m\), and its contribution divided by \(N_m=3^{m+1}+3\) tends to zero.

There is also a uniform bound on \(g_m\). The six-node skeleton \(Q_m(-\mu)\) is the Schur complement of the full parent matrix \(H_{m+1}+\mu I\) onto its six skeleton vertices. For any positive-definite matrix with spectrum in \([a,b]\), its Schur complement onto a coordinate subspace also has spectrum in \([a,b]\): the inverse Schur complement is the corresponding principal submatrix of the inverse, and principal compressions preserve these Rayleigh bounds. Hence the glue principal block \(G_m(-\mu)\), which is \(6\times6\), has spectrum in \([\mu,8+\mu]\). Put

$$
C_\mu=\max\{|\log\mu|,\log(8+\mu)\}.
$$

Then \(|g_m|\leq6C_\mu\) for every level. The series below therefore converges absolutely, and division of the solved recurrence by \(N_m\) gives the exact limit

$$
\boxed{
\mathcal L(\mu,\theta):=
\lim_{m\to\infty}\frac{\log\det(H_m(\theta)+\mu I)}{N_m}
=
\frac{\log D_1(-\mu)}{9}
+\sum_{j=1}^{\infty}\frac{\log\det G_j(-\mu)}{3^{j+2}}.
}
$$

Truncating after \(M\) glue updates has the rigorous analytic remainder estimate

$$
\boxed{
\left|
\mathcal L(\mu,\theta)
-\frac{\log D_1(-\mu)}9
-\sum_{j=1}^{M}\frac{\log\det G_j(-\mu)}{3^{j+2}}
\right|
\leq\frac{C_\mu}{3^{M+1}}.
}
$$

For the difference between the non-commuting connection and its commuting control, the two series have the same bound, so the normalized effective-action difference has the representation

$$
\mathcal F(\mu,\theta)=
\frac{\log D_1^{\mathrm{NC}}-\log D_1^{\mathrm C}}9
+\sum_{j=1}^{\infty}
\frac{\log\det G_j^{\mathrm{NC}}-\log\det G_j^{\mathrm C}}{3^{j+2}},
$$

with truncation error at most \(2C_\mu/3^{M+1}\). Here every \(G_j\) is obtained from the constant-size boundary state, without constructing the full level-\(j\) graph.

The regression script evaluates this series for 30 terms at each tested angle and mass and prints both the analytic truncation bound and the distinction that floating-point roundoff is additional. This is a new fixed-size representation of the normalized log-determinant density for all \(\mu>0\). It is independent of the large-\(\mu\) trace-moment expansion and gives a practical route to evaluating the density at small positive mass.

For the massless limit, at any fixed \(\theta\notin4\pi\mathbb Z\), Section 7 supplies a level-independent gap \(\lambda_{\mathrm{face}}(\theta)>0\). The same proof then applies with the lower spectral bound \(\mu+\lambda_{\mathrm{face}}(\theta)\), and remains valid at \(\mu=0\). At angles in \(2\pi\mathbb Z\), the two connections coincide exactly, so their normalized log-determinant difference is zero; at \(4\pi\mathbb Z\) the individual operators have the ordinary gasket zero modes, and separate massless log-determinant densities are not asserted. The source-pinned numerical script now evaluates the fixed-size determinant series directly at \(\theta=\pi/2,\mu=0\), as well as at \(\mu=10^{-1}\) and \(10^{-3}\), using \(C_{\mu,\theta}=\max\{|\log(\mu+\lambda_{\mathrm{face}}(\theta))|,\log(8+\mu)\}\) in the analytic tail bound.


## 10. Independent high-mass comparison with the trace-moment expansion

The fixed-size determinant series is independent of the trace-moment representation derived in [FIXED_MASS_SPECTRAL_LIMIT.md](FIXED_MASS_SPECTRAL_LIMIT.md). The two representations overlap when \(\mu>8\). For a reproducible cross-check, the script evaluates the determinant series for

$$
\theta=\frac{\pi}{2},\qquad \mu=100,
$$

and compares its non-commuting-minus-control value with the exact normalized GFT moments \(I_4,\ldots,I_8\) from the pinned source file NORMALIZED_LIMITS.md:

$$
I_4=-\frac{16s^2}{9},\quad
I_5=-\frac{20s^2(16-c)}9,\quad
I_6=\frac{16s^2(30c-257)}9,
$$

$$
I_7=\frac{s^2(-130368+22260c+56s)}{27},
$$

$$
I_8=\frac{s^2(-1236736+282240c-2016c^2+s(1792-192c))}{27},
\qquad
s=\sin(\theta/2),\ c=\cos(\theta/2).
$$

The independent partial sum is

$$
M_8(\mu,\theta)=
\sum_{k=4}^8\frac{(-1)^{k+1}I_k(\theta)}{k\mu^k}.
$$

The all-order norm bound \(|I_k|\leq2\cdot8^k\) gives

$$
|\mathcal F(\mu,\theta)-M_8(\mu,\theta)|
\leq
\frac{2(8/\mu)^9}{9(1-8/\mu)}.
$$

The determinant-series truncation contributes the separate bound \(2C_\mu/3^{M+1}\). The regression test checks that the numerical discrepancy between the two independent partial calculations is no larger than the sum of these two analytic bounds plus an explicit \(10^{-12}\) floating-point allowance. This does not turn floating-point arithmetic into an interval proof, but it is an independent consistency check of the block recursion against the already certified moment coefficients.


## 11. Full-period massless angle diagnostic

The fixed-size determinant series is now evaluated at \(\mu=0\) on the 23-point grid

$$
\theta_k=\frac{k\pi}{6},\qquad k=1,\ldots,23,
$$

which covers one \(4\pi\)-period of the SU(2) connection while omitting the two endpoints where the local-face gap closes. The point \(k=12\), i.e. \(\theta=2\pi\), is included: there the flux matrices are all \(-I\), so the non-commuting and commuting operators coincide and \(\mathcal F(0,2\pi)=0\).

The script reports the sampled range of \(\mathcal F(0,\theta)\) away from \(2\pi\) and compares pairs \(\theta\) and \(4\pi-\theta\). These are numerical diagnostics only. In particular, a positive value at every sampled point would not prove strict positivity for every angle, and a small reflection discrepancy must be assessed against the separately reported analytic truncation tails and floating-point error. No reflection identity or sign theorem is claimed by this grid.


The pinned CI run on 23 December 2026 returned the following values (30 glue terms; the final column is the sum of the two analytic series-tail bounds):

| \(k\) | \(\theta=k\pi/6\) | \(\mathcal F(0,\theta)\) | Tail bound |
|---:|---:|---:|---:|
| 1 | \(\pi/6\) | 0.00266341094111677 | \(1.580\cdot10^{-14}\) |
| 2 | \(\pi/3\) | 0.00509153454278310 | \(1.131\cdot10^{-14}\) |
| 3 | \(\pi/2\) | 0.00645469797563125 | \(8.697\cdot10^{-15}\) |
| 4 | \(2\pi/3\) | 0.00676497951937627 | \(6.849\cdot10^{-15}\) |
| 5 | \(5\pi/6\) | 0.00625518751018217 | \(6.733\cdot10^{-15}\) |
| 6 | \(\pi\) | 0.00521764151531467 | \(6.733\cdot10^{-15}\) |
| 7 | \(7\pi/6\) | 0.00393494148480711 | \(6.733\cdot10^{-15}\) |
| 8 | \(4\pi/3\) | 0.00264630829390589 | \(6.733\cdot10^{-15}\) |
| 9 | \(3\pi/2\) | 0.00152761185504802 | \(6.733\cdot10^{-15}\) |
| 10 | \(5\pi/3\) | 0.000686132821672070 | \(6.733\cdot10^{-15}\) |
| 11 | \(11\pi/6\) | 0.000171916545007367 | \(6.733\cdot10^{-15}\) |
| 12 | \(2\pi\) | 0 | \(6.733\cdot10^{-15}\) |
| 13 | \(13\pi/6\) | 0.000171031314278203 | \(6.733\cdot10^{-15}\) |
| 14 | \(7\pi/3\) | 0.000678048035354539 | \(6.733\cdot10^{-15}\) |
| 15 | \(5\pi/2\) | 0.00149565343299485 | \(6.733\cdot10^{-15}\) |
| 16 | \(8\pi/3\) | 0.00255965877159192 | \(6.733\cdot10^{-15}\) |
| 17 | \(17\pi/6\) | 0.00375226620546343 | \(6.733\cdot10^{-15}\) |
| 18 | \(3\pi\) | 0.00490402150432701 | \(6.733\cdot10^{-15}\) |
| 19 | \(19\pi/6\) | 0.00581060557067659 | \(6.733\cdot10^{-15}\) |
| 20 | \(10\pi/3\) | 0.00624935195585774 | \(6.849\cdot10^{-15}\) |
| 21 | \(7\pi/2\) | 0.00598260203997203 | \(8.697\cdot10^{-15}\) |
| 22 | \(11\pi/3\) | 0.00477900335800796 | \(1.131\cdot10^{-14}\) |
| 23 | \(23\pi/6\) | 0.00255452027766356 | \(1.580\cdot10^{-14}\) |

Every one of the 22 non-\(2\pi\) sample values is positive. This is a numerical grid, not a proof of positivity for every angle. The largest discrepancy between reflected pairs \(\theta\) and \(4\pi-\theta\) is \(5.1562756351853\cdot10^{-4}\), far above the combined analytic series-tail bound \(3.159\cdot10^{-14}\). Thus the sampled function is not reflection-symmetric; Section 12 identifies the exact moment responsible for this asymmetry.


## 12. Exact high-mass asymmetry under \(\theta\mapsto4\pi-\theta\)

Let \(\theta^\sharp=4\pi-\theta\), \(s=\sin(\theta/2)\), and \(c=\cos(\theta/2)\). Then \(s^\sharp=-s\) and \(c^\sharp=c\). The pinned exact normalized moments \(I_4,I_5,I_6\) are even under this transformation, but the seventh moment is

$$
I_7(\theta)=\frac{s^2(-130368+22260c+56s)}{27},
$$

so that

$$
I_7(\theta)-I_7(\theta^\sharp)=\frac{112s^3}{27}.
$$

The eighth moment gives

$$
I_8(\theta)-I_8(\theta^\sharp)
=\frac{(3584-384c)s^3}{27}.
$$

For \(\mu>8\), the normalized determinant density has the absolutely convergent moment expansion

$$
\mathcal F(\mu,\theta)
=\sum_{k=4}^{\infty}
\frac{(-1)^{k+1}I_k(\theta)}{k\mu^k}.
$$

Subtracting the reflected expansion and using the exact \(I_7,I_8\) formulas yields

$$
\boxed{
\mathcal F(\mu,\theta)-\mathcal F(\mu,\theta^\sharp)
=
\frac{16s^3}{27\mu^7}
-\frac{(3584-384c)s^3}{216\mu^8}
+R_9(\mu,\theta).
}
$$

The all-order moment bound \(|I_k|\leq2\cdot8^k\) implies the explicit remainder estimate

$$
\boxed{
|R_9(\mu,\theta)|
\leq
\frac{4}{9}\,
\frac{(8/\mu)^9}{1-8/\mu},
\qquad \mu>8.
}
$$

In particular,

$$
\mathcal F(\mu,\theta)-\mathcal F(\mu,4\pi-\theta)
=\frac{16}{27}\sin^3(\theta/2)\,\mu^{-7}
+O(\mu^{-8}).
$$

Therefore the density is not an even function under \(\theta\mapsto4\pi-\theta\). For each fixed \(\theta\) with \(\sin(\theta/2)\ne0\), the leading coefficient proves a nonzero reflected difference for all sufficiently large \(\mu\); its sign is the sign of \(\sin(\theta/2)\). This is an analytic consequence of the exact seventh moment, not an inference from the finite angle grid.

The exact asymmetry is consistent with the source construction: the copy-order reversal always acts on the \(y\)-axis flux edge, while the \(x\)- and \(z\)-axis edges retain their original orientation. The continuum determinant density inherits that oriented axis-label structure.


## 13. Small-angle massless diagnostic

The same fixed-size series is evaluated at \(\mu=0\) for

$$
\theta\in\{0.2,\ 0.1,\ 0.05,\ 0.02,\ 0.01\}.
$$

These points approach the gap-closing angle \(\theta=0\) from the right. The local lower bound behaves as

$$
\lambda_{\mathrm{face}}(\theta)
=2-2\cos(\theta/6)
=\frac{\theta^2}{36}+O(\theta^4),
\qquad \theta\downarrow0,
$$

so the determinant-series tail constant grows like \(2|\log\theta|\), but remains finite at every sampled nonzero angle. The script prints the non-commuting-minus-control density and the explicit 30-term analytic tail bound at each point.

This scan is intended to distinguish two possible behaviours: \(\mathcal F(0,\theta)\to0\) or convergence to a nonzero boundary value as \(\theta\downarrow0\). It does not interchange the limits \(m\to\infty\) and \(\theta\downarrow0\) without proof. At \(\theta=0\) itself both finite operators have zero modes and the separate massless determinants are not defined.


## 14. Self-similar small-angle scaling diagnostic

For the standard Sierpiński gasket, the spectral dimension is

$$
d_s=\frac{\log 9}{\log5}\approx1.36521238897.
$$

The continuum eigenvalue scale grows by \(5\) per refinement while the number of degrees of freedom grows by \(3\), so a low-energy contribution controlled by a gap of order \(\theta^2\) suggests the candidate nonanalytic scale

$$
\mathcal F(0,\theta)\asymp\theta^{d_s}.
$$

To test this without selecting arbitrary angle spacings, the script evaluates the massless determinant density on the self-similar sequence

$$
\theta_j=0.2\,5^{-j/2},\qquad j=0,\ldots,5,
$$

and reports both \(\mathcal F(0,\theta_j)\) and \(\mathcal F(0,\theta_j)/\theta_j^{d_s}\), together with the analytic series-tail estimate. Constancy or convergence of the scaled values would support the exponent but would not prove it: log-periodic modulation and the nonuniformity of the \(\theta\downarrow0\) limit remain possible. The exact spectral dimension by itself does not force this determinant asymptotic.


The second run uses the same scale factor \(5^{-1/2}\) but starts at \(\theta_0=0.1\), rather than \(0.2\). Comparing the two scaled sequences tests whether the normalized amplitude has phase dependence in \(\log\theta\). A persistent difference between limiting amplitudes would be evidence of log-periodic modulation; agreement would be evidence for a constant leading coefficient. Neither outcome alone proves an asymptotic law.


## 15. High-precision small-angle scaling

The double-precision angle scan suggests that

$$
\mathcal F(0,\theta)\sim C\,\theta^{d_s},
\qquad d_s=\frac{\log9}{\log5}.
$$

A high-precision companion script now repeats the two self-similar sequences with 50 decimal digits and nine points per phase. It checks its first two points against the established NumPy calculations, reports the scaled ratios and local exponents, and retains the same rigorous analytic series-tail bound. The purpose is to separate the small-angle scaling trend from ill-conditioning and cancellation in double precision.

No asymptotic theorem is claimed. A constant limiting ratio, a phase-dependent log-periodic amplitude, or a different exponent must be distinguished from the finite scan before a proof is attempted.


## 16. Extended 80-digit small-angle scan

The high-precision calculation has been extended to 80 decimal digits, 45 determinant-series terms, and 16 scales in each of the two starting phases. This moves the smallest sampled angle below \(10^{-7}\). The analytic series-tail bound remains explicit at every scale. The extended run is intended to resolve the limiting coefficient and the decay rate of the normalized-amplitude correction; any fitted subleading exponent remains conjectural unless derived from the matrix renormalization recursion.


## 17. Testing the first analytic correction

For \(d_s=\log9/\log5\),

$$
5^{-(2-d_s)/2}=\frac35
$$

exactly. Thus the candidate two-term expansion

$$
\mathcal F(0,\theta)=C\theta^{d_s}+A\theta^2+o(\theta^2)
$$

predicts that the normalized amplitude \(R(\theta)=\mathcal F(0,\theta)/\theta^{d_s}\) has first correction \(A\theta^{2-d_s}\), contracting by exactly \(3/5\) under \(\theta\mapsto\theta/\sqrt5\).

The high-precision script is extended to 90 digits, 55 determinant-series terms, and 25 scales in each phase. It now prints the local exponents, the observed ratio of consecutive increments, and two extrapolations of \(C\): a fixed-\(3/5\) Richardson estimate and an Aitken \(\Delta^2\) estimate. It also reports the corresponding estimate of \(A\). These are numerical diagnostics for the proposed two-term asymptotic, not a proof of it.


## 18. Eight-phase scan for a log-periodic leading amplitude

The two long high-precision sequences give slightly different fixed-\(3/5\) Richardson limits, even though the normalized amplitudes themselves continue to move by the predicted factor. This difference is much larger than the analytic truncation tails. It may indicate a small log-periodic modulation of the leading coefficient, which is natural for a discretely self-similar spectrum.

To test this, the script now samples eight starting phases

$$
\theta_{0,p}=0.2\,5^{-5}\,5^{-p/2},
\qquad p=0,\frac18,\ldots,\frac78,
$$

and follows each for six further scale steps. It reports the fixed-\(3/5\) Richardson estimate, Aitken estimate, first correction coefficient, and observed increment ratio for every phase. The spread between the phase estimates is the key diagnostic. This is not a proof of log-periodicity: residual higher-order corrections must be separated from a true nonconstant periodic amplitude.


## 19. Infinitesimal determinant coefficient from determinantal linear spanning forests

Kassel and Lévy, *Determinantal linear spanning forests* (arXiv:2610.16963, 12 October 2026), prove a general expansion for the determinant of a rank-\(N\) covariant Laplacian near the trivial connection. Their Theorem 7.1 gives

$$
\det\Delta_{h_t}
=t^{2N}\sum_{\underline K\in\mathcal C(G,N)}
|\det M_A(\underline K)|^2\,x^{\underline K}
+O(t^{2N+1}),
$$

where \(\mathcal C(G,N)\) consists of \(N\)-tuples of connected spanning subgraphs whose total first Betti number is \(N\), and the columns of \(M_A\) are obtained from the cycle integrals of the infinitesimal connection. Their Proposition 7.2 and Proposition 7.3 give an equivalent cycle-space projection formula. This theorem is for finite connected graphs and a fixed rank; it does not itself take a refinement limit.

### 19.1 Exact matching to the pinned SU(2) operator

For a flux edge with endpoints \(u<v\), the pinned GFT builder sets

$
H_m[u,v]=-U_e(\theta),\qquad
H_m[v,u]=-U_e(\theta)^\dagger,\qquad
U_e(\theta)=\exp(-i\theta\sigma_{a(e)}/2).
$

Orient the DLSF edge as \(e:u\to v\) and take the skew-Hermitian infinitesimal 1-form

$
A_e=\frac{i}{2}\sigma_{a(e)},\qquad A_{e^{-1}}=-A_e,
$

with \(A_e=0\) on non-flux edges. In the paper's half-edge convention, the forward transport is \(\exp(\theta A_e)=U_e(\theta)^\dagger\), and the reverse transport is \(\exp(-\theta A_e)=U_e(\theta)\). Thus \(d_h^*d_h\) reproduces exactly both GFT off-diagonal blocks, without changing the pinned edge orientation convention. The non-commuting model uses \(a(e)=i\bmod3\) for face index \(i\); the commuting control uses \(a(e)=z\). This is a rank-two unitary local system, so the theorem applies with \(N=2\).

Let \(B_m\) be an oriented incidence matrix of the unweighted graph, with one vertex row deleted, and let

$$
P_m=I-B_m^\mathsf{T}(B_mB_m^\mathsf{T})^{-1}B_m
$$

be the orthogonal projection on the cycle space \(\ker B_m\). Let \(A_1,A_2\) denote the two columns of the matrix-valued 1-form \(A\), each viewed as a vector in the edge-space with its two-dimensional fibre. Define

$$
\Gamma_m(A)=
\det\left[
\left\langle P_mA_i,P_mA_j\right\rangle_{\Omega^1}
\right]_{i,j=1}^{2}.
$$

The edge inner product is the unit-weight inner product in the paper, equivalently the sum over unoriented edges. The determinant expansion then implies, for each fixed \(m\),

$
\det H_m(\theta)
=\theta^4\,T_m^2\,\Gamma_m(A)+O_m(\theta^5),
$

where \(T_m\) is the ordinary spanning-tree count of the level-\(m\) graph and \(\Gamma_m(A)\) is computed from the **raw edge columns** \(A_1,A_2\) with the ordinary edge inner product. Therefore the spanning-tree factor cancels exactly between the two GFT connections:

$$
\boxed{
\lim_{\theta\downarrow0}
\left[\log\det H_m^{\rm NC}(\theta)
-\log\det H_m^{\rm C}(\theta)\right]
=
\log\frac{\Gamma_m(A^{\rm NC})}{\Gamma_m(A^{\rm C})}.
}
$$

**Zero-mode normalization.** The DLSF paper's 0-form inner product is unnormalised:
\[
(f,g)_{\Omega^0}=\sum_{v\in V}\langle f(v),g(v)\rangle_v
\qquad\text{(Eq. 12),}
\]
while its 1-form inner product is
\[
(\omega_1,\omega_2)_{\Omega^1}
=\frac12\sum_{e\in\vec E}x_e\langle\omega_1(e),\omega_2(e)\rangle_e
\qquad\text{(Eq. 13).}
\]
For the trivial rank-two connection, \(H_0=\ker d_{h_0}\) consists of constant sections. Its orthonormal basis is therefore \(u_j(v)=|V_m|^{-1/2}e_j\), not the unnormalised constant sections \(v\mapsto e_j\). In the Schur-complement expansion (Section 7, Eqs. 50--58), the first-order map on \(H_0\) has columns \(A_j/\sqrt{|V_m|}\). Hence its \(2\times2\) Gram determinant is \(|V_m|^{-2}\Gamma_m(A)\), where \(\Gamma_m(A)\) is the determinant formed from the **raw edge columns** \(A_1,A_2\) with the unit edge inner product. The nonzero-mode determinant contributes \((|V_m|T_m)^2\) by the matrix-tree theorem, so the product is
\[
\boxed{\det H_m(\theta)
=\theta^4\,T_m^2\,\Gamma_m(A)+O_m(\theta^5).}
\]
This normalization is independently calibrated on the one-flux-edge triangle: the exact cycle-space Gram gives \(\Gamma=1/144\), \(T=3\), and the direct determinant has leading coefficient \(1/16=T^2\Gamma\). The source-pinned CI script checks the calibration before the level-1--6 SU(2) Gram calculation.

### 19.2 Quaternionic scalarity of the rank-two Gram matrix

Let \(\mathcal J=i\sigma_yK\) on the fundamental spin space, where \(K\) is complex conjugation. Then \(\mathcal J^2=-I\), and for every \(A_e\in\mathfrak{su}(2)\),
\[
\mathcal J A_e\mathcal J^{-1}=A_e.
\]
Writing \(a_1,a_2\) for the two columns of the edge-valued one-form, this gives \(a_2=-\mathcal J a_1\) edgewise. The projection \(P_m\) is real and acts only on the edge coordinate, so the same relation holds for the projected columns. An antiunitary with square \(-I\) maps each vector to an orthogonal vector of equal norm. Hence the projected column Gram matrix is exactly scalar:
\[
\operatorname{Gram}_m(A)=\lambda_m(A)I_2,\qquad
\Gamma_m(A)=\lambda_m(A)^2.
\]
This proves the equality of its two eigenvalues for every level, rather than treating the observed degeneracy as a numerical pattern.

### 19.3 Refinement data for the finite-level Gram coefficients

The successful pinned CI run on 23 December 2026 gives:

| Level \(m\) | \(\log\Gamma_m^{NC}\) | \(\log\Gamma_m^{C}\) | \(\log(\Gamma_m^{NC}/\Gamma_m^{C})\) | Ratio divided by \(2|V_m|\) |
|---:|---:|---:|---:|---:|
| 1 | -2.19722457733622 | -2.77258872223978 | 0.575364144903562 | 0.0479470120752968 |
| 2 | 0.177106794682890 | -0.214840497241674 | 0.391947291924564 | 0.0130649097308188 |
| 3 | 2.38350052866009 | 2.03412591928388 | 0.349374609376209 | 0.00415922154019296 |
| 4 | 4.57822737955285 | 4.24174546663578 | 0.336481912917069 | 0.00136781265413443 |
| 5 | 6.77376199071265 | 6.44141153083484 | 0.332350459877810 | 0.000454030682893182 |
| 6 | 8.97026838090831 | 8.63926691285483 | 0.331001468053481 | 0.000151142222855471 |

For levels 1--3, the direct finite-\(\theta\) determinant ratios converge toward the cycle-space prediction as \(\theta\) is halved from \(0.02\) to \(0.005\); the worst observed absolute error is \(1.129\\times10^{-3}\) at level 1 and \(\theta=0.02\). The two Gram eigenvalues coincide exactly by the quaternionic antiunitary symmetry proved in §19.2.

The raw log-Gram ratio decreases toward approximately \(0.33\) across these six levels, while its per-spin-degree normalization decreases by approximately a factor of three per refinement. This is a finite-level numerical trend only: the data do not prove convergence of the raw sequence, identify its limiting constant, or justify exchanging the graph-level limit with the infinitesimal-angle limit.

The projection formula is computationally preferable to enumerating the subgraphs \(\underline K\): it needs only a reduced graph Laplacian solve and a \(2\times2\) Gram determinant. The new source-pinned script [check_dlsf_infinitesimal.py](check_dlsf_infinitesimal.py) evaluates this ratio through level 6 and compares it against direct finite-angle determinants at levels 1--3.

This is a fixed-graph infinitesimal theorem applied to the actual SU(2) connection. It does **not** justify exchanging the limits \(\theta\downarrow0\) and \(m\to\infty\); the refinement asymptotics of \(\Gamma_m(A^{\rm NC})/\Gamma_m(A^{\rm C})\) are precisely what the new calculation is meant to investigate.


The finite-level coefficient identity is therefore expressed in terms of the unnormalised edge-column Gram as \(T_m^2\Gamma_m(A)\). The common factor \(T_m^2\) cancels from the non-commuting/control ratio, exactly as used in the table. No vertex-count factor remains in this raw-Gram convention.


## 19.4 Green-pair reduction of the scalar Gram difference

Let \(q_{m,a}\in\mathbb R^{E_m}\), \(a=0,1,2\), be the indicator of the flux edges whose face index is congruent to \(a\pmod3\), with each edge oriented in increasing vertex-index order. These three vectors have disjoint supports. The matrix-valued infinitesimal connections are
\[
A_m^{NC}=\frac{i}{2}\left(q_{m,0}\sigma_x+q_{m,1}\sigma_y+q_{m,2}\sigma_z\right),
\qquad
A_m^C=\frac{i}{2}(q_{m,0}+q_{m,1}+q_{m,2})\sigma_z.
\]
Let \(B_m\) be the reduced incidence matrix, \(L_m=B_mB_m^{\mathsf T}\), and \(b_{m,a}=B_mq_{m,a}\). Define
\[
E_{m,ab}=b_{m,a}^{\mathsf T}L_m^{-1}b_{m,b}.
\]
Since \(P_m=I-B_m^{\mathsf T}L_m^{-1}B_m\) and the colour supports are disjoint,
\[
q_{m,a}^{\mathsf T}P_mq_{m,b}=-E_{m,ab}\quad(a\ne b).
\]
The quaternionic Gram scalar therefore satisfies
\[
\boxed{\lambda_m^{NC}-\lambda_m^C
=\frac12(E_{m,01}+E_{m,02}+E_{m,12}).}
\]

The exact Green-pair recurrences are proved for every level in [CYCLE_GREEN_PAIR_RECURSION.md](CYCLE_GREEN_PAIR_RECURSION.md), using the three-copy gluing and the unique copy-2 orientation reversal. In particular,
\[
\boxed{
E_{m,01}=-\frac1{18},\qquad
E_{m,02}=3^{m-3},\qquad
E_{m,12}=\frac19,\qquad
\lambda_m^{NC}-\lambda_m^C=\frac{2\cdot3^{m-1}+1}{36}
}
\quad(m\ge1).
\]
This is an all-level theorem for the infinitesimal finite-graph Gram coefficient, not merely a numerical fit.

The source-pinned regression script [check_cycle_green_pairings.py](check_cycle_green_pairings.py) independently checks the three colour pairings and the two local edge-transfer constants. Fraction-free Bareiss elimination gives exact rational values through level 4; a floating-point reduced-Laplacian solve extends the regression through level 6. These finite checks audit the base data and local transfer constants used by the induction; they are not the proof of the all-level statement.

