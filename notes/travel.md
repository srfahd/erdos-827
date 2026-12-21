# Travel along a straight comparison

Use the pivot walls and chamber counts of [the second-cut calculation](resistance.md).
These observations concern possible choices of the second cuts. They give no new unrestricted exponent.

## Global restriction on the travel degree

Take the orientation with both horizontal coordinates increasing. The lift of a straight path in the seven variables has six invariants

$$
 \theta=(\alpha,\beta,\rho,p,q,s),\qquad
 p=y-\alpha u,\quad q=z-\beta v,\quad s=v-\rho u.
$$

With travel coordinate $t=u$, the positions are
$(t,p+\alpha t)$ and $(s+\rho t,q+\beta(s+\rho t))$.
The change of variables is polynomial in both directions. Write
$H(\theta,t)$ for a nonzero cutting polynomial in these coordinates.

Suppose every open chamber in $\rho>0$ meets the walls of at most
$Cr/h$ of the $r>0$ pivots, with the orientation walls included. Then

$$
 \deg_t H\ \ge\ \frac{r-Cr/h}{1+Cr/h}.
$$

In particular for $r\ge h$ and large $h$ the travel degree must be
$\Omega_C(h)$. A product $A(\theta)B(t)$ is impossible for $h>C$,
regardless of the degrees.

Indeed fix an arbitrary open interval $I$ in the travel coordinate.
Take both positions translating as

$$
 (t,M(t-t_0)),\qquad (t+b,M(t-t_0)+m b)
$$

where $t_0\in I$, $b>0$, and $m$ is chosen so that the numbers
$x_y-m x_u$ are distinct over the pivots. The orientation wall of
$x$ has a simple root at

$$
 t=t_0+\frac{x_y-m x_u+m t_0}{M-m}.
$$

All $r$ roots lie in $I$ for large $M$. This persists on an open set
of $\theta$, so we may require that $H(\theta,\cdot)$ is nonzero.
If it has $j$ distinct roots in $I$, at most $j$ of the orientation
witnesses are on those roots. Every remaining interval is in one
chamber, giving $r\le j+(j+1)Cr/h$. For the product take $I$ missing
all zeros of $B(t)$, giving $j=0$. This proof uses the global chamber
condition in the positive speed domain.

## Many crossings on a positive fraction of matched straight paths

The same order of crossings can occur for $\Omega(n^4/D^4)$ matched
quadruples, even using only derivative walls. Here the pivot list
can be any subset of a fixed positive fraction of the $n$ points.
The example uses a balanced planar grid of degree at most $D$, for
large $D$ with $n/D^2$ sufficiently large.

Specifically, there are disjoint sets $A,B,X$ of size $\asymp n$ in
general position, all in this grid with $O(n/D^2)$ points per chamber.
There are $\Omega(n^2/D^2)$ increasing matched pairs in $A$, and as
many in $B$, such that the following holds for every pair of pairs
in their Cartesian product. Their horizontal intervals are disjoint.
For any list $L\subseteq X$ of size $r\ge h$ and any cutting polynomial
with chamber conflict bound $Cr/h$ for that list, the lift of the straight
interpolation requires at least $h/(C+20)$ chamber closures. This is
stable under sufficiently small perturbations of the interpolation
endpoints, with $X$ fixed. The band parameter $\epsilon$ may be taken
arbitrarily small after the points are chosen.

To construct the example fix $x_0=(0,0)$ and $b_0=(2,0)$. For
$a=(u,y)$, $y>0$, put

$$
 T(a)=\frac{u^2-2u+y^2}{2y}.
$$

The circle through $x_0,b_0,a$ has center $(1,T(a))$, so in an open
box around $(1,2)$ we have
$f_{x_0}(a,b_0)=\pm(2\sqrt{1+T(a)^2})^{-1}$
with fixed sign, and its derivative as a function of $T$ never
vanishes. For $a,c$ on one such circle with common value $T_0$, the
chord $a_\lambda=(1-\lambda)a+\lambda c$ satisfies

$$
 2(a_\lambda)_y\,(T(a_\lambda)-T_0)
 =-\lambda(1-\lambda)|c-a|^2 .
$$

