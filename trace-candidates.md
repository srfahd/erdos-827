# How many base pairs survive a test by disk traces?

**Research diagnostic for [827](https://erdosproblemaday.com/problem/827) · 22 December 2026**

Let $P$ have $n$ points, no three collinear and no four concyclic.
For two disks and four specified distinct anchors, call a point of
$P$ outside the four anchors exceptional if it lies on either
boundary or its two strict membership tests differ.
For $0\le h\le n$ count the ordered quadruples $(a,b,c,d)$ for
which two equal-radius disks through $a,b$ and $c,d$, respectively,
can be chosen with transversely crossing boundaries and at most
$h$ exceptional points. Require each boundary to avoid the other
pair of anchors. Write this count as $Z_h(P)$.
An intersection of the boundaries need not be an input point.

**Claim.** $Z_h(P)=\Theta(n^3(h+1))$ uniformly for every
such $P$ and all integer $h$ for sufficiently large $n$.
One may even take an initial set $P$ whose triangles already
have pairwise distinct circumradii. For this generic example,
for each $h$, at least
$\Omega(n^3(h+1))$ ordered quadruples can each be assigned their own
new pivot $x$ outside $P$ so that

* the two disks are those of $xab,xcd$ and there are no other
  original points on their boundaries,
* the full enlarged set is in general position and the only
  ties are the prescribed pairs of triangles, each with its own
  radius.

The test for exceptional points uses only the original set $P$
throughout. The enlarged set may be much bigger. In particular
this construction yields no comparable lower bound for
quadruples with a pivot **in** $P$.

## 1. Sampling in the space of circles

Fix one witness per counted quadruple. Retain each input point
independently with probability $p=1/(h+2)$. The probability of
retaining all four anchors and no exceptional point of that
witness is at least $p^4(1-p)^h\gg p^4$.

Given a sample of size $s$, use parameters $(u,v,t)$ for a
circle with center $(u,v)$ and squared radius $t+u^2+v^2$.
The equation for passing through a fixed point $(i,j)$ is the
plane
$$
                      2iu+2jv+t=i^2+j^2 .
$$
For each successful witness the two parameters lie in the
relative interiors of edges in the arrangement of the $s$
planes. They belong to the closure of a **common open cell**.
Indeed signs on the other planes agree strictly. On each anchor
plane one parameter gives equality and the other a strict sign.
The open segment between them therefore lies in a single cell.
We can use the whole arrangement, ignoring the constraint on
squared radius inside the segment.

Each ordered pair of edges determines the ordered anchors up
to at most four choices. All triples of planes meet transversely
by noncollinearity, and no four concur. By the
[sum of squared cell complexities in dimension three](https://www.csun.edu/~ctoth/Handbook/chap28.pdf#page=11)
(Aronov, Matoušek and Sharir), the total number of edge pairs
on common cells is $O(s^3)$ for $s\ge 4$. For $s<4$ there is no
success. Taking expectations gives
$$
           p^4 Z_h(P)\ll \mathbb E[s^3]\ll (np)^3,
$$
since $np\ge 1/2$ for $n\ge2$. This gives the upper estimate.

## 2. Rotating a center on an arbitrary input

Take $n$ sufficiently large. For each $c$ choose $a$ among the
farther half of the other points from $c$, and take any $b$
distinct from them. Write $o,R_0$ for the center and radius of
$abc$. At least $\lfloor n/2\rfloor-6$ points $d$ besides
$a,b,c$ have distance strictly less than $2R_0$ from $c$.
Indeed $|a-c|\le 2R_0$ and at most three points can tie in
distance from $c$.

Consider centers $c+R_0 u(t)$ where $u(t)$ is the unit vector
obtained by rotating $(o-c)/R_0$ through angle $t$.
The moving boundary of radius $R_0$ passes through each such
$d$ twice, with simple crossings. Neither event occurs at
$t=0$ by general position. For each $d$, at most one occurs at angle $\pi$.
Thus one of the two directions of rotation gives an open
semicircle $0<t<\pi$ with events for at least $\lfloor n/5\rfloor$
different outside points. Use that direction. By finiteness,
choose $\varepsilon>0$ so that these selected events lie in
$(\varepsilon,\pi-\varepsilon)$ and no outside point is met on
$[0,\varepsilon]$. Here and below outside means outside $a,b,c$.

Increase the common radius slightly to $R>R_0$. Avoid all
triangle radii and half the distances of all pairs of $P$.
Use a fixed center through the chord $ab$ tending to $o$ as
$R\downarrow R_0$, and the moving center $c+Ru(t)$.
The original center separation $2R_0\sin(t/2)$ stays strictly
between zero and $2R_0$ on $[\varepsilon,\pi-\varepsilon]$.
By continuity the two new boundaries still cross transversely
there. The disk tests agree on all outside points initially,
and no outside point is encountered before $\varepsilon$.
The selected simple crossings persist. All events are now
simple and no two are simultaneous, by the exclusions on $R$.

At the first encounters with the first
$\min(h+1,\lfloor n/5\rfloor)$ distinct outside points $d$,
the two disk tests away from the four anchors differ on at
most $h$ points. Every disagreement requires an encounter
earlier in this turn. The two boundaries contain exactly their
two specified anchors each. Each ordered choice gives a different
quadruple, proving the uniform lower estimate.

For each choice the common radius may be varied further on an
open interval while keeping the chords $ab,cd$ fixed. The centers
vary continuously on their chosen branches since neither chord
is a diameter. This retains all strict tests and the transverse
crossings. Each such interval yields infinitely many possible
pivots as a crossing point $x$ determines the radius from $xab$.
If we require only general position, we can add a different
pivot for each of these quadruples except the $O(n^2)$
[line cases](proper-factors.md). The comparison has no circular
component by §2 of that note. Thus Bézout lets us avoid all
lines through two and circles through three existing points
at every step.

## 3. Realizing only the prescribed repetitions

Now choose the $2n$ original coordinates algebraically independent
over the rationals. No distances or circumradii repeat on
distinct pairs or triples. Indeed varying one unshared point
changes the value, so each forbidden equality is a nontrivial
polynomial condition after clearing denominators. There are also
no parallel disjoint bases.

For each selected quadruple let $F$ be the comparison polynomial
of [the factorization note](proper-factors.md). It is an
irreducible real sextic. Indeed parallel bases, the line
configuration of §1 of that note, equal base lengths and either
shared-side radius equality are all excluded on $P$. The
crossings obtained by varying the radius give infinitely many
distinct real points on $F$, since the triangle with base $ab$
recovers that radius. Thus $F$ is absolutely irreducible, since
otherwise the real points lie on intersections of distinct
complex factors. This applies to every selected quadruple.

Keep just one ordering of each matching, losing at most a factor
eight. Different matchings here have different sextics. Every
anchor of a comparison is a zero, and no other original point
is a zero since $P$ has no ties. For different matchings of the
same four anchors, [equation (1) of §3](proper-factors.md)
distinguishes them. On the isotropic fiber through $a$ the only
missing root among the four conjugate coordinates is the mate
of $a$.

Add crossings in turn, allowing any finite number of pivots per
selected matching. At each step choose
a point of the current varying family outside the following
finite exceptions on its sextic.

* Exclude singular points of the current sextic, previously
  used points, all lines through two existing
  points and circles through three. Also exclude all the other
  selected sextics. Bézout makes these exclusions finite,
  also for singularities by using a nonzero partial derivative.
* For every existing radius and every existing base exclude the
  at most two circles giving that radius on the base.
* For any two different existing bases other than the prescribed
  comparison, exclude the zeros of their own comparison.
  If they share an endpoint $u$, remove the common $Q_u$
  factor first. What remains is nonzero of degree at most four,
  by restriction to a base line and noncollinearity.
  For disjoint bases the new comparison is nonzero of degree
  at most six. To contain the current sextic it would have to be
  a scalar multiple. Its four anchors would be singular
  points of $F$ since each term vanishes to order at least two
  there. Thus they would have to be the original four. Earlier
  new pivots are either off this sextic or smooth on it. The isotropic
  restriction then recovers exactly the prescribed matching.

These cases exclude any new collinearity, concyclicity, repetition
with an old radius or additional repetition between two new
triangles. Induction proves the claim.

## 4. What the test loses

Write $m_{x,R}$ for the number of triangles through $x$ with
radius $R$. For a counted quadruple $Q$ write $r_Q(h)$ for the number of
actual pivots in $P$ whose two corresponding disks satisfy
all conditions of the test with at most $h$ exceptions. For $1\le h\le n$
one has
$$
 \sum_{x,R}m_{x,R}^2\ll \frac nh\left(n^3+
                            \sum_{Q\ {\rm counted}}r_Q(h)\right).
$$
Indeed, for each $x,R$ rotate a center at distance $R$ about $x$.
Mark every time when another input point is on the boundary.
There are at most $2n$ times, and at most two other boundary
points per time. Each triangle at $x,R$ determines a different
marked time. Group the times in consecutive blocks of
$\lfloor(h+1)/2\rfloor$ elements, allowing a shorter last block.
Cauchy–Schwarz costs $O(n/h)$ per pivot and radius. In the
resulting count within blocks, equal triangles, triangles
sharing a side, and centers antipodal about $x$ cost $O(n^3)$
in total. For each triangle they leave boundedly many partners
by the two-circle rule and general position. In all other
cases the two disks cross, no other anchor is on the opposite
boundary and the exceptional points are $x$ and at most two
per intervening time. This gives the inequality.

Even if one counts only one actual pivot per quadruple, replacing
that contribution by all $Z_h(P)$ candidates gives an estimate
of order $n^4$ at every scale. The [selection proof](harmonic-threshold.md)
via $9\sum_R m_R^2\le n\sum_{x,R}m_{x,R}^2$ would need a
power below $n^{15/4}$ for the pivoted sum to beat four.
In the example above **none** of those candidates has a pivot
in the original set. Testing the traces and the existence of
a freely chosen crossing discards the constraint responsible for
this difference.

## 5. Even one exceptional point allows many actual pivots

For each $N\ge5$ there is a set of $N$ points in general
position with a matching having **all** $N-4$ remaining
points as pivots. For each of these comparisons, in the final
set the sole exceptional point is the pivot itself. The only ties
are the prescribed ones. In particular a bound independent of $N$
on pivots per matching cannot follow from a small trace difference.

Take four generic anchors as in §3. For each base $i=1,2$ choose
a unit normal $\nu_i$ and put
$
      o_i(R)=m_i+t_i(R)\nu_i,\qquad
      t_i(R)=\sqrt{R^2-l_i^2/4},
$
where $m_i,l_i$ are its midpoint and length. As $R\to\infty$ the
scaled centers $o_i(R)/R$ tend to two distinct nonopposite unit
vectors. The scaled circles therefore have transverse intersections
tending to $0$ and $\nu_1+\nu_2$. Choose the latter branch of
the original crossings, denoted by $x(R)$. It satisfies
$
       (x(R)-m_i)\cdot\nu_i>0
$
for both bases and every sufficiently large $R$, since
$1+\nu_1\cdot\nu_2>0$. Each circle misses the other anchors for
large $R$ since the original four points have only finitely many
triangle radii.

Choose $N-4$ distinct sufficiently large radii on this branch
by the finite exclusions of §3. The same irreducibility argument
applies because this branch supplies infinitely many crossings.
For distinct chosen $R,S$ we have
$
   |x(S)-o_i(R)|^2-R^2=
      2(t_i(S)-t_i(R))(x(S)-m_i)\cdot\nu_i .
$
Indeed subtract the power of the same point at radius $S$,
which vanishes. The sign is that of $S-R$ for either base, so
the two disk tests agree at every other new pivot.

## 6. Reproduction

Run `python3 -B -O experiments/trace_candidates.py` from the root.
The [script](experiments/trace_candidates.py) uses integer interval
bounds at a common perturbed squared diameter for each starting
triple of a twelve-point example. It certifies at least 1,623,
3,175 and 4,443 ordered candidates at $h=0,1,2$ respectively,
despite zero actual ties. A second example adds four rational
pivots to sixteen rational points. It checks all 1,140 triples
and finds just the four intended ties. These are finite checks
of §§2–3. For §5 run
`python3 -B -O experiments/all_pivots.py`. The [second script](experiments/all_pivots.py)
uses chords with half-lengths three and four and a rational
parameter for the two center offsets. The twenty exact crossings
are given by the circle intersection formula. The two positive
side tests and strict ordering of radii imply the single-exception
condition by §5. Integer intervals separate all 2,004 radius
classes among 2,024 triangles on 24 points. Four concyclic
points would have required four triangles in the same class.
These examples are independent of the asymptotic proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. This is a
limitation of a proposed method. It does not improve the submitted
bound or resolve 827.
