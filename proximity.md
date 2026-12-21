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
