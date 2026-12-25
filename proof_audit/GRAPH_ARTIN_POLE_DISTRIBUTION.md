# Pole distribution of the finite Q8 and C4 graph-Artin factors

**Status: WRITTEN PROOF for every finite level; asymptotic moment limits proved.** This note concerns graph-Artin poles of the pinned finite Sierpiński graphs. It does not identify them with non-trivial zeros of the Riemann zeta function.

## 1. Fixed graph and representations

Let $F_m=3^m$, $V_m=(3F_m+3)/2$, $E_m=3F_m$, and $r_m=E_m-V_m+1=(3F_m-1)/2$. The pinned graph has exactly three degree-two outer corners; every other vertex has degree four. Exactly six edges meet the outer corners, and no edge joins two outer corners. These statements follow by induction from the three-copy gluing rule. The edge set is the disjoint union of the elementary face-edge sets.

Use $d=2$ for the standard representation of $Q_8$, and $d=1$ for either individual character of $C_4$. Let $M_{\rho,m}$ be the Hermitian twisted adjacency matrix, and define

$$
H_{-,m}=D_m\otimes I_d-M_{\rho,m},\qquad
H_{+,m}=D_m\otimes I_d+M_{\rho,m},
$$

$$
P_{\rho,m}(u)=I-uM_{\rho,m}
+u^2((D_m-I)\otimes I_d).
$$

The Bass-Stark-Terras identity in [TWISTED_IHARA_ARTIN_BRIDGE.md](TWISTED_IHARA_ARTIN_BRIDGE.md) reads

$$
L_{\rho,m}(u)^{-1}
=(1-u^2)^{a_{m,d}}\det P_{\rho,m}(u),
\qquad a_{m,d}=d(r_m-1)=d(V_m-3).
$$

## 2. Exact universal poles at both $u=1$ and $u=-1$

At $\theta=\pi$, each local triangle holonomy has eigenvalues $+i,-i$ in the two-dimensional representations, or is one of these scalars in an individual $C_4$ character. The local connection Laplacian on a triangle therefore has least eigenvalue

$$
g=2-2\cos(\pi/6)=2-\sqrt3.
$$

Because the face-edge sets partition the graph edges and every vertex lies in a face, summing the local forms gives $H_{-,m}\succeq gI$.

The signless operator $H_{+,m}$ is also a connection Laplacian: replace every oriented edge transport $U_e$ by $-U_e$. Each triangular holonomy is multiplied by $(-1)^3=-1$, which leaves the eigenvalue set $\{+i,-i\}$ unchanged. Thus $H_{+,m}\succeq gI$ as well. In particular,

$$
P_{\rho,m}(1)=H_{-,m},\qquad P_{\rho,m}(-1)=H_{+,m},
$$

so the determinant does not vanish at either point. The graph-Artin function has a pole of exact order $a_{m,d}$ at each point, with

$$
\lim_{u\to1}(1-u)^{a_{m,d}}L_{\rho,m}(u)
=\frac1{2^{a_{m,d}}\det H_{-,m}},
$$

$$
\lim_{u\to-1}(1+u)^{a_{m,d}}L_{\rho,m}(u)
=\frac1{2^{a_{m,d}}\det H_{+,m}}.
$$

Thus the Q8 pole order is $3^{m+1}-3$ at each point, and each individual C4 character has order $(3^{m+1}-3)/2$.

## 3. Uniform exclusion disks around $+1$ and $-1$

Let $B_m$ project onto the spin degrees of freedom at the three outer corners. The degree profile is $D_m\otimes I_d=4I-2B_m$. Direct substitution gives

$$
P_{\rho,m}(u)
=u\left[H_{-,m}+\left(\frac1u-4+3u\right)I
+2(1-u)B_m\right],
$$

and, for $v=-u$,

$$
P_{\rho,m}(-v)
=v\left[H_{+,m}+\left(\frac1v-4+3v\right)I
+2(1-v)B_m\right].
$$

If $u\ne0$ is a determinant root, take a unit kernel vector $x$ and put
$\lambda=\langle x,H_{-,m}x\rangle\ge g$,
$b=\langle x,B_mx\rangle\in[0,1]$, and $c=3-2b\in[1,3]$.
The first identity yields

$$
cu^2-(c+1-\lambda)u+1=0. \tag{1}
$$

For non-real $u$, (1) gives $|u|^2=1/c$ and then
$|u-1|^2=\lambda/c\ge g/3>1/49$.
A negative real root is more than distance one from $+1$.
For a positive real root, if $6/7\le u\le1$, then

$$
cu^2-(c+1-\lambda)u+1
\ge 3u^2-(2+\sqrt3)u+1>0,
$$

because the right side is increasing there and equals
$(73-42\sqrt3)/49>0$ at $u=6/7$.
For $u\ge1$ the expression is at least $u^2-\sqrt3u+1>0$.
Hence no positive real root is at or above $6/7$. Altogether,

$$
|u-1|\ge\frac17.
$$

The same argument applied to the second identity, with $v=-u$ and
$H_{+,m}\succeq gI$, gives $|u+1|\ge1/7$. Therefore the only pole
inside either open disk $|u-1|<1/7$ or $|u+1|<1/7$ is its central
universal pole. The radius is independent of graph level and applies
to Q8 and to each C4 character.

## 4. Compact support of the remaining pole measures

