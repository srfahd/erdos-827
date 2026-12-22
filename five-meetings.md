# Separating third jets at five common points

**Fahd Afwallah · 22 December 2026 · Research proof for review**

We strengthen the [seven-point argument](seven-meetings.md), called
**J** below. Compare also the
[six-point argument for problem 831](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/comparison.md),
whose [review](https://erdosproblemaday.com/submission/phr8fb) left
the geometric input unverified. We use J independently of that argument.

**Theorem.** For regular real analytic open graphs of distinct
absolutely irreducible real plane curves of degrees at most $D$, let
$H$ be a nonzero polynomial of degree at most $b$ in
$(x,y,y',y'',y''')$. Each graph can be cut at $O_{D,b}(1)$ points,
independently of the other graphs, so that each surviving piece
has its third jet on the wall $H=0$ or in a single component of
$H\ne0$. Pieces sharing five distinct points have the same component
or are both on the wall.

Consequently $N$ such curves can be cut to at most four meetings per
pair of pieces from different curves at cost $O_{D,\epsilon}(N^{5/4+\epsilon})$.
Apply J §8 with five in place of seven, obtaining at least ten meetings
across the two perturbation signs. The
[application](five-threshold.md) uses five-element subsets of nine marks.

The new step concerns two nearby centers. Two meetings close to
the centers enforce growth of the graph difference on the way out.
That growth excludes part of the range of exponents that could
account for three more meetings farther away.

## 1. Five marks and one intermediate case

Use the compactness construction and individual profiles of J §1
with five marks $x_1<\cdots<x_5$, assuming different labels.
Write $h=f-g$, $I=[x_1,x_5]$, $L=x_5-x_1$. On two additive scales,
common centers or separated scales, J §§2–8 already yield a contradiction
using four of the marks including the extremes. Thus assume there are
two centers with separation $d=o(L)$ which are not common. They lie
on the same side. Reflect the axis if necessary so both lie to the
left, reflecting the jet coordinates and wall as well. Write
$z=x-\max(c_f,c_g)$, so the two distances are $z,z+d$.

Call a mark near when $z=O(d)$, far when $z/d$ is infinite.
There is at least one of each. Four near marks would give separated
or two additive scales after restriction, and four far marks would
give common or two additive scales. This is the restriction argument
in J §2. Thus either two or three marks are near, the rest far.

We use the profile notation $\sim$ of J, meaning relative error
infinitesimal. The first jets have the same algebraically independent
type over the wall field $A$ as in J §2. Every nonzero expression
$U\in B=A(x,y,y')^{\rm rc}$ has equal values on the two graphs in
each closed gap between consecutive meetings, with at least four
distinct equality positions. This follows by the sign argument of
J §2, using the meetings themselves if the slope derivative vanishes.
In particular a near and a far equality occur.

Both profiles must be constant. Indeed one varying exponent or
two different nonzero exponents are excluded by the logarithmic
derivative test at the end of J §2. That test in these two cases
uses only the individual profiles, the derivative comparison at
a critical point and the existence of two such critical points.
Separation of the centers was needed there only to exclude *equal*
nonzero exponents. Here that last case would imply equal leading
coefficients to relative $o(1)$ by the far equality. This contradicts
the near equality, since $(z+d)/z$ is bounded away from one there.
The constant profiles agree by any equality.

## 2. A variable second derivative residual

The entire constant-lower-profile argument of J §6 works here.
Indeed $\tau=\min(L,z)$ is positive and Lipschitz, the two disks
needed for (9) are available, and the gap comparison (8) holds at
each center distance. Both distance ranges reach scales comparable
to $L$. Thus the dominant index is the same at both and at $L$.
There was no further use of separation in J §6.

It follows as in J §7 that the second jets have the same
algebraically independent type. If every second derivative residual
$s-R(x,y,y')$ with $R\in B$, $s=y''$, has constant profile on
both graphs, these constants agree by J §6. All nonzero second-jet
expressions then have common constant profiles by factorization,
and J §6 applied at order three gives a contradiction.

Fix a residual $K=s-R$ with a variable profile. Write $k_1,k_2$
for its values and use a separating threshold $S$ in the third
derivative as in J §7. With $v=y'$ write
$$
 F(x,y,v,K)=S(x,y,v,R+K)-R_x-vR_y-(R+K)R_v .
$$
Order the graphs so $k_1'\ge F_1,\ k_2'\le F_2$, with one strict.
The gap of $K$ over $B$ and representation (12) in J §7 apply.

Consider a position where
$$
 k_1/k_2\sim1,\qquad k_1'\le (k_1/k_2) k_2'.                  \tag{1}
$$
If such a position exists, the argument for J (13) up to its
last use of separation gives
$$
 k_i'\sim F_i,\qquad F\sim C_0 |K|^r,\qquad
 p_1=p_2=p\ne0,\qquad r=1-1/p .
$$
Here $C_0$ is an expression in $B$ with common constant leading
value. Indeed (1) sandwiches both derivatives between equivalent
nonzero values, and the equivalences persist on the individual
types. A constant profile on one side would have
$L|k_i'/k_i|=o(1)$ there, impossible by (1) and the other profile.
Comparing powers gives $p_i-1=rp_i$. The two logarithmic derivatives
at (1) are equivalent, so (1) occurs at a far position. It follows
that for some common nonzero $C$,
$$
        k_i\sim C(x-c_i)^p.                                    \tag{2}
$$
In particular the ratio is never equivalent to one at a near
position.

Let $l$ be the dominant index of the equation
$$
 h''=a h+b h'+k_1-k_2,\qquad a\sim R_y,\quad b\sim R_v,         \tag{3}
$$
from J (5) with errors absorbed as in J §6, retaining zero coefficients.
For $l=0$ the local estimate in J §7 forces $k_1/k_2\sim1$ at
both endpoint zeros. If this equivalence fails anywhere inside,
the two-level argument at the end of J §7 produces (1), contradicting
the near endpoint. If it holds throughout, the two nonzero powers
must agree by comparing the ratio at $z$ and $2z$ in the far region.
A single varying profile is excluded by the same comparison. This
again contradicts the near endpoint.

For $l=1,2$ the positive-solution argument of J §7 applies to (3).
After division by that solution, differentiation and multiplication
by a positive factor we get a function with at least four zeros
whose derivative is a positive multiple of $k_1-k_2$. Thus the
difference has at least three distinct zeros, with a zero inside
the open span of every three consecutive meetings. At least one zero
has nonpositive derivative, since strictly positive crossings cannot
follow one another without an intervening zero. This proves (1)
somewhere and hence (2). Three near meetings are now impossible.
There are exactly two near marks and three far marks.

## 3. Growth before the first far mark

Let $\epsilon$ be an infinitesimal upper bound for both absolute
relative errors in (2). Take a scale $Z$ such that
$$
 Z/d\ \text{is infinite},\qquad \epsilon Z/d=o(1),\qquad
 Z/z(x_3)=o(1).
$$
For example use $Z/d=\min(\epsilon^{-1/2},\sqrt{z(x_3)/d})$
with positive $\epsilon$. For $z(x_1)\le z\le 2Z$, after an overall
sign choice on (3), the forcing $q=\pm(k_1-k_2)$ satisfies
$$
             q\sim |C|\,|(z+d)^p-z^p|>0 .                    \tag{4}
$$
Indeed the difference divided by the larger power is bounded
below by a positive constant times $\min(1,d/z)$.

Suppose $l=2$. Then $L^2|a|+L|b|=o(1)$ uniformly. The positive
homogeneous solution $Y$ with initial data $1,0$ at the left
endpoint satisfies $Y\sim1$ and $LY'=o(1)$ by J §6. Set
$u=\pm h/Y$ with the sign of (4), viewed as a function of $z$.
For some $\mu\sim1$ we have
$$
                    (\mu u')'=\mu q/Y,                         \tag{5}
$$
using the integrating factor with logarithmic derivative
$2Y'/Y-b$. Therefore $u$ is strictly convex in the coordinate
given by $\sigma(z)=\int_{z_2}^z dw/\mu(w)$. It vanishes at $z_1,z_2$, the two
near marks. In particular it is positive and increasing after
$z_2$ through $2Z$. For each standard $0<t<1$,
$$
          0<u(tZ)/u(Z)\le \sigma(tZ)/\sigma(Z)\sim t.
$$
Since $Y\sim1$, we obtain $|h(tZ)|/M(Z)\le(t+o(1))|h(Z)|/M(Z)$
with $M$ as in J §5. By J §§4–5 the normalized Laurent limit of $h$ at scale $Z$
is nonzero. Its value at $t=1$ is nonzero too, since otherwise
it would vanish on $(0,1)$ by this inequality. Thus its smallest
exponent is at least one.

For $p>0$ we have a stronger conclusion. Start integrating (5)
at a point $\xi$ between $z_1$ and $z_2$ with $u'(\xi)=0$.
For standard $0<t\le2$,
$$
  \int_\xi^{tZ}((w+d)^p-w^p)\,dw\sim d(tZ)^p .
$$
Indeed evaluate the primitive
$((w+d)^{p+1}-w^{p+1})/(p+1)$, whose lower endpoint contributes
$O(d^{p+1})$. Thus $\mu u'(tZ)\sim |C|d(tZ)^p$. Integrate again
from $z_2$ to obtain
$$
             u(tZ)\sim |C|d(tZ)^{p+1}/(p+1).
$$
For this step the derivative estimate is uniform on every standard
compact subinterval of $(0,2]$, and the part below $\eta Z$
costs $O(\eta |C| d Z^{p+1})$ by monotonicity of $\mu u'$.
Hence the Laurent limit is a multiple of $t^{p+1}$. In all cases
with $l=2$ the least exponent at scale $Z$ is at least
$$
                         s_*=\max(1,p+1).                      \tag{6}
$$

## 4. The three remaining meetings

On $Z\le z\le z(x_5)$ the centers are common in the sense of J.
All second-jet expressions have equivalent values on both graphs.
Indeed (2) gives $k_1\sim k_2$ and the gap of $K$ over $B$ makes
each polynomial in $K$ dominated by a single term. For algebraic
expressions apply the coefficient-ratio argument of J §7. Now use
J §5 for $m=3$ with opposite weak residual signs from $S$. The
common annulus, normalizations and sign argument apply on this
whole range including $Z$, since no endpoint zero is required to
derive J (6)–(7) or to count variations. Center the expansion at
$\max(c_f,c_g)$ throughout. The coefficient comparisons transfer
since both distances divided by $z$ are equivalent to one uniformly
on the far interval and its fixed multiplicative enlargements.

Write $P(E)$ for the limiting nonzero operator in J (6).
If $\deg P\le2$, its active list has at most two sign changes,
excluding three meetings. In particular this covers $l=1$.
To see this, at fixed lower jet coordinates, (12) of J and the
multiplicative gap formula J (1) give $K F_K/F=r+o(1)$.
Therefore at far scales
$$
 zS_s=zR_v+z F_K=zR_v+p-1+o(1),
$$
since $F_i\sim k_i'\sim p k_i/z$. For $l=1$ we have
$z|R_v|$ infinite by (8) of J, so the second derivative term
dominates the third. For $l=2$ we have $z|R_v|=o(1)$, including
the possibility $R_v=0$.

It remains that $l=2$ and $\deg P=3$. Normalize $P$ to be monic.
Its two highest coefficients come from
$$
          E(E-1)(E-2)-(p-1)E(E-1).
$$
Thus the sum of its three roots with multiplicity is $p+2$.
But $3s_*>p+2$ for every $p\ne0$. At most two roots counted with
multiplicity are real and at least $s_*$. By (6) and the ordering
of active exponents between noncomparable scales in J §5, every
exponent active at the three far marks is at least $s_*$.
On this restricted list the sign-variation argument of J §5
charges only real roots in $[s_*,\infty)$, since the nonzero
forcing powers have a single sign. Thus it allows at most two
changes. The three far meetings require at least three, counting
coalescing zeros by Rolle's theorem. This contradiction proves
the theorem.

OpenAI Codex (GPT-6) and its subagents developed the proof under
Fahd Afwallah's direction. No separate human review is claimed.
