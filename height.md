# Can rounding a convex height recover the whole ball?

**Fahd Afwallah · 21 December 2026 · Research note for review**

This note concerns the lower construction for [Erdős 827](https://erdosproblemaday.com/problem/827).
Use P for [projection kernels](https://github.com/srfahd/erdos-827/blob/fa0a31da0f1ea47fd00363d0746afd0a5c67c800/projection.md). A thin spherical shell
throws away all but a fraction of order $1/d$ of the ambient ball.
An alternative is to retain every lattice point and append a
single integer height. One can then draw from **all** layers of
the ball without collinear triples. We prove that the best
continuous test with translation-invariant positive definite
kernels, even of changing sign, has exactly the old leading
coefficient for a unit band. For a graph this holds with a
curvature bound or simultaneous success at all rounding phases.
We also prove sharpness for arbitrary disjoint thin radial
layers with discrete labels. This is an obstruction
to the method. It gives no upper bound for $n_k$.

## 1. Models and result

Use natural logarithms and write

$$
 L=\log k/\log\log k,\quad B=v_d^{-1/d},\quad D=B k^{1/d},\quad
 N=v_d R^d,\quad m_0=\sqrt{2e/\pi},\quad
 \Phi(s)=e^{-s^2/8}/(\sqrt{2\pi}\,s)
$$

where $v_d$ is unit ball volume. Let $d\ge3$ and
$g:\mathbb R^d\to\mathbb R$ be twice continuously differentiable with

$$
 B^2\nabla^2g\succeq 2I. \qquad (1)
$$

Consider either of the two sets over $|x|\le R$,

* the band $g(x)\le y<g(x)+1$ in $\mathbb R^d\times\mathbb R$,
* the graph $y=\lfloor g(x)+\theta\rfloor$ in
  $\mathbb R^d\times\mathbb Z$, for a fixed phase $0\le\theta<1$.

Use Lebesgue measure horizontally, and Lebesgue or counting measure
vertically, respectively. The host $H$ has measure $N$ in each case.
In a fixed lattice coset of horizontal minimum at least $B$, taking
one point over each base label in either model precludes collinear
triples. Indeed if $y=(1-s)x+sz$ in the base with $0<s<1$, then

$$
 (1-s)g(x)+s g(z)-g(y)
 \ge |x-y||z-y|/B^2\ge1 .
$$

Rounding or vertical changes in a half-open interval of length one
cannot cancel this deficit. Increasing the curvature to use any
smaller guaranteed minimum is allowed. As in P §3 a generic linear
projection to the plane then makes Sidon selection necessary.

Let $K$ on the ambient group be continuous, integrable, real, nonzero
and positive definite, so $K(x-y)$ is symmetric positive semidefinite.
It can have either sign. Say the kernel test succeeds if

$$
 k^2\inf_{\mu}\iint K(u-v)\,d\mu(u)\,d\mu(v)
 > kK(0)+\int K_+, \qquad (2)
$$

where $\mu$ ranges over probability measures on $H$. This is the
continuous benchmark analogous to P §4. Applying it on a lattice also
requires control of the sum over lattice vectors.

**Theorem.** Along any sequence of successful band tests with $k\to\infty$,

$$
 \limsup \frac{NL}{k^2}\le
 C_*=\max_{z>0}\frac{z^4\Phi(m_0z)}4
 =\frac{(6\pi/e)^{3/2}}{8e^2}. \qquad (3)
$$

The same holds for graph tests under the additional smoothness bound

$$
 B^2\nabla^2g\preceq C_d I,\qquad C_d=o(\sqrt d)
 \quad\text{as }d\to\infty. \qquad (4)
$$

The bound in (4) is along the sequence of tests. The phase
is arbitrary. Without (4) we obtain $2C_*$ for graph tests,
and still $C_*$ if a common kernel is required to succeed for every
phase. The constant $C_*$ in the band, smooth graph and simultaneous
phase statements is sharp, already with $g(x)=|x|^2/B^2$. The lower
construction also works with the modest increase of curvature used
to pass to an actual lattice in §6.

## 2. A device for nonradial hosts

Normalize $\int K_+=1$, possible since $K(0)>0$. Then $\|K\|_1\le2$
by positivity of the integral, obtained by testing on growing boxes.
Write

$$
 J(z,h)=\mathrm{vol}(H\cap(H+(z,h))),\qquad
 F(z)=\frac{1}{N}\int K(z,h)J(z,h)\,dh ,
$$

with the vertical integral a sum in the graph model. Then $\|F\|_1\le2$
and $F$ is continuous, since $J$ is continuous and compactly supported.
Also

$$
 F(0)\le K(0),\qquad F\text{ is positive definite on }\mathbb R^d .
$$

Indeed $J$ is an autocorrelation, hence $KJ$ is positive definite
by Schur multiplication. Integrating out the last coordinate preserves
positivity. One can average its quadratic forms on the given horizontal
points times $[-T,T]$ vertically with normalization by the interval
length, then let $T$ grow to infinity. The vertical factor in that
integral tends to one on the support. Also $\int J(0,h)\,dh=N$,
by the unit mass of each vertical fiber.

The uniform probability on $H$ in (2) gives

$$
 (1+kK(0))N/k^2 < \int F(z)\,dz \le 1 . \qquad (5)
$$

For a single graph kernel working for every phase one may replace $J$
by its average over phases throughout, using (5) for each phase.
In particular, when $N\ge ck^2/L$ for fixed $c>0$, $kK(0)=O(L)$.
For $d\ge L$, radialize **the product after integrating out height**.
P §4 (5) applies to the radial average of $F$, whose Fourier transform
has $L^1$ norm $F(0)$ by positive definiteness. Thus for every fixed
$0<b<m_0$,

$$
 \left|\int_{|z|<b D} F(z)\,dz\right|\le e^{-c_b d}. \qquad (6)
$$

This does not require the nonradial absolute value of the kernel
to satisfy a small-ball estimate.

## 3. Fiber estimates

Put $t=|z|>0$, $e=z/t$, and

$$
 Q_R(t)=\frac{B^2 v_{d-1}}{2tN}
 (R^2-t^2/4)_+^{(d-1)/2}.
$$

For the band, uniformly in $h$,

$$
 J(z,h)/N\le Q_R(t). \qquad (7)
$$

In fact write the two horizontal labels as $x_\pm=y+(s\pm t/2)e$
with $y\perp e$. Set $U=g(x_-)$ and $W=g(x_+)-g(x_-)$. Then
$\partial_s W\ge2t/B^2$ by (1). The intersection length of the
vertical intervals is $w(W-h)$ for $w(v)=(1-|v|)_+$. For each
fixed $y$, integrating over $s$ gives at most $B^2/(2t)$ since
$\int w=1$. Necessarily $|y|\le\sqrt{R^2-t^2/4}$, proving (7).
For graphs averaged over phases the same weight $w$ occurs exactly.
For a fixed phase the event
$\lfloor U+W+\theta\rfloor-\lfloor U+\theta\rfloor=h$
requires $|W-h|<1$. This gives the bound $2Q_R(t)$ unconditionally.

## 4. Reduction to the relevant dimensions

Restrict to $ck^2/L\le N< k^2$ as above. Write $T=R/B=N^{1/d}$,
$v=\sqrt d\,k^{-1/d}$ and $u=\sqrt d\,D/R$. Then

$$
 \frac{u}{v}=(k^2/N)^{1/d},\qquad
 Q_R(bD)=\frac{v_{d-1}}{\sqrt d\,v_d}
 \frac{uv^2}{2bd}\left(1-\frac{b^2 u^2}{4d}\right)_+^{(d-1)/2}.
 \qquad (8)
$$

If $d<L$, split (5) at $D'=B(k/L^4)^{1/d}$. Since
$\int J(z,h)\,dh\le N$, the inner contribution is $O(L^{-3})$
by the diagonal bound. The outer one is at most

$$
 2Q_R(D')\ll \sqrt d\,(L^5/(ck^3))^{1/d}=o(1/L),
$$

using $k^{1/L}=\log k$. This is impossible. For $d\ge L$ take a fixed
$0<b<m_0$ in (6). From (5), (7) with factor two and (8),

$$
 c\le NL/k^2\le L(2Q_R(bD)+e^{-c_b d})
 \ll (L/d)uv^2 e^{-b^2u^2/12}+o(1).
$$

Since $u/v=1+o(1)$, both $u$ and $v$ stay in a compact subinterval
of $(0,\infty)$. Thus $d\log d=2\log k+O(d)$, $d\sim2L$,
$R/B\asymp d$ and $D/B\asymp\sqrt d$.

Now (8) gives $LQ_R(bD)=v^4\Phi(bv)/4+o(1)$ by Stirling's formula.
Use (7) with factor one for the band and averaged graphs, and factor
two for the unrestricted single graph. Maximizing over $v$ and
letting $b\uparrow m_0$ proves the respective claims.

## 5. Rounding at an arbitrary phase

Assume (4) and the regime just obtained. For each fixed $0<b<M$ and
$bD\le t\le MD$, we show

$$
 J(z,h)/N\le (1+o(1))Q_R(t)+O(e^{-c' d}) \qquad (9)
$$

uniformly over all such displacements, heights and phases. This suffices
for (3), since for $t>MD$ we can use $2Q_R(MD)$, which is smaller
than $Q_R(bD)$ for large enough fixed $M$, by (8).

At fixed $s$ write $y=y_s+\rho\omega$ in the perpendicular space,
where $y_s$ is the unique minimizer of $U$ on that space. It exists
by strong convexity. The contribution with $\rho<R/2$ is at most
$2R v_{d-1}(R/2)^{d-1}/N$ after normalization. For $\rho\ge R/2$,

$$
 \partial_\rho U\ge R/B^2,\qquad
 |\partial_\rho W|\le C_d t/B^2.
$$

On this ray split into intervals where $U+\theta$ runs between
consecutive integers. Include all intervals meeting $\rho\ge R/2$
and $|x_\pm|\le R$. One can extend a partial interval to a whole
one, since $U(R/2)-U(0)\ge R^2/(4B^2)>1$, using radial notation.
Every such full interval has $\rho\ge R/3$ and length $O(B^2/R)$.
Consequently $W$ changes by at most $\eta=O(C_d t/R)=o(1)$.
Also the density $\rho^{d-2}/\partial_\rho U$ with respect to $U$
varies by a factor $1+o(1)$, since the variations of its logarithm
from the two factors are $O(dB^2/R^2)$ and $O(C_d B^2/R^2)$.

On a full interval with $W$ frozen, the fraction in the $U$ variable
where the rounded difference equals $h$ is $w(W-h)$. Allowing
variation by $\eta$ increases this by at most $2\eta$, by enlarging
the interval for the fractional part of $U+\theta$ at both ends.
Replacing the frozen value by the actual $W$ costs at most another
$\eta$. If any success occurs throughout the interval we have
$|W-h|\le1+\eta$ everywhere there. Hence the integral of the indicator
on the selected portion of that interval, with the original radial
element, is bounded by the integral over the full interval of

$$
 (1+o(1))\left(w(W-h)+3\eta\,1_{\{|W-h|\le1+\eta\}}\right).
$$

All these intervals obey $|x_\pm|\le R'=R+O(B^2/R)$.
Sum the estimates, return to Cartesian variables, and integrate
over $s$ as in §3. The displayed weight has integral $1+o(1)$
in $W$. The perpendicular volume increases by at most
$\exp(O(dB^2/R^2))=1+o(1)$ since $t=o(R)$. This proves (9).

## 6. Sharpness with all radial levels present

Fix $r>0$ and one projection tuple from P §1 with parameter $m$.
Choose $0<a<r^4\Phi(mr)/2$. Take $d$ largest with $(d/r^2)^d\le k^2$,
put $N=ak^2/d$ and $R=BN^{1/d}$. We have
$d\sim2L$, $R/B\sim d/r^2$, $\sqrt d\,D/R\to r$.
Use $g(x)=|x|^2/\lambda^2$ with either $\lambda=B$ or
$\lambda=B d^{-1/d}$. Let $K_d$ be the horizontal kernel of P §2
with this $k,d$. Use the product kernel

$$
 K(z,h)=K_d(z)(1-|h|)_+ .
$$

It is nonnegative, positive definite, of integral one in either
model, and $kK(0)\le d^{-2}$. Its vertical factor is the probability
that two heights belong to the same unit interval under a uniform
shift of the partition. It remains to give a uniform bound separately
for every partition.

For a fixed shift the height bins have left endpoints $j+\sigma$,
$j\in\mathbb Z$. The possible values of $|x|^2$ in a bin are contained
in an interval of length $2\lambda^2$, whose upper endpoint is
$\lambda^2(j+\sigma+c)$ for a common $c$ equal to one in the band
and $2-\theta$ for a graph. Cap the upper endpoint at $R^2$, and write $R_j$ for
its square root in every occupied bin. Put $N_j=v_d R_j^d$.
In particular only $O(1)$ occupied indices are capped. By comparison to
the integral of $v_d s^{d/2}$ over $[0,R^2]$,

$$
 \sum_j N_j\le N\left(\frac{R^2}{(d/2+1)\lambda^2}+O(1)\right)
 =(1+o(1))N/\delta,\qquad
 \delta=d\lambda^2/(2R^2)\sim r^4/(2d).
$$

For a probability in a bin, consider its horizontal $K_d$ energy.
For $R_j\ge R/2$ this energy is at least

$$
 [\Phi(m\sqrt d\,D/R_j)-o(1)]/N_j
$$

uniformly. Indeed for this particular $K_d$ the bin conditions used
in P §2 are relative thickness $O(d^{-2})$ in the radii and
$\sqrt d\,D/R_j$ bounded above and away from zero. The estimate follows
uniformly by compactness, applying that argument to any subsequence
where the ratio converges. Thus for $R_j\ge(1-d^{-1/2})R$ it is
at least $[\Phi(mr)-o(1)]/N_j$. For the other $R_j\ge R/2$ it
is at least $c_r/N_j$ with a fixed positive constant depending
also on the tuple, and $N_j\le Ne^{-\sqrt d}$.

For $R_j<R/2$ use the uniform probability on the ball of radius
$2R/3$. Its cross energy with the horizontal probability in the
bin is exactly $1/[N(2/3)^d]$ because $K_d$ has integral one and
support of radius $O(D)<R/6$. Its own energy is at most that value.
Cauchy–Schwarz for the positive definite kernel gives the same
value as a lower bound for the energy in the bin.

There are only $O(d^2)$ occupied bins. The sum of the reciprocals
of the energy lower bounds just proved is at most

$$
 (1+o(1))N/(\delta\Phi(mr)).
$$

Multiply each bound by the squared probability mass of its bin
and sum. By Cauchy–Schwarz the result is at least
$(1-o(1))\delta\Phi(mr)/N$. Averaging over the shift proves (2)
by the choice of $a$. Taking the supremum over $a,r,m$ gives (3)
as the limiting coefficient, by P §1.

Finally use $\lambda=B d^{-1/d}$ and the lattice choice in P §3,
with horizontal minimum greater than $\lambda$ and nonzero horizontal
kernel sum at most $1+o(1)$. Choose a translate with at least $N$
points in the entire ball and lift them with the graph rule. If
$k$ lifted points have distinct nonzero ordered differences, their
total $K$ energy is at most $kK(0)+1+o(1)$, since only pairs
at equal heights contribute and the lifted differences lie in
the product of the horizontal lattice and $\mathbb Z$. This
contradicts the strict margin above. The construction therefore
gives the same asymptotic lower coefficient for the actual
circumradius question.

These arguments compare certificates on a continuous base ball.
They leave open nonconvex heights, lattice-specific improvements
and the true Sidon threshold.

## 7. Arbitrary radial layers with discrete labels

Here is a second sharp obstruction. Drop convexity and all constraints
on how the layers are ordered. Take a finite family of disjoint
measurable radial sets $A_i\subset\mathbb R^d$ of positive volume,
indexed by distinct $i\in\mathbb Z^p$, with no bound on $p$ or the
number of indices. Assume only that the squared radii within each
$A_i$ have diameter at most $B^2$. The full host and its size are

$$
 H=\bigcup_i A_i\times\{i\},\qquad V_i=|A_i|,\qquad V=\sum_i V_i.
$$

This width hypothesis is necessary up to the endpoint for a
layer to exclude collinear triples with pairwise distances at
least $B$ before any lattice is chosen. If it contains two radii
$u<v$ with $v^2-u^2\ge B^2$, take a point at the smaller radius
as midpoint and move perpendicularly to its radius by
$\pm\sqrt{v^2-u^2}$. Additional constraints may be needed to
exclude triples across different layers. The upper bound below
needs no such constraints.

**Theorem.** For the same continuous signed kernel test (2) with
counting measure on $\mathbb Z^p$, any sequence of successes satisfies

$$
 \limsup VL/k^2\le C_* .
$$

This includes arbitrarily many disconnected radial levels and
arbitrary deletions by radius. Section 6 gives sharpness with
$p=1$. The argument in §2 applies with $V$ in place of $N$
since each vertical fiber above the union of the layers has
one vertical label. In particular (5) holds with this replacement,
and (6) holds for $V\ge ck^2/L$ and $d\ge L$. The proof by
growing intervals now uses growing cubes for each fixed test.

### A bound on overlaps between layers

Write $N_u=v_d u^d$, $t=|z|>0$ and

$$
 w(u)=\min\left(1,\sqrt{V/N_u},\frac{\sqrt d\, B}{\sqrt2\, u}\right)
 \qquad(u>0).
$$

For every layer,

$$
 \int_{A_i}\frac{N_{|x|}^{-1/2}}{w(|x|)}\,dx \le 4\sqrt{V_i}. \qquad (10)
$$

Bound the maximum of the three expressions by their sum.
For the first integrate $s^{-1/2}$ over a set of length $V_i$
in the volume coordinate $s=N_{|x|}$, giving at most $2\sqrt{V_i}$.
The second contributes $V_i/\sqrt V\le\sqrt{V_i}$. For the third
use Cauchy–Schwarz and the width constraint, since

$$
 \int_{A_i}\frac{2|x|^2}{d B^2 N_{|x|}}\,dx
 =\int_{\{u>0:u e_1\in A_i\}}\frac{2u\,du}{B^2}\le1 .
$$

Moreover, if the layer contains a radius comparable to $dB$ and
$d\to\infty$, the bound in (10) improves to $(1+o(1))\sqrt{V_i}$,
uniformly with fixed comparison constants. Indeed for any radius $u$
in this layer,

$$
 V_i/N_u\le (1+o(1))dB^2/(2u^2).
$$

This follows by differentiating $v_d s^{d/2}$ in squared radius
over an interval of length $B^2$. The derivative varies by a
factor $1+O(1/d)$. Together with $V_i\le V$ this bounds the integrand in
(10) pointwise by $(1+o(1))/\sqrt{V_i}$, as desired.

Let $G_{u,v}(t)$ be the difference density of two independent
uniform points on spheres of radii $u,v$, evaluated at a vector
of length $t$, and set $W=\sqrt{uv}$. With
$c_d=\Gamma(d/2)/(\sqrt\pi\,\Gamma((d-1)/2))$, P §2 gives

$$
 G_{u,v}(t)=
 \frac{c_d W}{dt\sqrt{N_u N_v}}
 \left[p\left(1-\frac{t^2}{4W^2}p\right)\right]^{(d-3)/2},
 \qquad p=1-\frac{(u-v)^2}{t^2}
$$

when $|u-v|<t<u+v$, and we use zero elsewhere. The bracket is
at most $1-t^2/(4W^2)$ for $t\le\sqrt2 W$, by monotonicity in
$p\in[0,1]$. For larger $t$ it is at most $W^2/t^2\le1/2$
by the quadratic maximum. Also $w(u)w(v)\le w(W)^2$ by taking
the three separate bounds. Thus

$$
 G_{u,v}(t)\le\frac{N_u^{-1/2}}{w(u)}
              \frac{N_v^{-1/2}}{w(v)}\, M(t,W),
$$

where

$$
 M(t,W)=\frac{c_d W}{dt}w(W)^2
    \left(1-\min\left(\frac{t^2}{4W^2},\frac12\right)\right)^{(d-3)/2}.
$$

The overlap of two layers separated horizontally by $z$ equals
the integral of $G_{|x|,|y|}(t)$ over $A_i\times A_j$ for almost
every $z$, by radial disintegration. By (10) it is at most

$$
 16\sqrt{V_iV_j}\sup_{W>0}M(t,W). \qquad (11)
$$

For a fixed label difference $h$ one has
$\sum_{i-j=h}\sqrt{V_iV_j}\le V$ by Cauchy. Hence
$J(z,h)/V\le16\sup_{W>0}M(t,W)$ uniformly in $h$ almost everywhere.

### Optimizing the bound

Restrict to $ck^2/L\le V<k^2$ with $c>0$ fixed. For $d<L$ split
at $D'=B(k/L^4)^{1/d}$ as before. Below that radius the
contribution to (5) is $O(L^{-3})$. Above it, the two trivial
bounds $Ww(W)^2\le\min(W,dB^2/(2W))\le\sqrt d B$ give
$M(t,W)=O(B/D')=o(1/L)$. Hence $d\ge L$.

Fix $0<b<m_0$. For $t\ge bD$ put

$$
 \ell=t/D,\quad q=\sqrt d\,D/W,\quad v=\sqrt d\,B/D .
$$

Here $v$ is a dimension parameter and no longer a radius.
We have

$$
 M(t,W)\le\frac{c_d}{\sqrt d\,\ell q}
 \min\left(1,(q/v)^d,\frac{q^2 v^2}{2d}\right)
 \left(1-\min\left(\frac{\ell^2 q^2}{4d},\frac12\right)\right)^{(d-3)/2}.
 \qquad (12)
$$

Indeed $V/N_W\le k^2/N_W=(q/v)^d$.

Suppose along a subsequence $LM(t,W)$ is bounded below by
a positive constant. If $q<v/2$, (12) is $O(2^{-d}/v)$ before
multiplication by $L$, impossible since $1/v\le \log k/\sqrt d$.
If $\ell q>\sqrt{2d}$ the exponential factor similarly rules
this out, now using $q\ge v/2$. Otherwise (12) gives

$$
 LM(t,W)\ll (L/d)\frac{q v^2}{\ell}
                \exp(-\ell^2 q^2/12).
$$

As $v\le2q$ and $\ell\ge b$, this forces $q,v,\ell$ into fixed
compact subsets of $(0,\infty)$. Thus $d\sim2L$ and
$W\asymp dB$. The middle term of the minimum in (12) further
implies $q\ge(1-o(1))v$. Consequently

$$
 LM(t,W)\le \frac{q^4}4\Phi(bq)+o(1)
 \le \max_{s>0}\frac{s^4}4\Phi(bs)+o(1).
$$

To see why the factor 16 disappears, consider any pair of layers
and any displacement with $t\ge bD$ for which the integral
formula holds and the overlap times $L/\sqrt{V_iV_j}$
bounded below by a positive constant. By (10) the integral formula
then requires some two radii with $LM(t,W)$ bounded below and
$|u-v_{\rm rad}|<t$, writing $v_{\rm rad}$ for the second radius.
By the preceding argument $W\asymp dB$ and $t=O(D)=o(W)$. Thus
both layers contain radii comparable to $dB$. Use the improved
(10) on each, replacing 16 by $1+o(1)$ in (11). The subsequence
argument proves uniformly for almost every $t\ge bD$ that

$$
 L J(z,h)/V\le\max_{s>0}s^4\Phi(bs)/4+o(1) .
$$

Use (6) below $bD$ and the unit positive integral above it in (5).
Letting $b\uparrow m_0$ concludes the proof.

[Finite checks](experiments/height.py) cover phase averages and
sphere identities, with separate numerical illustrations of the
asymptotics.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
