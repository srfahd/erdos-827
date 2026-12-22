# Arbitrary directions in thin packets of points

**Fahd Afwallah · 22 December 2026 · Proposed partial result for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Call a set rainbow if its unordered triangles have pairwise distinct
circumradii. General position means no three collinear and no four
concyclic. Start with $J$ distinct planar markers in general position.
Prescribe a nonzero real vector $v_a$ at each marker $a$. A packet at
$a$ consists of points close to $a$ with every secant direction close
to the unoriented line of $v_a$. The directions may be chosen
arbitrarily, even in dependence on the markers.

**Theorem.** There are positive distance and angular tolerances,
depending only on the finite marker and vector data, for which the
following holds. Let $P$ be the union of such packets, in general
position, with $n$ points in total, $J\le n$, and at most $C_0 n/J$
points per packet. Let $M\ge1$ bound the number of markers on each
real absolutely irreducible plane curve of degree at most 30 other
than a line or circle. Put
$$
 H=\min(M,\sqrt J),\qquad
 T=\max\{J,\sqrt{nH},nH/J\}.
$$
Then $P$ has a rainbow subset taking at most one point per packet
and of size
$$
              \gg_{C_0} \min\{J,(n^2/T)^{1/5}\}.                   \tag{1}
$$
In particular one can always use $M=J$. For $J\asymp n^{2/3}$
this gives size $\gg n^{4/15}$. For $J\asymp\sqrt n$ and $M=O(1)$
it gives $\gg n^{3/10}$. No distinctness assumption on the marker
radii is required.

The [earlier packet argument](notes/packets.md) used generic
directions to make a first variation ratio injective and regular
at all other markers. We use two possible pivots to control
stationary ratios, and count the levels that may repeat often.
The proof uses elementary geometry and Bézout's theorem.
It gives no uniform lower bound on the tolerances or evidence that
arbitrary sets admit this decomposition. The unrestricted threshold
remains open.

## 1. First variations and nonstationary triangles

For distinct markers $x,a,b$ write $C$ for the circumcenter, $R$ for
the radius, $\Delta=\det(a-x,b-x)$, and $\lambda_i$ for the affine
barycentric coordinates of $C$. Write $D_i$ for differentiation in
the direction $v_i$ of vertex $i$ alone, holding the vectors fixed.
We have
$$
 \lambda_a=\frac{|b-x|^2(b-a)\cdot(x-a)}{2\Delta^2},\qquad
 R D_iR=\lambda_i(i-C)\cdot v_i .
                                                                    \tag{2}
$$
The first formula follows by solving the two equidistance equations
for $C$ and the other coordinates follow by permutation.
For the second, differentiate the three identities
$|i-C|^2=R^2$, multiply by the corresponding barycentric coordinates
and add. The center velocity cancels.

Discard marker triangles in which some $D_iR$ vanishes. There are
$O(J^2)$ of them. A zero barycentric coordinate gives a right angle,
so fixing the right vertex and one other marker puts the third on
a line. If $(i-C)\cdot v_i=0$, fixing $i$ and another marker places
the center on a fixed line through $i$ and on a perpendicular
bisector missing $i$. There is at most one such center and the
circle has room for at most one further marker. We call the remaining
triangles nonstationary.

We consider only triples of actual points in distinct packets,
called transversal triangles. Choose the tolerances sufficiently
small that the packets are disjoint and distinct marker radii give
disjoint intervals of possible actual radii. This uses continuity
and a finite list. Thus any one actual radius specifies one marker
radius. In each packet order points by their projection along $v_i$,
taking angular tolerance below $\pi/4$. For each nonstationary
marker triangle the actual radius is strictly monotone separately
in each of the three packet orders, with a fixed sense in each.
Indeed the corresponding partial derivatives along normalized,
positively oriented secants have constant nonzero signs in a
neighborhood, by (2). Integrate on each segment. All these conditions
can be enforced simultaneously by shrinking the tolerances.

Here and below the **two-circle rule** means that a pair of points
and a prescribed radius give at most two circles, each with room
for at most one further point in a set in general position.

## 2. Choosing a pivot by two derivative tests

Fix a nonstationary marker triangle. Set
$$
 U=\lambda_a(a-C)\cdot v_a,\qquad
 V=\lambda_b(b-C)\cdot v_b,\qquad
 W=\lambda_x(x-C)\cdot v_x.
