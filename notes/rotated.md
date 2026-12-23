# Rotating the vectors to the circumcenters, one rotation per base

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ real planar points, no three collinear and
no four concyclic. For an unordered base $e=\{a,b\}\subset P$ and
a pivot $x\in P\setminus e$, let $o_e(x)$ be the circumcenter of
$xab$. Identify the plane with $\mathbb C$. Choose any unit complex
number $u_e$ for each base, the same at all its pivots. Write
$$
 z_e(x)=\overline{u_e}(o_e(x)-x),\qquad
 A_{x,z}=\#\{e:z_e(x)=z\}.
$$
Only eligible bases are counted. The ordinary circumradius is
$R_x(e)=|z_e(x)|$. Write $\lesssim$ for a bound allowing a factor
$C_\epsilon n^\epsilon$ for every fixed $\epsilon>0$.

**Theorem.** Uniformly in the points and all the rotations,
$$
                  \sum_{x,z} A_{x,z}^2\lesssim n^{18/5}.       \tag{1}
$$
In particular there is a pivot with at least $n^{7/5-o(1)}$
distinct vectors even after these choices. If the parameter
points of §2 lie on a fixed number of algebraic varieties of
bounded degree and dimension at most four, the bounds improve
to $n^{7/2+o(1)}$ and $n^{3/2-o(1)}$, respectively.

For example, one such choice is $u_{ab}=(\bar a-\bar b)/(a-b)$.
The reciprocal vectors are then the second divided differences of
the function $w\mapsto\bar w$ at the three vertices. In this example
they are unchanged by any permutation of the vertices.

