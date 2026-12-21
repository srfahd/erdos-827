# Optimality of the Fourier test

**Fahd Afwallah · 21 December 2026 · Research note for review**

## The class of kernels

Keep the fixed $r,a>0$ regime and the notation of
[the Fourier bound](https://github.com/srfahd/erdos-827/blob/70cdc82389d003f0ba2408f4f6f64032d4faaeca/frequency.md),
allowing any positive $a$. References to (1)–(4) are to that note. For any nonnegative
$h\in L^1\cap L^2(\mathbb R^d)$ with $\|h\|_2=1$, put
$K_h=|\widehat h|^2$. Thus $\int K_h=1$ and
$K_h(0)=\|h\|_1^2$. Define
$$
 E(h)=\inf_{\mu} N\iint K_h(x-y)\,d\mu(x)\,d\mu(y),
$$
where $\mu$ ranges over probability measures with $\mu(H)=1$.

**Proposition.** With $m=e/2$,
$$
 \sup_h \frac{E(h)}{1+k K_h(0)}=\Phi(mr)+o(1).
$$
The supremum allows arbitrary support and need not be restricted to
radial $h$. This concerns the universal energy lower bound paired with
the lattice estimate $1+kK_h(0)+o(1)$. Special lattices, tests using
integrality, and positive definite kernels without such a nonnegative
Fourier root remain outside the conclusion.

The lattice budget in this statement is available for any such
kernel fixed before the lattice. For each $k,d,h$, take the prime
$p>d^{3d}$ so large that the Riemann sum on $0<|x|\le2R$ with
grid spacing $p^{-1/d}$ is at most $1+1/d$, by continuity and
$\int K_h=1$. The lattice argument in §3 of the Fourier bound
requires only $q\ge d^3$ for the geometric estimates. An exact
Parseval identity is unnecessary for this extension.

**Proof.** We first prove a concentration estimate. If
$k K_h(0)\le d^2$, then for each fixed $0<\epsilon<m$ there exists
$c_\epsilon>0$ such that, uniformly for large $d$,
$$
 \int_{|x|\le(m-\epsilon)D} K_h(x)\,dx
 \le e^{-c_\epsilon d}. \qquad (5)
$$

Use the [sharp Nash inequality of Carlen and Loss](https://doi.org/10.1155/S1073792893000224),
in the normalization of [Bouin, Dolbeault and Schmeiser, Theorem 1.1](https://www.ceremade.dauphine.fr/~dolbeaul/Preprints/Fichiers/Nashproof-9.pdf#page=1),
$$
 \|u\|_2^{2+4/d}\le C_d\|\nabla u\|_2^2\|u\|_1^{4/d},
 \qquad C_d=\frac{(d+2)^{1+2/d}}{d\,j_{d/2,1}^2(2v_d)^{2/d}}
 \sim \frac{4 B^2}{d^2}.
$$
Here $j_{\nu,1}$ denotes the first positive zero of $J_\nu$.
The first positive radial Neumann eigenvalue on the unit ball is
$j_{d/2,1}^2$, since the regular radial solution for eigenvalue
$\alpha^2$ is proportional to $t^{1-d/2}J_{d/2-1}(\alpha t)$
and its derivative vanishes at $1$ precisely when $J_{d/2}(\alpha)=0$.
See [DLMF 10.6.6](https://dlmf.nist.gov/10.6.E6) for the derivative
and [DLMF 10.21.40](https://dlmf.nist.gov/10.21.E40) for
$j_{\nu,1}\sim\nu$.

For $s>0$ put $u_s=\exp(s\Delta/(8\pi^2D^2))h$. The heat kernel
has mass one, so $\|u_s\|_1=\|h\|_1$. By Plancherel,
$$
 P(s)=\int e^{-s|x|^2/D^2} K_h(x)\,dx=\|u_s\|_2^2,
 \qquad -P'(s)=\frac{\|\nabla u_s\|_2^2}{4\pi^2D^2}.
$$
The Gaussian multiplier gives $u_s\in H^1$ and justifies differentiation
even when the second moment of $K_h$ is infinite. Nash's inequality yields
$$
 -P'(s)\ge A_d P(s)^{1+2/d},\qquad
 A_d=\frac{1}{4\pi^2 D^2 C_d(d^2/k)^{2/d}}
 \sim \frac{d^2}{16\pi^2 B^4}\to m^2,
$$
using $D=B k^{1/d}$ and $B^2\sim d/(2\pi e)$.
Integrating the inequality for $(P^{-2/d})'$ and using $P(0)=1$
gives $P(s)\le(1+2A_ds/d)^{-d/2}$. With $s=\delta d$,
the mass in (5) is at most
$$
 \exp\!\left(d\left[\delta(m-\epsilon)^2-
                \tfrac12\log(1+2A_d\delta)\right]\right).
$$
The limiting bracket has strictly negative derivative at zero.
Taking a sufficiently small fixed $\delta>0$ proves (5).

For an upper bound on $E(h)$ take $\mu$ uniform on the sphere of
radius $R$, which belongs to $H$. Its difference density satisfies
$$
 NG_{R,R}(t)=\frac{c_d R}{d t}
 \left(1-\frac{t^2}{4R^2}\right)_+^{(d-3)/2}
 \qquad (t>0).
$$
This is decreasing for large $d$ and is $O(D/t)$. On $|x|<D/2$ its
integral against $K_h$ is $o(1)$, since $K_h(x)\le K_h(0)$ and
$$
 \int_{|x|<D/2}\frac{D}{|x|}K_h(x)\,dx
 \le \frac{d}{d-1}2^{1-d}k K_h(0).
$$
Fix $0<\epsilon<m-1/2$. Between $D/2$ and $(m-\epsilon)D$
the contribution is $o(1)$ by (5). Beyond this interval monotonicity
and (3) bound the contribution by $\Phi((m-\epsilon)r)+o(1)$.
Letting $\epsilon$ decrease to zero proves the desired upper bound
uniformly when $kK_h(0)\le d^2$.

If $kK_h(0)>d^2$, take $\mu$ uniform by volume on $H$. Its difference
density is at most $1/V$, so $E(h)/(1+kK_h(0))\le N/(Vd^2)=o(1)$.
Finally, the specific kernel of Section 1 satisfies $kK_h(0)\le d^{-2}$
and achieves the lower bound by (2). This proves the proposition.

## A spectral support condition

For the alternative support condition
$\operatorname{supp}\widehat K\subseteq\{\xi:|\xi|\le2\rho\}$, the
[minimum variance theorem of Ehm, Gneiting and Richards, Theorem 5.1](https://citeseerx.ist.psu.edu/document?doi=2d3fe181827ae34b1d30f8c615f0d66a0fa84100&repid=rep1&type=pdf#page=26)
gives $\int |x|^2K(x)\,dx\ge j_{d/2-1,1}^2/(4\pi^2\rho^2)
\sim m^2D^2$ for every probability density $K$ under our Fourier
convention. Indeed their characteristic function then vanishes outside
the ball of radius $4\pi\rho$. Estimate (5) controls the mass at
small radii directly, which is needed for the decreasing overlap density.

In fact (5) holds in this class as well. Radialize $K$, which
preserves the mass of all centered balls and the integral
against the sphere difference density. Its Fourier transform
is a continuous radial positive definite function equal to one
at zero and zero at and beyond radius $2\rho$. By
[Rudin's decomposition as stated in Ehm et al., Theorem 3.8](https://citeseerx.ist.psu.edu/document?doi=2d3fe181827ae34b1d30f8c615f0d66a0fa84100&repid=rep1&type=pdf#page=19)
it is a uniformly convergent sum of autocorrelations of real
$L^2$ functions $h_i$ supported in the ball of radius $\rho$.
Evaluating at zero gives $\sum_i\|h_i\|_2^2=1$. Fourier
inversion on this common compact support gives
$K=\sum_i|\widehat h_i|^2$ almost everywhere after radialization.
Every nonzero $h_i$, divided by its $L^2$ norm, has squared $L^1$
norm at most $v_d\rho^d=1/(kd^2)$ by Cauchy–Schwarz. The proof
of (5) works for these signed functions by using the inequality
$\|u_s\|_1\le\|h\|_1$ and the same bound on $\|h\|_1^2$.
Sum (5) with weights $\|h_i\|_2^2$. The same mixture argument
gives the small-ball integral bound with $1/(kd^2)$ in place
of $K_h(0)$. Thus the upper bound obtained by testing the
outer sphere still holds, with no restriction on the sign of
$\widehat K$. The kernel in the Fourier bound satisfies this
support condition and attains the limiting value.

## Varying the dimension and shell thickness

For the original nonnegative roots $h$ the resulting coefficient also bounds this universal test over all
dimensions $d\ge3$ and all shells of outer radius $R$ and positive
squared thickness at most $B^2$. Allow $d,R,h$ to vary with $k$,
write $N=v_dR^d$, $V=|H|_{\mathrm{vol}}$ and $L=\log k/\log\log k$,
and use the same definition of $E(h)$. Along any sequence satisfying
$$
 \frac{k^2}N E(h)>1+kK_h(0)
$$
we have
$$
 \limsup \frac{VL}{k^2}\le
 \max_{r>0}\frac{r^4\Phi(mr)}4.
$$

Indeed restrict to $V\ge c k^2/L$ for some fixed $c>0$.
Taking the uniform volume measure as above gives $V<k^2$ and
$k K_h(0)=O(L)$. Put $T=R/B$, $P=V/N$. We have
$T\ge(ck^2/L)^{1/d}$ and $P\le d/(2T^2)$ by the thickness bound.

If $d<L$, put $D'=B(k/L)^{1/d}$. Integrating the sphere estimate
$NG_{R,R}(t)\ll R/(\sqrt d\,t)$, splitting at $D'$ and using
$K_h\le K_h(0)$ inside and $\int K_h=1$ outside, gives
$E(h)\ll R/(\sqrt d\,D')$, since $v_d(D')^d K_h(0)=O(1)$. Thus
$$
 c\le\frac{VL}{k^2}<LP E(h)
 \ll L\sqrt d\,(L^2/(ck^3))^{1/d}=o(1),
$$
using $k^{1/L}=\log k$. This excludes that range.

For $d\ge L$ put $u=\sqrt d\,k^{1/d}/T$, $z=\sqrt d\,k^{-1/d}$.
Then $u\le(1+o(1))z$, $z\le\sqrt d$ and $P\le u^2z^2/(2d)$.
The heat estimate (5) applies since $kK_h(0)\le d^2$ eventually.
Fix $b=m-\epsilon>1/2$. Integrate the exact sphere density as before,
using $NG_{R,R}(t)\ll D/(ut)$ below $bD$ and $1-x\le e^{-x}$
in the density for $t\ge bD$ within its support. This gives
$$
 (z/u)^d=\frac N{k^2}< E(h)
 \le \frac1u\left[\frac{c_d}{\sqrt d}
    e^{-(1-3/d)b^2u^2/8}/b+O(e^{-c'_{\epsilon}d})\right].
$$
In particular $(z/u)^{d-1}\ll1/z$, and
$$
 c\le\frac{VL}{k^2}< LP E(h)
 \le\frac{L}{d}\frac{uz^2}{2}
 \left[\frac{c_d}{b\sqrt d}e^{-(1-3/d)b^2u^2/8}
      +O(e^{-c'_{\epsilon}d})\right].
$$
The error tends to zero since $u,z=O(\sqrt d)$. The function
$u e^{-(1-3/d)b^2u^2/8}$ is uniformly bounded for large $d$, so
$z$ is bounded away from zero. The first comparison now gives
$u\ge(1-o(1))z$. The exponential in the second comparison forces
$z$ to stay bounded above too. Hence $d\log d=2\log k+O(d)$,
$d\sim2L$ and the last bound is $z^4\Phi(bz)/4+o(1)$.
Maximize over $z>0$ and let $b\uparrow m$ to obtain the assertion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