Thus the derivatives of $f_{x_0}(a_\lambda,b_0)$ at the two ends are
nonzero with opposite signs.

Place a square grid of $\asymp D^2$ cells inside the chosen box around
$(1,2)$. In each small cell take $\asymp n/D^2$ distinct points in its
interior on an arc through the center, with distinct first coordinates.
The level circle through the center is locally a graph there when
the original box is small. By continuity and finiteness the strict
derivative signs for all pairs in each cell persist if the points
are perturbed sufficiently little, $b_0$ is replaced by any linear
interpolation between two points in a sufficiently small box near
$b_0$, and $x_0$ by any pivot in a sufficiently small box near $x_0$.

Grid the latter two boxes with $\asymp D^2$ cells each as well. Choose
these three large boxes with pairwise disjoint horizontal projections
and pairwise disjoint vertical projections, shifting the two lower
boxes slightly in opposite vertical directions before gridding.
Use at most $\lfloor D/10\rfloor$ lines of each orientation per box,
extended to full lines. Use $\asymp n/D^2$ points per small cell,
and choose all positions generically off every line. This gives
the claimed sizes and capacities. Take all increasing pairs in
each $A$ cell and in each $B$ cell.

Choose $X$ so that no 21 points of it lie on the zero set of a nonzero
polynomial of degree at most five, using the evaluation determinant
of the 21 monomials. Compactness as in [the nested proof](../nested.md)
then gives $\epsilon>0$ such that at most 20 points of $X$ lie in any
closed band $|G(x)|\le\epsilon\|G\|$ for such a nonzero polynomial.
Every pivot of $X$ gives a strict band witness along every indicated
straight interpolation by the endpoint derivative signs. In a covering
chamber whose closure contains that witness, the pivot either contributes
to the conflict count or lies in the closed band at every lift point of
the closure. Evaluate the latter at one path point per used closure.
The derivative polynomial there is nonzero of degree at most five.
Consequently $k$ chamber closures give $r\le k(Cr/h+20)$, as asserted.
More generally for a list $L$ of $r$ pivots anywhere in the input,
$k\ge|L\cap X|/(Cr/h+20)$ by counting just the witnesses in $X$.
For $L\subseteq X$ with $r\ge h$ and any finite family of cuts, generic arbitrarily small perturbations
also ensure the restrictions to the paths are nonzero, giving
$\Omega_C(h)$ distinct roots for large $h$.

The same construction works for the nested position scales of
[the nested proof](../nested.md) when $n$ is large. Make the three
grids at degree $k_1$ and subdivide each occupied parent by
$\lfloor k_i/2\rfloor$ lines in each direction at every later local
degree $k_i$, including the final degree. As before choose the full
grid in the upper box first so that the two lower boxes can be made
small enough. Distribute the points nearly equally over leaves. This
gives between $D^2/C^J$ and $C^J D^2$ leaves per box and satisfies
the local capacity estimates. The number of leaves per box is also
$O(D^2)$ since $(\lfloor k_i/2\rfloor+1)^2\le k_i^2$ for $k_i\ge2$,
so there are still $\Omega(n^2/D^2)$ matched pairs per box.

The quadruples can have absolutely irreducible comparison sextics by
generic choice. This example demonstrates the difficulty of counting
straight crossings by matched-pair mass and pivot-list size alone.
It does not supply many exact equalities, require the prescribed lists
to occur as first labels, or impose the same crossings on curved
admissible motions.

## Including actual rich comparisons

The example can also accommodate $\Omega(n^{1-\sigma})$ distinct
matched absolutely irreducible sextics having exactly
$m=\lfloor n^\sigma\rfloor$ genuine pivots each, for
$\sigma=59/205$ and $D=\lceil n^{66/205}\rceil$. All their pivots are
in $X$. Thus one can even take a different list of $\asymp n/D^{1/3}$
pivots per such sextic, containing all its pivots. The straight-path
obstruction remains valid simultaneously for all these lists. This
count is far below the $n^{556/205+\eta}$ sextics required in
[the rich comparison result](../pivots.md).

Here are the changes for a single planar partition. Put
$k=\lfloor D/20\rfloor$. Use $k$ narrow intervals of $u$ near 1 and
$k$ narrow intervals of $T$ near $3/4$, with distinct interior
values $T_j$ in the latter intervals. The upper branches