$$
We will use $x$ as pivot when $D_x(U/V)\ne0$, or $a$ when
$D_a(W/V)\ne0$. Fix any ordering of the three roles for this test.

**Lemma 1.** At most $O(J^2H)$ ordered nonstationary marker triangles
fail both tests.

For the proof fix $x,a$ and let $b$ vary. Introduce the vector
$$
 F=(\lambda_b D_xU-U D_x\lambda_b)(b-C)
                +U\lambda_b D_xC .
$$
Let $G$ be the analogous vector with $x,a$ exchanged and $W$ in
place of $U$. The numerators of the two quotient derivatives after
multiplication by $V^2$ are $F\cdot v_b$ and $G\cdot v_b$. Thus
simultaneous failure implies $\det(F,G)=0$.

After clearing denominators the determinant is a polynomial
$P_{xa}(b)$ of degree at most 30. Indeed $C$ has denominator
$\Delta$ and numerator of total degree at most three in the
vertices, up to constants. Each $\lambda_i$ has denominator
$\Delta^2$ and numerator degree at most four, and $U,W$ have
denominator $\Delta^3$ and numerator degree at most seven.
A directional derivative increases the denominator power by one
and the numerator degree bound by one. The two vectors therefore
have denominator $\Delta^7$ and numerator degrees at most 15.

Omit the $O(J)$ ordered pairs for which either $v_a$ or $v_x$
is parallel to $a-x$. For every other pair this polynomial is
nonzero. To see it, write $L$ for the line through $a$ perpendicular
to $a-x$. At $b\in L$ other than $a$,
$$
 \lambda_a=0,\qquad C=(x+b)/2,\qquad
 \lambda_x=\lambda_b=1/2.
$$
By (2),
$D_x\lambda_a=|b-x|^2(b-a)\cdot v_x/(2\Delta^2)$.
The vector $D_a C$ satisfies
$$
 (b-x)\cdot D_a C=0,\qquad
 (a-x)\cdot D_a C=(a-C)\cdot v_a .
$$
Consequently $F$ is a nonzero multiple of $b-C$ while $G$ is
not parallel to it, provided
$$
 (x+b-2a)\cdot v_a\ne0,\qquad (x-b)\cdot v_x\ne0,\qquad
 |b-x|^2\ne0.                                                       \tag{3}
$$
These hold at generic real points of $L$. The same determinant
calculation on $L$ holds over the complex numbers under (3),
with dot products extended bilinearly. In particular the
orthogonal complement of $b-x$ does not contain $b-x$.

The bound $O(J^2 M)$ now follows by factoring each polynomial.
Line and circle factors have bounded marker populations. Nonreal
irreducible factors have only boundedly many real points by
intersection with their distinct conjugates. We prove the other
bound $O(J^{5/2})$ by controlling common factors.

**Claim.** For any fixed real absolutely irreducible nonlinear
noncircular curve $B$ of degree at most 30 with infinitely many real
points, at most $O(J)$ ordered pairs have $P_{xa}$ vanishing
identically on $B$.

For each fixed $a$, omit the $O(1)$ choices of $x$ for which $L$
meets the projective closure of $B$ at infinity or with a repeated
intersection. The lines for different $x$ are distinct by general
position. There are boundedly many excluded directions at infinity.
For tangencies or singular intersections use the polar of the
homogeneous equation of $B$ with respect to $a$. Its directional
derivative in homogeneous coordinates is nonzero, since otherwise
the equation in coordinates with $a=[0:0:1]$ is a binary form,
impossible for an irreducible curve of degree at least two.
Bézout gives only boundedly many such intersections away from $a$.
If $a$ is a smooth point on $B$, omit its tangent too. Singular
markers $a$ on $B$ are bounded in number, so we may first omit
all their pairs.

For each fixed $x$, omit pairs for which some intersection
$b\in B\cap L$, $b\ne a$, satisfies $(x-b)\cdot v_x=0$ or
$|b-x|^2=0$. These conditions put $b$ on one of three complex
lines through $x$, hence give boundedly many choices of $b$.
The case $b=x$ is impossible on $L$. For each other $b$, the real
point $a$ satisfies $(b-a)\cdot(x-a)=0$. This gives a circle for
real $b$ and its imaginary part gives a line for nonreal $b$.
Thus general position bounds the number of $a$ by three per $b$.

