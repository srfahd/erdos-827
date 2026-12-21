# Variable distances in a binary hierarchy

This extends [the binary proof](../binary.md), abbreviated B. Use its
notation and references. This is a working extension outside the
submitted paper. All changes to the estimates are given below.

**Claim.** Let $n=2^d$ and suppose after a similarity that the
distance of two different labels with common prefix of length $j$ is
comparable to $r^{a_j}$, where $0<r\le n^{-100}$, $a_0=0$ and
$a_{j+1}-a_j\ge1$ for $0\le j<d-1$. Put

$$
 A_*=a_{d-1},\qquad L(u)=\#\{j:a_j<uA_*\}.
$$

Suppose there are fixed nondecreasing functions $f,g$ on $(0,1)$, with
$0<f\le g\le1$ and $g(0+)=0$, such that at every fixed $0<u<1$,

$$
 f(u)-o(1)\le L(u)/d\le g(u)+o(1).
$$

Then for some $\xi>0$ depending only on the two functions,
$\alpha(P)\ge n^{(212/205+(43/205)\xi/2)/5}$ for sufficiently large
$n$ in general position.

This includes $a_j/A_*\asymp(j/d)^p$ for any fixed $p>0$, with $f,g$
constant multiples of $u^{1/p}$ capped at one. It also includes $2m$
digits with raw exponents $M i^2,M i^2+i$ for $1\le i\le m$, $M=2m+1$,
upon subtracting the first exponent by similarity. Indeed
$L(u)/(2m)\to\sqrt u$. No bound on the largest jump is needed.

## Parameters and prefixes

Use $Q(u)=r^{uA_*}$ and prefixes of length $L(u)$. Every such prefix
has diameter $O(Q(u))$ and points in different prefixes have distance
$\gg Q(u)$. Both statements hold even if a jump straddles the chosen
level. Powers of $n$ are absorbed by any fixed loss in a $Q$ exponent
since $A_*\ge d-1$.

Choose $T_1\in(0,10^{-3})$ with $g(5.25T_1)<10^{-3}$. For each $T=T_i$,
put $a=f(0.95T)$ and $C(u)=g(5u)$. Choose a fixed integer $J\ge1$ so
large that $s=T2^{-J/2}$ satisfies $C(s)<10^{-6}a$. Set

$$
 \mu_0=10^{-6}a/J,\qquad \delta=10^{-10}\mu_0,\qquad e=10^{-8}s\delta .
$$

After the first such choice take $T_2=10^{-6}e_1$ and repeat. Use
$b=10^{-8}e_2$, $h=10^{-6}b$, and put

$$
 b'=10^{-3}\min(f(h),\delta_1,\delta_2),\qquad h'=10^{-6}b',\qquad \xi=10^{-6}h'.
$$

In B §2 and throughout, keep $b,h$ in geometric depths and in $Q$
exponents. Use $b',h'$ instead in all exponents of population counts,
including the greedy class size, number of pairs of classes, and
deletion estimates. This is valid since at depths $h,2h,b,2b$ each
prefix has at most $n^{1-2b'}$ labels for large $n$. The chart
inequalities hold since $12T_2+3b<e_1/1000$, $10h+3b<e_2/1000$ and
$20T_2<e_1/2$.

## Choosing the levels

Use $J$ stages in B §3 in place of 40. In both cases use
$\lceil16/\delta\rceil$ candidates at each stage as there, with
preceding intervals of length $1000e$. They fit since their total
length is at most $0.00017s$. After the first regularization, select
$w=v_l$ so that

$$
 (M_w/M_{w-1000e})2^{L(w)-L(w-1000e)}\le n^{\delta/8}.
$$

Indeed the product over disjoint intervals is at most $n^2$ by
nesting. The second regularization and preceding cell bound of B §3
apply unchanged. In Case 2 the prefixes already have equal capacities.

At $u=s,1.05T$, use $M_u\ge n^{32C(u)}$ as the high height
alternative. At most $n^{C(u)+o(1)}$ planar prefixes occur at depth
$5u$. Form height blocks of size $\lceil N/n^{28C(u)}\rceil$ within
each, allowing a shorter last block. Each depth $u$ cell holds
$O(N n^{-32C(u)})$ points, so the interval test in B §3 applies. The
conic argument and A (2) give the energy factor
$n^{(2-28\cdot83/205)C(u)+o(1)}$, ample since $C(u)\ge f(h)$.
Otherwise

$$
 M_s\le n^{32C(s)+o(1)},\qquad n^{a-\xi-o(1)}\le M=M_{v_J}\le n^{32C(1.05T)+o(1)} .
$$

At intermediate stages the corresponding lower bound is
$M_w\ge n^{L(w)/d-\xi-o(1)}$ by the new prefix capacity. The bounds
hold directly in Case 2.

## The local estimates and final sum

In B §4 the shell scale is $D=r^{a_j}$ with $j<L(b)$. Thus $D\ge Q(b)$
and there are at most $d$ shells. The movement to terminal
representatives is $O(Q(v_J))$. In B §5 at an earlier split
$j<L(w-100e)$ the separation before projection is
$\gg r^{a_j}\ge Q(w-100e)$ up to constants. Each daughter has diameter
$O(r^{a_j+1})$, so the horizontal gap argument is unchanged. The
number of scalar values at a terminal node of the recursion is bounded
by

$$
 2^{L(w)-L(w-100e)}\le n^{\delta/8}.
$$

Its fourth power times the $n^{4\delta}$ bound on the last child fits
in $n^{6\delta}$ including fixed factors, giving B (5).

Throughout B §§6–8 replace $0.001s$ by $\mu_0$, with
$\delta=10^{-10}\mu_0$. The last inequality of B §6 now uses
$V^{0.012}\ge n^{0.012\mu_0}\gg n^{66\delta}$. Use $\zeta=h'/10$ or
$b'/10$ respectively, so $4\zeta<\delta$ and the angle and deletion
estimates hold. The number of surviving second choices is at most

$$
 O(1)^J M_s^{0.51} M^{0.49} n^{J\mu_0}\le M^{0.491},
$$

since $0.51\cdot32 C(s)+J\mu_0<0.000018a$ and $a-\xi>0.99a$. Including
the $O(n^{2h'})$ class pairs and the other factors still gives
$M^{1.492}$ ordered products. Also $M\le N^{11/17}$. Thus B §§8–9 give
the claimed selection bound with the new $\xi$.

For the interleaved exponents $E_h$ of
[the restricted disk example](restriction.md), take $a_j=E_{j+1}-E_1$.
Then $L(u)/(2m)\to u^{1/4}$ for a single copy with $m$ bits per axis.
This gives another way of gaining a power there. See the
[finite prefix counts](../experiments/restriction.py). These
computations do not test the asymptotic argument.

OpenAI Codex (GPT-6) and its agents developed these research notes at
Fahd Afwallah's request. They have not been independently verified by
a human.
