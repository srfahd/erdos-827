# Arbitrary patterns of agreement at four close pivots

Research diagnostic for [pivot signatures](../pivot-signatures.md).
Like the [conic grid](conic-grid.md), this tests a local obstruction
to counting reused bases. Here even the pattern of reuse across
four columns can be prescribed.

**Claim.** Let $L_0,L_1,L_2,L_3$ be finite totally ordered sets.
Take a nonempty set of distinct rows
$\mathcal E\subseteq L_0\times L_1\times L_2\times L_3$, with every
symbol used in its column. There exist $2|\mathcal E|+4$ points in
the real plane, no three collinear and no four concyclic, consisting
of four pivots $z_j$ and one disjoint base $a_\omega b_\omega$
per row. For suitable positive levels $g_{j,\ell}$,
$$
  4R(z_j a_\omega b_\omega)^2=g_{j,\omega_j}.
$$
The levels increase strictly within each column and every level in
column $j$ precedes every level in column $j+1$. Together they form
a **single consecutive block** in the ordered list of all distinct
squared diameters of triangles of the point set. No other triangle
has its squared diameter in the closed span of that block. The pivots
can be arbitrarily close and all levels arbitrarily close to $10$.

Thus the same order and consecutivity hold for the radii. Each
column occupies a consecutive subblock. The four entries on one
row can have other levels of the block between them. The claim
prescribes the pattern of equalities within columns and the orders,
leaving the numerical levels free. In fact each column can use an
arithmetic progression of squared diameters with its own step.

For example, use the $m^3$ rows
$$
     (i,j,k,i+j+k\bmod m),\qquad 0\le i,j,k<m .
$$
Specifying entries in any three columns determines one row since
the missing symbol is recovered by addition or subtraction modulo
$m$. Thus any one entry occurs on $m^2$ bases and any pair in two
columns occurs on $m$ bases. After fixing one pivot and one level,
the **same** $m^2$ disjoint bases project bijectively to the pairs
of symbols for each of the three remaining pairs of columns. For
each row and each pair of columns there are $m-1$ other rows agreeing
on that pair and on neither remaining column. This example concerns
four pivots. It gives no lower bound of comparable density when the
number of pivots grows.

## 1. Four independent coordinates

Write $Q(z)=z\cdot z$ and
$$
  G(z;a,b)=\frac{Q(a-b)Q(a-z)Q(b-z)}{\det(a-z,b-z)^2}
          =4R(zab)^2 .
$$
With $a=(u,v)$ and $b=(p,q)$, work near $a_*=(1,1)$, $b_*=(1,2)$.
Use the four points
$$
 z_j=\left(jt,\binom j2t^2\right),\qquad j=0,1,2,3,
 \qquad G_j=G(z_j;a,b).
$$
For $t\ne0$ take the invertible linear change of levels
$$
 F_t=\left(G_0,\frac{G_1-G_0}{t},
  \frac{G_2-2G_1+G_0}{t^2},
  \frac{G_3-3G_2+3G_1-G_0}{t^3}\right).
$$
This extends analytically to
$$
 F_0=(G,G_X,G_{XX}+G_Y,G_{XXX}+3G_{XY})
$$
at $z=(X,Y)=O=(0,0)$. Indeed the coefficient of $t^r$ in $G_j$
has degree at most $r$ in $j$, and the terms of order three are
$j^3G_{XXX}/6+j\binom j2G_{XY}$.

At the seed $F_0=(10,6,8,24)$. The Jacobian of the first three
coordinates with respect to $(u,v,p)$ has determinant $1488$.
Consequently their level $(10,6,8)$ is locally an analytic arc
$(A(s),B(s))$ parametrized by $q=2+s$, with the seed at $s=0$.
The derivative along the arc of the last coordinate at zero is
$60/31$. Thus the full Jacobian has determinant $2880$ and the
equations $F_t=w$ admit a unique nearby analytic solution for
$(t,w)$ near $(0,F_0(a_*,b_*))$.

