# Stieltjes transforms from the finite-dimensional Schur recursion

**Status: WRITTEN PROOF for the pinned Q8 and C4 graph-Artin representations.** This note derives the Stieltjes transform of the limiting twisted-adjacency spectral measures from the existing Dirichlet determinant recursion. It also gives an explicit transform formula for the limiting non-universal pole measure. The result does not give a closed-form density or establish a classical zeta/RH identity.

## 1. Normalization and the finite-rank boundary identity

Let $v_m=|V_m|=(3^{m+1}+3)/2$ and $N_m=2v_m=3^{m+1}+3$. Work at $\theta=\pi$. For the Q8 representation and for the two-dimensional commuting control, let $M_m$ be the corresponding $2v_m\times2v_m$ twisted adjacency matrix and $H_m$ its connection Laplacian.

The three outer corners have degree two and every other vertex has degree four. If $\Pi_m$ is the orthogonal projection onto the six spin coordinates at the outer corners, then
$$
H_m=4I-2\Pi_m-M_m,
\qquad
(4+t)I-M_m=H_m+tI+2\Pi_m
\tag{1}
$$
for $t>-g$, where
$$
g=2-\sqrt3,\qquad A=4-g=2+\sqrt3,\qquad \delta=t+g>0.
$$
Also $0\preceq H_m\preceq8I$.

The local-face estimate in the pole-distribution proof gives
$$
H_{-,m}=D_m\otimes I_2-M_m\succeq gI,\qquad
H_{+,m}=D_m\otimes I_2+M_m\succeq gI.
$$
Since $D_m\otimes I_2=4I-2\Pi_m$,
$$
M_m=(4I-H_{-,m})-2\Pi_m,\qquad
-M_m=(4I-H_{+,m})-2\Pi_m.
$$
Both matrices $4I-H_{\pm,m}$ have spectrum in $[-4,4-g]$, and the correction has rank six. The Hermitian rank inequality therefore shows that the empirical spectral measures of $M_m$ and of $-M_m$ have the same weak limits as their respective unperturbed matrices. Passing to the limit in both inclusions gives the sharper two-sided support bound
$$
\boxed{\operatorname{supp}\sigma_\rho\subset[-4+g,4-g]=[-2-\sqrt3,2+\sqrt3]=[-A,A].}
$$
This argument applies to Q8 and to the two-dimensional C4 control; its two conjugate one-dimensional sectors have the same spectral measure.

Let
$$
\sigma_{m,\rho}=\frac1{N_m}\sum_{\lambda\in\operatorname{spec}(M_m)}\delta_\lambda
$$
be the normalized adjacency spectral measure, and let $\sigma_\rho$ be its weak limit from the pole-distribution theorem. Since $H_m+tI\succeq\delta I$, the positive determinant lemma and $\operatorname{rank}\Pi_m=6$ give
$$
0\le
\log\det(H_m+tI+2\Pi_m)-\log\det(H_m+tI)
\le6\log(1+2/\delta).
\tag{2}
$$
After division by $N_m$, the boundary correction vanishes. Since $4+t>A$, the sharpened support bound and (1) therefore imply
$$
\mathcal L_\rho(t):=
\lim_{m\to\infty}\frac1{N_m}\log\det(H_m+tI)
=
\int_{[-A,A]}\log(4+t-\lambda)\,d\sigma_\rho(\lambda).
\tag{3}
$$
Differentiating under the integral, justified by the spectral distance $\delta>0$, yields the Stieltjes transform
$$
m_{\sigma_\rho}(4+t):=
\int\frac{d\sigma_\rho(\lambda)}{4+t-\lambda}
=\mathcal L_\rho'(t).
\tag{4}
$$

For the commuting control, the two spin sectors are the two conjugate one-dimensional C4 characters. Their Hermitian adjacency matrices have the same eigenvalue multiset, so the normalized two-sector trace in (3)–(4) is exactly the Stieltjes transform of either individual C4 character measure.

## 2. Differentiating the Schur/Dirichlet series

The existing Dirichlet recursion gives
$$
\mathcal L_\rho(t)=
\frac{\log D_1(-t)}9+
\sum_{j=1}^{\infty}\frac{\log\det G_j(-t)}{3^{j+2}},
\tag{5}
$$
where $D_1(-t)$ is the level-one interior Dirichlet determinant and $G_j(-t)$ is the $6\times6$ glue block in the level-$j+1$ skeleton before the three glue vertices are eliminated. The exact block determinant factorization remains valid throughout $t>-g$: in the original notation its matrix is $K_m(z)=H_m-zI$ with $z=-t<g$, and $H_m-zI\succeq\delta I$, so every principal block and every Schur complement used in the recursion is positive definite.