For every remaining pair with $B$ dividing $P_{xa}$, each
intersection on $L$ other than $a$ must satisfy
$(x+b-2a)\cdot v_a=0$ by (3). This gives at most one point since
$v_a$ is not parallel to $a-x$. All intersections are simple and
finite. Hence $B$ must be a conic containing $a$. The same exclusions
with $a,x$ exchanged cost another $O(J)$ pairs and force $x\in B$,
since the determinant only changes sign on exchanging these roles.

For completeness translate $a$ to the origin and write the conic as
$q(y)+l(y)=0$ with $q,l$ homogeneous of degrees two and one.
Both are nonzero and $l$ does not divide $q$. Write $J_0$ for a
quarter-turn and $A(u)=v_a\cdot u$. In the direction $u$ of $x$
the second intersections with the conic are
$$
 x=-l(u)u/q(u),\qquad b=-l(J_0u)J_0u/q(J_0u).
$$
The denominators are nonzero by irreducibility and the exclusions
at infinity. The necessary equation becomes
$$
 l(u)A(u)q(J_0u)+l(J_0u)A(J_0u)q(u)=0.                            \tag{4}
$$
This binary form is nonzero. If $q$ and $q\circ J_0$ are coprime,
an identity would imply $q\mid l A$, which would force $l\mid q$.
If they share a projective root they are proportional. Indeed a
shared nonisotropic root and its quarter-turn are distinct and
both roots of $q$, and a shared isotropic root brings its conjugate
by reality. The proportionality constant is $1$ or $-1$. The first
case makes $q$ proportional to the Euclidean quadratic form and
the real conic a circle. In the second case an identity in (4)
would make $l A$ invariant under a quarter-turn. A nonzero real
product of linear forms cannot be proportional to the Euclidean
quadratic form. Thus (4) permits only boundedly many directions
per $a$, proving the claim.

Successively remove the remaining markers on a curve as in the
claim whenever it holds more than $\sqrt J$ remaining markers.
There are at most $\sqrt J$ removed sets, pairwise disjoint.
Curves with only finitely many real points have bounded real
population since those points are singular. For any nonzero
$P_{xa}$ its factors hold $O(\sqrt J)$ residual markers. On each
removed set the polynomial holds only $O(1)$ markers by Bézout
unless it contains the whole corresponding curve. For a removed
set of size $s$ this last case costs $O(Js)$ by the claim.
Summing gives $O(J^{5/2})$, including the originally omitted
pairs. Together with the $M$ bound this proves Lemma 1.

## 3. Repeated levels of the first variation

**Lemma 2.** After discarding another $O(J^2)$ ordered marker
triangles, for each fixed ordered base $a,b$ and any finite
nonzero real $r$, at most $O(H)$ remaining nonstationary pivots
$x$ satisfy $U/V=r$.

Write $Q_i(x)=|x-i|^2$ and let $\ell$ denote signed distance
to the oriented line $ab$. Move the endpoints with velocities
$v_a,-r v_b$ and use a dot for this derivative. Away from the
base line,
$$
 f(x)=\frac{\ell(x)}{\sqrt{Q_a(x)Q_b(x)}},\qquad
 |f(x)|=1/(2R).
$$
The level equation implies $\dot f=0$, hence
$$
 D(x)=\ell(x)(\dot Q_a Q_b+Q_a\dot Q_b)-2\dot\ell(x)Q_aQ_b=0.       \tag{5}
$$
This polynomial of degree at most five is nonzero. Otherwise
restricting to the base line forces $\dot\ell$ proportional to
$\ell$. The unit length of the normal forces that multiple to be
zero. Then relative primality gives $Q_a\mid\dot Q_a$, impossible
for a nonzero endpoint velocity. This proves the $M$ bound.

