# Fixed-mass spectral limit and heat-kernel representation

**Status:** a source-dependent mathematical corollary of the all-order recurrence in the pinned General-Field-Theory source. The weak-limit and transform arguments below are written out here. The all-order recurrence itself is not yet a Lean theorem. This note establishes no connection with the Riemann zeta function and does not close S14.

## 1. Frozen model and source boundary

Use the non-commuting SU(2) connection operator H_m(theta) and its fixed-axis commuting control H_m^c(theta) from General-Field-Theory at commit [cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/commit/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b). Their common Hilbert-space dimension is

$$
N_m=3^{m+1}+3.
$$

The connection Laplacians are Hermitian and positive semidefinite. In the edge-spinor realization their quadratic form is

$$
\langle \psi,H_m\psi\rangle
=\sum_{\{a,b\}\in E_m}\|\psi_a-U_{ab}\psi_b\|^2\geq0,
$$

with the same identity for the control operator. The gasket graph has maximum degree four. Since

$$
\|u-v\|^2\leq 2\|u\|^2+2\|v\|^2,
$$

the quadratic form is at most
\(2\sum_v \deg(v)\|\psi_v\|^2\leq8\|\psi\|^2\). Thus both spectra, including multiplicities, are contained in [0,8].

The source dependency details were cross-checked rather than silently conflated:

- The GFT Lake manifest at the pinned commit selects Evgeny-Theorem revision f3f0442c2070d938d72a7487260d1a50784ab687.
- The GFT documentation/numerical workflow checks out revision 7763e6101351876400d062036f69cc4bc56f0a07. The blobs for src/graph/sg_graph.py, src/operators/operators.py, and THEOREM.md are identical at these two revisions (respectively f0c19818bae4936a783edc0d01a7dd1b4745fa0f, 1375dadf9c5dc2473cd77d1ededde88888252447, and c0f4dfa1594b2094ba0eb5114219d675af7de386).
- The two Lean operator source files used in the comparison, formalization/EvgenyTheorem/Operator.lean and PointModel2.lean, have the same blobs at the Lake pin f3f0442c and the portfolio audit pin 847d87934af049717a5c7e8796087f7ef41ae3e1 (blob SHAs 0e4ce362eff81b243efc6b2cf0fb98317d010159 and 4ef219081bc9c74ab1f58cd38888e071086d3c1d).