Write
$$
\dot G_j(t)=\frac{d}{dt}G_j(-t).
$$
Then the Stieltjes transform is given by the differentiated finite-dimensional series
$$
\boxed{
m_{\sigma_\rho}(4+t)=
\frac19\frac{d}{dt}\log D_1(-t)
+\sum_{j=1}^{\infty}\frac{
\operatorname{Tr}\!\left(G_j(-t)^{-1}\dot G_j(t)\right)}
{3^{j+2}}.
}
\tag{6}
$$

Here the derivatives in (6) are obtained by differentiating the same $6\times6/8\times8$ Schur updates; the copy-2 edge-flip matrix is independent of $t$, while the glue correction $zI_2$, with $z=-t$, has derivative $-I_2$.

### Uniform derivative bound

For any finite connection Laplacian $0\preceq H\preceq8I$, partition $A(t)=H+tI$ into retained skeleton coordinates $S$ and eliminated interior coordinates $I$. Its Schur complement is
$$
\mathscr S(t)=A_{SS}-A_{SI}A_{II}^{-1}A_{IS}.
$$
With
$$
X(t)=
\begin{pmatrix}
I\\-A_{II}^{-1}A_{IS}
\end{pmatrix},
$$
the minimizing property of the Schur complement gives
$$
\mathscr S(t)=X(t)^*A(t)X(t),
\qquad
\mathscr S'(t)=X(t)^*X(t).
$$
Since $A_{II}\succeq\delta I$ and $\|A_{IS}\|\le\|H\|\le8$,
$$
0\preceq\mathscr S'(t)
\preceq\left(1+\frac{64}{\delta^2}\right)I.
\tag{7}
$$
The glue matrix $G_j(-t)$ is a six-dimensional principal compression of this skeleton Schur complement. Since the full Schur complement is formed from $H_m+tI\succeq\delta I$, the previous spectral bound gives $G_j(-t)\succeq\delta I_6$. Consequently
$$
0\le
\operatorname{Tr}\!\left(G_j(-t)^{-1}\dot G_j(t)\right)
\le
\frac6\delta\left(1+\frac{64}{\delta^2}\right).
\tag{8}
$$
The level-one Dirichlet block has six interior spin coordinates, so
$$
0\le\frac{d}{dt}\log D_1(-t)\le\frac6\delta.
\tag{9}
$$
Equations (8)–(9) prove local uniform convergence of the derivative series on every compact subinterval of $(-g,\infty)$, and justify termwise differentiation in (5). The undifferentiated series also has a uniform tail in this range: every $6\times6$ glue block has spectrum in $[\delta,8+t]$, so with $C_\delta=\max\{|\log\delta|,\log(8+t)\}$ the tail after $M$ glue terms is at most $C_\delta/3^{M+1}$.

Truncating (6) after $M$ glue terms has the explicit tail bound
$$
\boxed{
\left|
m_{\sigma_\rho}(4+t)
-\frac19\frac{d}{dt}\log D_1(-t)
-\sum_{j=1}^{M}
\frac{\operatorname{Tr}(G_j(-t)^{-1}\dot G_j(t))}{3^{j+2}}
\right|
\le
\frac{1+64/\delta^2}{\delta\,3^{M+1}}.
}
\tag{10}
$$
Thus the Stieltjes transform is computable on the full real ray $w>2+\sqrt3$ using only the fixed-size boundary state, with a rigorous geometric truncation error. Since $g>0$, this domain includes $t=0$ and hence the point $w=4$.

### Complex Stieltjes parameters

The same differentiated recursion converges for every nonreal $t$. Put $\eta=|\operatorname{Im}t|>0$ and let $A(t)=H+tI$. Every principal block of $A(t)$ has inverse norm at most $1/\eta$. For a retained skeleton $S$ and eliminated interior $I$, write
$$
\mathscr S(t)=A_{SS}-A_{SI}A_{II}^{-1}A_{IS}.
$$
Set $Y=-A_{II}^{-1}A_{IS}$ and $X=(I,Y)^{\mathsf T}$. Then
$$
A(t)X=\begin{pmatrix}\mathscr S(t)\\0\end{pmatrix},
\qquad
\mathscr S(t)=X^*A(t)X.
$$
Taking imaginary parts gives
$$
\operatorname{sgn}(\operatorname{Im}t)\operatorname{Im}\mathscr S(t)
=\eta X^*X\succeq\eta I.
$$
Thus every principal compression of the skeleton response, in particular the glue block $G_j(-t)$, has inverse norm at most $1/\eta$.

The derivative is obtained directly from the Schur formula:
$$
\mathscr S'(t)=I+A_{SI}A_{II}^{-2}A_{IS},
\qquad
\|\mathscr S'(t)\|\le1+\frac{64}{\eta^2}.
$$
Consequently
$$
\left|\operatorname{Tr}\!\left(G_j(-t)^{-1}\dot G_j(t)\right)\right|
\le\frac6\eta\left(1+\frac{64}{\eta^2}\right),
\qquad
\left|\frac{d}{dt}\log D_1(-t)\right|\le\frac6\eta.
$$
The derivative series (6) converges locally uniformly in both open half-planes, with truncation tail
$$
\boxed{
\frac{1+64/\eta^2}{\eta\,3^{M+1}}.
}
$$

