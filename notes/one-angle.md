# One angle, one area or one ratio of sides

**Fahd Afwallah · 23 December 2026 · Research proof for review**

We use the notation and hypotheses on the points from
[the label-degree proof](../label-degree.md), called LD below.
In particular there are $n$ real plane points, no three collinear
and no four concyclic. The label of a triangle is $u=4R^2$.

Fix $D$, the purely transcendental base $K=\mathbb Q(\mathcal T)$
and a common tuple $t$ of at most $D$ real parameters as in LD.
Call $s$ admissible if it is a root of a polynomial in $s,t$ of
total degree at most $D$, nonzero in $s$ at the given $t$, with
coefficients individually of degree at most $D$ over $K$.
The polynomial may vary with the triangle.

**Theorem under U5.** Let $\mathcal H$ be any family of triangles.
For each triangle suppose at least one of the following is
admissible.

* The squared sine of **one** of its angles.
* Four times its squared area.
* The ratio of the squared lengths of two **distinct** sides.

The choice can vary freely. Then the multiplicities within this
family satisfy
$$
                 \sum_u m_u(\mathcal H)^2\ll_D n^{14/3}.
$$
In particular the hypotheses can be imposed just on triangles
whose label has total multiplicity at least $n^{5/3}$. In this
case LD §6 gives the same energy bound on all triangles and a
subset of size $\gg_D n^{4/15}(\log(2n))^{1/5}$ with distinct
circumradii. One can also allow triangles satisfying the local
hypothesis of LD. Indeed, split the family by the chosen condition
and apply the triangle inequality in $\ell^2$. Admissibility of
the unsquared area or side ratio also suffices after increasing
the fixed bound, by multiplying the polynomial at $s$ and $-s$
and writing the product in $s^2$, with a factor of four in the
change of variable for areas.

Only the reconstruction in LD §3 needs changing. We give the
details for each of the three families separately.

## 1. Curves for the missing vertex

Write $Q(v)=v_1^2+v_2^2$. Fix the choice of data on each
triangle. In the angle case mark the vertex $q$ of the angle.
In the ratio case mark the vertex $q$ common to the two sides.
Call a triangle eligible at a vertex $x$ if $x\ne q$. In the
area case all three vertices are eligible.

Given a parent pair $a,b$ and a completion $w$, choose a line
or circle through $w$ as follows. The actual choice is made on
the real configuration. The same rules give bounded lists of
curves over $\mathbb C$ for fixed parents at the given $t$.
Require all side squares, triangle determinants and data $s$
to be nonzero.

**Angle.** If $q=w$, the squared diameter is $Q(a-b)/s$ by
the sine rule. Use the actual circumcircle among the at most
two circles through $a,b$ with this squared diameter. If $q=b$,
use the line through $b,w$. Its direction $v$ satisfies
$$
          \det(a-b,v)^2=s Q(a-b)Q(v).
$$
This is a nonzero homogeneous quadratic in $v$ since $Q(a-b)\ne0$
and $s\ne0$. It gives at most two projective directions. Exchange
$a,b$ when $q=a$.

**Area.** The equation $\det(b-a,w-a)^2=s$ gives two lines
parallel to $ab$. Use the one containing $w$.

**Ratio.** Write $s=Q(q-A)/Q(q-B)$ for the chosen ordering of
the two other vertices. When $w=A$ or $B$, use the circle with
center $q$ and squared radius $sQ(q-B)$ or $Q(q-A)/s$,
respectively. When $w=q$, the equation $Q(w-A)=sQ(w-B)$ gives
the perpendicular bisector for $s=1$. Otherwise it gives a
circle with center and squared radius
$$
          \frac{A-sB}{1-s},\qquad \frac{sQ(A-B)}{(1-s)^2}.
$$
For every circle obtained from a ratio the center lies on the
parent line.

We need two properties of these choices.

1. For a fixed $w$, distinct parents $xb,xc$ in triangles
   eligible at $x$ give **distinct** curves. In the angle case
   two lines would pass through $b,w$ and $c,w$, respectively,
   and two identical circles would contain $x,b,c,w$.
   In the area case the parent lines are nonparallel.
   In the ratio case the centers lie on $xb,xc$, respectively,
   and neither is $x$ by eligibility and the center formula.
   Two bisectors have nonparallel normals. A line and a circle
   are always distinct.
