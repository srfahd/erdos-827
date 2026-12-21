# Projection kernels and distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $n_k$ be the least number of planar points in general position
forcing a subset of size $k$ whose unordered triples have pairwise
distinct circumradii. General position excludes collinear triples
and concyclic quadruples. Write $L=\log k/\log\log k$ with natural
logarithms. We prove the following partial result for
[Erdős 827](https://erdosproblemaday.com/problem/827).

**Theorem.** With $m_0=\sqrt{2e/\pi}$,

$$
 \liminf_{k\to\infty}\frac{n_k L}{k^2}
 \ge \frac{(6/e)^{3/2}}{2\sqrt\pi\, m_0^4}
 =\frac{(6\pi/e)^{3/2}}{8e^2}
 =0.308909319651716\ldots . \qquad (1)
$$

Sections 1–3 prove this inequality. Sections 4–5 give a matching
limit for continuous energy tests and a semidefinite relaxation on random shells. The
asymptotic order of $n_k$ remains open.

The parallelogram construction and the projection to the plane
are due to [SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).
[Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
obtained this order of lower bound with a lattice shell.
Our previous [angular kernel](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/angular.md) gave $0.30436538\ldots$.
Here we combine the ball transform of
[Cohn and Zhao](https://arxiv.org/pdf/1212.5966#page=9)
with the projection construction from Chapter 2 of OpenAI,
[Ten Advances in Mathematics and Theoretical Computer Science](https://cdn.openai.com/pdf/ten-proofs-oai.pdf)
(TA). The key point is that a bound on the **mean** cosine suffices.
We use the short lattice selection of
[Fernando Moreno Ruiz, §2](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex).
Our converse uses a different result from TA, Chapter 1.

## 1. Spherical kernels from projections

In dimension $d$ let $\tau$ be the cosine distribution of two
independent uniform unit vectors. For fixed constants $A\ge1$ and
$0<s<1$ from the construction below we obtain continuous functions
$g_d$ on $[-1,1]$ for all sufficiently large $d$. The kernel
$g_d(u\cdot v)$ on the sphere is positive semidefinite and

$$
 g_d\ge0,\quad \int g_d\,d\tau=1,\quad
 g_d(1)\le C_d,\quad C_d^{1/d}\to A,\quad
 \int t g_d(t)\,d\tau(t)\ge s-o(1). \qquad (2)
$$

Moreover $m=A\sqrt{2-2s}$ can be made arbitrarily close to $m_0$.

Here are the precise inputs from TA, Chapter 2. Choose a fixed
hierarchy level $j$ and a fixed strictly interlacing tuple
$(\mathbf a,\mathbf b)$ in
[(82)](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=62)
with a positive first coordinate. In the notation there put

$$
 A=2^{\Phi_j(\mathbf a,\mathbf b)},\qquad
 s=2\Gamma_j(\mathbf a,\mathbf b).
$$

The formula for the positive residues summing to one gives
$0<s<1$. Use the finite truncations of §7.1 with their dimension
parameter $n=d$. For each unit vector $u$ take the orthogonal
projection $P_u$ of common rank $p$ in ambient dimension $D_0$
in the [proof of Theorem 4.2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=53).
With $\Lambda$ the largest weighted adjacency eigenvalue, put
$C_d=D_0/p$. By [Lemma 7.2 and (86)–(88)](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=63)
we have $\liminf\Lambda\ge s$ and $C_d^{1/d}\to A$.
All stable dimension requirements hold eventually with $j$ fixed.
The projections in that proof only require a positive eigenvalue,
so one can take a comparison threshold strictly below $s$ there.

By rotation equivariance the overlap

$$
 g^*(u\cdot v)=\mathrm{tr}(P_u P_v)=\|P_u P_v\|_{\mathrm{HS}}^2
$$

is continuous and nonnegative. It is positive semidefinite as
a Gram kernel of matrices in the Hilbert–Schmidt inner product.
For uniform $u$ its integral $I$ in the cosine variable is
$\|\mathbb E P_u\|_{\mathrm{HS}}^2\ge p^2/D_0$ by trace
Cauchy–Schwarz. Thus $g_d=g^*/I$ has $g_d(1)=p/I\le C_d$.
By the [residual Gram identity (53)](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=51),
$(t-\Lambda)g^*(t)$ is also positive semidefinite. Integration on
the product of spheres gives $\int t g_d\,d\tau\ge\Lambda$.

Finally [equations (93), (95)](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=69)
and [Theorem 8.3](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=72)
give, over fixed finite tuples,

$$
 \sup\log_2(2/m)=
 \sup\left(\tfrac12\log_2(2/(1-s))-\log_2 A\right)
 =\tfrac12\log_2(2\pi/e).
$$

So $\inf m=m_0$. We take the limit over tuples only after the
large-$k$ limit.

## 2. From the mean cosine to a uniform energy bound

Write $v_d$ for the volume of the Euclidean unit ball. Fix $a,r>0$.
Put $N=ak^2$, and take the largest integer $d$ with $(d/r^2)^d\le N$.
Define

$$
 B=v_d^{-1/d},\quad D=B k^{1/d},\quad R=B N^{1/d},
 \quad \lambda=B d^{-1/d},\quad
 H=\{x:R^2-\lambda^2<|x|^2\le R^2\}.
$$

Comparing $d$ with $d+1$ gives $d\sim 2L$,
$N^{1/d}\sim d/r^2$, $\sqrt d\,D/R\to r$. Thus

$$
 V=\mathrm{vol}(H)=N\left[1-(1-\lambda^2/R^2)^{d/2}\right]
 \sim Nr^4/(2d).
$$

Let $\chi$ be the indicator of the ball of volume $M=kd^2 C_d$
and radius $U$. Then $U/D\to A$. Write $\omega(x)=x/|x|$,
with arbitrary unit value at zero. Use the transform

$$
 K(x-y)=M^{-2}\int \chi(x-z)\chi(y-z)
 g_d(\omega(x-z)\cdot\omega(y-z))\,dz .
$$

This is a nonnegative radial positive semidefinite kernel by
integration. It is continuous by dominated convergence at fixed $d$,
supported on the ball of radius $2U$ and $kK(0)\le d^{-2}$.
It is the density of the difference $Z$ of two uniform ball points
whose joint law is weighted by $g_d$ of their cosine. This follows
by a change of variables, and (2) gives total mass one.
Their radii are still independent with first and second moments
$Ud/(d+1)$ and $U^2d/(d+2)$, independent of the cosine. Therefore

$$
 \mathbb E\frac{|Z|^2}{D^2}
 =2(U/D)^2\left[\frac d{d+2}
 -\left(\frac d{d+1}\right)^2\int t g_d(t)\,d\tau(t)\right]
 \le m^2+o(1).
$$

For every probability measure $\mu$ on $H$ we claim uniformly

$$
 N\iint K(x-y)\,d\mu(x)\,d\mu(y)\ge\Phi(mr)-o(1),
 \qquad \Phi(t)=\frac{e^{-t^2/8}}{\sqrt{2\pi}\,t}. \qquad (3)
$$

Averaging $\mu$ over rotations only decreases the energy. Indeed
the difference of $\mu$ and its average has nonnegative energy
by approximation with finite sums on the compact closed shell,
and the cross term equals the energy of the average by invariance.
The average is a mixture of uniform sphere measures.

For radii $u,v$ in the shell put $z=(u^2+v^2-t^2)/(2uv)$. By
changing variables in the cosine density, the Lebesgue density
of the difference of two independent uniform sphere points at a
vector of length $|u-v|<t<u+v$ is

$$
 G_{u,v}(t)=\frac{c_d}{dv_d\,uv\,t^{d-2}}(1-z^2)^{(d-3)/2},
 \qquad c_d=\frac{\Gamma(d/2)}{\sqrt\pi\,\Gamma((d-1)/2)} .
$$

Uniformly for $1/2\le t/D\le3A$ we have $NG_{u,v}(t)=\Phi(rt/D)+o(1)$.
Indeed $u/R,v/R=1+O(d^{-2})$ and

$$
 1-z^2=\frac{t^2}{uv}\left(1-\frac{(u-v)^2}{t^2}\right)
 \frac{(u+v)^2-t^2}{4uv}
 =\frac{t^2}{uv}\left(1-\frac{t^2}{4R^2}+O(d^{-3})\right).
$$

The bracket to power $(d-3)/2$ gives $\exp(-dt^2/(8R^2))+o(1)$,
and the other factors in $NG_{u,v}$ give $(1+o(1))c_dR/(dt)$,
where $c_d\sim\sqrt{d/(2\pi)}$.

Now $f(x)=\Phi(r\sqrt{x})$ is decreasing and convex for $x>0$.
Use its affine tangent minorant at $m^2$. The omitted ball
$|Z|<D/2$ has probability at most $2^{-d}/d^2$ since $K\le K(0)$,
and $2U\le 3AD$ eventually. The tangent is bounded on $[0,9A^2]$.
Integrating the minorant against $K$ on the indicated annulus
and using nonnegativity elsewhere bounds the energy times $N$
from below by

$$
 f(m^2)+ f'(m^2)\left(\mathbb E|Z|^2/D^2-m^2\right)-o(1)
 \ge f(m^2)-o(1).
$$

This proves (3) without assuming concentration of the cosine.

## 3. Lattice selection and projection

Fix $a<\Phi(mr)$. Use the following argument from Moreno Ruiz for
the kernel of §2. Choose a uniform nonzero $c\in\mathbb F_p^d$
for a large prime $p$. The lattice
$\mathcal L=p^{-1/d}\{z\in\mathbb Z^d:c\cdot z=0\bmod p\}$
has covolume one. For $W=K+1_{\{|x|\le\lambda\}}$, with $k,d$ fixed,

$$
 \mathbb E\sum_{0\ne w\in\mathcal L} W(w)
 =\frac{p^{d-1}-1}{p^d-1}\sum_{0\ne z\in\mathbb Z^d} W(z/p^{1/d})
 \longrightarrow 1+1/d .
$$

Indeed every contributing nonzero numerator is nonzero modulo $p$
for large $p$ by compact support. The last step is a Riemann sum.
Select a lattice with sum at most $1+2/d<2$. The vectors $w,-w$
exclude any nonzero vector of length at most $\lambda$. Some
translate meets $H$ in a set $X$ of at least $V$ points by averaging
over a fundamental domain. No three are collinear. Otherwise for
$y=(1-t)x+tz$, $0<t<1$, and distinct $x,y,z\in X$,

$$
 \lambda^2< |x-y||z-y|
 =(1-t)|x|^2+t|z|^2-|y|^2<\lambda^2 .
$$

If $S\subseteq X$ of size $k$ has distinct nonzero ordered
differences, apply (3) to its uniform probability measure. Then

$$
 \frac{\Phi(mr)-o(1)}a\le
 \sum_{x,y\in S} K(x-y)
 \le kK(0)+\sum_{0\ne w\in\mathcal L} K(w)\le 1+o(1),
$$

a contradiction. A repeated nonzero ordered difference gives a
nondegenerate parallelogram because three points cannot be collinear.

A generic linear projection to the plane is injective and preserves
noncollinearity for this finite set. Every pair and triple exclusion
follows by avoiding a nonzero polynomial. For four affinely independent
points we can prescribe images of their three differences from one
of them, so the circle determinant is also a nonzero polynomial.
For four coplanar points write them after translation as
$0,u,v,\alpha u+\beta v$ with $\alpha\beta\ne0$. Taking $u,v$ to
the coordinate vectors, the determinant with columns $1,x,y,Q(x,y)$
has a nonzero coefficient of the mixed term of the quadratic form
$Q$. Some positive definite $Q$ therefore works, and it is realized
by a planar linear change of coordinates. This proves all exclusions
simultaneously. Parallelograms persist and their two triangles along
a diagonal have equal circumradii by a half-turn.

Thus $n_k>|X|\ge V$. Since $VL/k^2\to ar^4/4$, let $a$ increase
to $\Phi(mr)$, maximize $r^4\Phi(mr)/4$ at $r=\sqrt{12}/m$, and
let $m$ approach $m_0$. This proves (1).

## 4. A matching limit for continuous energy tests

Allow any nonzero continuous integrable real function $K$ on
$\mathbb R^d$ for which $K(x-y)$ is symmetric positive semidefinite.
It can have either sign and need not be radial. Put $K_+=\max(K,0)$.
For fixed $r,a$ and the shells above,

$$
 \sup_K
 \frac{\inf_{\mu}\,N\iint K(x-y)\,d\mu(x)\,d\mu(y)}
 {kK(0)+\int K_+}
 =\Phi(m_0r)+o(1), \qquad (4)
$$

where $\mu$ ranges over probability measures on $H$. Sections 1–2
give the lower bound. We now prove the upper bound.

**A small-ball estimate.** Suppose $K$ is real, continuous and radial,
with $\|K\|_1$ and $k\|\widehat K\|_1$ bounded by a fixed polynomial in $d$. For any fixed
$0<\epsilon<m_0$ and all sufficiently large $d$,

$$
 \int_{|z|<(m_0-\epsilon)D}|K(z)|\,dz\le e^{-c_\epsilon d}.
 \qquad (5)
$$

Use $\widehat K(\xi)=\int e^{-2\pi i x\cdot\xi}K(x)\,dx$.
By Bochner's theorem and integrability, in the positive semidefinite case
$\widehat K$ is nonnegative of integral $K(0)$. For (5) alone
we need no such positivity. In general $F(x)=kK(k^{1/d}x)$ and $\widehat F$
both have polynomially bounded $L^1$ norms, with
$|F(0)|\le\|\widehat F\|_1$ by Fourier inversion.

By [TA, Chapter 1, Proposition 3.1](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=9),
for each fixed $0<c<1/\pi$, real radial Schwartz functions $g$ with
$\widehat g=\pm g$ and $g(0)=0$ satisfy

$$
 \int_{|x|<c\sqrt d}|g(x)|\,dx
 \le C_c e^{-\gamma_c d}\|g\|_1 .
$$

This extends to real radial integrable eigenfunctions whose
continuous representatives vanish at zero. For fixed $d$ convolve $g$ with a Gaussian
approximate identity and multiply by $e^{-\pi\eta |x|^2}$ with
$\eta\downarrow0$. These Schwartz approximants converge in $L^1$
on both sides of the transform, by the approximate identity property
and dominated convergence. Project each to its prescribed eigenspace
by half the sum or difference with its transform. Convergence is
also uniform by Fourier inversion. Subtract the value at zero times
$G=e^{-\pi|x|^2}$ for the plus sign or $G-2H_1$ for the minus sign,
where $H_1=(2\pi|x|^2/d)G$. Indeed $\widehat H_1=G-H_1$.
This restores the zero at the origin and permits passage to the limit.

Put $h=F-F(0)G-(\int F-F(0))H_1$. Then $h(0)=\int h=0$.
Apply the estimate to $h+\widehat h$ and $h-\widehat h$ and average.
Both norms are polynomially bounded. The Gaussian corrections also
have exponentially small mass in this ball. For a random vector of
density $G$, $2\pi |x|^2$ has the chi-squared distribution with $d$
degrees of freedom and $2\pi c^2<1$, so the exponential Markov bound
applies. Finally $B/\sqrt d\to1/\sqrt{2\pi e}$ by Stirling,
and $m_0/\sqrt{2\pi e}=1/\pi$. Choose $c<1/\pi$ with
$(m_0-\epsilon)B<c\sqrt d$ eventually and scale back to get (5).

**Applying the estimate.** Normalize $\int K_+=1$, possible since
$K(0)>0$. As $\int K=\widehat K(0)\ge0$ we have $\|K\|_1\le 2$.
For $kK(0)>d^2$ use uniform volume on $H$. Its difference density
is at most $1/V$, giving a ratio at most $N/(Vd^2)=o(1)$.
Otherwise use uniform probability on the outer sphere. Its energy
is unchanged by radializing $K$, which preserves the diagonal,
does not increase the positive integral, and preserves positivity
as a kernel. At $0<t<2R$ the exact density from §2 is

$$
 NG_{R,R}(t)=\frac{c_d R}{d t}
 \left(1-\frac{t^2}{4R^2}\right)^{(d-3)/2}.
$$

Below $D/2$, the contribution is $O_r(2^{-d} k K(0))$ by
$|K|\le K(0)$ and polar integration of $D/t$. Between $D/2$
and $(m_0-\epsilon)D$ use (5) with small fixed $\epsilon$.
Above this range the decreasing density and the positive integral
give at most $\Phi((m_0-\epsilon)r)+o(1)$. Send $\epsilon$ to
zero. This proves (4).

The same constant in (1) bounds the volume coefficient in this
test even for varying dimensions $d\ge3$, outer radii and squared
shell thicknesses at most $B^2$. More precisely, if $k^2$ times the
infimum of the energy exceeds $kK(0)+\int K_+$, then
$\limsup VL/k^2$ is at most the right side of (1). Apply the
[last section of the Nash note](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/nash.md) with $m=m_0$.
For clarity, that argument uses only the volume bound, the sphere
density, $K\le K(0)$, unit mass and the exponential estimate there.
After the above normalization, replace all upper integrals by
their positive parts, keep $\int K_+\le1$ after radialization
and use (5) instead of the heat estimate for $d\ge L$. The volume
bound first implies $kK(0)=O(L)$ whenever $V\gg k^2/L$,
so the polynomial hypothesis for (5) holds in this range. Smaller
dimensions use only the diagonal bound and the unit positive integral.

## 5. A transition for a semidefinite relaxation

Consider the same fixed $a,r$ and the same parameters as §2
except $\lambda=(1-d^{-1/2})B$. Take the random coset model of the
[translation note](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/barrier.md). Thus $p$ is prime,
$q=p^{1/d}\asymp d^3$, $c\in\mathbb F_p^d$ and $b\in\mathbb F_p$
are independent uniform, and

$$
 \mathcal L_i=\{z/q:z\in\mathbb Z^d,\ c\cdot z=i\bmod p\}.
$$

Let $X$ be $H\cap\mathcal L_b$ after any deletions up to a
prescribed $o(V)$ budget, and put $n=|X|$. Write $\mathbf1$
for the all-ones vector indexed by $X$. Consider a nonnegative
vector $f$ with $\mathbf1^T f=k$ and a real symmetric matrix $Y$
satisfying

$$
 \begin{aligned}
 Y-ff^T&\succeq 0, &Y_{xx}&=f_x, &Y\mathbf1&=k f,\\
 Y_{xy}&\ge0, &\sum_{x-y=w}Y_{xy}&\le1
 &&(0\ne w\in X-X).
 \end{aligned} \qquad (6)
$$

The first inequality denotes positive semidefiniteness. An indicator
of a $k$-element subset with distinct nonzero ordered differences
satisfies these constraints with $Y=ff^T$. The constraints are
linear and semidefinite in $Y,f$ by the Schur complement.

**Proposition.** With probability tending to one $n\sim V$ and,
uniformly for the permitted deletions, the following hold.

* If $a<\Phi(m_0r)$ there is no solution to (6).
* If $a>\Phi(m_0r)$ there is a solution with $f=k\mathbf1/n$.

The assertion above the transition is fractional. It does not
give an actual subset with distinct differences.

**The infeasible side.** The kernel of §2 works after smoothing. Let
$\rho$ be uniform probability density on the ball of radius $B$
and put $K'=K*\rho*\rho$. It is still nonnegative and positive
semidefinite, $K'(0)\le K(0)$ and its support radius grows by at
most $2B=o(D)$. Adding the two independent centered shifts increases
the second moment by at most $2B^2=o(D^2)$. The proof of (3) thus
applies unchanged, also with the present $\lambda$.

We have with high probability
$\sum_{0\ne w\in\mathcal L_0} K'(w)\le1+o(1)$.
Indeed for every translate of $\rho$ its grid sum divided by $p$
is at most $(1+\sqrt d/(2qB))^d=1+o(1)$ by covering with grid
cubes. Integrating gives the same bound for $K'$ and hence for
the expected nonzero lattice sum. Every contributing nonzero
numerator is nonzero modulo $p$ since the support lies in the ball
of radius $2R$ and $4qR<p$. Two events of lattice membership
are independent unless the numerator rows are proportional modulo
$p$. A single nonzero coordinate bounds the number of such partners
per row by $O(qR+1)$, because all coordinates lie in intervals of
length below $p$. Bounding each joint probability by $1/p$ and
each partner weight by $K'(0)$ gives variance
$O((qR+1)K'(0))=o(1)$.

Take a tuple with $a<\Phi(mr)$. Apply (3) to $f/k$ and put
$A_{xy}=K'(x-y)$. The trace inner product of two positive
semidefinite matrices is nonnegative, so (6) gives

$$
 \frac{\Phi(mr)-o(1)}a\le f^TAf
 \le\langle A,Y\rangle
 \le kK'(0)+\sum_{0\ne w\in\mathcal L_0}K'(w)
 \le1+o(1).
$$

This contradiction holds simultaneously after all deletions.

**Inputs for the feasible side.** Work on the simultaneous high
probability event of [the translation note](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/barrier.md), equations
(3)–(5) and the construction of $Q$ there. In that notation
$T\sim d/r^2$, $P\sim r^4/(2d)$ and
$d\sim2L=o(\log k/\sqrt{\log\log k})$. We record what is used.

* We have $n\sim V$, $N/n=O(d)$, and
  $|\mathcal L_0\cap B(0,D/2)|\le 1+k\exp(-d^{3/4}/2)$ for large
  $d$. There is a measurable set $Q$ of volume $1-o(1)$ in the
  ball of radius $3B$ with disjoint $\mathcal L_0$ translates
  up to null sets.
* Outside at most $k^{o(1)}$ exceptional $w\in X-X$, for every
  fixed $b_0\ge1/2$ and $|w|\ge b_0D$ we have

$$
 \frac{N}{n^2}\#\{(x,y)\in X^2:x-y=w\}
 \le \Phi(rb_0)+o(1). \qquad (7)
$$

Indeed the majorant in (3) there decreases in $|w|$, has factor
$A_d\to1$ and the error in (4) there tends to zero. The exceptional set can be
chosen before the deletions because counts only decrease and the
normalization changes by a factor $1+o(1)$.

**Separation.** Fix $f=k\mathbf1/n$. Suppose (6) fails. The
symmetric matrices with the stated diagonal, entrywise nonnegativity
and difference constraints form a compact convex set containing
$\mathrm{diag}(f)$.
It misses the closed convex set
$\{ff^T+Z: Z\succeq0,\ Z\mathbf1=0\}$. By strict separation there
is a symmetric matrix $M$ with smaller supremum on the first set
than infimum on the second, for the trace inner product.
Finiteness on the lower side requires $P_0 M P_0\succeq0$ for
$P_0=I-\mathbf1\mathbf1^T/n$, by testing nonnegative multiples of
$vv^T$ for $v\perp\mathbf1$. Thus the infimum is $f^TMf$.
The supremum is obtained independently on each pair of opposite
differences by using maximizing entries and their transposes,
or zero if the maximum is negative. Hence

$$
 k^2\delta>
 \frac{k}{n}\sum_x M_{xx}+
 \sum_{0\ne w\in X-X}\max_{x-y=w}(M_{xy})_+,
 \qquad \delta=\frac{\mathbf1^TM\mathbf1}{n^2}. \qquad (8)
$$

Write the centered matrix $P_0 M P_0$ as a Gram matrix of
vectors $v_x$ with $\sum v_x=0$. With
$\beta=M\mathbf1/n-\delta\mathbf1$ we have

$$
 M_{xy}=\delta+\beta_x+\beta_y+\langle v_x,v_y\rangle,
 \qquad \sum_x\beta_x=0.
$$

The average diagonal is $\delta+\sum\|v_x\|^2/n$, so (8) implies
$k(k-1)\delta>0$. Normalize the positive right hand side of (8)
to one. Then $0<\delta\le1/k$ and $\sum\|v_x\|^2\le n/k$.
All differences within one row off the diagonal are distinct,
so their entries sum to at most one. That is,

$$
 (n-1)\delta+(n-2)\beta_x-\|v_x\|^2\le1.
$$

Summing over positive $\beta_x$ gives
$\|\beta\|_1=2\sum_{\beta_x>0}\beta_x\le2(n+n/k)/(n-2)=O(1)$.

**Smoothing the separating matrix.** Define the signed weights

$$
 j(w)=\frac{N}{n^2}\sum_{x-y=w} M_{xy}.
$$

For any given shift, each index appears at most once on each
side. By Cauchy–Schwarz the sum of absolute matrix entries there
is at most $n\delta+2\|\beta\|_1+\sum\|v_x\|^2=O(n/k)$.
So $|j(w)|=O(d/k)$. The short and exceptional vectors, including
zero, contribute $o(1)$ in absolute sum. On the rest,
$\sum j_+\le\Phi(r/2)+o(1)$ by (7) and the normalized budget.
Since $\sum j=N\delta>a$, we have $\sum |j|=O(1)$.

Put $\psi=1_Q*1_{-Q}/|Q|^2$, where $|Q|$ is volume, and
$T(x)=\sum_w j(w)\psi(x-w)$. We have $\|T\|_1=O(1)$.
Although $M$ need not be positive semidefinite, we claim

$$
 \|\widehat T\|_1\le\frac{N}{n^2|Q|}
 \left(n\delta+2\sqrt n\,\|\beta\|_2+\sum_x\|v_x\|^2\right)
 =O(d^{3/2}/k).
$$

Indeed the functions $e_x(\xi)=e^{-2\pi i x\cdot\xi}$ for
$x\in X$ are orthogonal with squared norm $1/|Q|$ in the measure
$\widehat\psi(\xi)\,d\xi$ by disjoint translates and Fourier
inversion. Indeed $\widehat\psi=|\widehat{1_Q}|^2/|Q|^2$
is integrable by Plancherel. In the Fourier sum $\sum_{x,y}M_{xy}e_x\overline{e_y}$
the constant and Gram terms give $\delta|\sum e_x|^2$ and
$\|\sum v_x e_x\|^2$. Apply Cauchy–Schwarz to the two cross terms
using $\sum\beta_x e_x$ and $\sum e_x$. This proves the claim
since $n\asymp k^2/d$.

Apply (5) to the radialization of $T$, which contracts both norms
and preserves integration against radial functions.
Fix small $\epsilon>0$ and take a Lipschitz function $\chi$ valued
in $[0,1]$, equal to one up to $m_0-2\epsilon$ and zero from
$m_0-\epsilon$ onwards. We obtain

$$
 \sum_w j(w)\chi(|w|/D)
 =\int T(x)\chi(|x|/D)\,dx+O_\epsilon(B/D)=o(1).
$$

The error follows from the support of $\psi$ in the ball of radius
$6B$ and the absolute sum bound. The complementary weighted sum
is at most $\Phi(r(m_0-2\epsilon))+o(1)$ by dropping negative terms,
using (7) and the budget, and treating exceptional vectors by
the preceding $o(1)$ estimate. Choose $\epsilon$ so small that
this limit is below $a$. This contradicts $\sum j>a$ and proves
the feasible side of the proposition.

**Scope.** These optimality statements concern the specified tests.
They leave open stronger combinatorial obstructions, different
lattices and different point configurations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