For the $\sqrt J$ bound use the same removed marker sets as in
Lemma 1. For a fixed associated curve $B$ only $O(J)$ ordered
bases $a,b$ admit **any** such $r$ for which $B$ divides (5).
Here are the details. In coordinates $z=X_1+iX_2$, $w=X_1-iX_2$
identify real markers with their complex coordinates. The equation
of $B$ has equal degree $m$ in $z$ and $w$ by reality. We have
$m\ge2$, since a real bidegree $(1,1)$ equation gives a line or
circle when it has infinitely many real points. Outside $O(1)$
values of $a$ the fiber $z=a$ has $m$ distinct finite roots in
$w$, by the leading coefficient and discriminant. These are
nonzero polynomials by absolute irreducibility and separability.
Now $Q_a=(z-a)(w-\bar a)$ and at $z=a$ the right-hand polynomial
in (5) is a nonzero constant times
$(w-\bar a)^2(w-\bar b)$. Indeed $\dot Q_a$ there is
$-v_a(w-\bar a)$ in complex notation and $\ell(a,w)$ is a nonzero
multiple of $w-\bar a$. Therefore at least one root is $\bar b$.
This permits only $O(1)$ choices of $b$ per nonexceptional $a$.
The exceptional $a$ cost $O(J)$ bases too.

Discard triangles with pivot in a removed set and base among its
exceptional bases just counted, using all role permutations. This
costs $O(J^2)$ by disjointness. For a fixed remaining base and
level, each removed set supplies only $O(1)$ pivots by Bézout,
or none if its curve divides (5). The residual markers supply
$O(\sqrt J)$ by factorization as before. This proves Lemma 2.

## 4. From marker equations to actual comparisons

For each remaining marker triangle after Sections 1–3 choose a
working pivot by Lemma 1 and order the other vertices once and
for all. Denote the roles after this choice by $x,a,b$. Thus
$D_x(U/V)\ne0$. The same roles are used for every actual triangle
on these three packets.

Fix distinct actual points $a_1,a_2$ in packet $a$ and $b_1,b_2$
in packet $b$. Write their differences as $s_a e_a,s_b e_b$
respectively, where $s_a,s_b$ are signed, nonzero, and the vectors
$e_i$ have lengths $|v_i|$ and directions close to $v_i$.
Along the straight interpolation $a(t),b(t)$ define
$$
 U_*(y)=\int_0^1 \nabla_a R(y,a(t),b(t))\cdot e_a\,dt,\qquad
 V_*(y)=\int_0^1 \nabla_b R(y,a(t),b(t))\cdot e_b\,dt .
$$
For an actual pivot $y$ in packet $x$, equality of the two radii
forces $U_*(y)/V_*(y)=-s_b/s_a$. As the tolerances tend to zero
these ratios and their first derivatives in $y$ converge uniformly
near each relevant marker to the corresponding ratio of partial
derivatives at the marker base. Its value at $x$ is $U/V$ by (2).
This follows from smoothness on compact neighborhoods separated
from zero determinants, and nonvanishing of the denominator.
There are only finitely many marker triples.

Shrink the tolerances again. For each fixed marker base, the
distinct marker ratios have disjoint neighborhoods containing
the corresponding actual values. Also the derivative of the
actual ratio along every positively oriented secant direction
in a working pivot packet has one strict sign throughout its
ball. Thus at most one actual pivot per such packet is possible,
by integration along the segment between any two candidates.
Lemma 2 now allows at most $O(H)$ actual pivots in total for
these four anchors. This conclusion needs no lower bound on
their two secant lengths or on the angle between the directions.

## 5. Counting the triangles in groups

For an arbitrary scale $J\le B_0\le n$ put $t=\lceil B_0/J\rceil$.
Divide every packet in its order into at most $t$ consecutive
blocks of size $O_{C_0}(n/B_0)$. For a fixed actual pivot and
radius, at most $2J$ ordered pairs of base packets occur by the
marker two-circle rule. For one ordered pair the base points
realizing the radius form a strictly monotone matching by Section 1.
Their block pairs consequently number at most $2t$, by following
both indices in their monotone orders. Thus grouping by actual
pivot, actual radius and ordered pair of blocks uses $O(B_0)$
groups per pivot and radius.

Take $B_0=T$ and the working pivot choices of Section 4.
The sum of squared group sizes counts comparisons. A shared
base endpoint costs $O(n^3)$ over all groups by the two-circle
rule. The number of ordered pairs in common blocks is
$O_{C_0}(n^2/T)$, so there are $O_{C_0}(n^4/T^2)$ quadruples
with four distinct anchors. They cost $O_{C_0}(n^4H/T^2)=O_{C_0}(n^3)$
by Section 4. Each radius uses $O(nT)$ groups. Cauchy–Schwarz
therefore bounds the sum of squared radius counts by $O_{C_0}(n^4T)$.