2. With no eligibility restriction, at most $n$ parent pairs
   can give the same curve for a fixed $w$. For angles a circle
   determines the parent pair by no four concyclic, and a line
   through $w$ fixes one endpoint by no three collinear.
   For areas or ratio bisectors all parent lines for a given
   line are parallel, so the pairs are disjoint. For a ratio
   circle all parent lines pass through its center. If the
   center belongs to the point set every such pair contains it.
   Otherwise the pairs are disjoint.

Two distinct curves from these lists give at most two common
positions over $\mathbb C$. Indeed the circles have nonzero
squared radius and are irreducible conics, and their equations
with the same quadratic part subtract to a nonzero affine
polynomial. In each witness formula require the two curves to
be distinct, for instance by nonproportionality of their
coefficient vectors. Lines and directions can be normalized by
setting a chosen nonzero coefficient to one. These conditions
use only bounded polynomial equations and inequations.

## 2. Two rounds with a fixed center

Remove triangles with two vertices on a rich curve as in LD §2.
For any list of $1\le L\le n^{4/3}$ labels let $T$ count the
remaining triangles of the family on the list. Put
$k=\lfloor T/(2n^2)\rfloor$. As in LD §3 we
may assume $k\ge C n^{2/3}$ for a sufficiently large absolute
constant $C$.

For each **ordered** pair $(x,b)$ count current triangles
through this pair eligible at $x$. Whenever the count lies
between $1$ and $k-1$, delete just these triangles. The total
cost is at most $n(n-1)k\le T/2$. Every surviving unordered
pair has at least $k$ completions, since in any triangle at
least one of the two endpoints is eligible. Also, at any $x$
the link restricted to triangles eligible there has minimum
degree at least $k$ after removing isolated vertices, provided
it is nonempty.

Choose such a nonempty link. As in LD §3 take $y,z$ in it with
a common neighborhood $V$ of size at least $k(k-1)/n$.
The seeds $x,y,z$ give finite lists for all $w\in V$ by
property 1 applied to $xy,xz$. Begin with $S_0=\{xb:b\in V\}$.

In rounds 0 and 1 use only the star pairs $xb$ and completions
eligible at $x$. Drop records for a completion seen only once,
losing at most $n$ per round. By property 1 every other
completion has two witnesses. Add all pairs from surviving
records as in LD. Each new star pair has at least $k$ eligible
completions by the pruning rule. Round 0 gives at least
$k|V|-n$ records, at most $|V|$ per completion. Thus at least
$k/2$ star pairs lie in $S_1$, since $k|V|\ge k^2(k-1)/n\ge 2n$.
Round 1 gives at least
$k^2/2-n$ records. Each pair opposite $x$ occurs at most twice,
so $|S_2|\gg k^2$.

## 3. Subsequent rounds and transfer

For $i\ge2$ use all pairs of $S_i$ and all their completions.
Discard the records for $w$ if its chosen curves are all the
same. Property 2 bounds the loss by $n^2$ in each round.
Since $k|S_i|\ge k|S_2|\gg k^3$ and $k\ge Cn^{2/3}$, at least
$k|S_i|/2$ records survive for $C$ sufficiently large. Add all
their pairs to form $S_{i+1}$. The twelve ratios in LD §3 give
the same choice of round and the same bounds (4).

Every new vertex has two parent pairs with distinct curves.
Expanding its witnesses to depth at most 15 gives a bounded
formula with finite coordinate lists at the actual parameters.
Each datum is drawn from its own polynomial in $s,t$.
For each retained label choose one representing triangle and
use the rational formula for $4R^2$ on its vertex lists,
requiring a nonzero determinant. This too gives a finite list.

Now apply LD §4 to the retained vertices and labels. The angle,
area or ratio data have served their purpose in constructing
the lists and need no further tests. The preserved geometry
and radius identities are exactly those used in LD §5, giving
the same bound (3) for $T$. LD §6 proves the assertion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
