# Products of circumradii from nearby pairs of pivots

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n\ge3$ points in the real Euclidean plane,
no three collinear and no four concyclic. Write $R_x(e)$ for
the circumradius of a triangle on a pivot $x$ and an unordered
base $e=\{a,b\}$ disjoint from $x$. For nonempty finite sets
of positive reals $A,B$ let $AB$ be the product set and put
$$
     \#\{(x,e): R_x(e)\in A\}=u n^3,\qquad u>0.
$$
Write $\gtrsim$ for a lower bound allowing a factor $c_\epsilon
n^{-\epsilon}$ for each $\epsilon>0$. Constants are independent
of both lists, even when their sizes exceed any power of $n$.

**Theorem.** Uniformly in the data,
$$
            \frac{|AB|^2}{|B|}\gtrsim n^{23/18}u^{53/18}.       \tag{1}
$$
This uses only published partition and incidence theorems.
In particular, if $\mathcal R$ is the set of all radii, then
$$
       |\mathcal R\mathcal R|,\ |\mathcal R/\mathcal R|
            \gtrsim n^{23/36}|\mathcal R|^{1/2}
            \gg n^{41/36}                                    \tag{2}
$$
where the last comparison uses the elementary two-circle bound
$|\mathcal R|\gg n$. Substituting also the
[general estimate in this project](harmonic-threshold.md)
gives exponent $(23/18+9385/8747)/2=1.1753585\ldots$ up to
the allowed loss. More generally, repeated use of (1) gives
$$
       |\mathcal R^j|\gtrsim
       n^{(23/18)(1-2^{1-j})}|\mathcal R|^{2^{1-j}}
$$
for the product set of any fixed $j\ge1$ factors, allowing
repetitions.

## 1. Ratios at a fixed pair of pivots

Fix distinct $x,y\in P$. Consider a list of $L\ge1$ distinct
realized ratios $\lambda=R_x(e)^2/R_y(e)^2$ other than 1,
so $L\le n^2$. The number of eligible bases giving those ratios is
$$
                  \lesssim n^{15/11} L^{9/11}.                \tag{3}
$$

For each $a\notin\{x,y\}$ write $p_a,q_a$ for the slopes of
$xa,ya$ in a frame without vertical segments on $P$. The points
$(p_a,q_a)$ are distinct by noncollinearity. Put $p=p_a,q=q_a$
and $s=p_b,t=q_b$. From the sine rule the ratio $\lambda$
equals the square of the sine at $y$ divided by that at $x$.
This gives the equation in $s,t$
$$
 (t-q)^2(1+s^2)(1+p^2)
       -\lambda (s-p)^2(1+t^2)(1+q^2)=0.                     \tag{4}
$$
There is one curve for each $a,\lambda$.

To check absolute irreducibility set $C=(1+s^2)(1+p^2)$
and $D=\lambda(s-p)^2(1+q^2)$. The quadratic in $t$ is
primitive in $\mathbb C[s][t]$ since $C,D$ have no common
root and $(t-q)^2,1+t^2$ are linearly independent. Its
discriminant is
$$
 4 D((1+q^2)C-D).
$$
The second factor after removing $1+q^2$ is
$(1+s^2)(1+p^2)-\lambda(s-p)^2$, of discriminant
$4(1+p^2)^2(\lambda-1)$. It is a nonconstant linear
polynomial if the quadratic coefficient vanishes, and
otherwise has distinct roots. Thus the discriminant of (4)
is not a square in $\mathbb C(s)$.

There is also no repetition of curves. For slope $s$ write
$U=(1+is)/(1-is)$ and likewise use $V$ for $t$ and
$U_0,V_0$ for $p,q$. After division by
$(1+s^2)(1+p^2)(1+t^2)(1+q^2)$ and multiplication by four,
(4) becomes the Laurent polynomial
$$
  2(1-\lambda)-V/V_0-V_0/V+\lambda(U/U_0+U_0/U).
$$
Proportional equations (4) yield proportional Laurent
polynomials by the same change of variables, absorbing the
constant denominators. The product of the two $V$ coefficients
is 1, so the scalar is $\pm1$. The product of the $U$
coefficients is $\lambda^2$, which recovers positive $\lambda$.
The nonzero constant term fixes the scalar to 1. Now $U_0,V_0$
and hence $a$ are determined.

