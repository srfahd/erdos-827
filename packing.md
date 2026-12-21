# Passing the continuous shell test with dense lattices

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ be a planar set of $n$ points, no three collinear and no
four concyclic. Write $\alpha(P)$ for the largest size of a subset
with all triangle circumradii distinct. Determining the least
$n_k$ forcing $\alpha(P)\ge k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

Use P for [projection kernels](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/projection.md). This is a finite-dimensional
improvement over the full continuous shell benchmark in P §4, assuming
only a lower bound for lattice packing density. In particular it applies
even to signed kernels. The resulting unconditional lower bound has the same leading
coefficient as in P.

## 1. Statement

In dimension $d$ write $v_d$ for the unit ball volume, $B=v_d^{-1/d}$,
$D=B k^{1/d}$, $N=v_d R^d$, and

$$
 H_T=\{x:R^2-T^2<|x|^2\le R^2\}.
$$

Write $p_d=2^d\Delta_d^L$ for the supremum of $(\lambda/B)^d$ over
unimodular lattices of shortest nonzero length $\lambda$.
The bound $p_d\le 2^d$ follows by packing balls.
Fix any constant $C>1$, and work in the balanced range

$$
 C^{-1}\le N/k^2\le C,\qquad C^{-1}\le N^{1/d}/d\le C.
 \qquad (1)
$$

In particular $R\asymp dB$ and $D\asymp \sqrt d\,B$.
All implied constants may depend on $C$ only.

**Theorem.** Suppose a nonzero continuous integrable real kernel
$K$ with $K(x-y)$ symmetric positive semidefinite satisfies

$$
 k^2\inf_{\mu}\iint K(x-y)\,d\mu(x)\,d\mu(y)
 > kK(0)+\int K_+ ,
 \qquad (2)
$$

where $\mu$ ranges over probability measures on $H_T$,
$0<T\le B$. Then for large $d$,

$$
 n_k\ge p_d^{2/d}\,(1-O(1/d))\,\mathrm{vol}(H_B).
 \qquad (3)
$$

In fact it suffices to have (2) for the single uniform measure on
the outer sphere. Thus one may take the supremum over all the
successful kernels and all $R$ in (1), with $d,k$ fixed.
The comparison uses the full finite-dimensional continuous test.

