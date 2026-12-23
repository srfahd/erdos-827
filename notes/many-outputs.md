# Many points on the short lists

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Consider the single-pass reconstruction in
[tests on fewer earlier points §5](fewer-anchors.md#5-an-unconditional-consequence-for-every-ordering).
We show that its lists can simultaneously contain many points
even with general position imposed on the entire output.

**Proposition.** For $r=6,8$ and all sufficiently large $s$
there is an ordered configuration consisting of $s$ anchors
followed by $\Omega(s^{2r/3})$ further points, no three collinear
and no four concyclic. The anchors are algebraically independent
in their $2s$ coordinates. Each further point $x$ occurs in a
finite list on $r$ anchors given by two comparisons of type F in
[the two-color proof](online.md). They have the forms
$$
\begin{array}{ll}
r=6 & R(xab)=R(xcd)=R(xef),\\
r=8 & R(xab)=R(xcd),\quad R(xef)=R(xgh).
\end{array}
$$
In either case $x$ is transcendental over the field of **all**
anchors with any one of its own $r$ anchors removed. Consequently
in the pass with $q=r$ the anchors are all retained and the later
points are all skipped. In particular with six slots, general
position and the mere existence of the lists cannot force a bound
$o(s^4)$.

This concerns only the reconstruction. The output need not have
rainbow number comparable with $s$. In particular this gives no
quartic lower bound for [Erdős 827](https://www.erdosproblems.com/827).

## 1. Open sets of inputs

For $r=6$ use the following exact instance. Put $x=0$ and let
$P(o,k)=2(o_1+ko_2)(1,k)/(1+k^2)$ be the second intersection
of the line of slope $k$ through zero with the circle of center
$o$ through zero. Take $a,b$ from the first row, $c,d$ from
the second and $e,f$ from the last.

| Center | First slope | Second slope |
|---|---|---|
| $(3,4)$ | 2 | 3 |
| $(-4,3)$ | 5 | 7 |
| $(-3,-4)$ | 11 | 13 |

The [rational check](../experiments/many_outputs.py) verifies
all triples and quadruples for general position. The three
radii are 5. For $L_{ab}(X)=\log(4R(Xab)^2)$ the Jacobian
determinant of $(L_{ab}-L_{cd},L_{ab}-L_{ef})$ at zero is
$45660/96679$. Indeed, with $h(X)=\det(a-X,b-X)$ the gradient
of $L_{ab}$ at zero is
$$
           -2(a/Q(a)+b/Q(b)+\nabla h/h(0)).
$$
The implicit function theorem supplies disjoint open disks for
the six anchors, with a transverse real solution $x$ and general
position on those seven points for every choice in the disks.
Transversality persists on clearing the radius equations since
the denominators and radii at the solution are nonzero. Thus
no common factor passes through $x$ and dividing out any gcd
leaves it on the finite list. In particular it is algebraic
over its six anchors.

For $r=8$ take the F-F disks of [the intersection lemma](online.md#3-generic-intersections).
For independent coordinates every real solution is on the
finite list. It is in general position with its eight anchors.
Indeed given any three of them, in each of the two equations
at least one anchor is missing. Over the field of the six
anchors other than these two missing ones, those two free
anchors have transcendence degree four. Adjoining $x$ leaves
at most two because each lies on a circle through two known
points at a prescribed radius. Thus $x$ has transcendence
degree two even over the given three, as in §5 of that proof.

## 2. Selecting supports

Use $p=\lfloor s/r\rfloor$ anchors per disk, with all coordinates
independent over $\mathbb Q$. Place any surplus anchors freely
with the same independence. A support chooses one point per disk.
There is a family of $\Omega(p^{2r/3})$ supports such that among
any $j=1,2,3,4$ distinct supports **more than $4-j$** anchors
appear just once. The $j=1$ assertion is immediate.

Select each support independently with probability $c p^{-r/3}$.
For $j=2,3,4$, a violating tuple uses at most
$\lfloor(jr+4-j)/2\rfloor$ distinct anchors, by counting those
seen once and those seen at least twice. For fixed $r,j$ the
number of tuples is bounded by a constant times $p$ to that
power, by specifying the equality pattern and the anchors.
The expected numbers of violations are therefore bounded by
constant multiples of
$$
               c^2p^{r/3+1},\qquad c^3p^{r/2},\qquad
               c^4p^{2r/3},
$$
respectively. Take $c>0$ small enough. Deleting a support per
violation leaves the required order of magnitude for some
outcome by comparison with the expectation $cp^{2r/3}$.

## 3. General position across different supports

Add a solution as in §1 for every selected support. If an
anchor of one support is removed from the field of all anchors,
its output $x$ cannot be algebraic over the remaining field.
Otherwise the missing anchor would lie on a circle defined over
an algebraic extension of that field by its triangle and one
of the other triangles with the same radius. Its two coordinates
are independent over this field, a contradiction.

Check any group of at most four points, of which $j\ge1$
are outputs. There is an anchor occurring exactly once among
these supports and not itself among the at most $4-j$ specified
anchors. Write $x$ for its output. The other specified points
are algebraic over the remaining anchors, so $x$ differs from
them. It lies on a comparison F on four remaining anchors. For
six slots use the two unaffected bases, for eight slots the
unaffected equation.

Consequently $x$ cannot lie on a line through two of the other
points or on a circle through three of them. Otherwise the line
or circle and F intersect at $x$, which is transcendental over
the field defining them. By Bézout that line or circle is a
component of F. A real line component cannot contain $x$ by
[the line argument](../exchange.md#1-obstructions-to-adding-one-point)
and general position within its own support. A real circle
component is impossible by [proper factors §2](../proper-factors.md#2-circle-components).
Checking triples before quadruples makes the circle well-defined.
This proves general position for the whole configuration.