## 2. Choosing all the levels together

Let $g_j^*(t)=G(z_j;a_*,b_*)=10+6jt+O(t^2)$. Put
$$
 g_{j,\ell}=g_j^*(t)+t^3\lambda_{j,\ell}
$$
with small increasing lists of coefficients in the four columns.
Choose them so that the numbers
$$
 d_\omega=\lambda_{3,\omega_3}-3\lambda_{2,\omega_2}
            +3\lambda_{1,\omega_1}-\lambda_{0,\omega_0}
$$
are nonzero and pairwise distinct. This avoids finitely many proper
hyperplanes since rows are distinct. Even on taking
$\lambda_{j,\ell}=\alpha_j+\beta_j\operatorname{rank}_j(\ell)$
with $\beta_j>0$, each difference of two row expressions has a
nonzero coefficient of some $\beta_j$, and each row expression has
a nonzero coefficient of $\alpha_0$.

For each row, apply the change of levels in §1 to the four targets.
At $t=0$ the transformed target is $(10,6,8,24+d_\omega)$. The
local solutions therefore tend to $(A(s_\omega),B(s_\omega))$
for distinct nonzero parameters $s_\omega$ as small as desired.
Fix the coefficients sufficiently small before taking $t>0$
sufficiently small. The levels have the asserted order, including
the order between columns since the adjacent seed gaps are
$6t+O(t^2)$.

We verify that the limiting configurations work for **all** choices
of distinct nonzero parameters sufficiently near zero. This matters
because the parameters of different rows may satisfy relations.

## 3. Endpoint tests with at most one pivot

At $t=0$ keep one copy of $O$. For $P=A,B$ let $P_i$ denote
the coefficient of $s^i$ in the row
$$
         (1,P_x(s),P_y(s),Q(P(s))).
$$
In a determinant word, successive occurrences of $P$ stand for
$P_0,P_1,\ldots$ in order. The letter $O$ stands for $(1,0,0,0)$.
The relevant determinants are
$$
\begin{array}{c|r@{\quad}c|r@{\quad}c|r}
 AAAA&1198592/7987533129 & BBBB&183906250/7987533129
     & AABB&-192/961\\
 AAAB&752/89373 & BBBA&-21875/89373 & AAAO&-32/89373\\
 BBBO&-34375/89373 & AABO&-16/31 & BBAO&20/31 .
\end{array}
$$
These are the limits of the actual four-point determinants divided
by the product of the Vandermonde factors within each repeated
letter. Indeed, replace the rows of each letter by successive Newton
divided differences on its first one, two, and subsequent nodes.
Each replacement divides the determinant by the corresponding
product of node gaps. For an analytic row its divided differences
extend continuously to equal nodes, with value at zero given by
the Taylor coefficient of the corresponding order. This also follows
by expanding in monomials, whose divided differences of order $k$
are zero below degree $k$ and the complete homogeneous polynomials
of degree $r-k$ for degree $r\ge k$. In particular no restriction
on ratios of gaps is needed. The nonzero determinants exclude all
concyclic quadruples with at most one pivot.

For the triangles, the limits as the parameters tend to zero of the
squared diameters are
$$
 \begin{array}{c|rrrrrr}
 \text{type} & AAA & BBB & AAB & BBA & AAO & BBO\\ \hline
 \text{limit} &1152/529&45000/4489&2&1250/289&2&1250/169 .
 \end{array}
$$
To compute these, set $U=P'(0)$ and $V=P''(0)/2$. For three
points on the same arc the signed double area divided by the
Vandermonde tends to $\det(U,V)$, and each squared chord divided by
the squared parameter gap tends to $Q(U)$. Hence the first two
entries are $Q(U)^3/\det(U,V)^2$. For two points on one arc and
a third tending to $H$ on the other arc or at $O$, put $W=H-P(0)$.
The divided area tends to $\det(U,W)$ after division by the one
parameter gap. The formula is $Q(U)Q(W)^2/\det(U,W)^2$. All these
area limits are nonzero. They also show that the arcs have nonzero
velocities, so each is injective locally, and they lie in disjoint
neighborhoods away from $O$.