For example, by [Klartag's lattice packing theorem](https://doi.org/10.1007/s00222-026-01412-w)
we have $p_d\gg d^2$. Hence the relative factor in (3) is
at least $1+(4\log d-O(1))/d$. The stronger input
$p_d\ge d^{3-o(1)}$ asserted in the [preprint by Gu, Theorem 1.1](https://hexagonmath.org/pdf/2612.02192v4#page=1)
would replace $4$ by $6-o(1)$. We leave this last implication
conditional on that preprint. The theorem needs neither specific input.

In particular, writing $L=\log k/\log\log k$, the construction
in P §§1–3 gives

$$
 \liminf_{k\to\infty} n_k L/k^2
 \ge \frac{(6\pi/e)^{3/2}}{8e^2}\,
 \liminf_{d\to\infty} p_d^{2/d}.
 \qquad (4)
$$

Indeed take each fixed successful choice of $a,r$ and projection
tuple there, so (1) holds with a sufficiently large constant.
Its uniform sphere energy passes (2) by a fixed margin.
Then optimize as in P. For the corresponding limsup statement one
can prescribe the dimensions $d$ and take $k$ nearest
$((d/r^2)^d/a)^{1/2}$ at each such $d$, using the same limiting
proof. A fixed positive gain in the exponential rate of lattice
packing over $2^{-d}$ would therefore increase the corresponding
coefficient. The logarithmic relative gain above does not by itself
give an explicit second term in (4), because the approach of the
continuous optimum to its limit has not been estimated at this precision.

## 2. A small fundamental domain and exact smoothing

Take a unimodular lattice $\Lambda$ with $(\lambda/B)^d>p_d/2$.
We need no compactness theorem. Every coset of $\Lambda$ in
$\frac12\Lambda$ has a representative of norm at most $\lambda$.
Otherwise adjoining a representative to $\Lambda$ gives an index-two
superlattice with the same minimum and determinant $1/2$, contradicting
the definition of $p_d$ after rescaling. Every dyadic division
point $x\in 2^{-j}\Lambda$ is consequently within $2\lambda$
of $\Lambda$. Indeed reduce $2^{j-1}x$ modulo $\Lambda$, then
iterate at depth $j-1$, with total error bounded by the geometric
series $\lambda\sum_{i\ge0}2^{-i}$. Density proves the same for all
$x$. Take a centered Voronoi domain $Q$ of volume one, supported
in the ball of radius $2\lambda\le4B$, ignoring null boundaries.

Normalize $\int K_+=1$, possible since $K(0)>0$. Radialize $K$ by
averaging over rotations. This preserves $K(0)$ and the energy on the
outer sphere and can only decrease $\int K_+$. Continue to use the
original budget 1. We have $|K|\le K(0)$ and $\|K\|_1\le2$ since
$\int K\ge0$, for instance by testing the kernel on growing balls.
Let $W$ be uniform on $Q$ and $\Sigma=\mathbb E WW^T$, so
$\mathbb E W=0$ and $\operatorname{tr}\Sigma\le16B^2$.
With $\psi=1_Q*1_{-Q}$ put $K'=K*\psi$. Then

$$
 K'(0)\le K(0),\qquad
 \sum_{w\in\Lambda} (K'(w))_+
 \le\sum_{w\in\Lambda}(K_+*\psi)(w)\le1.
 \qquad (5)
$$

This follows by the tiling identity $\sum_{w\in\Lambda}\psi(z-w)=1$
and Tonelli. The energy of $K'$ at any probability measure $\mu$
equals that of $K$ at the law of $X+W$, with $X\sim\mu$ independent
of $W$. By positive semidefiniteness and rotation invariance, averaging
that law over rotations can only decrease the energy.

## 3. Uniform outer sphere estimates

For radii $u,v$ let $G_{u,v}(t)$ denote the Lebesgue difference
density at a vector of length $t$ for independent uniform points
on the two spheres, as in P §2. Put

$$
 F_R(t)=N G_{R,R}(t)=
 \frac{c_d R}{d t}\left(1-\frac{t^2}{4R^2}\right)_+^{(d-3)/2},
 \quad c_d=\frac{\Gamma(d/2)}{\sqrt\pi\,\Gamma((d-1)/2)},
 \quad A_R=\int K(z)F_R(|z|)\,dz.
$$

Set $F_R(t)=0$ for $t\ge 2R$, also for $d=3$. The formula on
$0<t<2R$ follows by changing variable from angle to distance.
We have $c_d\asymp\sqrt d$ and
$F_R(t)\ll (D/t)\exp(-c t^2/D^2)$ with $c>0$ depending only on (1).
On $t\ge D/2$ the contribution to $A_R$ is bounded, and on
$t<D/2$ the bound is $O(2^{-d} kK(0))$ by polar integration.
As $A_R>(N/k^2)(1+kK(0))$, this proves

$$
 kK(0)=O(1),\qquad A_R\asymp1 .
 \qquad (6)
$$

The upper estimates are uniform for all radii in a fixed enlargement
of (1), with $K$ held fixed. In particular $|d A_R/d\log R|=O(1)$ there. Indeed the
derivative of $F_R$ is bounded by
$O((D/t)(1+t^2/D^2)\exp(-c' t^2/D^2))$ by the explicit formula
for large $d$, and one integrates the same way.

We next work at any one radius satisfying the enlarged (1) with
$A_R$ bounded below by a fixed positive constant as in (6).
When $u,v$ are within $O(B)$ of $R$, put $M=(R^2/(uv))^{(d-1)/2}$.
On $D/2\le t\le R$ the exact density ratio is

$$
 \frac{N G_{u,v}(t)}{F_R(t)}
 =M\left(1-\frac{(u-v)^2}{t^2}\right)^{(d-3)/2}
 \left(\frac{(u+v)^2-t^2}{4uv(1-t^2/(4R^2))}\right)^{(d-3)/2}.
 \qquad (7)
$$

Here $M\asymp1$. The last factor differs from 1 by
$O(1/d+t^2/R^2)$, since the base differs from 1 by
$O((B/R)^2+(t^2/R^2)(B/R))$.
The middle factor differs from 1 by at most
$O(d (u-v)^2/t^2)$. Consequently

$$
 \left|N\int K(z)G_{u,v}(|z|)\,dz - M A_R\right|
 \ll 1/d+(u-v)^2/B^2 .
 \qquad (8)
$$

Indeed on $[D/2,R]$ use $\|K\|_1\le2$, $D^2/R^2\asymp1/d$
and the decay of $F_R$. Below $D/2$, both densities after
normalization are $O(D/t)$ by (7) before division by $F_R$,
setting the first density to zero outside its support. Above $R$
they are exponentially small since $((u+v)^2-t^2)/(4uv)$ is
bounded away from one on the support. The implicit constants
are uniform when $|u-R|,|v-R|\le6B$.

## 4. Compensating for the covariance

Let $H>1$ be a large fixed constant and set

$$
 q(x)=|x|^2+H x^T\Sigma x/D^2,\qquad
 s_x= x^T\Sigma x/(R^2 B^2).
$$

Use the host

$$
 \mathcal H=\{R^2-\lambda^2<q(x)\le R^2,\quad s_x\le H^{-2}\}.
$$

Its volume is

$$
 (1-O_H(1/d)) N\,d\lambda^2/(2R^2).
 \qquad (9)
$$

In fact the Jacobian of the inverse square root of the matrix
of $q$ is at least $\exp(-H\operatorname{tr}\Sigma/(2D^2))$.
In the full ellipsoid shell, uniform in volume, $\mathbb E s_x$
is at most $\operatorname{tr}\Sigma/(d B^2)$ by transforming to
a sphere mixture and using that the inverse square root is a contraction.
Markov bounds the discarded fraction, and the spherical volume
formula gives (9).

Fix $x,y\in\mathcal H$. Put $u=|x+W|,v=|y+W'|$, with independent
uniform $W,W'$ on $Q$. For $H$ large enough depending on (1),
$||x|-R|,||y|-R|\le B$ since
$0\le R^2-|x|^2\le\lambda^2+H s_x R^2 B^2/D^2$ and $H s_x\le1/H$.
Thus (8) applies with constants independent of $H$.
Convexity of the exponential and $-\log z\ge 1-z$ give

$$
 \mathbb E M\ge 1+\frac{d-1}{4R^2}
 (2R^2-\mathbb E u^2-\mathbb E v^2)
 \ge 1+c H(s_x+s_y)-O(1/d).
 \qquad (10)
$$

For the last inequality use $\mathbb E u^2=|x|^2+\operatorname{tr}\Sigma$
and $d B^2/D^2\asymp1$.
On the other hand

$$
 \mathbb E[(u-R)^2/B^2]
 \ll d^{-2}+H^2 s_x^2+s_x\ll d^{-2}+s_x ,
$$

since $|u-R|\le |u^2-R^2|/R$ and
$\mathbb E (x\cdot W)^2=x^T\Sigma x$. The same holds for $v$.
Averaging (8), using (10), and then taking $H$ large enough
relative to the positive lower bound in (6), gives

$$
 N\mathbb E\int K(z)G_{u,v}(|z|)\,dz\ge A_R-O(1/d).
$$

By the rotation argument of §2 this proves

$$
 N\iint K'(x-y)\,d\mu(x)\,d\mu(y)\ge A_R-O(1/d)
 \qquad (11)
$$

for every probability measure on $\mathcal H$. The correction in
$q$ pays for potentially very anisotropic covariance of the fundamental
domain. Simply replacing its support radius by an rms radius need not
give the needed uniform error.

## 5. Concluding

Return to the original radius in (2). Apply the construction at
$R'=R\exp(-J/d^2)$ with fixed sufficiently large $J$ and
$N'=N\exp(-J/d)$. By (6), $A_{R'}=A_R+O(J/d^2)$ and the positive
lower bound persists. All constants in (11) can be taken independently
of $J$ once $d$ is sufficiently large, by using a fixed enlargement
of (1). Thus

$$
 (k^2/N')(A_{R'}-O(1/d))>1+kK(0)
$$

by (2), taking $J$ large enough. A translate of $\Lambda$ meets the
resulting host in at least its volume by averaging. These points have
no three collinear because the quadratic form $q$ dominates squared
Euclidean length. Indeed, for $y=(1-t)x+tz$, $0<t<1$, the quantity
$(1-t)q(x)+t q(z)-q(y)=t(1-t)q(x-z)$ is at least
$|x-y||z-y|\ge\lambda^2$, contradicting the shell width.

Any $k$-subset of these points with distinct nonzero ordered
differences has total $K'$ energy, summed over its ordered pairs
including the diagonal, at most $kK(0)+1$ by (5), contradicting
(11). As in P §3 a generic linear projection to the plane is in
general position, preserves parallelograms and forces a radius tie
in every $k$-subset. From (9), the volume loss due to changing $R$
is $1-O(1/d)$. Since $(\lambda/B)^2\ge(p_d/2)^{2/d}$ and
$\mathrm{vol}(H_B)\sim N d B^2/(2R^2)$ with relative error
$O(1/d)$, this proves (3).

## 6. Comparing to the global benchmark

Let $U_k$ be the supremum of $\mathrm{vol}(H_T)$ over all
$d\ge3$, $R\ge T>0$, $T\le B$ and kernels satisfying (2).
Then

$$
 n_k\ge \left(1+(2-o(1))\frac{\log L}{L}\right) U_k .
 \qquad (12)
$$

This compares with a supremum allowing the dimension, thickness,
outer radius, and signed kernel all to vary. Using the stronger
lattice input cited after (3) would give $3-o(1)$ in place
of $2-o(1)$.

For clarity, the following adaptation of the last section of
[the Nash estimate](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/nash.md) needs no Fourier uncertainty bound.
By P choose a fixed $c>0$ small enough to restrict to successful
tests with $V=\mathrm{vol}(H_T)\ge c k^2/L$ when taking the
supremum. Testing normalized volume gives $V<k^2$ and
$kK(0)=O(L)$ since its difference density is bounded by $1/V$.
Put $t=R/B$, $P_0=V/N$. We have
$t\ge(ck^2/L)^{1/d}$ and $P_0\le d/(2t^2)$.
For $d<L$ integrate $F_R(s)\ll R/(\sqrt d\,s)$, splitting at
$D'=B(k/L)^{1/d}$. Use $K(0)$ inside and $\int K_+\le1$ outside,
obtaining $A_R\ll R/(\sqrt d\,D')$. Thus

$$
 c\le VL/k^2 < L P_0 A_R
 \ll L\sqrt d\,(L^2/(ck^3))^{1/d}=o(1),
$$

by $k^{1/L}=\log k$, a contradiction.

For $d\ge L$ put $u=\sqrt d\,k^{1/d}/t$, $z=\sqrt d\,k^{-1/d}$,
so $u\le(1+o(1))z$, $z\le\sqrt d$ and $P_0\le u^2 z^2/(2d)$.
Split at $D/2$, using $K(0)$ and polar integration inside,
monotone decay and $\int K_+\le1$ outside. This gives

$$
 (z/u)^d=N/k^2<A_R
 \ll u^{-1}(L2^{-d}+e^{-c' u^2})
$$

for some absolute $c'>0$ by the explicit formula for $F_R$.
Thus $c < L P_0 A_R\ll uz^2(L2^{-d}+e^{-c'u^2})$.
The right side would tend to zero along any subsequence
with $z\to0$. Hence $z$ is bounded below. The first bound now
implies $(z/u)^{d-1}\ll1/z$, so $u\sim z$. The second bound
excludes $z\to\infty$ as well. This gives $d\log d=2\log k+O(d)$,
$d\sim2L$ and $t=d/(uz)\asymp d$. Also $N/k^2=O(1)$ and
$N/k^2\ge c/(LP_0)\gg1$. The conditions of (1) therefore hold
uniformly, and (12) follows from (3) and Klartag's bound.

The finite calculations in `experiments/packing.py` illustrate the
estimates. The asymptotic proof is independent of these checks.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