The estimate concerns vectors. Passing to lengths alone requires
an additional hypothesis in §7. We obtain a conditional result
for [Erdős 827](https://www.erdosproblems.com/827).

## 1. A fixed pair of bases

Two different bases, with or without a common endpoint, can
have the same vector at at most ten eligible pivots.

For $e=ab$ put
$$
 D_e(w)=(w-a)(w-b),\qquad
 L_e(w)=\bar a+\gamma_e(w-a),\qquad
 \gamma_e=\frac{\bar a-\bar b}{a-b}.
$$
Writing $o=o_e(x)$ and $R=|x-o|$, we have
$$
 \omega_e(x):=\frac{\bar x-L_e(x)}{D_e(x)}
   =\frac{R^2}{(a-o)(b-o)(x-o)}
   =\frac{\gamma_e}{o-x}.
$$
Indeed $\bar w=\bar o+R^2/(w-o)$ at each vertex. Taking first
and second divided differences gives the identities. Thus
$z_e(x)=z_f(x)$ implies $\omega_e(x)=\lambda\omega_f(x)$
with $\lambda=\gamma_e u_f/(\gamma_f u_e)$ fixed, so
$$
          \bar x=F(x),\qquad
 F=\frac{L_eD_f-\lambda L_fD_e}{D_f-\lambda D_e}.
$$
The denominator is not identically zero. A simultaneous zero of
numerator and denominator outside the endpoints would require
$L_e(x)=L_f(x)$. The conjugates of these two maps are reflections
in the two supporting lines. Their coincidence requires $x$ on
both lines, impossible by general position.

If $F$ has degree $d\ge2$ after cancellation, these points are fixed
by the rational map $F^*\circ F$ with $F^*(w)=\overline{F(\bar w)}$.
It has degree $d^2\le9$ and at most $d^2+1$ fixed points. A constant
permits at most one point. In degree one, cross multiplication
gives a nonzero complex linear combination of $|x|^2,x,\bar x,1$.
One of its real or imaginary parts is a nonzero real equation of
a circle, point, line or empty set. This gives at most three
input points.

Two useful consequences are
$$
 A_{x,z}\le n,\qquad
 \sum_{x,z} A_{x,z}(\mathcal B)^2\le nM+10M^2                  \tag{2}
$$
for any list $\mathcal B$ of $M$ distinct bases, restricting the
counts in the second inequality to that list. Indeed at a pivot
with one radius prescribed, fixing another vertex allows at most
two circles, each with at most one further vertex. The second bound
counts the diagonal and then uses the fixed-pair assertion.

## 2. Level sets in the parameter space

Order each base once. Use a rational coordinate $\xi$ on the unit
circle, omitting a point outside the finite rotation list. Thus
$u=u(\xi)$ is a fixed rotation times
$(1-\xi^2+2i\xi)/(1+\xi^2)$. The parameter point is
$\theta=(a,b,\xi)\in\mathbb R^5$. Use the four real coordinates
of $a,b$ and interpret multiplication by $u$ as a rotation matrix.
With $Q(v)=v_1^2+v_2^2$, the level of $x,z$ for $z\ne0$ has
equations
$$
 Q(a-x-uz)=Q(z),\qquad Q(b-x-uz)=Q(z).                        \tag{3}
$$
These express precisely $z_e(x)=z$ at admissible parameters.
Complexify the five real coordinates, keeping $Q$ bilinear in
the sense $Q(v)=v\cdot v$. Work where $1+\xi^2\ne0$ and
$Q(a-b)\ne0$, imposing the exclusions at each pivot locally.
Denominators may always be cleared on these open sets.
For fixed $\xi$ each endpoint lies on a conic, so the level
has dimension at most three.

Two levels for distinct pivots $x,y$ have intersection of local
complex dimension at most one at any actual common incidence.
Indeed, for given $\xi$ the endpoints must be intersections of
two circles. The conics are irreducible over $\mathbb C$ since
both radii are nonzero. They are distinct in a neighborhood of
the parameter, since coincidence there at the input would put
$x,y,a,b$ on one circle. This leaves finite fibers over $\xi$.

We will partition on irreducible complex algebraic supports $V$
of bounded degree in the parameter space. A bound depending only
on the degree of the current support is denoted by $O_V(1)$.
Dimension bounds at a point refer to the largest dimension of
an irreducible component through it. The supports can depend on
the input. The following table gives the local dimensions needed
for the levels retained in the partition.
$$
\begin{array}{c|ccccc}
 d=\dim V &5&4&3&2&1\\ \hline
 r_d      &3&2&1&1&0
\end{array}                                                     \tag{4}
$$
More precisely, one may first pass the parameter points of a
proper algebraic subset of bounded degree to lower-dimensional
supports, and then discard $O_V(1)$ incidences per remaining
base. For every retained incidence the corresponding intersection
of (3) with $V$ has local dimension at most $r_d$.
We allow two stopping cases. A support with $O_V(n)$ bases is
terminal by (2). One with constant rotation is terminal as well,
since the center at fixed $x,z$ then determines at most one base
by general position.

Send singular points of $V$ to lower dimension first. If $V$ is
not invariant under conjugation, send all its real points to its
intersection with its conjugate. For $d=4$, if two levels at an
input point both have local dimension at least three, the two
components through that point meet in dimension at least two by
the dimension inequality inside smooth $V$. This contradicts
the common-incidence bound above, since a base has just one
entry at each pivot. Thus at most one incidence is discarded.
For $d=2,1$ a level of dimension $d$ contains $V$. Choose any two
of its input bases. All such levels give equal vectors for those
two bases, so §1 gives at most ten. In this argument an input
with an endpoint equal to $x$ might satisfy (3) without giving
an eligible entry. Exclude the at most four pivots in the two
chosen bases first. The same argument would give the weaker
entry $r_3=2$, yielding $n^{11/3+o(1)}$ in (1) without §§3–5.

## 3. Lines of circles on a three-dimensional support

Assume now that $d=3$ and the rotation is nonconstant on $V$.
Represent a circle of center $o$ and squared radius $R^2$ by
$(o,k)$ where $k=R^2-Q(o)$. The circles through $a,b$ give the
line
$$
         2o\cdot a+k=Q(a),\qquad 2o\cdot b+k=Q(b).            \tag{5}
$$
With $m=(a+b)/2$ and $J$ rotation through a right angle, take
$o=m+t_0 J(b-a)$, $k=Q(a)-2o\cdot a$. Consider the map
$$
   \Phi:V\times\mathbb C\longrightarrow\mathbb C^4,\qquad
   (\theta,t_0)\longmapsto(\xi,o,k)
$$
and let $Y$ be its image closure. It is irreducible. At fixed
$\xi$, different bases determine different lines even over the
complex numbers on our open set. Indeed any common endpoint of
every circle of the line lies on the line $ab$ by subtracting
two circle equations, then on one circle, giving just $a,b$.
This uses $Q(a-b)\ne0$ and allows for exchanging the endpoints.
The generic two-dimensional slice of $V$ at fixed $\xi$ therefore
sweeps out at least a surface in $(o,k)$, since a curve cannot
contain infinitely many distinct lines. Thus $\dim Y$ is three
or four.

Use the open locus where the source and $Y$ are smooth, the
differential of $\Phi$ has rank $\dim Y$, and $\xi$ is submersive
on the source and target. These conditions hold generically
by characteristic zero and dominance. They can be used uniformly
as follows. A proper closed exceptional locus in $V\times\mathbb C$
is contained in the zero set of a polynomial in $(\theta,t_0)$
not identically zero there, of bounded degree. Send bases where
all coefficients in $t_0$ vanish to lower dimension. For every
other base the exceptional $t_0$ number $O_V(1)$. Each such
center allows at most one actual pivot by the circle condition.
We may add further proper algebraic exceptions to this procedure.

At an actual incidence lift (3) by the unique $t_0$ giving
$o=x+uz$. This lift is regular locally on (3), by the formula for
$o$ and $Q(a-b)\ne0$. Its image under $\Phi$ lies on the graph
$$
     \xi\longmapsto
           \big(\xi,x+uz,Q(z)-Q(x+uz)\big).                   \tag{6}
$$
If $\dim Y=4$, the map is locally invertible at our regular lifts.
Hence (3) has local dimension at most one, as needed.
If $\dim Y=3$, the map locally has one-dimensional fibers. A
component of (3) of dimension at least two through the input
then forces (6) to be contained in $Y$. Otherwise the graph
intersects $Y$ in dimension zero, leaving dimension at most one
in its preimage locally. This argument uses complex dimensions,
even at a real isolated point of a level.

### The local family of planes

Write $G(\xi,o,k)=0$ for the irreducible equation of $Y$ in
dimension three, with real coefficients. At any remaining real
lift the slice at fixed $\xi$ is smooth at $(o,k)$. Infinitely
many real lines of (5) pass through this point in that slice.
Indeed the real submersion gives a local one-dimensional fiber
of $\Phi$, distinct points on it giving distinct bases up to
exchange since the center fixes $t_0$ for a given base. All
these lines are in the tangent plane. A polynomial vanishing on
infinitely many distinct lines in a plane vanishes throughout it.
Thus the slice contains the whole plane, and locally equals it
by smoothness.

The same holds throughout an open real neighborhood in $Y$ by
the submersion. The planes vary real analytically with the angle
of $u$. Indeed take a local analytic section over that angle
through the point and use its tangent planes to the slices. In
a smaller neighborhood each such plane is the local slice by
the implicit function theorem. In particular every nearby base
in the support has its line of circles contained in the plane
for its own rotation, by following the lift locally and using
linearity.

For one fixed real base we may work separately with $O_V(1)$
germs of families of planes as the lift point varies on the
line (5). To see the bound, take any finite collection of distinct
germs at the same rotation. At a sufficiently close generic
rotation their planes are all distinct, by analyticity. Each
is a linear factor of the corresponding slice of $G$, which is
nonzero there and of bounded degree. Thus the size of every
such collection is bounded.

Below let $s$ be the change of angle from the base's rotation,
so that $u(s)=e^{is}u(0)$ and $\mathcal R_s$ denotes the
corresponding real rotation matrix. Use an oriented orthonormal
frame at the midpoint, so that
$$
       a=(-l,0),\quad b=(l,0),\quad o=(0,t),\quad
       x=o+Y_0,\quad Y_0=(U,V_0),\quad |Y_0|^2=l^2+t^2 .
$$
Here $l>0$ and $t$ is a rescaling of $t_0$. Under (6) the center
at the new angle must be
$$
                  o_s=o+(I-\mathcal R_s)Y_0,                 \tag{7}
$$
and the radius stays fixed. The following two sections bound
how many pivots can have (6) in $Y$ for this base. Translations
of the spatial frame induce affine changes of $(o,k)$ preserving
the distinction between planes vertical in $k$ and the others.

## 4. Planes with a nonzero coefficient of $k$

Suppose $G_k$ is not identically zero on $Y$. By §3 restrict to
$G_k\ne0$. Normalize the plane at angle change $s$ as
$$
              R^2-|o-p(s)|^2=h(s).
$$
In the original coordinates the functions on the smooth slice
are given by
$$
 p=\frac{\nabla_oG}{2G_k},\qquad h=k+2p\cdot o-Q(p).
$$
They are constant along each local plane. Their angle derivatives
are rational functions there. Indeed we can keep $o$ fixed and
differentiate with $\xi'=(1+\xi^2)/2$ and $k'=-G_\xi\xi'/G_k$.
Consequently
$$
                     c=h'/2+(p-m)\cdot p'                     \tag{8}
$$
at the lift is rational of bounded degree on $V\times\mathbb C$.

### The case where (8) vanishes identically

Take a regular real lift as in §3 if one exists. Near it,
at each angle in an interval, the nearby bases in $V$ form
a real surface. All their lines (5) belong to the same plane
for this angle. This implies
$$
    p\in\operatorname{line}(a,b),\qquad
    |a-b|^2/4=h+|m-p|^2.                                      \tag{9}
$$
Indeed substituting $o=m+t_0J(b-a)$ makes the coefficient
of $t_0$ vanish and gives the second identity at $t_0=0$.
The midpoints fill a set with interior. Those bases with $m=p$
form at most a one-dimensional family by (9). Elsewhere $m$
locally determines the ordered endpoints by (9), up to exchange,
with a smooth local inverse since their distance is positive.
The midpoint map on this part of the surface has rank two.

At each angle the identity $c=0$ on this open set of midpoints
forces $p'=0$ and $h'=0$. Thus $p,h$ are fixed on the interval.
The fixed plane contains the lines (5) for an open real piece
of the smooth locus of $V$, so does so for all bases on $V$.
Indeed substitute the line into the plane and use Zariski
density of that piece for its two coefficient equations.

All such bases satisfy (9) with this same $p,h$, hence
$(a-p)\cdot(b-p)=-h$. When $h=0$ each base contains $p$.
Otherwise each endpoint determines its partner uniquely.
Two distinct bases would be disjoint with distinct supporting
lines through $p$ by general position. Their perpendicular
bisectors meet, and at that common center (9) gives the same
squared radius for both pairs. This contradicts no four
concyclic. In either case the support is terminal. If there
was no regular real lift, §3 has already dealt with all
incidences.

### The remaining lifts

We may now impose $c\ne0$ by the algebraic exception procedure
of §3. Use the midpoint frame of (7). By (9), $p(0)=(q,0)$ and
$h(0)=l^2-q^2$. If (6) lies in $Y$, its points for small $s$
lie in the local planes. Substituting (7) and differentiating
at zero with $o'_0=-JY_0$ gives
$$
                  tU+qV_0=c-dt,\qquad d=p'_2(0).              \tag{10}
$$
For a fixed small nonzero $s$ the plane equation also gives
$$
 2(o-p(s))\cdot(I-\mathcal R_s)Y_0
   =(1-2(1-\cos s))(l^2+t^2)-h(s)-|o-p(s)|^2.                 \tag{11}
$$
For a given germ choose $s$ sufficiently small to work for
all the finitely many actual pivots under consideration.
These two linear equations for $U,V_0$ have determinant with
leading term $2(1-\cos s)t^2$. Outside at most two values of
$t$ they express $U,V_0$ as rational functions of $t$ of
bounded degree.

The identity $U^2+V_0^2=l^2+t^2$ cannot hold in $\mathbb R(t)$.
Otherwise by (10)
$$
                (t^2+l^2)(t^2+q^2)-(c-dt)^2
                   =(qU-tV_0)^2 .
$$
A rational square equal to a monic quartic is a polynomial
square. Here the cubic coefficient vanishes, so it must be
$(t^2+A)^2$. The linear coefficient forces $cd=0$, hence
$d=0$. Comparing the other terms gives $A=(l^2+q^2)/2$ and
$A^2=l^2q^2-c^2$, impossible for real $l,q,c$ with $c\ne0$.
Clearing denominators thus leaves only $O(1)$ values of $t$.
Each permits at most one pivot. Summing over the bounded
number of germs proves the required discard in this case.

## 5. Vertical planes

If $G_k$ vanishes identically on $Y$, irreducibility and degree
imply that $G$ is independent of $k$. In the midpoint frame
write the family of planes as
$$
          A_s\cdot o=C_s,\qquad |A_s|=1,\quad
          A_0=(1,0),\quad C_0=0.
$$
The normalization is real analytic locally. The graph (6) in
these planes would give
$$
 B_s\cdot Y_0=C_s-t(A_s)_2,\qquad B_s=(I-\mathcal R_s)^T A_s.
$$
If there are two independent rows arbitrarily close to zero,
use two such angles sufficiently small for the finite list of
pivots of this germ. Then both coordinates of $Y_0$ are affine
in $t$, and $x=(0,t)+Y_0$ runs on a line or is constant. This
permits at most two pivots.

Otherwise all the rows in a neighborhood are parallel to
$\lim_{s\to0}B_s/s=(0,1)$. The zero first coordinate and our
normalization force $A_s=(\cos(s/2),\sin(s/2))$. Then
$B_s=(0,2\sin(s/2))$. Even one graph as above entails
$$
                    C_s=(t+2V_0)\sin(s/2)
$$
throughout a neighborhood. Thus the projected lines of the
planes in the center coordinates all pass through the fixed
point $p=(0,t+2V_0)$ of this graph. By §3 the perpendicular
bisector of every nearby base coincides with the corresponding
projected line. Hence $|a-p|^2=|b-p|^2$ on an open smooth
real piece and therefore on all of $V$. Each circle about $p$
contains at most three points of $P$, so there are at most
$n$ such bases in total. This is terminal. Together §§3–5
prove the entry $r_3=1$ of (4).

## 6. Partition and energy

We prove the following version for a list $\mathcal B$ of $M$
distinct bases. Start with one or a bounded number of supports
of bounded degree covering their parameter points. Let $D$ be
an upper bound for the dimensions of these supports. Take
$\alpha=3/5$ if $D=5$ and $\alpha=1/2$ if $D\le4$. We claim
$$
       \sum_{x,z} A_{x,z}(\mathcal B)^2
          \lesssim nM\max\{1,(M/n)^\alpha\}.                   \tag{12}
$$
Constants can depend on the initial bounds on number and degree.
We can use $\mathbb C^5$ as a single initial support in general.
For $u_e=\gamma_e$ the equation $u(\xi)(a-b)=\bar a-\bar b$
in real coordinates gives the advertised bounded-degree support
of dimension at most four, since even one nonzero polynomial
equation suffices.

### Uniformity of the algebraic steps

All ambient dimensions in §§2–5 are fixed. Intersections with
bounded-degree equations, irreducible decomposition and taking
the closure of a bounded-degree image cost bounded complexity.
For intersections and components use Bézout. For images one
can apply [Guth and Zahl, Theorem 2.4](https://arxiv.org/pdf/1503.02173#page=3)
to the graph and take the closure of each basic constructible
piece by retaining those components of its equations on which
its inequations hold generically.

Here degree bounds also give set-theoretic equations of bounded
number and degree. For a proper irreducible variety of dimension
$d$ and degree $L$ one can separate each outside point by
projecting generically to $d+1$ coordinates and pulling back
the equation of the image closure, of degree at most $L$.
Indeed a generic projective fiber through the outside point
misses the projective closure by dimension, and the degree
bound follows by slicing with linear spaces. A basis of the
space spanned by the resulting equations suffices.

For the smooth open sets we may use the following more explicit
choice. Take $d$ independent generic linear coordinates, and for
each remaining coordinate form the irreducible hypersurface
equation of its projection together with the first $d$. Its
partial derivative in this extra coordinate is generically
nonzero by separability. Where all these derivatives are
nonzero the equations give independent normals and certify
smoothness by dimension. On that open set the rank conditions
in §3 require only bounded-size minors. Thus one can make all
the generic exclusions using polynomials of bounded degree,
also for (8) after clearing denominators. Each passage to
proper subvarieties uses only a bounded number of components
of bounded degree. These bounds are taken before choosing the
partition degree for the current dimension.

### The tree

Assign each parameter to one irreducible initial support.
At each node assign each base to only one child whenever
several apply. A node containing $m$ bases stops at $m\le n$
or in any terminal case of §§2–5, including dimension zero.
Its remaining entries have energy $O_V(nm)$ by (2) or by
uniqueness at constant rotation.

At any other node of dimension $d$ first send the points on
exceptional subsets to lower dimensional children and discard
the exceptional entries as in (4). Project the remaining
parameters by a real linear map to $\mathbb R^d$, chosen
dominant on the complex support and injective on the finite
list. Both conditions hold generically. Apply the polynomial
partition theorem in $\mathbb R^d$ with a large fixed degree
bound $B_d$. For each open cell create a child on the **same**
support with at most
$$
                C_d m/B_d^d = m/H_d
$$
bases. Points on the partition zero set go to children on
proper subvarieties obtained by pulling the wall back to $V$.
Dominance ensures that the wall does not contain $V$. There
are $O_{V,B_d}(1)$ such children of bounded degree.

For a fixed $x,z$ at most $C_V B_d^{r_d}$ open children
carry surviving entries for this level. In fact only components
of $V$ intersected with (3) of dimension at most $r_d$ can
contain these entries, by (4). The closures of their linear
images have bounded degrees and dimensions at most $r_d$.
Their real points satisfy bounded-degree equations, taking real
and imaginary parts when necessary, and their real dimensions
are at most their complex dimensions. Apply the cell-crossing
bound to each. The two partition results used here are
[Guth, Theorems 0.1 and 0.2](https://arxiv.org/pdf/1410.8871#page=1).

Fix $\epsilon>0$. Choose $B_d$ in decreasing order of dimension.
The complexity of a support in dimension $d$ depends only on
the initial bounds and choices at larger dimensions. Thus we
may ensure $H_d=B_d^d/C_d>2$ and
$$
                   C_V B_d^{r_d}\le H_d^{\alpha+\epsilon}
$$
uniformly at this dimension, since $r_d/d\le\alpha$. Along
any path there are at most five dimension drops. The product
of $H_d$ over open steps on the path is at most
$$
              (\max_d H_d)\max\{1,M/n\}.
$$
Indeed just before the last open step there must still be
more than $n$ bases. The depth is $O_\epsilon(1+\log n)$.

For the fixed level, classify paths by the numbers of open
steps in each dimension and the dimensions visited. There
are $O_\epsilon((1+\log n)^5)$ possibilities. For each such
pattern, branching over the drops costs only a bounded factor,
and branching over the open steps costs at most the preceding
product raised to $\alpha+\epsilon$. Consequently the level
occurs in at most $\lesssim\max\{1,(M/n)^\alpha\}$ leaves,
absorbing the logarithms and using $M\le n^2$.

The sum of the energies inside individual leaves is
$O_\epsilon(nM)$, since each base ends in one leaf. Apply
Cauchy–Schwarz across the leaves separately for each level.
This gives (12) for the retained entries. There are also
$O_\epsilon(M(1+\log n))$ discarded entries in total. Their
energy is at most $n$ times their number by (2). Adding the
two arrays by $(a+b)^2\le2a^2+2b^2$ proves (12).

Taking $M=\binom n2$ gives (1) and the improvement for
$D\le4$. There are $3\binom n3$ entries. Cauchy–Schwarz
gives at least $n^{3-\alpha-o(1)}$ different pairs $x,z$,
and averaging over the pivot proves the distinct-vector
assertions.

## 7. What this says about lengths

Let $m_{x,R}=\sum_{|z|=R}A_{x,z}$ and let $T_R$ be the number
of unordered triangles of radius $R$. Write
$$
 E=\sum_R T_R^2,\qquad
 S=\sum_{x,R}m_{x,R}^2,\qquad
 K(u)=\frac{S}{\sum_{x,z}A_{x,z}^2}.
$$
Take $n\ge3$. The numerator of $K$ is independent of the
rotations. We have
$$
             9E\le nS,\qquad
             S\lesssim K(u)n^{3+\alpha},                      \tag{13}
$$
since $\sum_x m_{x,R}=3T_R$. For instance, a sufficient
condition for $K(u)\le L$ is that at every $x,R$ the
rotated vectors occupy at most $L$ directions, by
Cauchy–Schwarz. The aggregate condition allows exceptions.

**Conditional rainbow bound.** Suppose some choice of rotations
has $K(u)\lesssim n^\kappa$ with $0\le\kappa<2-\alpha$.
Then $P$ has a subset of size at least
$$
               n^{(2-\alpha-\kappa)/5-o(1)}
$$
with all triangle radii distinct. In particular this exponent
is greater than $1/4$ if $\kappa<3/20$ for arbitrary rotations
or $\kappa<1/4$ with the bounded-degree hypothesis $D\le4$.

Indeed pairs of different equal-radius triangles use four,
five or six vertices. There are $O(n^3)$ pairs on four,
since a shared edge and one triangle fix at most one other
triangle by the two-circle argument. The numbers on five
and six are at most $S$ and $E$, respectively. Put
$\beta=(2-\alpha-\kappa)/5\le3/10$ and keep each vertex
independently with probability $p=n^{\beta-1-\delta}$
for any small fixed $\delta>0$. By (13) the expected
number of surviving conflicts is
$$
         \lesssim p^4n^3+p^5n^{3+\alpha+\kappa}
                           +p^6n^{4+\alpha+\kappa}
         =o(pn),
$$
taking the loss in $\lesssim$ sufficiently small. Delete
one vertex per conflict.

Unconditionally, (13) forces a lower bound on the loss from
forgetting directions. If $E\ge n^{19/4-o(1)}$, every choice
of rotations satisfies $K(u)\ge n^{3/20-o(1)}$, and every
bounded-degree choice as above satisfies $K(u)\ge
n^{1/4-o(1)}$. In particular this applies to the symmetric
second divided differences. No upper bound for the minimum
of $K$ strong enough to improve the unrestricted rainbow
exponent is proved here.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