The discarded marker triangles number $O(J^2H)$, representing
$O_{C_0}(n^3H/J)$ actual triangles. Each actual radius occurs at
most $O(n^2)$ times by the two-circle rule. Thus the discarded
triangles contribute at most $O_{C_0}(n^5H/J)$ in squared counts.
Adding by $(u+v)^2\le2u^2+2v^2$, the counts $m_R$ of **all**
transversal triangles satisfy
$$
                        E=\sum_R m_R^2\ll_{C_0} n^4 T .           \tag{6}
$$

## 6. Five vertices and the choice of a transversal

We need a bound at a prescribed pivot, which need not be the
working pivot of Section 4. Write $m_{y,R}$ for the counts
through $y$ among all transversal triangles. We claim
$$
 E'=\sum_{y,R}m_{y,R}^2
       \ll_{C_0} n^3\max\{J,n^{3/4}\}+n^4/J .                      \tag{7}
$$
For this bound discard only the $O(J^2)$ marker triangles in
Section 1. Their actual triangles cost $O_{C_0}(n^4/J)$ by the
$O(n)$ upper bound per pivot and radius. Group all the others
at every prescribed pivot using $B_0=\max\{J,n^{3/4}\}$ in
Section 5. There are now at most $O_{C_0}(n^{5/2})$ quadruples.

For clarity we give the elementary comparison bound, including
the multiplicity argument of [incidences.md §2](incidences.md).
For four distinct anchors $a,b,c,d$, the pivot lies on
$$
 Q_a Q_b\ell_{cd}^2-Q_cQ_d\ell_{ab}^2=0,                         \tag{8}
$$
where $\ell_{ij}$ is signed distance to the line $ij$.
This is nonzero by restriction to the first line. Lines and
circles contain at most three actual points, and nonreal factors
have bounded real population by intersection with their conjugates.
These cost $O_{C_0}(n^{5/2})$ altogether.

Each remaining real absolutely irreducible component has weight
$O(n^2)$ in ordered quadruples. Indeed fix $a,b$ and use the same
complex coordinates and fiber argument as for (5). A component with
bounded real population can simply be charged directly. For every
other one its degree in $w$ is at least two and its generic fiber
has that many distinct finite roots. At $z=c$ polynomial (8) is a
nonzero constant times $(w-\bar a)(w-\bar b)(w-\bar c)^2$.
Hence $c$ is one of the boundedly many exceptional fibers or
the component passes through $(c,\bar a)$ or $(c,\bar b)$.
There are only boundedly many such $c$, since the equation has
no line factor. The same holds for $d$, proving the weight bound.

Let $I$ be the resulting weighted incidence count. The sum of
weights is $O_{C_0}(n^{5/2})$. Squaring degrees at the $n$ pivot
points and using Bézout on pairs of distinct components gives
$$
 I^2\ll_{C_0} n(n^2 I+n^5),\qquad I\ll_{C_0} n^3 .
$$
Including shared endpoints, the squared group sum is $O_{C_0}(n^3)$.
Cauchy–Schwarz over the $O(B_0)$ groups per pivot and radius
proves (7).

Take $k=\min\{J,(n^2/T)^{1/5}\}$ and sample at probability
$p=c k/n$. For conflicts between distinct transversal triangles
with equal radii on four, five and six vertices the respective
counts are $O(n^3),O(E'),O(E)$. For four vertices choose a
triangle and a common edge and apply the two-circle rule.
The expected number of sampled pairs in one packet is
$O_{C_0}(n^2p^2/J)$. Relative to the expected sample size $np$,
the total expected deletion cost is at most a constant times
$$
 c k/J + c^3 k^3/n
 + c^4 k^4\left(\frac{\max\{J,n^{3/4}\}}{n^2}
                   +\frac1{nJ}\right)
 + c^5 k^5 T/n^2 .
$$
Each factor following a power of $c$ is bounded, using
$k\le J$, $k\le n^{3/10}$, $T\ge J$ and $k^5T\le n^2$.
For sufficiently small $c$ depending only on $C_0$ some sample
retains at least $ck/2$ points after deleting one point per
sampled pair or conflict. This proves the theorem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed the
argument at Fahd Afwallah's request. It awaits external review.
No independent human review or formal verification is claimed.