For a unit kernel vector of $P_{\rho,m}(u)$, set
$\mu=\langle x,M_{\rho,m}x\rangle\in[-4,4]$ and
$q=\langle x,((D_m-I)\otimes I_d)x\rangle\in[1,3]$.
The bound $|\mu|\le4$ follows from
$2\sum_{\{v,w\}\in E_m}\|x_v\|\|x_w\|
\le\sum_v\deg(v)\|x_v\|^2\le4\|x\|^2$.
Then $1-u\mu+u^2q=0$. With $r=|u|$,

$$
1\le4r+3r^2,\qquad r^2\le4r+1.
$$

Thus every non-universal pole lies in the fixed annulus

$$
\frac{\sqrt7-2}{3}\le|u|\le2+\sqrt5.
$$

The polynomial $\det P_{\rho,m}(u)$ has degree $2dV_m$, constant
term one, and leading coefficient

$$
\det((D_m-I)\otimes I_d)=3^{d(V_m-3)}.
$$

If its roots are $u_{m,j}$ counted with multiplicity, then
$\prod_j u_{m,j}=3^{-d(V_m-3)}$.
The normalized root measures

$$
\mu_{m,\rho}=\frac1{2dV_m}\sum_j\delta_{u_{m,j}}
$$

are consequently supported in a common compact annulus. Every sequence
of levels has a weakly convergent subsequence.

## 5. Exact moments and refinement limits

Set $Q_m=(D_m-I)\otimes I_d$, $A_m=Q_m^{-1}M_{\rho,m}$,
and $C_m=Q_m^{-1}$. Then

$$
\frac{\det P_{\rho,m}(u)}{u^{2dV_m}\det Q_m}
=\det(I-u^{-1}A_m+u^{-2}C_m)
=\prod_j(1-u_{m,j}/u).
$$

The logarithmic expansion is

$$
\log\det(I-tA_m+t^2C_m)
=-t\,\mathrm{Tr}A_m
+t^2\left(\mathrm{Tr}C_m-\frac12\mathrm{Tr}A_m^2\right)
+t^3\left(\mathrm{Tr}(A_mC_m)-\frac13\mathrm{Tr}A_m^3\right)
+O(t^4).
$$

The degree profile gives

$$
\mathrm{Tr}A_m=0,\qquad
\mathrm{Tr}C_m=d\left(\frac{V_m}{3}+2\right),
$$

$$
\mathrm{Tr}A_m^2
=2d\sum_{\{v,w\}\in E_m}
\frac1{(\deg v-1)(\deg w-1)}
=\frac{2d(E_m+12)}9.
$$

For the last equality, six edges join a degree-two corner to a
degree-four vertex; all remaining edges join two degree-four vertices.
Also $\mathrm{Tr}(A_mC_m)=0$.

The graph has exactly $4\cdot3^{m-1}$ simple 3-cycles. At level one
these are the three elementary faces and the central triangle. At
higher levels the graph consists of three copies meeting pairwise at
single vertices; a cycle using more than one copy must use a path
between two outer corners of a copy, whose length is at least two.
Therefore no new inter-copy 3-cycle is created, and the count triples
at each refinement. Every such 3-cycle has exactly one flux edge:
this holds in the level-one graph, and the face-axis sequence resets
in each recursive copy because its face count is divisible by three.
Its holonomy is therefore one generator or its inverse. The Q8 trace
is zero, while either C4 character takes the holonomy to $+i$ or $-i$.
The two orientations contribute conjugate terms, so
$\mathrm{Tr}A_m^3=0$.

Comparison of coefficients now gives

$$
\sum_j u_{m,j}=0,\qquad
\sum_j u_{m,j}^2=-\frac{d(F_m+7)}3,\qquad
\sum_j u_{m,j}^3=0.
$$

Consequently,

$$
\int z\,d\mu_{m,\rho}(z)=0,
$$

$$
\int z^2\,d\mu_{m,\rho}(z)
=-\frac{F_m+7}{9(F_m+1)}\longrightarrow-\frac19,
$$

$$
\int z^3\,d\mu_{m,\rho}(z)=0,
$$

and

$$
\int\log|z|\,d\mu_{m,\rho}(z)
=-\frac{F_m-1}{2(F_m+1)}\log3
\longrightarrow-\frac12\log3.
$$

These identities hold for the Q8 factor and for each C4 character.
They constrain every subsequential weak limit but do not prove that
the full sequence converges.

The total pole multiplicity is $2dE_m$. The universal poles at
$\pm1$ account for the fraction

$$
\frac{2a_{m,d}}{2dE_m}
=\frac{F_m-1}{2F_m}\longrightarrow\frac12,
$$

and the remaining determinant poles account for the complementary
fraction, also tending to one half.

## 6. Remaining open work

The exact universal poles, their orders, a uniform exclusion radius,
compact support, and the first three moments plus logarithmic mean of
the remaining poles are established. Still open are:

1. Prove weak convergence without passing to a subsequence and determine
   the limiting measure or its support.
2. Find a higher pole moment or another statistic distinguishing Q8
   from the two C4 characters, and derive its refinement recurrence.
3. Establish any arithmetic interpretation by a separate theorem.

No graph cycle is identified with a rational prime, no graph-Artin pole
is identified with a Riemann-zeta zero, and no RH-equivalent criterion
is proved.
