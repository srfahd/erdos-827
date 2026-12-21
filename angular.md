# An angular kernel for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

For [Erdős 827](https://erdosproblemaday.com/problem/827), let $n_k$
be the least number of real planar points, no three collinear and
no four concyclic, forcing a subset of size $k$ whose unordered triples
have pairwise distinct circumradii. Use natural logarithms and write
$L=\log k/\log\log k$.

**Theorem.** For any fixed $\alpha>0$ put

$$
 H_\alpha=(1+\alpha)\log(1+\alpha)-\alpha\log\alpha,\qquad
 s=\frac{2\sqrt{\alpha(1+\alpha)}}{1+2\alpha},
 \qquad m=e^{H_\alpha}\sqrt{2-2s}.
$$

Then

$$
 \liminf_{k\to\infty}\frac{n_k L}{k^2}
 \ \ge\ \frac{(6/e)^{3/2}}{2\sqrt\pi\, m^4}.
$$

For $\alpha=0.061176$ the right side is $0.304365383865\ldots$,
improving the [Fourier bound](https://github.com/srfahd/erdos-827/blob/ab679b077b64d88e20b0f55b07e702f94af8473d/frequency.md) $0.2710954794\ldots$.

The parallelogram obstruction and generic projection are due to
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).
The order of growth and lattice shell construction are due to
[Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
We use the integral transform in
[Cohn and Zhao, proof of Theorem 3.4](https://arxiv.org/pdf/1212.5966#page=9)
and the same entropy and angle parameters as the Kabatyanskii–Levenshtein
bound in their §2. Here the spherical input is a nonnegative square.
It weights the directions of two shifts so that their cosine approaches
$s$. The resulting difference has length close to $mD$ with
$m=1.3203718015\ldots<e/2$ at the stated parameter. This passes the
[barrier for nonnegative Fourier roots](https://github.com/srfahd/erdos-827/blob/ab679b077b64d88e20b0f55b07e702f94af8473d/nash.md).

## 1. Concentrating an angular weight

Use probability surface measure on $S^{d-1}$, $d\ge3$, and let $\tau$
be the law of the cosine of two independent uniform directions.
There are polynomials $g_d$ such that $g_d(u\cdot v)$ is a positive
semidefinite kernel on the sphere and

$$
 g_d\ge0,\quad \int g_d\,d\tau=1,\quad
 g_d(1)^{1/d}\longrightarrow e^{H_\alpha},\quad
 \int (t-s)^2g_d(t)\,d\tau(t)\longrightarrow0. \qquad (1)
$$

To see this, let $V_j$ consist of restrictions to the sphere of
polynomials of degree at most $j$ and let $W_j=V_j\ominus V_{j-1}$,
where $V_{-1}=0$. Its dimension is

$$
 h_j=\binom{d+j-1}{j}-\binom{d+j-3}{j-2}
     =\frac{(2j+d-2)(j+d-3)!}{j!(d-2)!},
$$

using zero for a negative lower index. In fact the kernel of restriction
consists of multiples of $|x|^2-1$. Division in the last variable leaves
a remainder linear in that variable, and evaluating on the two sheets
above the open unit ball in $\mathbb R^{d-1}$ makes both coefficients
vanish. Subtract the dimensions for successive degrees.

Take an orthonormal real basis $Y_i$ of $W_j$. The kernel
$\sum_iY_i(u)Y_i(v)$ is invariant under simultaneous rotations and
reflections, by independence of basis. Its diagonal is constant $h_j$
by integration. It is a polynomial in $u\cdot v$ of degree at most $j$.
Indeed, set $u=e_1$ and $v=(t,\sqrt{1-t^2},0,\ldots,0)$ and average
over both signs of the second coordinate. Write the kernel as
$\sqrt{h_j}\,p_j(u\cdot v)$. Thus $p_j(1)=\sqrt{h_j}$ and $p_j$ is
positive semidefinite on the sphere. Integrating in $v$ gives an
orthonormal polynomial sequence in $L^2(\tau)$.

The recurrence is

$$
 t p_j=b_jp_{j+1}+b_{j-1}p_{j-1},\qquad
 b_j=\sqrt{\frac{(j+1)(j+d-2)}{(2j+d-2)(2j+d)}},
 \qquad b_{-1}p_{-1}=0 .
$$

Orthogonality, symmetry of $\tau$ and self-adjointness of multiplication
by $t$ give the form of the recurrence. The coefficients are determined
successively at $t=1$. The displayed values work since the two terms
there, divided by $\sqrt{h_j}$, are $(j+d-2)/(2j+d-2)$ and
$j/(2j+d-2)$.

Set $l=\lfloor\alpha d\rfloor$, $w=\lceil\sqrt d\rceil$ and take

$$
 Q=\frac1{\sqrt w}\sum_{j=l}^{l+w-1}p_j,\qquad g_d=Q^2 .
$$

The sum is positive semidefinite and so is its pointwise square,
using tensor squares of the representing vectors. Orthonormality gives
$\int g_d\,d\tau=1$. Uniformly on the band,
$\log h_j=dH_\alpha+o(d)$ by Stirling's formula and $b_j=s/2+o(1)$.
Hence $Q(1)^2=\exp(dH_\alpha+o(d))$. In $(t-s)Q$ each interior
coefficient is $o(1/\sqrt w)$ and the at most four boundary coefficients
are $O(1/\sqrt w)$. Its squared norm tends to zero, proving (1).

## 2. A positive semidefinite kernel in space

Let $v_d$ be the volume of the Euclidean unit ball and put
$B=v_d^{-1/d}$, $D=B k^{1/d}$. Choose $U$ by

$$
 M=v_d U^d=k d^2g_d(1),\qquad U/D\to e^{H_\alpha}.
$$

Write $\chi$ for the indicator of the ball of radius $U$ and
$\omega(u)=u/|u|$ away from zero, with any unit vector at zero.
Apply the Cohn–Zhao transform

$$
 K(x-y)=M^{-2}\int_{\mathbb R^d}
 \chi(x-z)\chi(y-z)
 g_d\big(\omega(x-z)\cdot\omega(y-z)\big)\,dz .
$$

The kernel is radial, nonnegative, supported on $|x-y|\le2U$ and
positive semidefinite by integration of positive semidefinite kernels.
It is continuous by dominated convergence at fixed $d$ and
$K(0)=g_d(1)/M=1/(kd^2)$.

For any bounded measurable $F$,

$$
 \int F(z)K(z)\,dz
 =M^{-2}\iint F(u-v)\chi(u)\chi(v)
  g_d(\omega(u)\cdot\omega(v))\,du\,dv.
$$

This is a probability law by (1). Under it the two radii are
independent with the original ball distribution, so each divided by
$U$ tends to one in probability. The angular cosine has law
$g_d\,d\tau$ and tends to $s$ in probability. By the cosine rule,

$$
 \int_{\{z:\,||z|/D-m|>\epsilon\}} K(z)\,dz=o(1)
 \quad\text{for every fixed }\epsilon>0. \qquad (2)
$$

## 3. Uniform energy on a thin shell

Fix $r>0$ and $a>0$. Write
$\Phi(x)=e^{-x^2/8}/(\sqrt{2\pi}\,x)$. Put $N=ak^2$, take the largest
integer $d$ satisfying $(d/r^2)^d\le N$, and put

$$
 R=BN^{1/d},\quad \lambda=(1-d^{-1/2})B,\qquad
 H=\{x:R^2-\lambda^2<|x|^2\le R^2\}.
$$

As in [the Fourier bound](https://github.com/srfahd/erdos-827/blob/ab679b077b64d88e20b0f55b07e702f94af8473d/frequency.md), maximality gives
$d\sim 2L$, $N^{1/d}\sim d/r^2$, $\sqrt d\,D/R\to r$ and

$$
 V=|H|_{\mathrm{vol}}=N(1-(1-\lambda^2/R^2)^{d/2})
 \sim \frac{Nr^4}{2d}.
$$

For every probability measure $\mu$ with $\mu(H)=1$ we have

$$
 N\iint K(x-y)\,d\mu(x)\,d\mu(y)\ \ge\ \Phi(mr)-o(1). \qquad (3)
$$

Indeed, averaging $\mu$ over rotations only decreases the energy.
Positive semidefiniteness gives nonnegative energy for signed measures
by approximation with finite sums on the compact closed shell. Apply
this to the difference between $\mu$ and its rotation average, using
radiality to identify the cross term with the averaged energy.

The averaged measure is a mixture of uniform sphere measures.
For radii $u,v$ in the shell, let $G_{u,v}(t)$ be the Lebesgue density
of the difference of independent uniform sphere points at a vector
of length $t$. For $|u-v|<t<u+v$, setting $z=(u^2+v^2-t^2)/(2uv)$
and changing variables from the cosine law gives

$$
 G_{u,v}(t)=
 \frac{c_d}{dv_d\,uv\, t^{d-2}}(1-z^2)^{(d-3)/2},
 \qquad c_d=\frac{\Gamma(d/2)}{\sqrt\pi\,\Gamma((d-1)/2)} .
$$

Uniformly for $m/2\le t/D\le 2m$ and the indicated radii,

$$
 NG_{u,v}(t)=\Phi(rt/D)+o(1).
$$

Indeed $u/R,v/R=1+O(d^{-2})$ and

$$
 1-z^2=\frac{t^2}{uv}
 \left(1-\frac{(u-v)^2}{t^2}\right)
 \frac{(u+v)^2-t^2}{4uv}
 =\frac{t^2}{uv}\left(1-\frac{t^2}{4R^2}+O(d^{-3})\right).
$$

The power of the bracket gives $\exp(-dt^2/(8R^2))+o(1)$ and
the remaining factors give $(1+o(1))c_dR/(dt)$, with
$c_d\sim\sqrt{d/(2\pi)}$. Integrate against $K$ on this annulus
and apply (2) and continuity of $\Phi$. Contributions elsewhere
are nonnegative. This proves (3).

## 4. A single lattice for all subsets

Now require $a<\Phi(mr)$. For each $k$ take a prime $p$ so large that $q=p^{1/d}\ge d^3$
and $q^{-d}\sum_{z\in\mathbb Z^d}K(z/q)\le 1+1/d$. This is possible
by continuity and compact support with the kernel fixed before $p$.
Choose $c\in\mathbb F_p^d$ and $b\in\mathbb F_p$ independently
uniformly and write

$$
 L_i=\{z/q:z\in\mathbb Z^d,\ c\cdot z=i\bmod p\}.
$$

With probability tending to one,

$$
 |H\cap L_b|=(1+o(1))V,\qquad
 \min\{|y|:0\ne y\in L_0\}\ge\lambda .
$$

In fact grid cubes have circumradius $\eta=\sqrt d/(2q)$.
The expected shell count differs from $V$ by $O(Nd\eta/R)=o(V)$
by the two boundary layers. Its variance is at most its mean, since
distinct grid points in the shell have distinct numerators modulo
$p$ by $2qR<p$, giving independent rows $(z,-1)$. The expected number
of nonzero short vectors is at most $v_d(\lambda+\eta)^d=o(1)$.
The same nonzero residue observation gives

$$
 \mathbb E\sum_{y\in L_0,\,0<|y|\le2R}K(y)\le1+1/d .
$$

Take relative tolerance $1/d$ for the count, possible since the
relative grid error is $O(d^{-2})$ and the variance is $O(V)$.
Conditional on both high probability events the expected nonnegative
sum is at most $(1+1/d)/(1-o(1))$. This gives a choice satisfying
both with the sum at most $1+o(1)$.

Take $X=H\cap L_b$. Three distinct collinear points $x,y,z\in X$
with $y=(1-t)x+tz$, $0<t<1$, would satisfy

$$
 \lambda^2\le |x-y||z-y|=(1-t)|x|^2+t|z|^2-|y|^2<\lambda^2 .
$$

If $S\subset X$ of size $k$ had all ordered nonzero differences
distinct, then (3) for its uniform measure and nonnegativity give

$$
 \frac{\Phi(mr)-o(1)}a\le
 \sum_{x,y\in S} K(x-y)\le
 kK(0)+\sum_{y\in L_0,\,0<|y|\le2R}K(y)\le1+o(1),
$$

contradicting $a<\Phi(mr)$. Thus every such $S$ contains a
parallelogram on four distinct vertices by noncollinearity.

A generic real linear projection to the plane preserves distinctness
and noncollinearity, by avoiding finitely many polynomial zero sets.
A further generic invertible linear map avoids all concyclic quadruples.
Indeed each quadruple has a unique affine dependence up to scale and
its corresponding weighted sum of squared lengths is a nonzero linear
functional of the metric matrix. In affine coordinates sending the
first three points to $0,e_1,e_2$, only the fourth contributes to the
mixed term and both its coordinates are nonzero. Avoid the finitely
many hyperplanes in the positive definite cone. Every parallelogram
persists and its two triangles across a diagonal have equal circumradii.

Finally $VL/k^2\to ar^4/4$. Let $a\uparrow\Phi(mr)$ and maximize
$r^4\Phi(mr)/4$ at $r=\sqrt{12}/m$ to obtain the theorem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