$$
 y=T+\sqrt{T^2+2u-u^2}
$$

give $k^2$ small cells near $(1,2)$ for $A$. Use the full level
circles at interval boundaries and the vertical lines at the $u$
boundaries for the partition, using consecutive intervals. Place
$\lfloor n/(3k^2)\rfloor$ preliminary points on the arc $T=T_j$
in each such cell with this $T$ interval. Within each cell use
distinct abscissae.

Choose $k$ further consecutive intervals of positive $u$ very close
to zero. Use the same $T$ intervals and the lower branches
$y=T-\sqrt{T^2+2u-u^2}$ there, giving $k^2$ cells for $X$ near
$x_0$. These lower branches are all strictly below the horizontal
axis. The intervals can be taken so close to zero that the earlier
strict derivative inequalities hold throughout these cells for
all pairs in each upper cell, including small perturbations and
motions of the second endpoints near $b_0$.

For a pair $a,c$ in an upper cell at level $T_j$, first take
$b=d=b_0$. Then $f_x(a,b_0)-f_x(c,b_0)$ vanishes simply along
the level circle $T_j$ in the lower cells of the same row. To see
simplicity write $d_*=|b_0-x|$ and take orthonormal coordinates
$(p,w)$ with origin $x$, first axis towards $b_0$ and positive
orientation. The center of the circle through $x,b_0,a$ has
coordinates

$$
 (d_*/2,U_a),\qquad U_a=\frac{|a-x|^2-d_*p_a}{2w_a}.
$$

We have $w_a,w_c\ne0$ and on the level circle $U_a=U_c$ is near
$3/4$. Thus the signed inverse diameter difference equals
$U_a-U_c$ times a smooth nonvanishing factor there. Up to sign,
$2d_*w_aw_c(U_a-U_c)$ is the four-point circle determinant with
rows $(1,u,y,u^2+y^2)$ at $x,b_0,a,c$. As a polynomial in $x$ this
is a nonzero constant times the equation of the circle through the
three noncollinear points $b_0,a,c$. Its gradient never vanishes
on this circle. This proves simplicity.

The implicit function theorem at one interior point of each of the
$k$ lower arcs per upper pair now allows small perturbations of
$a,c$ and of $b,d$ near $b_0$ while retaining a real arc of signed
equalities in each indicated lower cell. There are finitely many
conditions. Place the $k$ by $k$ grid for $B$ in a sufficiently
small box near $b_0$, missing all the previous walls. Its projections
can be disjoint from those of both other patches, since all used
lower cells are strictly below the axis. Add its grid lines to the
partition. The total degree is at most $D$. Take
$\lfloor n/(3k^2)\rfloor$ points per $B$ cell and perturb all the
$A,B$ points generically subject to the open conditions. By the
generic sextic statement in [the incidence note](../incidences.md),
all the indicated sextics can be made absolutely irreducible, with
no other anchor of $A\cup B$ incident to any of them.

For each row $j$ choose
$\lfloor n/(4km)\rfloor$ such sextics, distinct over all rows.
Indeed even one fixed increasing pair in one $B$ cell gives
$\asymp k(n/k^2)^2$ possible upper pairs per row. This exceeds the
total $O(n/m)$ selections by a power of $n$, and the multiplicity
per sextic is bounded. On each chosen curve place $m$ new pivots in
the lower cells of its row, distributing the total in that row
nearly equally over its $k$ lower cells. This is possible since every
chosen curve has arcs in all $k$ cells. Avoid all the other chosen
curves and every forbidden line and circle, which removes only finitely
many points by Bézout. Also impose independence of evaluation on every
set of at most 21 new pivots for polynomials of degree at most five.
At each step and for every subset of at most 20 earlier pivots,
choose a nonzero polynomial of degree at most five vanishing on
that subset. Its zeros on the new arc are finite, so independence
is preserved by avoiding them. Pad the remaining places in the
$n$-set with generic points of $X$ distributed evenly in the lower
cells, avoiding every chosen curve. This completes the construction
and proves the exact pivot counts. All positions are interior to
their respective cells and can be copied arbitrarily closely.
