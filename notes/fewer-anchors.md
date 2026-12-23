# Tests on fewer earlier points

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Keep the notation and ordering of [the two-color theorem](online.md).
For $q\in\{6,8,9,10\}$ assume just the indicated rows of its degree
test, truncated at $|S|\le q$. That is, for each point $x$ and each
set $S$ of at most $q$ earlier points require $d(x,S)>28$ up to
size eight, $>16$ at size nine and $>8$ at size ten when applicable.

**Theorem.** For $n=|P|$ the following lower bounds hold, with
absolute implied constants. Here $\alpha$ is the largest size of a
subset with pairwise distinct triangle circumradii.

| $q$ | Lower bound for $\alpha$ |
|---|---|
| 6 | $\gg n^{2/5}$ |
| 8 | $\gg n^{3/5}$ |
| 9 | $\gg n^{4/5}$ |
| 10 | $\lceil n/2\rceil$ |

The last row and the impossibility of always splitting into two
rainbow sets with $q=9$ were proved in the cited note. We claim
no sharpness for the first three exponents. The unrestricted
problem [827](https://www.erdosproblems.com/827) remains open.

## 1. Removing small conflicts

A conflict is a pair of different triangles with equal circumradius.
Its size is the number of vertices in its union. With $q=6$ we can
split the points into two classes avoiding size four. With $q=8$
or $9$ the classes can avoid both four and five. Indeed online
coloring restricted to these conflicts requires at most three,
respectively four, earlier anchors for each forbidden color.
The argument of §§1–2 of the two-color theorem therefore applies
using at most six, respectively eight, earlier points throughout.
Keep a larger class $B$ of size at least $n/2$ with its induced order.

## 2. At six earlier points

We show that on $B$ for each $x$ and each radius, there are at
most two triangles of that radius with last vertex $x$. Three
would have the form $xab,xcd,xef$ on six distinct earlier anchors,
since size four was excluded. The comparison equations F for
all pairs among the three bases must have the same unique
irreducible component $\Gamma$ through $x$. Indeed the orbit
bound of §1 of the two-color proof gives degree at most 28 if
any two components differ. It only uses the degree of the
equations and the number of anchors, including when a base
is common to the comparisons.

The component $\Gamma$ cannot be a line by [the line argument](../exchange.md#1-obstructions-to-adding-one-point).
Let $b$ be the latest anchor after renaming bases. The restriction
of the comparison of $cd,ef$ to its base lines gives an endpoint
$y$ of $cd$ and an endpoint $z$ of $ef$ on $\Gamma$, by the same
reference. Evaluate the comparison of $ab,ef$ at $y$, and that of
$ab,cd$ at $z$. This gives
$$
                  R(yab)=R(yef),\qquad R(zab)=R(zcd).
$$
All substituted triangles have distinct noncollinear vertices. The
two circles through $a,b$ with respective third points $y,z$
are distinct by general position. As in §2 of the two-color
proof, $b$ has degree at most four over the other five anchors
by taking the second intersection after $a$. This is impossible.

It follows that each radius occurs on at most $2n$ triangles.
Summing over the first triangle bounds the number of size-six
conflicts by $O(n^4)$. We next bound size-five conflicts by
$O(n^3)$. If their latest vertex $x$ is shared, the two-triangle
bound just proved gives the result. Otherwise write the two
triangles as $xab,acd$ with a common vertex $a$ earlier than $x$.
For given $x$ the two distinct earlier pairs $ab$ and $a'b'$
of two such conflicts give circle equations C through $x$.
The two actual circles cannot coincide, as they would contain
at least four input points. Their intersection determines $x$
with degree at most eight over the union of the supports
$\{a,b,c,d\}$ and $\{a',b',c',d'\}$, by two quadratic center
choices and one quadratic intersection. Thus different pairs
cannot have two shared support vertices. Charge each conflict
to the pair $a,c$ using a fixed order on $c,d$. For a fixed
base $ab$ and a fixed charged pair at most two choices of $d$
are possible, by the two-circle rule at the known radius with
side $ac$. If the role of $a$ is ambiguous, pay a factor of two.
This gives $O(n^2)$ conflicts at $x$ as required.

## 3. At eight or nine earlier points

All conflicts remaining in $B$ have size six. Fix their latest
point $x$ and write them $xab,cde$. Call $ab$ the base and
$cde$ the earlier triangle. For different bases, as in §2,
the two C circles through $x$ force degree at most eight over
the union of the two five-point supports. This contradicts
the test when the union has at most $q$ points. Thus supports
for different bases meet in at most one vertex for $q=8$
and are disjoint for $q=9$. For a single base the distinct
earlier triangles are pairwise disjoint, since they have the
same radius and there are no smaller conflicts.

For $q=8$ charge each conflict to a pair made of one base
vertex and one vertex of the earlier triangle. No pair can
be charged twice. For $q=9$ charge just one vertex of the
earlier triangle, again without repetition. Summing over $x$
gives $O(n^3)$ and $O(n^2)$ conflicts respectively.

## 4. Selection

Take each vertex of $B$ independently with probability $p$
and remove one vertex per surviving conflict. For $q=6$ put
$p=c n^{-3/5}$. Expected losses are $O(n^3p^5+n^4p^6)$.
For $q=8,9$ put $p=c n^{-2/5},c n^{-1/5}$ respectively, with
losses $O(n^3p^6),O(n^2p^6)$. Each total is less than $np/4$
for sufficiently small absolute $c>0$, whereas the expected
initial size is at least $np/2$. This gives the table.

## 5. An unconditional consequence for every ordering

For **any** input in general position and any order, a single pass
retaining some of the points produces a set $S$ of the following
size. Every skipped point is on a finite list given by at most
$q$ **earlier retained** points. There is no exceptional set.

| $q$ | Maximum retained size |
|---|---|
| 6 | $O(\alpha^{5/2})$ |
| 8 | $O(\alpha^{5/3})$ |
| 9 | $O(\alpha^{5/4})$ |
| 10 | $2\alpha$ |

There is a fixed finite collection of list rules. Each application
to ordered inputs returns at most 28 points, using no numerical radii.
The particular rule and the choice of inputs can vary. The table
bounds the number of retained points. It does not assert that the
union of all lists is that small.

Here are explicit rules, using the equations of [the two-color proof](online.md#1-two-obstructions-at-the-same-point).

1. For a single equation take intersections of different irreducible
   factors over $\mathbb C$, giving at most 15 points.
2. For two equations divide both by their greatest common divisor
   and take all affine intersections. Use F-F, C-F, C-C and all
   pairs involving G. The bound is 28 by §1 of that proof.
   Even a shared factor in C-C costs at most nine residual
   intersections by ordinary Bézout. Return the empty set if either
   quotient is constant.
3. For two C tests choose one circle from each, omit coincident
   pairs and take all intersections. This gives at most eight points
   even when the supports overlap.
4. Take the sum of two points minus a third, or reflect one point
   about the center of any nondegenerate central conic factor of
   one F equation. This gives one or at most three points.

Use only admissible inputs within each comparison, so the polynomials
are nonzero. Discard nonreal outputs. Across the two tests inputs
may overlap. The rules are invariant under relabeling by specifying
the ordered slots, including repeated slots. Each point in a list
before restricting to real outputs has degree at most 28 over
its inputs, by the field action or the explicit circle construction.

At each arrival skip the point if one of these rules produces it
from at most $q$ retained points. Otherwise retain it. To see the
bound, repeat the proofs of the table and the two-color theorem
on the retained set. Every use of the degree hypothesis there
actually excludes a point on one of the indicated lists on
earlier inputs. Distinct components use rules 1 and 2, the shared
F cases and the common component in §2 here use rule 3 after
substitution, and the G cases use rule 4 or the same substitution.
The counting arguments with different bases always use rule 3.
Thus the retained set satisfies the same rainbow lower bound
without any degree test. Its rainbow number is at most $\alpha$,
giving the claimed sizes. At $q=10$ the retained set itself
admits the online coloring. At $q=6$ there are six input slots,
so this result does not by counting alone give a power below four.
