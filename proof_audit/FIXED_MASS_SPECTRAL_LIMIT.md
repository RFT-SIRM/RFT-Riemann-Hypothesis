# Fixed-mass spectral limit and heat-kernel representation

**Status:** a source-dependent mathematical corollary of the all-order recurrence in the pinned General-Field-Theory source. The weak-limit and transform arguments below are written out here. The all-order recurrence itself is not yet a Lean theorem. This note establishes no connection with the Riemann zeta function and does not close S14.

## 1. Frozen model and source boundary

Use the non-commuting SU(2) connection operator H_m(theta) and its fixed-axis commuting control H_m^c(theta) from General-Field-Theory at commit [cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/commit/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b). Their common Hilbert-space dimension is

```math
N_m=3^{m+1}+3.
```

The connection Laplacians are Hermitian and positive semidefinite. In the edge-spinor realization their quadratic form is

```math
\langle \psi,H_m\psi\rangle
=\sum_{\{a,b\}\in E_m}\|\psi_a-U_{ab}\psi_b\|^2\geq0,
```

with the same identity for the control operator. The gasket graph has maximum degree four. Since

```math
\|u-v\|^2\leq 2\|u\|^2+2\|v\|^2,
```

the quadratic form is at most
2∑<sub>v</sub> deg(v)‖ψ<sub>v</sub>‖²≤8‖ψ‖². Thus both spectra, including multiplicities, are contained in [0,8].

The source dependency details were cross-checked rather than silently conflated:

- The GFT Lake manifest at the pinned commit selects Evgeny-Theorem revision f3f0442c2070d938d72a7487260d1a50784ab687.
- The GFT documentation/numerical workflow checks out revision 7763e6101351876400d062036f69cc4bc56f0a07. The blobs for src/graph/sg_graph.py, src/operators/operators.py, and THEOREM.md are identical at these two revisions (respectively f0c19818bae4936a783edc0d01a7dd1b4745fa0f, 1375dadf9c5dc2473cd77d1ededde88888252447, and c0f4dfa1594b2094ba0eb5114219d675af7de386).
- The two Lean operator source files used in the comparison, formalization/EvgenyTheorem/Operator.lean and PointModel2.lean, have the same blobs at the Lake pin f3f0442c and the portfolio audit pin 847d87934af049717a5c7e8796087f7ef41ae3e1 (blob SHAs 0e4ce362eff81b243efc6b2cf0fb98317d010159 and 4ef219081bc9c74ab1f58cd38888e071086d3c1d).