The all-order recurrence used below is Theorem 4 in GFT's LEVEL_RECURRENCE.md. It proves, for each fixed k and angle, eventual affine level recurrence and explicitly states that the argument applies separately to Tr(H_m^k) and Tr((H_m^c)^k), not merely to their difference. GFT's Lean files formalize important locality and copy-decomposition steps, but not the full all-order stabilization proof. The exact low-order coefficients below are recorded in NORMALIZED_LIMITS.md; the latest GFT documentation/numerical audit run [50989296803](https://github.com/RFT-SIRM/General-Field-Theory/actions/runs/50989296803) completed successfully, including the exact closed-form certificate step.

## 2. Weak convergence of the empirical spectral measures

Let

$$
\nu_m=\frac1{N_m}\sum_{j=1}^{N_m}\delta_{\lambda_j(H_m)},\qquad
\nu_m^c=\frac1{N_m}\sum_{j=1}^{N_m}\delta_{\lambda_j(H_m^c)},
$$

where eigenvalues are counted with multiplicity. Both are probability measures supported on [0,8].

For every fixed integer k at least zero, the moments of each sequence converge. For k=0 this is the unit-mass identity. For k at least one, apply the all-order recurrence separately to the two trace sequences. If

$$
T_{m+1,k}=3T_{m,k}+C_k
$$

for all m beyond a fixed starting level m_0(k), then

$$
T_{m,k}+\frac{C_k}{2}
=3^{m-m_0(k)}
\left(T_{m_0(k),k}+\frac{C_k}{2}\right).
$$

Division by N_m=3^{m+1}+3 gives a finite limit for T_{m,k}/N_m.

The space of probability measures on the compact interval [0,8] is weakly compact. Every subsequential weak limit of nu_m has the same moments, because all moments converge. Polynomials are uniformly dense in C([0,8]), so two probability measures with the same moments agree. Hence all subsequential limits coincide and the full sequence nu_m converges weakly to a probability measure nu_theta. The same argument gives nu_m^c converging weakly to nu_theta^c.

Put

$$
\eta_m=\nu_m-\nu_m^c,\qquad
\eta_\theta=\nu_\theta-\nu_\theta^c.
$$

Then eta_m converges weakly to the finite signed measure eta_theta, has total mass zero, and

$$
\|\eta_m\|_{\mathrm{TV}}\leq2,\qquad
\|\eta_\theta\|_{\mathrm{TV}}\leq2.
$$

For every k at least one, define

$$
I_k(\theta)=\int_0^8 x^k\,d\eta_\theta(x)
=\lim_{m\to\infty}\frac{\operatorname{Tr}(H_m^k)-\operatorname{Tr}((H_m^c)^k)}{N_m},
$$

and set I_0=0.

## 3. Limiting heat-trace difference

For real t at least zero, let

$$
G_m(t)=\int e^{-tx}\,d\eta_m(x)
=\frac{\operatorname{Tr}(e^{-tH_m})-
\operatorname{Tr}(e^{-tH_m^c})}{N_m}.
$$

Weak convergence gives pointwise convergence to

$$
G_\theta(t)=\int_0^8 e^{-tx}\,d\eta_\theta(x).
$$

In fact this convergence is locally uniform for complex t: on every compact t-set the functions x ↦ exp(-tx) vary uniformly continuously in t, uniformly over x in [0,8], and the total variations of eta_m are bounded by two. Since eta_theta has compact support, G_theta extends to an entire function and

$$
G_\theta(t)=\sum_{k=0}^{\infty}\frac{(-t)^k}{k!}I_k(\theta).
$$

The low-order identities in GFT give I_1=I_2=I_3=0, while the mass identity gives I_0=0. Therefore G_theta(t)=O(t^4) at the origin.

There are useful uniform bounds. For t at least zero, each normalized heat trace lies in [0,1], hence |G_m(t)|≤1. Also, Taylor's theorem for exp(-tx), together with the vanishing moments of orders zero through three, yields

$$
|G_m(t)|\leq
2\frac{(8t)^4}{4!}=\frac{1024}{3}t^4.
$$

The same bounds pass to G_theta. Truncating after order six gives the explicit local expansion

$$
\begin{aligned}
G_\theta(t)
={}&-\frac{2}{27}s^2t^4
+\frac{(16-c)s^2}{54}t^5
+\frac{(30c-257)s^2}{405}t^6+R_6(t),\\
& s=\sin(\theta/2),\quad c=\cos(\theta/2),\\
& |R_6(t)|\leq2\frac{(8t)^7}{7!},\quad t\geq0.
\end{aligned}
$$

The first nonzero coefficient is negative whenever s is nonzero. This is a local-in-t statement; it does not prove that G_theta(t) is nonpositive for every t.

## 4. Effective action for every positive mass

For mu>0 define

$$
\Gamma_m(\mu,\theta)=\log\det(H_m(\theta)+\mu I),
\qquad
\Gamma_m^c(\mu,\theta)=\log\det(H_m^c(\theta)+\mu I),
$$

and

$$
F_m(\mu,\theta)=
\frac{\Gamma_m(\mu,\theta)-\Gamma_m^c(\mu,\theta)}{N_m}.
$$

The spectral theorem gives

$$
F_m(\mu,\theta)=\int_0^8\log(\mu+x)\,d\eta_m(x).
$$

Because eta_m has total mass zero, Frullani's identity gives

$$
F_m(\mu,\theta)=
-\int_0^\infty\frac{e^{-\mu t}}{t}G_m(t)\,dt.
$$

This integral is dominated uniformly in m. Near zero, the previous t^4 estimate bounds the absolute integrand by (1024/3)t^3. For t at least one, it is bounded by exp(-mu t)/t. Dominated convergence therefore proves

$$
\boxed{
F(\mu,\theta):=\lim_{m\to\infty}F_m(\mu,\theta)
=\int_0^8\log(\mu+x)\,d\eta_\theta(x)
=-\int_0^\infty\frac{e^{-\mu t}}{t}G_\theta(t)\,dt
}
$$

for every mu>0. This extends the large-mass-only series in the pinned GFT note to all strictly positive masses.

Differentiation under the integral gives the corresponding resolvent limit:

$$
\frac{\partial F}{\partial\mu}
=\int_0^\infty e^{-\mu t}G_\theta(t)\,dt
=\int_0^8\frac{d\eta_\theta(x)}{\mu+x}
$$

and hence

$$
\lim_{m\to\infty}\frac{
\operatorname{Tr}(H_m+\mu I)^{-1}
-\operatorname{Tr}(H_m^c+\mu I)^{-1}}{N_m}
=\frac{\partial F}{\partial\mu}.
$$

## 5. A convergent centered-moment expansion with an explicit remainder

Define the centered moments

$$
J_j(\theta)=\int_0^8(x-4)^j\,d\eta_\theta(x)
=\sum_{k=0}^{j}\binom{j}{k}(-4)^{j-k}I_k(\theta).
$$

Since |x-4|≤4 on [0,8], one has |J_j|≤2·4^j. Set q=4/(mu+4), which is strictly smaller than one for every mu>0. Expanding the logarithm uniformly on the support gives

$$
F(\mu,\theta)=
\sum_{j=1}^{\infty}
\frac{(-1)^{j+1}J_j(\theta)}{j(\mu+4)^j}
$$

with the rigorous truncation estimate, for every integer L at least zero,

$$
\left|F-
\sum_{j=1}^{L}\frac{(-1)^{j+1}J_j}{j(\mu+4)^j}\right|
\leq
\frac{2q^{L+1}}{(L+1)(1-q)}.
$$

The first centered moments are

$$
J_1=J_2=J_3=0,\qquad
J_4=-\frac{16}{9}s^2,\qquad
J_5=\frac{20}{9}cs^2,\qquad
J_6=-\frac{272}{9}s^2.
$$

Consequently,

$$
F(\mu,\theta)=
\frac{4s^2}{9(\mu+4)^4}
+\frac{4cs^2}{9(\mu+4)^5}
+\frac{136s^2}{27(\mu+4)^6}
+R_6(\mu,\theta),
$$

where

$$
|R_6(\mu,\theta)|\leq
\frac{2q^7}{7(1-q)}.
$$

At theta=pi/2 the first three terms are

$$
\frac{2}{9(\mu+4)^4}
+\frac{\sqrt2}{9(\mu+4)^5}
+\frac{68}{27(\mu+4)^6}.
$$

This expansion converges for every positive mass, but the stated remainder bound degenerates as mu decreases to zero. The heat-kernel formula is the appropriate representation for studying that limit.

## 6. Shifted spectral zeta transform and the RH boundary

For fixed mu>0 define

$$
Z_\theta(z;\mu)=
\int_0^8(\mu+x)^{-z}\,d\eta_\theta(x).
$$

Because mu+x stays in the compact positive interval [mu,mu+8], this is an entire function of z, and

$$
F(\mu,\theta)=-\frac{\partial}{\partial z}Z_\theta(0;\mu).
$$

Thus the fixed-positive-mass limit does not itself produce the meromorphic Riemann zeta function or its pole. Section 7 proves a uniform local-face spectral gap for every fixed angle outside 4πℤ; at angles in 2πℤ the two operator families coincide exactly. Consequently the μ↓0 limit of their normalized log-determinant difference exists for every angle. The unshifted limiting spectral-zeta difference is entire, so the current bounded, unscaled operator family does not directly reproduce the pole of ζ(s).

Known spectral-zeta formulae for the standard Sierpiński gasket do not supply the missing arithmetic bridge. Teplyaev's formula uses dynamical zeta functions associated with R(z)=z(5-4z); the Riemann zeta function appears separately in the interval-Laplacian case: https://arxiv.org/abs/math/0505546. Magnetic spectral-decimation results for U(1) connections likewise do not automatically apply to the non-commuting SU(2) connection used here; one example is https://arxiv.org/abs/1909.05662.

**Conclusion:** weak convergence, the all-positive-mass heat/log-determinant representation, and the μ↓0 extension are established at written-proof level from the pinned GFT recurrence and the local-face gap. The full all-order recurrence is not yet Lean-checked. The unshifted spectral-zeta difference is entire for this operator family. Any rescaled/renormalized spectral limit and every theorem-level map to Li, Weil, Nyman–Beurling, Robin, Lagarias, or a prime-counting criterion remain open. S14 remains open; no RFT-SIRM result about RH is claimed.


## 7. Uniform spectral gap from the elementary-face decomposition

This section closes the fixed-angle small-mass question for the unscaled operator pair.

### 7.1 The elementary faces partition the graph edges

At level m the pinned graph has

$$
|E_m|=3^{m+1},\qquad |F_m|=3^m.
$$

Every graph edge belongs to at least one elementary face: this is the inductive edge/face construction proved in [General-Field-Theory LOW_ORDER_DEFECTS.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/LOW_ORDER_DEFECTS.md), §5, Step 2. Each face has exactly three edge incidences, so the total number of face-edge incidences is

$$
3|F_m|=3^{m+1}=|E_m|.
$$

Since every edge occurs at least once and the total incidence count equals the number of edges, every edge occurs in exactly one elementary face. Thus the elementary faces partition E_m. Every vertex belongs to at least one face, since the base-level vertices do and every higher level is built as the union of three images of the previous vertex and face sets.

The pinned operator assigns exactly one flux matrix to the first edge of each face; the other two edge matrices are the identity. The assigned matrix is

$$
U_a(\theta)=\cos(\theta/2)I
-i\sin(\theta/2)\sigma_a,
\qquad a\in\{x,y,z\}.
$$

This phase convention is checked independently in both the Python source and the Lean definition of su2Rotation. The commuting control uses a=z on every face; the non-commuting model uses the cyclic axes x,y,z. The lower bound below depends only on the eigenvalues of U_a, not on a.

### 7.2 Exact spectrum of one decorated triangle

For spinors \(\psi_a,\psi_b,\psi_c\in\mathbb C^2\), the contribution of one face to the quadratic form is

$$
E_T(\psi)=
\|\psi_a-U\psi_b\|^2
+\|\psi_b-\psi_c\|^2
+\|\psi_c-\psi_a\|^2.
$$

A constant unitary change of spin basis diagonalizes U, because U is normal. Its two eigenvalues are \(e^{i\phi}\) and \(e^{-i\phi}\), where \(\phi=\theta/2\). The 6-by-6 local face matrix therefore splits into two scalar 3-by-3 Hermitian matrices, one for z=e^{i\phi} and one for z^{-1}:

$$
L_z=
\begin{pmatrix}
2&-z&-1\\
-z^{-1}&2&-1\\
-1&-1&2
\end{pmatrix}.
$$

Its characteristic polynomial is

$$
\det(\lambda I-L_z)
=\lambda^3-6\lambda^2+9\lambda+z+z^{-1}-2
=\lambda^3-6\lambda^2+9\lambda+2\cos\phi-2.
$$

Putting \(\lambda=2-2\cos\alpha\) gives the identity

$$
\lambda^3-6\lambda^2+9\lambda+2\cos\phi-2
=2(\cos\phi-\cos 3\alpha).
$$

Hence its three eigenvalues are exactly

$$
\lambda_k(\phi)=
2-2\cos\left(\frac{\phi+2\pi k}{3}\right),
\qquad k=0,1,2.
$$

The inverse-phase channel has the same spectrum. Let

$$
\delta(\theta)=\arccos(\cos(\theta/2))\in[0,\pi].
$$

Among the three cube-root phases, the one closest to zero modulo 2π has absolute value δ(θ)/3. Therefore the smallest eigenvalue of the full local 6-by-6 face matrix is

$$
\boxed{
\lambda_{\mathrm{face}}(\theta)
=2-2\cos\left(\frac{\delta(\theta)}{3}\right).
}
$$

It is strictly positive exactly when \(\theta\notin4\pi\mathbb Z\). It is independent of which Pauli axis labels the face flux. As checks, the exact formula gives approximately 0.0135956795851 at θ=0.7, 0.0681483474219 at θ=π/2, 0.2679491924311 at θ=π, and 1 at θ=2π. Direct diagonalization of the 6-by-6 local matrix for all three Pauli axes agrees with these values.

### 7.3 The level-independent global gap

Because the elementary faces partition the graph edges, the global quadratic form is exactly the sum of their local contributions:

$$
\langle\psi,H_m(\theta)\psi\rangle
=\sum_{T\in F_m}E_T(\psi|_T).
$$

The same decomposition holds for the commuting control. Applying the local bound to every face gives

$$
\begin{aligned}
\langle\psi,H_m(\theta)\psi\rangle
&\geq \lambda_{\mathrm{face}}(\theta)
\sum_{T\in F_m}\sum_{v\in T}\|\psi_v\|^2\\
&\geq \lambda_{\mathrm{face}}(\theta)\|\psi\|^2,
\end{aligned}
$$

because every vertex belongs to at least one face. Thus, for every m≥1 and every θ outside 4πℤ,

$$
\boxed{
H_m(\theta)\geq\lambda_{\mathrm{face}}(\theta)I,
\qquad
H_m^c(\theta)\geq\lambda_{\mathrm{face}}(\theta)I.
}
$$

The lower bound is independent of refinement level. It also applies to the weak-limit measures ν_θ and ν_θ^c, so both are supported on [λ_face(θ),8].

At θ in 2πℤ, every face rotation is either +I or −I, independently of the Pauli axis. Therefore the non-commuting operator and its commuting control are exactly equal at those angles, and η_m=η_θ=0. This handles the exceptional angles θ∈4πℤ, where the local gap vanishes, as well as odd multiples of 2π, where the gap is positive but the defect is still identically zero.

### 7.4 The massless limit and the unshifted spectral-zeta transform

For θ outside 4πℤ, the uniform gap gives

$$
|G_m(t)|\leq 2e^{-\lambda_{\mathrm{face}}(\theta)t},
\qquad
|G_\theta(t)|\leq 2e^{-\lambda_{\mathrm{face}}(\theta)t}.
$$

Together with the already proved \(O(t^4)\) bound at t=0, this makes \(G_\theta(t)/t\) integrable on (0,∞). Dominated convergence in μ therefore yields

$$
\boxed{
F(0,\theta):=\lim_{\mu\downarrow0}F(\mu,\theta)
=\int_{\lambda_{\mathrm{face}}(\theta)}^8
\log x\,d\eta_\theta(x)
=-\int_0^\infty G_\theta(t)\,\frac{dt}{t}.
}
$$

For θ∈2πℤ the same limit is zero because F(μ,θ)=0 for every μ>0. Thus the normalized log-determinant difference has a finite massless limit for every real θ. For θ outside 4πℤ the individual limiting log-determinants are also finite; at θ∈4πℤ the two determinants may separately have zero modes, but their μ-regularized difference is identically zero.

For θ outside 4πℤ the unshifted limiting spectral-zeta difference

$$
Z_\theta(z)=\int x^{-z}\,d\eta_\theta(x)
$$

is entire in z, since its measure is supported in the compact interval [λ_face(θ),8]. For θ∈2πℤ it is identically zero. Consequently this particular unscaled limiting spectral-zeta difference has no Riemann-zeta-type pole. This rules out a direct identification of this transform with ζ(s), but does not rule out a different rescaled operator, renormalization, or an independent arithmetic bridge.

