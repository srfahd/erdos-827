# A limit for angular squares

**Fahd Afwallah · 21 December 2026 · Research note for review**

Keep the notation $D,\tau,p_j,h_j,H_\alpha$ from
[the angular construction](https://github.com/srfahd/erdos-827/blob/c1c8e795593a82e48920de76210e792420b03719/angular.md), extend $H_0=0$ and write

$$
 s_\alpha=\frac{2\sqrt{\alpha(1+\alpha)}}{1+2\alpha},
 \qquad m_*=\inf_{\alpha\ge0}e^{H_\alpha}\sqrt{2-2s_\alpha}.
$$

Here $m_*\ge1$, for example by the concentration result (2)
of that construction applied separately at every positive $\alpha$.
Indeed $K(0)=1/(kd^2)$ and $\int_{|x|\le D}K(x)\,dx\le d^{-2}$.
The same result is immediate at zero.

Consider the following class of kernels. Use the integral transform
of [Cohn and Zhao](https://arxiv.org/pdf/1212.5966#page=9)
from §2 of the angular construction with arbitrary radius $U>0$,
$M=v_d U^d$, and

$$
 g=Q^2,\quad Q=\sum_{j\ge0}q_jp_j,\qquad
 q_j\ge0,\quad\sum_j q_j^2=1,\quad
 Q(1)=\sum_j q_j\sqrt{h_j}<\infty .
$$

The series converges uniformly by $|p_j(t)|\le\sqrt{h_j}$, a
consequence of positive semidefiniteness. Also allow arbitrary
probability mixtures of these kernels with finite value at zero.
This subsumes different radii for different squared kernels.

**Proposition.** As $d\to\infty$, uniformly in this class and in $k$
with $kK(0)\le d^2$, for every fixed $0<\epsilon<m_*$ we have

$$
 \int_{|x|\le(m_*-\epsilon)D} K(x)\,dx=O_\epsilon(d^{-2}). \qquad (1)
$$

In particular for fixed shell parameters $r,a>0$,

$$
 \sup_K
 \frac{\inf_{\mu}N\iint K(x-y)\,d\mu(x)\,d\mu(y)}{1+kK(0)}
 =\Phi(m_*r)+o(1), \qquad (2)
$$

where $\mu$ ranges over probability measures with $\mu(H)=1$.
Use $N,R,H,V,B,\Phi$ of §3 of the angular construction. The test
uses the same lattice budget. Indeed, domination by the integrable
component values at zero gives continuity of a mixture, and the
Riemann sums in §4 can be truncated to $|x|\le2R$, with boundary
of volume zero and truncated integral at most one.
It leaves open the use of other positive semidefinite kernels
and other approaches to Erdős 827.

## The scalar minimum

The infimum is attained at a unique $\alpha$. Set
$x=\sqrt{\alpha/(1+\alpha)}\in(0,1)$, so $s_\alpha=2x/(1+x^2)$.
The logarithmic derivative of $e^{H_\alpha}\sqrt{2-2s_\alpha}$
with respect to $x$ is $4xF(x)/(1-x^2)^2$, where

$$
 F(x)=-\log x-\frac{(1-x)(1+x)^3}{4x(1+x^2)}.
$$

Differentiation gives

$$
 F'(x)=\frac{(1-x)^2}{4(1+x^2)^2}
 \left[(x+1/x)^2-2(x+1/x)-4\right].
$$

Thus $F$ increases until $x+1/x=1+\sqrt5$ and decreases thereafter.
Its endpoint limits are $-\infty$ and zero, so it has a unique
interior zero giving the minimum. Numerically
$x\approx0.24010257116$, $\alpha\approx0.06117599456$
and $m_*\approx1.32037180153$.

## Proof of (1)

The total mixture weight of components for which the component has
$kK(0)>d^5$ is at most $d^{-3}$, so consider one component with
$kK(0)\le d^5$. Set $A=U/D$ and recall

$$
 Q(1)^2=MK(0)\le d^5 A^d,\qquad Q(1)\ge1.
$$

Under the pair law giving $K$ the two radii are independent with
density bounded by $d/U$. If $A\ge d^3$, they differ by at most
$m_*D$ with probability at most $2m_*d/A=O(d^{-2})$.
Thus we may assume $d^{-5/d}\le A\le d^3$.

Choose $\delta>0$ so small that
$(1-\delta)e^{-3\delta}m_*>m_*-\epsilon$. Define $\alpha>0$ by
$H_\alpha=\log A+2\delta$. This exists for large $d$ as $H$ is
strictly increasing from zero to infinity. We have
$\alpha\ge c_\delta>0$ and $\alpha\le e^{2\delta}d^3$, using
$H_\alpha=\log(1+\alpha)+\alpha\log(1+1/\alpha)$.
Set $l=\lceil\alpha d\rceil$ and $P=\sum_{j\le l}q_jp_j$.
The dimensions $h_j$ increase with $j$ and Stirling's formula
gives $\log h_l=dH_{l/d}+O_\delta(\log d)$ uniformly for this
range by the factorial formula. Positivity of the coefficients gives

$$
 \|Q-P\|_{L^2(\tau)}^2
 \le Q(1)^2/h_l\le \exp(-2\delta d+O_\delta(\log d)). \qquad (3)
$$

Take $n=\lfloor\eta d(1+\alpha)\rfloor$ with small fixed
$\eta=\eta(\delta)>0$. For $\beta=(l+n+2)/(d-4)$ we can ensure
$H_\beta\le\log A+3\delta$ uniformly for large $d$. Indeed
$\beta-\alpha\le (\eta+O_\delta(1/d))(1+\alpha)$,
$H'$ is decreasing, and
$(1+\alpha)H'_\alpha=(1+\alpha)\log(1+1/\alpha)$ is bounded
for $\alpha\ge c_\delta$. Set $S=s_\beta$. We obtain

$$
 A\sqrt{2-2S}\ \ge\ m_*e^{-3\delta}. \qquad (4)
$$

Both radii are at least $(1-\delta)U$ except on an event of
probability at most $2(1-\delta)^d$. When this holds, a difference
of length at most $(m_*-\epsilon)D$ requires the cosine $t$ to
satisfy

$$
 t\ge S+c(1-S),\qquad
 c=1-\left(\frac{m_*-\epsilon}{(1-\delta)e^{-3\delta}m_*}\right)^2>0,
$$

by $|u-v|^2\ge2|u||v|(1-t)$ and (4).

It remains to bound this angular tail under the law $Q^2\,d\tau$.
Compress multiplication by $t$ to degrees at most $l+n$, giving
a symmetric tridiagonal matrix $J$ in the basis $p_j$. By the
recurrence in the angular construction, for $0\le j<l+n$,

$$
 4b_j^2=1-\frac{(d-2)(d-4)}{(2j+d-2)(2j+d)}
 \le 1-\frac{(d-4)^2}{(2(l+n)+d)^2}=S^2.
$$

Thus the absolute row sums of $J$ are at most $S$.
Let $T_n$ be the Chebyshev polynomial with
$T_n(\cos x)=\cos(nx)$. On polynomials of degree at most $l$,
$T_n(J/S)$ agrees with multiplication by $T_n(t/S)$, since no
intermediate degree exceeds $l+n$. The spectral theorem gives

$$
 \int T_n(t/S)^2 P(t)^2\,d\tau(t)\le\|P\|_2^2\le1 .
$$

On the angular tail $t/S\ge1+c(1-S)$, and
$1-S=(1+2\beta)^{-2}/(1+S)\gg_\delta(1+\alpha)^{-2}$.
Hence $T_n(t/S)=\cosh(n\,\operatorname{arcosh}(t/S))$
is at least $\exp(c'_\epsilon d)$ there for some $c'_\epsilon>0$
and sufficiently large $d$. Applying (3) and $Q^2\le2P^2+2(Q-P)^2$
gives an exponentially small angular tail, proving (1).

## Consequences

For (2), kernels with $kK(0)>d^2$ give $o(1)$ by taking $\mu$
uniform by volume on the shell, since the energy is at most $1/V$
and $N/V=O(d)$. Otherwise take $\mu$ uniform on the sphere of
outer radius $R$. Its difference density satisfies

$$
 NG_{R,R}(t)=\frac{c_d R}{d t}
 \left(1-\frac{t^2}{4R^2}\right)_+^{(d-3)/2},
$$

which is decreasing and $O_r(D/t)$. On $|x|<D/2$, the integral
against $K$ is $o(1)$ since $K(x)\le K(0)$ and
$\int_{|x|<D/2} (D/|x|)\,dx=kd\,2^{1-d}/(d-1)$.
From $D/2$ to $(m_*-\epsilon)D$ use (1) with small fixed
$\epsilon$. Beyond this, the integral is at most
$\Phi((m_*-\epsilon)r)+o(1)$ by monotonicity and the sphere
density asymptotic. Let $\epsilon$ tend to zero.
The matching lower bound follows by the angular construction
for each fixed $\alpha>0$, then taking the infimum in $m_*$.

The same coefficient $(6/e)^{3/2}/(2\sqrt\pi\, m_*^4)$ bounds
the variable dimension and shell thickness test of
[the Nash note](https://github.com/srfahd/erdos-827/blob/c1c8e795593a82e48920de76210e792420b03719/nash.md) for this class. In its last section
replace $m$ by $m_*$, use (1) in place of its exponential tail
estimate and replace the term $O(e^{-c'_\epsilon d})$ by
$O_\epsilon(d^{-2})$. That term is multiplied by at most a constant
times $uz^2=O(d^{3/2})$, and so still gives $o(1)$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
