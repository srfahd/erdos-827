# Why proximity alone does not remove a parameter

This is a local obstruction to an approach to [Erdős 827](https://www.erdosproblems.com/827).
The comparison at a pivot $x$ is $R(xab)=R(xcd)$, with cleared
polynomial $F$ as in [the incidence note](incidences.md). We restrict
$a,c$ to one open disk and $b,d$ to a disjoint open disk. Both disks
may be arbitrarily small. General position means no three collinear
and no four concyclic.

## Eight independent constraints in two small disks

For any integer $m\ge8$ there are $m$ pivots in general position such
that the sets of pivots satisfying the comparison include at least
$\lfloor m/8\rfloor^8$ different eight-element sets. For each such
choice, the four anchors can be taken in general position together
with all $m$ pivots. There is no restriction on the total size of the
anchor pool across choices.

To see this, vary the four anchors in the disks, avoiding parallel
bases and violations of general position. The absolutely irreducible
homogeneous sextics give a dense open subset, by the closed-set
argument and explicit witness in §2 of the incidence note. Map the
eight real anchor coordinates to the projective coefficients of $F$.
This map has finite fibres there, since all four anchors must be
singular points of the sextic. In any open piece of this domain the
maximum differential rank is eight. Otherwise it is constant near
some point of maximum rank, giving a positive-dimensional fibre by
the constant rank theorem in a coefficient chart.

Fix parameters of rank eight. There is a smooth real affine arc on
this curve. Indeed, writing $n_1,n_2$ for the unit normals of the two
base lines, its leading form is, up to scale,

$$
(X_1^2+X_2^2)^2((n_2-n_1)\cdot X)((n_2+n_1)\cdot X).
$$

The two simple real roots at infinity give transverse intersections
and hence affine branches. Work on a small subarc that is a graph
after choosing axes.

The derivatives of $F(x)$ with respect to the eight parameters, as
row vectors for $x$ on this arc, span dimension eight. Otherwise a
nonzero parameter direction annihilates all evaluations. The
directional derivative polynomial vanishes along the arc, so is a
scalar multiple of $F$ by Bézout and the degree bound. This contradicts
the projective differential rank. Select eight points giving independent
rows, in general position with each other and the anchors. At each
step the forbidden lines and circles meet the arc only finitely, and
any nonzero direction killing the selected rows excludes only finitely
many more zeros of the corresponding derivative.

The implicit function theorem now allows arbitrary perturbations of
the eight pivots in sufficiently small disjoint neighbourhoods by
adjusting the four anchors. General position of these twelve points
persists. Distribute the $m$ pivots among the neighbourhoods as evenly
as possible, independently with densities. For any one choice per
neighbourhood solve for the four anchors using just those eight.
Conditionally the other pivots have continuous densities, so almost
surely none belongs to this curve and general position holds for
all $m+4$ points. There are finitely many choices. This proves the
trace count simultaneously.

The order $m^8$ is tight for exact zero sets. For each realized trace
$S$ choose one witnessing parameter vector $\theta_S$. Form
$P_S(\theta)=\prod_{i\notin S}F_\theta(x_i)$ using the polynomial
after clearing the two squared base lengths. The evaluation at
$\theta_T$ is nonzero precisely if $T\subseteq S$. The evaluation
matrix is triangular with nonzero diagonal in order of size, so the
polynomials are linearly independent. Their degrees in the eight real
coordinates are at most $10m$ since each term before multiplication
uses two squared distances, a squared area and a squared length.
There are at most $\binom{10m+8}{8}$ such polynomials.
This is the standard zero-pattern argument.

**Multiple intersections also persist locally.** On the same graph arc,
order the eight points by abscissa. The eight heights at these fixed
abscissae form local coordinates on the family by the inverse function
theorem. The eight independent rows are just rescaled by the negatives
of the reciprocal vertical derivatives. For each of $M$ distinct small
numbers $t_i$, prescribe the heights $y_j+(-1)^j t_i$, $1\le j\le8$,
where $y_j$ are the initial heights. Each pair of the resulting graphs
changes order in every consecutive interval. Thus each pair intersects
at least seven times on this patch. These strict endpoint inequalities
persist on an open set of parameters, so all $4M$ anchors may jointly
be chosen in general position. In particular even this local family
does not satisfy a two-intersection hypothesis. This says nothing
about the number of pairwise nonoverlapping lenses.

## A check on simultaneous differentiation

There is a second problem with replacing secants by tangents. Use
base coordinates $A=(-1,0,1,0)$ and $v=(1,2,-2,3)$. For a pivot
$X$ write $g_X(A)=4R(Xab)^2=N_X(A)/D_X(A)$ with numerator the
product of the three squared side lengths and denominator the
squared signed double area. Compare $A+tv$ and $A-tv$ for small $t>0$.
There are four pivots $X_i(t)$ simultaneously giving equality for
which the four rows $\nabla g_{X_i(t)}(A)$ have rank four. Thus even
an arbitrary common nonzero direction at the midpoint is unavailable.

Here are exact instructions for the check in
[experiments/proximity.py](experiments/proximity.py). Use

$$
C_X(t)=
\frac{N_X(A+tv)D_X(A-tv)-N_X(A-tv)D_X(A+tv)}{2t}.
$$

This is an even polynomial in $t$. At $t=0$ it has simple roots in
the pivot ordinate with limiting pivot coordinates

$$
(-1,-4/3),\quad (1,-1),\quad
(0,(-3+\sqrt{34})/5),\quad (0,(-3-\sqrt{34})/5).
$$

Keep the abscissae fixed. By the implicit function theorem each
ordinate is even analytic, with quadratic coefficient
$-[t^2]C_X(t)/\partial_y C_X(0)$ at the limiting pivot. Substitution
through degree two gives a nonzero coefficient below degree four
for each of the 56 area and 70 circle determinants on the eight points.
Terms omitted are $O(t^4)$, so general position holds for all small
positive $t$.

Let $c_{ij}=[s^j]g_{X_i(0)}(A+sv)$. The determinant of the first three
gradient columns at the limiting pivots followed by $(c_{i3})_i$ is
$970496\sqrt{34}/3125$. At the moving pivots, equality at $s=\pm t$
gives

$$
\nabla g_{X_i(t)}(A)\cdot v=-t^2 c_{i3}+O(t^4).
$$

The determinant with last column the directional derivatives is thus
nonzero for all small $t>0$. Since this column replacement multiplies
the determinant by three, the original determinant is
$-(970496\sqrt{34}/9375)t^2+O(t^4)$. Also, for each of the first two pivots,
$c_{i2}\ne0$ and the derivative in $s$ vanishes uniquely on $[-t,t]$
at $s=t^2 c_{i3}/(2c_{i2})+O(t^4)$ by strict monotonicity of the
derivative and Taylor expansion. The two ratios are $-15/122$ and $-81/26$. Rolle's theorem
cannot supply a common evaluation point for those two comparisons
in the displacement direction $v$.

These obstructions concern specific simplifications. They do not prove
a lower bound on the exponent of $n_k$ or exclude improvements using
a common small anchor set and many incidences per curve.

## Five equalities exclude every direction along the segment

The first four pivots alone do allow a common null direction somewhere
on the segment. To see the distinction, take their gradient rows at
$A+sv$, for the moving pivots $X_i(t)$. Replace the fourth column by
the derivative along $v$, thus multiplying the determinant by three.
Let $B_j$ be the determinant with the first three gradient columns at
the limit and fourth column $(c_{ij})_i$. The exact calculation gives

$$
B_2=-768\sqrt{34}/3125,\qquad B_3=970496\sqrt{34}/3125 .
$$

The replaced determinant equals
$2sB_2-t^2B_3+O(s^2+|s|t^2+t^4)$.
By the implicit function theorem its unique zero in $[-t,t]$ for
all sufficiently small $t>0$ is
$s=h t^2+O(t^4)$, with $h=B_3/(2B_2)=-3791/6$.

Add a fifth pivot with abscissa $-4$ and limiting ordinate a root
in $(1,2)$ of

$$
p(z)=9z^4+14z^3+120z^2+30z-225 .
$$

At this abscissa $C_{(-4,z)}(0)=-16zp(z)$. The roots are simple
and $p(1)<0<p(2)$. As before the ordinate of the moving fifth pivot
has an even analytic expansion. All extra general-position determinants
have a nonzero constant or linear term, which can be tested without
the quadratic correction to this ordinate.

Evaluate the minor with rows $1,2,3,5$ at the unique possible zero above,
again using the directional derivative as its last column.
Its order-two coefficient is the determinant of the first three limiting
gradient columns followed by $(2h c_{i2}-c_{i3})_i$ on those rows.
As a rational function of $z$, both numerator and denominator are
coprime to $p$ over $\mathbb Q(\sqrt{34})$. The script checks this
by Euclidean division, also for the extra position tests. Thus the
five-row matrix has full column rank at every $A+sv$, $-t\le s\le t$,
for all sufficiently small $t>0$. No nonzero common null direction
exists anywhere on the segment, even if it is allowed to vary with
the evaluation point.

## A uniform obstruction on irreducible sextics

A shorter argument applies to rich irreducible sextics. Let $a,b$ be
any distinct endpoints, let $\ell$ be signed distance to their line,
and take any nonzero velocity of the ordered base. Differentiating
$Q_a Q_b/\ell^2$ with respect to the base, and multiplying by $\ell^3$,
gives the polynomial in the pivot

$$
G=\ell(\dot Q_a Q_b+Q_a\dot Q_b)-2\dot\ell Q_a Q_b.
$$

It has degree at most five and cannot be identically zero. Otherwise
restriction to $\ell=0$ forces $\dot\ell$ proportional to $\ell$.
Differentiating the squared norm of the unit normal forces this
proportionality constant to be zero. The two distinct real squared
distance polynomials are coprime. Hence $Q_a$ divides $\dot Q_a$,
which has degree at most one, and likewise at $b$. Both velocities
would vanish.

For a fixed absolutely irreducible comparison sextic, at most **22**
distinct affine pivots on it can also lie on $G=0$. Homogenize $G$
to degree five, even when its degree drops. The forms have no common
component. At each of the two circular points $[1:\pm i:0]$, every
homogeneous squared distance and its derivative vanish. Both forms
therefore vanish to order at least two. The local intersection
multiplicity is at least four. Indeed, quotient the local ring further
by the cube of the maximal ideal. In the resulting six-dimensional
space of jets of order at most two, the two equations remove at most
two dimensions since their linear and constant terms vanish.
Projective Bézout (Fulton, *Algebraic Curves*, §5.3)
therefore leaves at most $6\cdot5-2\cdot4=22$ affine intersections.
Hence 23 pivots on this sextic cannot share a nonzero null direction
at any base where all their radii are defined.

With generic pivots, eight suffice. For the latter
claim the family of pairs of a base and a velocity up to scale has
dimension seven. For each such parameter the possible eight ordered
pivots on $G=0$ have dimension at most eight, even before imposing
general position. Thus the union has dimension at most 15 in the
16-dimensional space of eight pivots by semialgebraic dimension
and projection. The perturbation construction in the first section
allows an open set of eight pivots. The finitely many selected
eight-tuples there almost surely all avoid the tangent family.
These statements concern *exact* equalities. They do not control
the cost of covering approximate equalities by thin regions.