To identify its sum, write $D_m(t)$ for the interior Dirichlet determinant and $S_m(t)$ for the six-dimensional outer-corner Schur response. The exact determinant recursion gives
$$
\frac{d}{dt}\log D_{m+1}(t)
=3\frac{d}{dt}\log D_m(t)
+\operatorname{Tr}\!\left(G_m(-t)^{-1}\dot G_m(t)\right).
$$
The full determinant factorization gives
$$
\frac1{N_m}\operatorname{Tr}(H_m+tI)^{-1}
=
\frac1{N_m}\left[
\frac{d}{dt}\log D_m(t)
+\operatorname{Tr}\!\left(S_m(t)^{-1}S_m'(t)\right)
\right].
$$
The last trace is bounded in absolute value by $6(1+64/\eta^2)/\eta$, so its normalized contribution tends to zero. Solving the scalar recurrence and using the uniform tail bound yields (6) as the limit of the normalized resolvent trace of $H_m+tI$.

Finally, the finite-rank resolvent identity from (1) gives
$$
\left|
\frac1{N_m}\operatorname{Tr}(wI-M_m)^{-1}
-\frac1{N_m}\operatorname{Tr}(H_m+tI)^{-1}
\right|
\le\frac{12}{N_m\eta^2},
\qquad w=4+t.
$$
Since $\sigma_{m,\rho}\Rightarrow\sigma_\rho$ and $\lambda\mapsto(w-\lambda)^{-1}$ is bounded and continuous for nonreal $w$, the first normalized trace converges to $m_{\sigma_\rho}(w)$. Local uniform convergence justifies the limit. Thus (6) represents the Stieltjes transform throughout both nonreal half-planes, not only on the real ray $w>2+\sqrt3$. Its boundary values remain the route to determining the exact support components.

## 3. Stieltjes transform of the non-universal pole measure

Let $\mu_\rho$ be the limiting non-universal pole measure. The weak-limit theorem expresses it as the symmetric quadratic-root push-forward of $\sigma_\rho$, where
$$
3r_\pm(\lambda)^2-\lambda r_\pm(\lambda)+1=0,
\qquad
r_+(\lambda)+r_-(\lambda)=\lambda/3,
\qquad
r_+(\lambda)r_-(\lambda)=1/3.
$$
For $z\notin\operatorname{supp}\mu_\rho$, $z\ne0$, define
$$
m_{\mu_\rho}(z)=\int\frac{d\mu_\rho(u)}{z-u}.
$$
Summing over the two roots gives the exact identity
$$
\begin{aligned}
m_{\mu_\rho}(z)
&=\int
\frac{z-\lambda/6}{z^2-z\lambda/3+1/3}
\,d\sigma_\rho(\lambda)\\
&=\boxed{
\frac1{2z}
+\frac{3-z^{-2}}2\,
m_{\sigma_\rho}\!\left(3z+\frac1z\right).
}
\end{aligned}
\tag{11}
$$
In particular, for real $z>a_+$, the argument $3z+z^{-1}$ is greater than $A$, and the right-hand side is evaluated directly by (6) with
$$
t=3z+z^{-1}-4>-g.
$$
Values on this ray determine the unique analytic continuation of the compactly supported Stieltjes transform.

The support relation can be written compactly as
$$
\boxed{
\operatorname{supp}\mu_\rho
=
\left\{z\ne0:\ 3z+\frac1z\in
\operatorname{supp}\sigma_\rho\right\}.
}
\tag{12}
$$
Since $\operatorname{supp}\sigma_\rho\subset[-A,A]$, (12) gives the sharper containing set
$$
\operatorname{supp}\mu_\rho
\subset
\left\{|z|=\frac1{\sqrt3}\right\}
\cup[-a_+,-a_-]\cup[a_-,a_+],
\qquad
a_\pm=\frac{A\pm\sqrt{A^2-12}}6
=\frac{2+\sqrt3\pm\sqrt{4\sqrt3-5}}6.
$$
Equation (12) is sharper: only preimages of the actual limiting adjacency support occur. Determining that support, its interval components, and any density remains open.

## 4. Evidence boundary

The identities (1)–(12) are a written proof based on the pinned graph/operator source and the exact finite-dimensional Schur/Dirichlet recursions. The accompanying source-based regression differentiates the matrix Schur updates, checks them against finite-level resolvent traces, and verifies the explicit derivative-tail bound. Floating-point comparisons are regression evidence, not the proof.

This is a graph-spectral Stieltjes transform. It is not a number-field $L$-function, does not identify graph cycles with rational primes, and does not prove or imply the classical Riemann Hypothesis.