The coefficient family has dimension at most three and bounded
complexity by the polynomial parametrization (4), with
parameters $p,q,\lambda$. Apply
[Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
to at most $n$ points and $nL$ such curves in the full
three-parameter family. The terms are
$$
  \lesssim n^{6/11}(nL)^{9/11}
            + n^{2/3}(nL)^{2/3} + n+nL .
$$
The loss from the theorem is absorbed since $L\le n^2$.
The first term dominates for $1\le L\le n^2$. Every eligible
base with the required ratio gives an incidence, proving (3).
The exclusion of 1 matters. For that ratio (4) splits.

## 2. Simultaneous gaps under multiplication

Let $U=|AB|$ and $h=C_0/u$ for a sufficiently large absolute
constant $C_0$. If $h>n$ use $U^2/|B|\ge1$, so assume $h\le n$.

Partition the pivots into $O(n/h)$ cells of size $O(h)$. We
require that each base and each positive threshold not equal
to any eligible radius have records on both sides in at most
$O(\sqrt{n/h})$ cells. For completeness use generic copies
of the pivots keeping the bases fixed. Preserve the signs
for all bases at one representative threshold per gap between
consecutive distinct radii, also taking the exterior intervals.
Only finitely many strict tests need to be preserved. Apply
[Guth, Theorem 0.1](https://arxiv.org/pdf/1410.8871#page=1)
with degree of order $\sqrt{n/h}$ and use connected open
chambers, keeping wall points as singleton cells. There are
$O(n/h)$ wall points by genericity of the copies, from the
linear independence of evaluations of monomials through that
degree on a generic set of the corresponding size. For a
base $a,b$ and representative $s$ the test wall is
$$
 |a-b|^2|x-a|^2|x-b|^2-4s^2\det(x-a,b-a)^2=0.
$$
It meets only $O(\sqrt{n/h})$ open chambers by the curve
crossing bound in Theorem 0.2 there. Each split requires such
a meeting by continuity.

For each base and cell sort the records with values in $A$
by increasing radius. Equal values occur at most twice by
the two-circle rule. Keep one per distinct value, pairing
consecutive survivors disjointly and omitting any final
unpaired record. We have at least
$$
              u n^3/4-O(n^3/h)\gg u n^3
$$
pairs in total. For a fixed $b\in B$, multiply both entries
of each pair by $b$ and measure their rank gap in $AB$.
In one cell for one base these gaps sum to at most the full
rank span of the scaled records. A separator in $AB$ divided
by $b$ can be chosen off every actual radius. The split bound
therefore gives a total sum of gaps
$$
                   \ll n^2 U\sqrt{n/h}
$$
for every $b$. Average over $B$. At least half the pairs have
mean gap at most $H=C_1 U/\sqrt{un}$ with $C_1$ absolute.

For each ratio of squared radii represented among those pairs,
take one witnessing pair. At least $|B|/2$ of its scalings have
gap at most $2H$. Those ordered pairs of products are distinct
for distinct scalings. Also their squared ratios distinguish
the ratios for which they were chosen. There are $O(UH)$ such
short ordered pairs in $AB$. Consequently the total number of
squared ratios used is
$$
                  \ll U^2/(|B|\sqrt{un}).                     \tag{5}
$$
This step does not assume that small gaps in $A$ yield a
small quotient list.

## 3. Combining the counts

There are $O(nh)$ ordered pivot pairs within cells. One such
pair supplies $\gg u n^3/(nh)\gg n^2u^2$ of the good pairs
of records above, on distinct bases. Their ratios are different
from 1. Calling the number of these ratios $L$, (3) gives
$$
       n^2 u^2\lesssim n^{15/11} L^{9/11},\qquad
       L\gtrsim n^{7/9}u^{22/9}.
$$
Together with (5) this proves (1).

For [Erdős 827](https://erdosproblemaday.com/problem/827)
let $A$ be a dyadic class of radii with multiplicities in
$[M,2M)$. If $K=|AA|/|A|$, (1) with $B=A$ yields
$$
 \sum_{R\in A}m_R^2
       \ll \frac{u^2 n^6}{|A|}
       \lesssim K^2 n^{85/18}u^{-17/18}.                     \tag{6}
$$
This beats the critical power $19/4$ on a class of density
$u=n^{-c}$ if $2\log_n K+17c/18<1/36$ by a fixed margin.
The [unit-equation method](cosets.md) has a different range,
including sparser classes with subpower doubling.
Neither argument controls classes with arbitrary product growth.
In particular (2) is a lower bound for products and quotients,
and does not assert the same exponent for individual radii.

## 4. A normalization that can depend on the base

Inequality (1) continues to hold if membership in $A$ tests
$c_e R_x(e)$ for arbitrary positive $c_e$, fixed separately for
each base. Use the same proof with each separator divided by
$b c_e$ for the split count on that base. Multiplication by
$c_e$ preserves order and equality and cancels in the ratio
from any one pair of records. Thus the original curves (4)
still apply. For instance $c_{ab}=2/|a-b|$ gives the reciprocal
sines of the angles at the pivots.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