The all-order recurrence used below is Theorem 4 in GFT's LEVEL_RECURRENCE.md. It proves, for each fixed k and angle, eventual affine level recurrence and explicitly states that the argument applies separately to Tr(H_m^k) and Tr((H_m^c)^k), not merely to their difference. GFT's Lean files formalize important locality and copy-decomposition steps, but not the full all-order stabilization proof. The exact low-order coefficients below are recorded in NORMALIZED_LIMITS.md; the latest GFT documentation/numerical audit run [50989296803](https://github.com/RFT-SIRM/General-Field-Theory/actions/runs/50989296803) completed successfully, including the exact closed-form certificate step.

## 2. Weak convergence of the empirical spectral measures

Let

```math
\nu_m=\frac1{N_m}\sum_{j=1}^{N_m}\delta_{\lambda_j(H_m)},\qquad
\nu_m^c=\frac1{N_m}\sum_{j=1}^{N_m}\delta_{\lambda_j(H_m^c)},
```

where eigenvalues are counted with multiplicity. Both are probability measures supported on [0,8].

For every fixed integer k at least zero, the moments of each sequence converge. For k=0 this is the unit-mass identity. For k at least one, apply the all-order recurrence separately to the two trace sequences. If

```math
T_{m+1,k}=3T_{m,k}+C_k
```

for all m beyond a fixed starting level m_0(k), then

```math
T_{m,k}+\frac{C_k}{2}
=3^{m-m_0(k)}
\left(T_{m_0(k),k}+\frac{C_k}{2}\right).
```

Division by N_m=3^{m+1}+3 gives a finite limit for T_{m,k}/N_m.

The space of probability measures on the compact interval [0,8] is weakly compact. Every subsequential weak limit of nu_m has the same moments, because all moments converge. Polynomials are uniformly dense in C([0,8]), so two probability measures with the same moments agree. Hence all subsequential limits coincide and the full sequence nu_m converges weakly to a probability measure nu_theta. The same argument gives nu_m^c converging weakly to nu_theta^c.

Put

```math
\eta_m=\nu_m-\nu_m^c,\qquad
\eta_\theta=\nu_\theta-\nu_\theta^c.
```

Then eta_m converges weakly to the finite signed measure eta_theta, has total mass zero, and

```math
\|\eta_m\|_{\mathrm{TV}}\leq2,\qquad
\|\eta_\theta\|_{\mathrm{TV}}\leq2.
```

For every k at least one, define

```math
I_k(\theta)=\int_0^8 x^k\,d\eta_\theta(x)
=\lim_{m\to\infty}\frac{\mathrm{Tr}(H_m^k)-\mathrm{Tr}((H_m^c)^k)}{N_m},
```

and set I_0=0.

## 3. Limiting heat-trace difference

For real t at least zero, let

```math
G_m(t)=\int e^{-tx}\,d\eta_m(x)
=\frac{\mathrm{Tr}(e^{-tH_m})-
\mathrm{Tr}(e^{-tH_m^c})}{N_m}.
```

Weak convergence gives pointwise convergence to

```math
G_\theta(t)=\int_0^8 e^{-tx}\,d\eta_\theta(x).
```

In fact this convergence is locally uniform for complex t: on every compact t-set the functions x ↦ exp(-tx) vary uniformly continuously in t, uniformly over x in [0,8], and the total variations of eta_m are bounded by two. Since eta_theta has compact support, G_theta extends to an entire function and

```math
G_\theta(t)=\sum_{k=0}^{\infty}\frac{(-t)^k}{k!}I_k(\theta).
```

The low-order identities in GFT give I_1=I_2=I_3=0, while the mass identity gives I_0=0. Therefore G_theta(t)=O(t^4) at the origin.

There are useful uniform bounds. For t at least zero, each normalized heat trace lies in [0,1], hence |G_m(t)|≤1. Also, Taylor's theorem for exp(-tx), together with the vanishing moments of orders zero through three, yields

```math
|G_m(t)|\leq
2\frac{(8t)^4}{4!}=\frac{1024}{3}t^4.
```

The same bounds pass to G_theta. Truncating after order six gives the explicit local expansion

```math
\begin{aligned}
G_\theta(t)
={}&-\frac{2}{27}s^2t^4
+\frac{(16-c)s^2}{54}t^5
+\frac{(30c-257)s^2}{405}t^6+R_6(t),\\
& s=\sin(\theta/2),\quad c=\cos(\theta/2),\\
& |R_6(t)|\leq2\frac{(8t)^7}{7!},\quad t\geq0.
\end{aligned}
```

The first nonzero coefficient is negative whenever s is nonzero. This is a local-in-t statement; it does not prove that G_theta(t) is nonpositive for every t.

## 4. Effective action for every positive mass

For mu>0 define

```math
\Gamma_m(\mu,\theta)=\log\det(H_m(\theta)+\mu I),
\qquad
\Gamma_m^c(\mu,\theta)=\log\det(H_m^c(\theta)+\mu I),
```

and

```math
F_m(\mu,\theta)=
\frac{\Gamma_m(\mu,\theta)-\Gamma_m^c(\mu,\theta)}{N_m}.
```

The spectral theorem gives

```math
F_m(\mu,\theta)=\int_0^8\log(\mu+x)\,d\eta_m(x).
```

Because eta_m has total mass zero, Frullani's identity gives

```math
F_m(\mu,\theta)=
-\int_0^\infty\frac{e^{-\mu t}}{t}G_m(t)\,dt.
```

This integral is dominated uniformly in m. Near zero, the previous t^4 estimate bounds the absolute integrand by (1024/3)t^3. For t at least one, it is bounded by exp(-mu t)/t. Dominated convergence therefore proves

```math
\boxed{
F(\mu,\theta):=\lim_{m\to\infty}F_m(\mu,\theta)
=\int_0^8\log(\mu+x)\,d\eta_\theta(x)
=-\int_0^\infty\frac{e^{-\mu t}}{t}G_\theta(t)\,dt
}
```

for every mu>0. This extends the large-mass-only series in the pinned GFT note to all strictly positive masses.

Differentiation under the integral gives the corresponding resolvent limit:

```math
\frac{\partial F}{\partial\mu}
=\int_0^\infty e^{-\mu t}G_\theta(t)\,dt
=\int_0^8\frac{d\eta_\theta(x)}{\mu+x}
```

and hence

```math
\lim_{m\to\infty}\frac{
\mathrm{Tr}(H_m+\mu I)^{-1}
-\mathrm{Tr}(H_m^c+\mu I)^{-1}}{N_m}
=\frac{\partial F}{\partial\mu}.
```

## 5. A convergent centered-moment expansion with an explicit remainder

Define the centered moments

```math
J_j(\theta)=\int_0^8(x-4)^j\,d\eta_\theta(x)
=\sum_{k=0}^{j}\binom{j}{k}(-4)^{j-k}I_k(\theta).
```

Since |x-4|≤4 on [0,8], one has |J_j|≤2·4^j. Set q=4/(mu+4), which is strictly smaller than one for every mu>0. Expanding the logarithm uniformly on the support gives

```math
F(\mu,\theta)=
\sum_{j=1}^{\infty}
\frac{(-1)^{j+1}J_j(\theta)}{j(\mu+4)^j}
```

with the rigorous truncation estimate, for every integer L at least zero,

```math
\left|F-
\sum_{j=1}^{L}\frac{(-1)^{j+1}J_j}{j(\mu+4)^j}\right|
\leq
\frac{2q^{L+1}}{(L+1)(1-q)}.
```

The first centered moments are

```math
J_1=J_2=J_3=0,\qquad
J_4=-\frac{16}{9}s^2,\qquad
J_5=\frac{20}{9}cs^2,\qquad
J_6=-\frac{272}{9}s^2.
```

Consequently,

```math
F(\mu,\theta)=
\frac{4s^2}{9(\mu+4)^4}
+\frac{4cs^2}{9(\mu+4)^5}
+\frac{136s^2}{27(\mu+4)^6}
+R_6(\mu,\theta),
```

where

```math
|R_6(\mu,\theta)|\leq
\frac{2q^7}{7(1-q)}.
```

At theta=pi/2 the first three terms are

```math
\frac{2}{9(\mu+4)^4}
+\frac{\sqrt2}{9(\mu+4)^5}
+\frac{68}{27(\mu+4)^6}.
```

This expansion converges for every positive mass, but the stated remainder bound degenerates as mu decreases to zero. The heat-kernel formula is the appropriate representation for studying that limit.

## 6. Shifted spectral zeta transform and the RH boundary

For fixed mu>0 define

```math
Z_\theta(z;\mu)=
\int_0^8(\mu+x)^{-z}\,d\eta_\theta(x).
```

Because mu+x stays in the compact positive interval [mu,mu+8], this is an entire function of z, and

```math
F(\mu,\theta)=-\frac{\partial}{\partial z}Z_\theta(0;\mu).
```

Thus the fixed-positive-mass limit does not itself produce the meromorphic Riemann zeta function or its pole. Section 7 proves a uniform local-face spectral gap for every fixed angle outside 4πℤ; at angles in 2πℤ the two operator families coincide exactly. Consequently the μ↓0 limit of their normalized log-determinant difference exists for every angle. The unshifted limiting spectral-zeta difference is entire, so the current bounded, unscaled operator family does not directly reproduce the pole of ζ(s).

Known spectral-zeta formulae for the standard Sierpiński gasket do not supply the missing arithmetic bridge. Teplyaev's formula uses dynamical zeta functions associated with R(z)=z(5-4z); the Riemann zeta function appears separately in the interval-Laplacian case: https://arxiv.org/abs/math/0505546. Magnetic spectral-decimation results for U(1) connections likewise do not automatically apply to the non-commuting SU(2) connection used here; one example is https://arxiv.org/abs/1909.05662.

**Conclusion:** weak convergence, the all-positive-mass heat/log-determinant representation, and the μ↓0 extension are established at written-proof level from the pinned GFT recurrence and the local-face gap. The full all-order recurrence is not yet Lean-checked. The unshifted spectral-zeta difference is entire for this operator family. Any rescaled/renormalized spectral limit and every theorem-level map to Li, Weil, Nyman–Beurling, Robin, Lagarias, or a prime-counting criterion remain open. S14 remains open; no RFT-SIRM result about RH is claimed.


## 7. Uniform spectral gap from the elementary-face decomposition

This section closes the fixed-angle small-mass question for the unscaled operator pair.

### 7.1 The elementary faces partition the graph edges

At level m the pinned graph has

```math
|E_m|=3^{m+1},\qquad |F_m|=3^m.
```

Every graph edge belongs to at least one elementary face: this is the inductive edge/face construction proved in [General-Field-Theory LOW_ORDER_DEFECTS.md](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/LOW_ORDER_DEFECTS.md), §5, Step 2. Each face has exactly three edge incidences, so the total number of face-edge incidences is

```math
3|F_m|=3^{m+1}=|E_m|.
```

Since every edge occurs at least once and the total incidence count equals the number of edges, every edge occurs in exactly one elementary face. Thus the elementary faces partition E_m. Every vertex belongs to at least one face, since the base-level vertices do and every higher level is built as the union of three images of the previous vertex and face sets.

The pinned operator assigns exactly one flux matrix to the first edge of each face; the other two edge matrices are the identity. The assigned matrix is

```math
U_a(\theta)=\cos(\theta/2)I
-i\sin(\theta/2)\sigma_a,
\qquad a\in\{x,y,z\}.
```

This phase convention is checked independently in both the Python source and the Lean definition of su2Rotation. The commuting control uses a=z on every face; the non-commuting model uses the cyclic axes x,y,z. The lower bound below depends only on the eigenvalues of U_a, not on a.

### 7.2 Exact spectrum of one decorated triangle

For spinors ψₐ,ψ<sub>b</sub>,ψ<sub>c</sub>∈ℂ², the contribution of one face to the quadratic form is

```math
E_T(\psi)=
\|\psi_a-U\psi_b\|^2
+\|\psi_b-\psi_c\|^2
+\|\psi_c-\psi_a\|^2.
```

A constant unitary change of spin basis diagonalizes U, because U is normal. Its two eigenvalues are e<sup>iφ</sup> and e<sup>−iφ</sup>, where φ=θ/2. The 6-by-6 local face matrix therefore splits into two scalar 3-by-3 Hermitian matrices, one for z=e<sup>iφ</sup> and one for z<sup>−1</sup>:

```math
L_z=
\begin{pmatrix}
2&-z&-1\\
-z^{-1}&2&-1\\
-1&-1&2
\end{pmatrix}.
```

Its characteristic polynomial is

```math
\det(\lambda I-L_z)
=\lambda^3-6\lambda^2+9\lambda+z+z^{-1}-2
=\lambda^3-6\lambda^2+9\lambda+2\cos\phi-2.
```

Putting λ=2−2cosα gives the identity

```math
\lambda^3-6\lambda^2+9\lambda+2\cos\phi-2
=2(\cos\phi-\cos 3\alpha).
```

Hence its three eigenvalues are exactly

```math
\lambda_k(\phi)=
2-2\cos\left(\frac{\phi+2\pi k}{3}\right),
\qquad k=0,1,2.
```

The inverse-phase channel has the same spectrum. Let

```math
\delta(\theta)=\arccos(\cos(\theta/2))\in[0,\pi].
```

Among the three cube-root phases, the one closest to zero modulo 2π has absolute value δ(θ)/3. Therefore the smallest eigenvalue of the full local 6-by-6 face matrix is

```math
\boxed{
\lambda_{\mathrm{face}}(\theta)
=2-2\cos\left(\frac{\delta(\theta)}{3}\right).
}
```

It is strictly positive exactly when θ∉4πℤ. It is independent of which Pauli axis labels the face flux. As checks, the exact formula gives approximately 0.0135956795851 at θ=0.7, 0.0681483474219 at θ=π/2, 0.2679491924311 at θ=π, and 1 at θ=2π. Direct diagonalization of the 6-by-6 local matrix for all three Pauli axes agrees with these values.

### 7.3 The level-independent global gap

Because the elementary faces partition the graph edges, the global quadratic form is exactly the sum of their local contributions:

```math
\langle\psi,H_m(\theta)\psi\rangle
=\sum_{T\in F_m}E_T(\psi|_T).
```

The same decomposition holds for the commuting control. Applying the local bound to every face gives

```math
\begin{aligned}
\langle\psi,H_m(\theta)\psi\rangle
&\geq \lambda_{\mathrm{face}}(\theta)
\sum_{T\in F_m}\sum_{v\in T}\|\psi_v\|^2\\
&\geq \lambda_{\mathrm{face}}(\theta)\|\psi\|^2,
\end{aligned}
```

because every vertex belongs to at least one face. Thus, for every m≥1 and every θ outside 4πℤ,

```math
\boxed{
H_m(\theta)\geq\lambda_{\mathrm{face}}(\theta)I,
\qquad
H_m^c(\theta)\geq\lambda_{\mathrm{face}}(\theta)I.
}
```

The lower bound is independent of refinement level. It also applies to the weak-limit measures ν_θ and ν_θ^c, so both are supported on [λ_face(θ),8].

At θ in 2πℤ, every face rotation is either +I or −I, independently of the Pauli axis. Therefore the non-commuting operator and its commuting control are exactly equal at those angles, and η_m=η_θ=0. This handles the exceptional angles θ∈4πℤ, where the local gap vanishes, as well as odd multiples of 2π, where the gap is positive but the defect is still identically zero.

### 7.4 The massless limit and the unshifted spectral-zeta transform

For θ outside 4πℤ, the uniform gap gives

```math
|G_m(t)|\leq 2e^{-\lambda_{\mathrm{face}}(\theta)t},
\qquad
|G_\theta(t)|\leq 2e^{-\lambda_{\mathrm{face}}(\theta)t}.
```

Together with the already proved O(t⁴) bound at t=0, this makes G<sub>θ</sub>(t)/t integrable on (0,∞). Dominated convergence in μ therefore yields

```math
\boxed{
F(0,\theta):=\lim_{\mu\downarrow0}F(\mu,\theta)
=\int_{\lambda_{\mathrm{face}}(\theta)}^8
\log x\,d\eta_\theta(x)
=-\int_0^\infty G_\theta(t)\,\frac{dt}{t}.
}
```

For θ∈2πℤ the same limit is zero because F(μ,θ)=0 for every μ>0. Thus the normalized log-determinant difference has a finite massless limit for every real θ. For θ outside 4πℤ the individual limiting log-determinants are also finite; at θ∈4πℤ the two determinants may separately have zero modes, but their μ-regularized difference is identically zero.

For θ outside 4πℤ the unshifted limiting spectral-zeta difference

```math
Z_\theta(z)=\int x^{-z}\,d\eta_\theta(x)
```

is entire in z, since its measure is supported in the compact interval [λ_face(θ),8]. For θ∈2πℤ it is identically zero. Consequently this particular unscaled limiting spectral-zeta difference has no Riemann-zeta-type pole. This rules out a direct identification of this transform with ζ(s), but does not rule out a different rescaled operator, renormalization, or an independent arithmetic bridge.



## 8. Scaling audit: the continuum operator is a different limit

### 8.1 The standard Sierpiński-gasket scale

For the standard resistance-form Laplacian on the Sierpiński gasket, the positive graph Laplacian is rescaled by

```math
\mathcal L_m=\frac32\,5^m H_m
```

(up to boundary and measure conventions). The factor 5 is the spectral-decimation scale; the factor 3/2 is the common normalization associated with the natural self-similar probability measure. This convention is recorded in [Phi-Genesis, spectral-limit.md](https://github.com/RFT-SIRM/Phi-Genesis/blob/917d29113462a162c7db4d243580bbecee68a589/docs/spectral-limit.md) and in the standard analysis of the gasket Laplacian; see Strichartz–Teplyaev, [arXiv:1011.1049](https://arxiv.org/abs/1011.1049).

For a fixed angle θ outside 4πℤ, Section 7 therefore gives

```math
\lambda_{\min}(\mathcal L_m(\theta))
\geq\frac32\,5^m\lambda_{\mathrm{face}}(\theta)
\longrightarrow+\infty.
```

Thus the fixed-angle family used in the moment calculation is not a finite continuum magnetic Laplacian under the standard Sierpiński scaling. Its microscopic face holonomy stays nontrivial as the face size shrinks, and the local lower bound forces the rescaled bottom of the spectrum to escape to infinity.

### 8.2 How fast would the face holonomy have to shrink?

Let θ depend on the refinement level and set

```math
\varepsilon_m=d_{4\pi\mathbb Z}(\theta_m)=\min_{k\in\mathbb Z}|\theta_m-4\pi k|\in[0,2\pi].
```

Then the exact local gap is

```math
\lambda_{\mathrm{face}}(\theta_m)
=2-2\cos(\varepsilon_m/6)
=\frac{\varepsilon_m^2}{36}
-\frac{\varepsilon_m^4}{15552}
+O(\varepsilon_m^6).
```

Consequently,

```math
\frac32\,5^m\lambda_{\mathrm{face}}(\theta_m)
=\frac{5^m\varepsilon_m^2}{24}
\left(1+O(\varepsilon_m^2)\right).
```

For a finite continuum bottom to be possible, it is therefore necessary that

```math
\varepsilon_m=O(5^{-m/2}).
```

This is only a necessary condition from the local lower bound; it is not a construction of a limiting connection or a proof of convergence of the full operators.

Three candidate scalings illustrate the distinction. For θ₀=π/2, the table records the rescaled **local lower bound** (3/2)5<sup>m</sup>λ<sub>face</sub>(θₘ), not a computed global eigenvalue:

| Level m | Fixed θ₀ | θ₀·4⁻ᵐ | θ₀·3⁻ᵐ | θ₀·5⁻ᵐᐟ² |
|---:|---:|---:|---:|---:|
| 1 | 0.511112606 | 0.032116151 | 0.057079528 | 0.102690993 |
| 2 | 2.555563029 | 0.010039657 | 0.031728744 | 0.102784893 |
| 4 | 63.889075708 | 0.000980457 | 0.009793504 | 0.102807440 |
| 8 | 39930.672317 | 0.000009350 | 0.000932928 | 0.102808378 |
| 10 | 998266.807937 | 0.000000914 | 0.000287940 | 0.102808380 |

The fixed-angle lower bound diverges. If the face angle is assumed proportional to Euclidean face area, θ_m=θ₀4⁻ᵐ, this lower bound tends to zero at rate (5/16)^m. If it is proportional to the natural self-similar cell mass, θ_m=θ₀3⁻ᵐ, it tends to zero at rate (5/9)^m. Those two decaying lower bounds do not prove that the actual spectral gap closes. The scale θ_m=θ₀5⁻ᵐᐟ² keeps the local lower bound finite and gives the limit θ₀²/24; no geometric or gauge-theoretic derivation of that scaling is present in the pinned sources.

The source does not define a connection 1-form, a curvature measure on the resistance space, or a rule relating face holonomy to face level. Therefore choosing among 4⁻ᵐ, 3⁻ᵐ, 5⁻ᵐᐟ², or another law would currently be an additional model assumption, not a consequence of the existing construction.

### 8.3 Scalar rescaling does not change the normalized determinant defect

For any common scalar c_m>0 and any level where the massless determinants are defined,

```math
\frac{
\log\det(c_mH_m)-\log\det(c_mH_m^c)
}{N_m}
=
\frac{
\log\det H_m-\log\det H_m^c
}{N_m},
```

because both matrices have the same dimension. Thus the standard factor (3/2)5^m does not change the massless normalized log-determinant difference. At positive mass the same cancellation holds when the mass is scaled together with the operator; holding μ fixed instead changes the regularization and must be treated as a different limit.

For the normalized unshifted spectral-zeta difference at fixed nontrivial θ, define

```math
Z_m(s)=\frac1{N_m}
\left(\mathrm{Tr}H_m^{-s}
-\mathrm{Tr}(H_m^c)^{-s}\right).
```

With c_m=(3/2)5^m, the scaled transform is exactly c_m^{-s}Z_m(s). The uniform gap makes Z_m(s) uniformly bounded on compact s-sets, so c_m^{-s}Z_m(s) tends locally uniformly to zero in Re(s)>0. Multiplying back by c_m^s simply recovers the entire unscaled limit from Section 7. This normalized empirical transform is not the unnormalized spectral zeta of the continuum Laplacian; constructing the latter requires spectral decimation or another analysis of the unnormalized eigenvalue sequence and multiplicities.

### 8.4 The classical gasket zeta is not the Riemann zeta

The distinction is explicit in Teplyaev's spectral-zeta formula. For the standard Sierpiński-gasket Laplacian, the polynomial in the dynamical zeta factors is

```math
R_{SG}(z)=z(5-4z),
```

and the spectral zeta is a product of the corresponding polynomial zeta functions and geometric factors. In the same paper, the Riemann zeta function is represented using a different polynomial,

```math
R_I(z)=2z(2-z),
```

arising from the Laplacian on an interval, not the Sierpiński gasket. See Teplyaev, [Spectral zeta functions of fractals and the complex dynamics of polynomials](https://arxiv.org/abs/math/0505546), especially Theorem 3 and the Sierpiński-gasket formula (1.7). The article also lists the gasket's complex spectral dimensions in terms of log 5 and log 9, not the nontrivial zero set of ζ(s).

This literature does not prove that no other operator on a gasket can encode arithmetic. It does show that the standard SG spectral-decimation formula is not itself the missing RH bridge. For the present SU(2) family, the fixed-angle version has already been excluded as a direct route by the local gap, and a level-dependent continuum connection remains undefined.

**Scaling verdict:** do not proceed by simply multiplying the current fixed-angle matrices by 5^m and calling the result a continuum operator. First define a gauge field/holonomy scaling compatible with the gasket resistance form; then establish convergence and only afterwards compute its spectral zeta. S14 remains open.
