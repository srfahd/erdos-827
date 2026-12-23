# Two disjoint six-input recoveries at one pivot

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n\ge1$ real plane points, no three collinear and no
four concyclic. For disjoint bases $e=ab,f=cd$ use the polynomial
$$
          G_{ef}(X)=Q_a(X)Q_b(X)\ell_{cd}(X)^2
                  -Q_c(X)Q_d(X)\ell_{ab}(X)^2
$$
of [the two-color proof §1](online.md#1-two-obstructions-at-the-same-point),
called type F there. Write $F_x(e)=4R(xab)^2$.
Count ordered lists of six pairwise disjoint unordered bases
$e_1,\ldots,e_6$ in $P$. Call the count $W$ when the following
conditions are imposed.

1. For some $x\in P$ outside those twelve points,
   $F_x(e_1)=F_x(e_2)=F_x(e_3)$ and
   $F_x(e_4)=F_x(e_5)=F_x(e_6)$, with the two values different.
2. The six comparison curves within the two groups of three are
   absolutely irreducible sextics, pairwise distinct and all smooth
   at $x$. Distinctness is up to scalar multiples of their equations.

Each half of a record lists the pivot among at most 20 eligible candidates
by the refinement in §3. We do not count $x$ in $W$ or assume the
intersections transverse. Let $m_{x,R}$ count triangles through
$x$ at radius $R$ and $E'=\sum_{x,R}m_{x,R}^2$.

**Theorem.** Unconditionally,
$$
                  E'\ll n^{7/2}+n^{7/4}W^{1/4}.                 \tag{1}
$$
In particular, if for some $0<\delta\le1$ one has
$W\ll n^{8-\delta}$ then the maximum rainbow size satisfies
$\alpha\gg n^{1/4+\delta/20}$. A uniform such bound would give
$n_k\ll k^{20/(5+\delta)}$ in [Erdős 827](https://www.erdosproblems.com/827).
The required estimate on $W$ is open. The statement concerns
a count of simultaneous supports with actual equalities.
The conclusion is independent of the sampling argument in
[repeated recovery](repeated-recovery.md).

## 1. Removing exceptional comparisons

Regard the bases through each $x$ at each radius as a separate
list. It has size at most $n$ since each vertex occurs in at
most two bases by the two-circle rule. There are $O(n^3)$
list entries in total. Diagonal pairs and pairs sharing a
base endpoint therefore cost $O(n^3)$ across all lists.

Among the remaining pairs, singular incidences at $x$ cost
$O(n^3)$ in total. Indeed at equality the gradient of $G_{ef}$
is a nonzero scalar times the difference of the gradients of
the two squared circumdiameters, since both denominators are
nonzero. At a nonzero gradient the direction is normal to the
circumcircle at $x$, since the value is constant on that
circle. For a fixed $x,e$ equality of nonzero gradients forces
the center for $f$ to agree with the center for $e$ or its
reflection in $x$, since the radii agree. Each circle through
$x$ allows at most one base by general position.

The zero gradient case requires the base to be a diameter.
Indeed in coordinates $a=(-h,0),b=(h,0)$ and $X=(u,v)$,
$$
                 F_X(ab)=4h^2+(u^2+v^2-h^2)^2/v^2 .
$$
Off $v=0$ the inner quotient $(u^2+v^2-h^2)/v$ has nonzero
gradient, since its $u$-derivative can vanish only at $u=0$
where its $v$-derivative is $1+h^2/v^2$.
At a fixed $x$ the bases giving a right angle at $x$ form a
matching, since the perpendicular to $xa$ through $x$ contains
at most one other input point. This gives $O(n^2)$ pairs per
pivot in the zero gradient case.

Now apply [proper factors §4](../proper-factors.md#4-counting-the-comparisons)
with the whole set as one part. The $O(n^4)$ term there for
a factor irreducible over $\mathbb R$ splitting over $\mathbb C$ can be omitted here.
Every real point on that factor is on two conjugate components
and hence singular for $G_{ef}$. The line cases cost $O(n^3)$.
The comparisons with a degree drop or other real factorization
cost $O(n^{7/2})$ on the retained smooth incidences. In detail
the cited proof has $O(n^3)$ such quadruples, boundedly many
components each, costing $O(n^{7/2})$ on components with at
most $10\sqrt n$ points and $O(n^3)$ in total above that cutoff.
Thus the total number of excluded ordered pairs is $O(n^{7/2})$.

## 2. Selecting triples

Write $m$ for a list size. Drop lists with $m$ below a sufficiently
large absolute constant or more than $m^2/100$ excluded pairs.
The sum of their squared sizes is $O(n^{7/2})$.
In each remaining list there are $\gg m^3$ ordered triples of
bases with all three pairs retained and three distinct sextics.
Indeed the exclusions cost at most $3m^3/100$. Any retained
sextic determines its four endpoints up to constantly many
choices because they are all singular points of its equation.
At an endpoint both terms vanish to order at least two.
The singular locus is bounded by Bézout with a nonzero partial
derivative since the sextic is absolutely irreducible.
If two pairs in a triple have proportional sextics, fixing the
first pair therefore leaves only constantly many choices for
the third base. This costs $O(m^2)$.

Let $T_x$ count the retained ordered triples at $x$ over all
its lists, and $T=\sum_xT_x$. By Cauchy–Schwarz on the surviving
lists,
$$
                  E'\ll n^{7/2}+(n^3T)^{1/2}.                 \tag{2}
$$

## 3. Pairing triples

Fix a retained triple at $x$. It excludes at most $O(n^3)$
other triples at that pivot from pairing with it. Its own
radius costs at most $n^3$ triples. Avoid its six endpoints
and every singular point of its three sextics. This is a bounded
set. Each fixed point occurs in $O(n^3)$ triples, by choosing
its partner in $O(n)$ ways and the two other bases from the
resulting list in $O(n^2)$ ways. The avoidance guarantees
disjointness and also that no comparison in the second triple
reuses a sextic of the first.

There are at most 20 eligible pivots per resulting record. Take
two distinct sextics from its first triple. Their 36 projective
intersections counted with multiplicity include at least eight at
the two circular points at infinity by §1 of the two-color proof.
At each endpoint of their common base each equation vanishes
to order at least two. This costs a further eight intersections
at points ineligible as pivots. Hence
$$
                   T^2/n\le\sum_x T_x^2\ll W+n^3T .
$$
This gives $T\ll n^4+(nW)^{1/2}$ and proves (1) by (2).

## 4. Consequence and numerical gap

The total energy of triangle radii is at most $nE'/9$ by
Cauchy–Schwarz over the pivots. There are $O(n^3)$ conflicts
on four vertices by the two-circle rule, at most $E'$ on five,
and at most $nE'/9$ on six. Under the assumed saving in $W$,
(1) gives $E'\ll n^{15/4-\delta/4}$. At rate
$p=c n^{-3/4+\delta/20}$ expected deletions to remove all
conflicts cost
$$
                    O(n^3p^4+E'p^5+nE'p^6)<np/2
$$
for $c>0$ sufficiently small. This proves the claimed bound.

Counting at the pivot without further restrictions gives only
$W\ll n^9$ using all eligible triples, including those
in lists discarded in §2. Indeed there are $O(n^2)$ choices of the first
base and $O(n^2)$ of the other two. One can sharpen this to
$W\ll n^5 E'$ by bounding the full triple count at $x$ also
by $n\sum_R m_{x,R}^2$. The [earlier estimate](../harmonic-threshold.md)
then yields exponent $5+34350/8747+o(1)$, still above eight.