The remaining type $OAB$ is noncollinear by continuity from the
seed. We have
$$
 G(O;A(s),B(s))=10,\qquad
 \left.\partial_r G(O;A(s),B(r))\right|_{s=r=0}=-160/31 .
$$
Strict monotonicity in $r$ on a small rectangle shows that equality
to $10$ occurs precisely for $r=s$. Together with the six limits
this excludes $10$ for every triangle except a pivot with its
designated base.

All numerical entries through this section can be computed using
only third-order Taylor coefficients. Clear the denominators of the
first three equations in §1 at their seed levels. With $q=2+s$,
solve successively for the degree one, two and three coefficients
of $(u,v,p)$ by multiplying the negative residual coefficient by
the inverse of the same three-by-three Jacobian of the cleared
equations at the seed. The [exact check](../experiments/four_columns.py)
performs these steps and verifies the determinants and limits.

## 4. Separating the pivots and isolating the block

For $t>0$ the pivots are on $Y=X(X-t)/2$, so no three are collinear.
They are not concyclic. Substituting the parabola into a circle
equation $Q(X,Y)=\alpha X+\beta Y+\gamma$ gives a quartic with
root sum $2t$, whereas $0,t,2t,3t$ sum to $6t$. For each triple of
pivots the coefficients of its circle satisfy
$$
  (\alpha/t,\beta,\gamma/t^2)\longrightarrow(1,2,0).
$$
Indeed, dividing by $t^2$ amounts to interpolating
$j^2+t^2\binom j2^2$ at three distinct indices in the basis
$j,\binom j2,1$. The squared diameter tends to $4$.

For an endpoint $Z=(X,Y)$ with positive ordinate put
$\rho(Z)=Q(Z)/Y$. Along the two limiting arcs we have
$$
\begin{array}{c|rr}
 & \rho(P(0)) & (\rho\circ P)'(0)\\ \hline
 A & 2 & -8/31\\
 B & 5/2 & 25/124 .
\end{array}
$$
Thus the limiting endpoints for the fixed rows all have distinct
values of $\rho$, none equal to $2$. This uses the nonzero
parameters on the first arc. No limiting endpoint lies on the
limiting circle $Q=2Y$ through three pivots.

For two pivots $z_i,z_j$ with $i<j$, take coordinates $(U,V)$
with origin $z_i$, first axis directed toward $z_j$ and second
axis rotated counterclockwise by $\pi/2$. Let $d=|z_i-z_j|$.
Every moving endpoint has $V>0$ for small $t>0$. The circle through
both pivots and the endpoint has equation
$$
 U^2+V^2=dU+cV,\qquad c=(U^2+V^2-dU)/V .
$$
The parameter $c$ tends to $\rho$ of the limiting endpoint. Hence
two endpoints cannot give the same circle. The squared diameter
$d^2+c^2$ tends to a number close to $4$ or $25/4$, separated
from $10$.

By §3 every test with at most one pivot persists by continuity
for each choice of that pivot. This completes general position.
For each fixed base the four circumcenters necessarily lie on its
perpendicular bisector. They are distinct since any repeated center
would give a concyclic quadruple. The construction permits these
collinear centers for every row simultaneously.

Finally every designated squared diameter tends to $10$ as $t$
tends to zero with the row parameters fixed. All other triangles
have limits different from $10$, including the cases of two and
three pivots just checked. Finiteness therefore gives a single gap
around $10$ free of all other triangles for small positive $t$.
Since every column symbol occurs, the indicated levels fill the
entire consecutive block, as claimed.
