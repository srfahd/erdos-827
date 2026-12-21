# A Fourier bound for Sidon subsets of a thin shell

**Fahd Afwallah · 21 December 2026 · Research note for review**

For [Erdős 827](https://erdosproblemaday.com/problem/827), write $n_k$
for the least number of real planar points, no three collinear and
no four concyclic, forcing a subset of size $k$ whose unordered triples
have pairwise distinct circumradii. For natural logarithms we obtain

$$
 \liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
 \ \ge\ \frac{64}{e^4}\frac{(6/e)^{3/2}}{8\sqrt\pi}
 \ =\ 0.2710954794\ldots .
$$

The parallelogram obstruction and generic projection are due to
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).
The order of growth and lattice shell construction are due to
[Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
Our [radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md)
gave the coefficient $0.23127049\ldots$ using a set of shifts.
Here we square a Fourier transform. Its spatial mass has root mean
square radius $(e/2+o(1))D$, improving the $\sqrt2 D$ scale for
the difference of two independent uniform shifts in a ball.
Nonnegativity in frequency space gives a lower bound for every
candidate subset, even one selected after the lattice is known.

## 1. Parameters and kernel

Let $v_d$ denote the volume of the Euclidean unit ball and put
$B=v_d^{-1/d}$. Let $r>0$ be fixed, $m=e/2$ and
$\Phi(u)=e^{-u^2/8}/(\sqrt{2\pi}\,u)$. Choose $0<a<\Phi(mr)$.
For integer $k$ tending to infinity put $N=ak^2$, and take the
largest integer $d$ with $(d/r^2)^d\le N$. Put

$$
 R=BN^{1/d},\qquad D=B k^{1/d},\qquad
 \rho=B(k d^2)^{-1/d},\qquad \lambda=(1-d^{-1/2})B .
$$

Maximality and Stirling's formula give

$$
 d\sim2\log k/\log\log k,\qquad
 N^{1/d}\sim d/r^2,\qquad
 \sqrt d\,D/R\to r,\qquad
 D\rho\sim d/(2\pi e).
$$

In particular $R\asymp d^{3/2}$, $D\asymp d$ and $\rho\asymp1$.
Take the shell $H=\{x:R^2-\lambda^2<|x|^2\le R^2\}$. Its volume is

$$
 V=N(1-(1-\lambda^2/R^2)^{d/2})\sim Nr^4/(2d).
$$

Use the Fourier convention with phase $-2\pi i x\cdot\xi$. For
$j=\lceil\sqrt d\rceil$ take the real even function
$h(\xi)=c(1-|\xi|^2/\rho^2)_+^j$, normalized by $\int h^2=1$
and $c>0$. Put $K(x)=|\widehat h(x)|^2$. Then $K$ is nonnegative
and radial, $\widehat K=h*h\ge0$, and

$$
 \int K=1,\qquad K(x)\le K(0)\le v_d\rho^d=1/(k d^2).
$$

The last inequality is Cauchy–Schwarz. With $b=d/2$, Plancherel
and the beta integral give

$$
 \int |x|^2 K(x)\,dx
 =\frac{\int|\nabla h|^2}{4\pi^2}
 =\frac{j^2}{\pi^2\rho^2}\,
   \frac{b(b+2j)}{2j(2j-1)}
 =(m^2+o(1))D^2 .
$$

Indeed the ratio of beta integrals is
$\mathrm B(b+1,2j-1)/\mathrm B(b,2j+1)$.
Also, for any $q>2\rho$, Fourier series Parseval applied to $h$
on the cube of side $q$ centered at zero implies

$$
 q^{-d}\sum_{z\in\mathbb Z^d}K(z/q)=1. \qquad (1)
$$

## 2. A lower bound for every set in the shell

Let $\mu$ be any probability measure supported on $H$. We claim,
uniformly in $\mu$,

$$
 N\iint K(x-y)\,d\mu(x)\,d\mu(y)\ge\Phi(mr)-o(1). \qquad (2)
$$

Average $\mu$ over all orthogonal maps about the origin. This
can only decrease the energy, since the energy is
$\int|\widehat\mu|^2\widehat K$, a convex rotation-invariant
functional by Fourier inversion. Here $\widehat K$ is integrable
with compact support. The average is a mixture of uniform
probability measures on spheres.

Fix two radii $u,v$ in the shell. Let $G_{u,v}(t)$ be the
Lebesgue density, at a vector of length $t$, of the difference
of two independent uniform points on these spheres. For
$|u-v|<t<u+v$ set $z=(u^2+v^2-t^2)/(2uv)$. The cosine of two
independent uniform directions has density $c_d(1-z^2)^{(d-3)/2}$,
where $c_d=\Gamma(d/2)/(\sqrt\pi\Gamma((d-1)/2))$.
Changing variables and dividing by the area of a sphere gives

$$
 G_{u,v}(t)=
 \frac{c_d}{d v_d\,uv\, t^{d-2}}
 (1-z^2)^{(d-3)/2}.
$$

For any fixed $A>1$, uniformly for $D/2\le t\le AD$ and all
the indicated radii,

$$
 N G_{u,v}(t)=\Phi(rt/D)+o(1). \qquad (3)
$$

Indeed $u/R,v/R=1+O(d^{-2})$ and $|u-v|=O(R/d^2)$, so this
interval is feasible for large $d$. In the identity

$$
 1-z^2=\frac{t^2}{uv}\left(1-\frac{(u-v)^2}{t^2}\right)
                 \frac{(u+v)^2-t^2}{4uv}
$$

the last two factors together are $1-t^2/(4R^2)+O(d^{-3})$.
After taking the power $(d-3)/2$, their product contributes
$\exp(-dt^2/(8R^2))+o(1)$. The other factors in $NG_{u,v}$
give $(1+o(1))c_d R/(dt)$, proving (3).

Now $g(s)=\Phi(r\sqrt s)$ is strictly convex and decreasing for
$s>0$, as is seen by differentiating $s^{-1/2}e^{-r^2s/8}$.
Its tangent line $\ell(s)$ at $m^2$ is nonpositive for
$s\ge A^2$ with $A=3$, since the root is
$m^2+(r^2/8+1/(2m^2))^{-1}<3m^2<9$. Thus for $t\ge D/2$,
$NG_{u,v}(t)\ge\ell(t^2/D^2)-o(1)$ almost everywhere, using
nonnegativity beyond $AD$. The omitted ball has $K$-mass at most
$K(0)v_d(D/2)^d\le2^{-d}/d^2$ and $\ell$ is bounded there.
Integration against $K$ and the second moment calculation give

$$
 N\int K(x)G_{u,v}(|x|)\,dx
 \ge \ell(m^2+o(1))-o(1)=\Phi(mr)-o(1).
$$

Averaging over the two radii proves (2).

## 3. One lattice, all candidate subsets

Choose a prime $d^{3d}<p<2d^{3d}$, put $q=p^{1/d}$, and choose
$w\in\mathbb F_p^d$, $b_0\in\mathbb F_p$ independently and uniformly.
Write $L_i=\{z/q:z\in\mathbb Z^d,\ w\cdot z=i\bmod p\}$.
With probability tending to one,

$$
 |H\cap L_{b_0}|\sim V,\qquad
 \min\{|y|:0\ne y\in L_0\}\ge\lambda. \qquad (4)
$$

Indeed all numerator differences at distance at most $2R$ are
of length at most $2qR<p$, so nonzero ones are nonzero modulo $p$.
Membership in the coset for distinct points of the shell grid is
pairwise independent since the rows $(z,-1)$ are linearly independent
modulo $p$. Grid cubes have circumradius $\eta=\sqrt d/(2q)$.
The expected count differs from $V$ by $O(Nd\eta/R)=o(V)$ by
the volumes of the two boundary layers. Its variance is at most
its mean. The expected number of nonzero short vectors is at most
$v_d(\lambda+\eta)^d=o(1)$.

For the nonnegative random variable

$$
 Z=\sum_{y\in L_0,\ 0<|y|\le2R}K(y)
$$

we have $\mathbb E Z\le1$ by (1), since each candidate vector
has probability $1/p=q^{-d}$ of membership. Thus there is a
choice satisfying (4) and $Z\le1+o(1)$, by conditioning on the
event (4) with relative tolerance $1/d$ in the first estimate. Indeed the
relative grid error is $O(d^{-2})$ and Chebyshev gives probability
$o(1)$ of a fluctuation beyond $V/(2d)$. The conditional expectation
of $Z$ is at most the reciprocal of the probability of (4).

Take $X=H\cap L_{b_0}$ for this choice. It has no three collinear
points, since for $x,y,z\in X$ with $y$ strictly between $x,z$,

$$
 |x-y||z-y|=(1-t)|x|^2+t|z|^2-|y|^2<\lambda^2
 \quad\text{if } y=(1-t)x+tz,
$$

contradicting (4). A Sidon subset $S\subset X$ of size $k$
would have distinct nonzero ordered differences. By (2) for
the uniform probability measure on $S$,

$$
 \frac{\Phi(mr)-o(1)}a
 \le\sum_{x,y\in S}K(x-y)\le kK(0)+Z\le1+o(1),
$$

contrary to $a<\Phi(mr)$. Every $k$-subset thus contains a
parallelogram on four distinct vertices, since a repeated
nonzero ordered difference on three vertices would be collinear.

A generic real linear map to the plane preserves distinctness
and noncollinearity of all triples. In the plane a generic
invertible linear map then avoids all concyclic quadruples.
Indeed each quadruple has a unique affine dependence up to
scale, and its weighted sum of squared lengths is a nonzero
linear functional of the metric matrix. To see nonvanishing,
move three points by an affine map to $0,e_1,e_2$. The remaining
point has two nonzero coordinates and is the only contributor
to the mixed term. Avoid the finitely many resulting hyperplanes
inside the positive definite cone. Every parallelogram persists
and gives two congruent triangles, contradicting distinct radii.

Finally $VL/k^2\to ar^4/4$ with $L=\log k/\log\log k$.
Let $a$ increase to $\Phi(mr)$ and maximize over fixed $r>0$.
The maximum occurs at $r=\sqrt{12}/m$ and equals
$4(6/e)^{3/2}/(8\sqrt\pi\, m^4)$, as asserted.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
