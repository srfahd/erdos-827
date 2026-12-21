# Product rigidity for circumradius comparisons

**Fahd Afwallah · 21 December 2026 · Research note for review**

For finite planar sets in general position, §9 rules out a complete
tripartite product of sufficiently large size among equal-radius
comparisons with no common side length. Section 10 bounds the cost
of the comparisons removed. The product theorem below is the main
input. Sections 5–8 also classify large families that share a
single comparison curve.

Use the complexification of the real Euclidean plane and write
$Q(v)=v_1^2+v_2^2$. For three variable points put

$$
 f(p,q,r)=
 \frac{Q(p-q)Q(q-r)Q(r-p)}{\det(p-r,q-r)^2}.
$$

On real nondegenerate triangles this is the squared diameter of their
circumcircle.

## The product theorem

Let $C_i$, $1\le i\le3$, be irreducible complex algebraic curves of
point pairs $(p_i,q_i)$ defined over the reals, each with a dense set
of real points. Assume that all six plane projection closures are
curves other than lines and circles. Suppose that

$$
 f(p_1,p_2,p_3)=f(q_1,q_2,q_3)
 \qquad (1)
$$

as rational functions on $C_1\times C_2\times C_3$. Then a single
real Euclidean isometry $h$ gives $q_i=h(p_i)$ on all three curves,
with the following additional possibility. The three source curves
are the same rectangular hyperbola $H$, the three targets are $h(H)$,
and $q_i=h(\sigma_i(p_i))$, where each $\sigma_i$ independently is
the identity or the half-turn about the center of $H$. Both kinds of
configuration do satisfy (1).

We use $z=x+iy,w=x-iy$ and their counterparts $Z,W$ for a target
point. On each plane projection the two coordinate functions have
degrees at least two on its smooth projective model. Indeed their
degrees agree by reality, and bidegree $(1,1)$ or less gives a line
or circle. In particular a generic fiber of either coordinate has at
least two distinct plane points. Work throughout on smooth projective
models of the $C_i$, so all coordinate functions are meromorphic.
A moving divisor on $C_j\times C_k$ below means an irreducible curve
dominant over both factors. At a generic point of such a divisor both
coordinates on either factor avoid any fixed finite exceptional set.

### 1. A linear algebra observation

For independent points $x,y$ ranging over two nonlinear plane curves,
suppose their partners $x',y'$ on two other nonlinear curves satisfy

$$
 \det(x-y,x'-y')=0. \qquad (2)
$$

Partners may a priori be algebraic correspondences. Then

$$
 x'=Mx+v,\qquad y'=\operatorname{adj}(M)y+u,
 \qquad M\text{ invertible}.
 \qquad (3)
$$

Indeed, the rectangular difference of (2) at two choices of each pair
gives

$$
 \det(\Delta x,\Delta y')=\det(\Delta x',\Delta y).
$$

Two independent fixed differences of $y$ determine $\Delta x'$ linearly
from $\Delta x$. The other map is obtained in the same way, and
$\det(Ma,b)=\det(a,\operatorname{adj}(M)b)$ identifies its matrix.
Nonlinearity of the output curves gives invertibility. On substituting
(3), both $x,y$ satisfy the same equation

$$
 \det(t,Mt+v-u)=\text{constant}. \qquad (4)
$$

Consequently either $M$ is scalar and $v=u$, or the two sources
are one and the same irreducible conic. In the latter case the two
targets are also one and the same irreducible conic, by inversion
of the argument. All statements hold over the complex numbers.

### 2. A pole in a single coordinate

Fix $i$ and use $j,k$ for the other two indices. Pick a pole of $z_i$
or $w_i$. Suppose first that at this point $z_i$ tends to infinity
and $w_i$ tends to a finite $\beta$, interchanging $z,w$ if necessary.
In these coordinates the determinant formula gives the limit

$$
 f(p_i,p_j,p_k)\longrightarrow
 4\,\frac{z_j-z_k}{u_j-u_k},\qquad u_s=\frac1{w_s-\beta}.
 \qquad (5)
$$

This function has a simple pole along a moving divisor over $w_j=w_k$
with $z_j\ne z_k$. Such a divisor exists by the degree observation,
even when the two plane projections coincide. The equality $w_j=w_k$
has multiplicity one at generic points of that divisor, since generic
fibers are unramified.

The point $q_i$ cannot have both coordinates finite at the chosen pole.
For a fixed finite $q_i$, any moving pole of $f(q_i,q_j,q_k)$ is even.
In fact the factors $Q(q_i-q_j)$ and $Q(q_i-q_k)$ have only fixed
zeros in their respective factors. On a moving divisor of collinearity,
the joining line is generically nonisotropic since the two curves
are nonlinear. If $q_j=q_k$ along this divisor, $Q(q_j-q_k)$ vanishes to
even order there. Indeed the common plane curve is smooth at the
generic image, its tangent is nonisotropic, and local parameter
differences factor out of both coordinate differences. If both $Z_i,W_i$
diverge, the right side instead diverges for generic $q_j,q_k$,
as seen explicitly in §3. Hence, after possibly interchanging $Z,W$,
we have $Z_i\to\infty$ and $W_i\to\beta'$ finite.

Applying (5) twice gives (2) with the source variables $(z_s,u_s)$
and the target variables $(Z_s,U_s)$, $U_s=1/(W_s-\beta')$,
for $s=j,k$. None of these four curves is linear by the bidegree
condition. Nor can any be a conic. To see this translate the source
by a real vector to make $\beta=0$ in the new coordinates. An
irreducible conic in $(z,1/w)$ must have degree two in both coordinates,
by invariance of their degrees under inversion. Clearing denominators
yields an irreducible equation of the form

$$
 A z^2 w^2 + B zw + C w^2 + D zw^2 + E w + F=0,
 \qquad AF\ne0 .
$$

Reality exchanges $z,w$ while conjugating coefficients. The missing
$z^2,z^2w,z$ terms force $C=D=E=0$, leaving a reducible equation.
This also applies to the target.

Thus (3) gives $Z_s=\lambda z_s+\gamma$ and
$U_s=\lambda u_s+\delta$ with the same constants for both factors.
Reality gives $W_s=\bar\lambda w_s+\bar\gamma$. Comparing the two
rational expressions for $U_s$ in $w_s$ gives $\delta=0$ and
$\lambda=1/\bar\lambda$. In the original real coordinates the two
maps are a single isometry, allowing a reflection for a coordinate
interchange.

### 3. Poles in both coordinates

Now suppose both $z_i,w_i$ diverge. In a local parameter $\tau$,
write $z_i\sim a\tau^{-m}$, $w_i\sim b\tau^{-l}$ with $m,l>0$.
Put

$$
 s=\frac{w_j-w_k}{z_j-z_k}.
$$

Up to a nonzero constant independent of $j,k$ the first term of
$f(p_i,p_j,p_k)$ is $\tau^{-2\min(m,l)} P(s)$ where

$$
 P(s)=
 \begin{cases}
  s/(s-b/a)^2 & m=l,\\
  1/s & m>l,\\
  s & m<l.
 \end{cases}
$$

This follows by taking the highest terms in
$Q(p_i-p_j)Q(p_i-p_k)$ and in the squared determinant, whose
unsquared expression is proportional to
$(z_i-z_j)(w_i-w_k)-(z_i-z_k)(w_i-w_j)$.
The chord direction $s$ varies since the curves are nonlinear.
The target must have both coordinates divergent too, so comparing
leading coefficients gives

$$
 P(s)=\lambda P'(s'),\qquad
 s'=\frac{W_j-W_k}{Z_j-Z_k},\qquad \lambda\ne0, \qquad (6)
$$

where $P'$ denotes the analogous rational function on the target.

We claim that $s'$ is a Möbius function of $s$. First record when a
direction $s_0$ can fail to give a reduced moving divisor of $s=s_0$.
Project the two source plane curves along this direction, using
$w-s_0z$ for finite $s_0$ and $z$ for infinity. For a generic
projection value the two fibers admit distinct points, unless the
plane curves coincide and the common projection has degree one.
Indeed two generically equal singleton fibers would give the same
plane curve. Distinct points yield a moving divisor, reduced at
its generic point by separability, also after passing to the covers
$C_j,C_k$. In particular the two isotropic directions $0,\infty$
always have such divisors.

If the degrees in (6) are one and two, the degree-one side has a
simple pole along a moving divisor of an isotropic direction, whereas
all poles of the degree-two side have even order. This excludes mixed
degrees. Two degree-one functions prove the claim immediately.

For two degree-two functions, both maps $P,\lambda P'$ have the
critical value $\infty$ and one other critical value, finite and
nonzero. If those values agree, the two double covers of the line
are Möbius-equivalent over the target. Explicitly one moves the
critical values to zero and infinity, after which each function
is a constant times a square of a Möbius function. The square identity
in a field gives the claim.

If the other critical values differ, the two inverse images under
$P$ of the finite critical value of $\lambda P'$ are distinct.
Neither direction can have a reduced moving divisor, because subtracting
that critical value from (6) would give vanishing of order one on the
left and of even order on the right. Thus the two plane source curves
coincide and each of the two projections has degree one. A degree $d$
plane curve with such a projection has multiplicity $d-1$ at the
corresponding point at infinity, by intersecting with a generic line
of the pencil. The line at infinity now gives $2(d-1)\le d$, so this
is a conic with two distinct points at infinity. The same holds for
the two target curves.

After separate complex affine transformations each conic can be
written as $(t,1/t)$. Affine transformations change directions by
Möbius functions, so $s$ and $s'$ are Möbius functions of $t_jt_k$
and $t'_jt'_k$ respectively. Locally on regular analytic arcs (6)
would give

$$
 t'_j(t_j)t'_k(t_k)=\psi(t_jt_k).
$$

Logarithmic differentiation in both independent variables shows that
$t_s(d t'_s/dt_s)/t'_s$ is one common constant $q\ne0$ for $s=j,k$.
The corresponding identity of logarithmic differentials holds on the
whole models, so by taking residues at a zero of $t_j$ we have
$q\in\mathbb Q$. For $q=r/d_0$ in lowest terms, $d_0>0$, the relation
is $(t'_jt'_k)^{d_0}=c(t_jt_k)^r$, with $c\ne0$.
On the torus this is irreducible since its exponent vector is primitive,
and its two projection degrees are $d_0,|r|$. Yet both degrees must be
two. Indeed (6) has degree at most two in either variable, and degree
one over $s$ would make $s'$ rational in $s$, impossible at the two
simple preimages of the mismatched critical value. The reverse holds
over $s'$. This contradiction proves the claim.

For degree two the zero sets in (6) show that the Möbius function
takes $\{0,\infty\}$ to itself. For degree one use its zero and pole.
Thus $s'=\mu s$ or $\mu/s$. Since real chords have $|s|=|s'|=1$,
$|\mu|=1$. Both possibilities express a fixed real orthogonal map
$U_{jk}$ of projective directions. Apply §1 with the two partners
replaced by $U_{jk}^{-1}q_j,U_{jk}^{-1}q_k$. This shows that both
original maps are real affine and for their linear parts

$$
 U_{jk}^{-1}T_k=\operatorname{adj}(U_{jk}^{-1}T_j).
 \qquad (7)
$$

Reality follows by uniqueness of the affine maps on nonlinear curves.

### 4. Compatibility of the three affine maps

Each pair of indices has now been treated, by choosing a pole on
the third curve. Each $q_i=T_ip_i+v_i$ is uniquely determined as
an affine function of $p_i$. Call a pair compatible if both maps
are one common similarity. In this case (7) holds with $U_{jk}$
its orthogonal part and $M=U_{jk}^{-1}T_j$ scalar. If all pairs are
compatible, (1) makes the common similarity an isometry.

Otherwise at least two pairs are incompatible. By §1 and §3 each such
pair has the same source conic and the same target conic, so all
three sources coincide and all three targets coincide. Denote by $H$
a real symmetric matrix for the quadratic part of the source equation,
and by $J$ rotation through a right angle. In each pair

$$
 M=U_{jk}^{-1}T_j=\alpha I+\beta JH.
$$

Indeed the quadratic part of (4) is a multiple of $x^t Hx$, and the
kernel of $M\mapsto\det(x,Mx)$ consists of scalar matrices.
In particular $\det M=\alpha^2+\beta^2\det H$.

Except for a rectangular hyperbola the sign of $\det M$ is the same
for each pair. For a parabola or ellipse it is positive by this
formula and invertibility. For a central conic center the equations
of the source and target separately and normalize them to
$x^t Hx=1$ and $y^t H'y=1$. The affine maps send center to center
and satisfy $T_j^t H'T_j=H$. Since $M^t H M=(\det M)H$ we get

$$
 H'=(\det M)^{-1}U_{jk}H U_{jk}^t .
$$

Taking traces gives the assertion whenever $\operatorname{tr}H\ne0$.

By (7) the determinants of all $T_i$ are equal. Hence outside
the rectangular case all three $U_{jk}$ have the same orientation.
Write $T_i(z)=a_i z+b_i\bar z$. For a real matrix with coefficients
$(a,b)$ in this notation the adjugate has coefficients $(\bar a,-b)$.
If $U_{jk}$ preserves orientation, (7) gives $b_k=-b_j$. If it
reverses orientation, it gives $a_k=-a_j$. The three pair relations
therefore make all $b_i$ zero or all $a_i$ zero, respectively.
In either case $M$ is an orientation-preserving similarity.
Then $\det(x,Mx)$ is a multiple of $Q(x)$, inconsistent with the
noncircular conic in (4) for any incompatible pair.

For the remaining case both conics are rectangular hyperbolas by
the trace formula. Write them in separate Euclidean coordinates as
$\rho(t,1/t)$ and $\rho'(t',1/t')$ with positive scales. Affine maps
between them fix their centers and send the asymptote pair to the
asymptote pair, hence $t'_i=p_i^*t_i$ or $p_i^*/t_i$ for nonzero
real constants $p_i^*$. Their determinant signs put all three maps
in the same case. After swapping target axes assume the first.
Writing $x_i=t_i^2$, direct substitution gives

$$
 f(p_1,p_2,p_3)=\rho^2\left(
 \sum_i (x_i+x_i^{-1})+x_1x_2x_3+(x_1x_2x_3)^{-1}
 \right).
$$

Comparing the coefficients of $x_i,x_i^{-1}$ in (1) gives
$\rho^2=(\rho')^2(p_i^*)^2=(\rho')^2/(p_i^*)^2$, hence
$\rho=\rho'$ and $p_i^*=\pm1$. This proves the product theorem and
verifies the exceptional identities.

## A consequence for a single comparison curve

Let $C$ be one irreducible curve of degree at most $D$ of pairs
$(X,Y)$ satisfying the hypotheses on each $C_i$ above. Let $P$ be
a set of $n$ real points with no three collinear or four concyclic.
Consider $(a,b,c,d)\in P^4$ with $a\ne b,c\ne d$ such that

$$
 f(X,a,b)=f(Y,c,d)\quad\text{identically on } C. \qquad (8)
$$

With at most $O_D(n)$ exceptions, there is a real isometry $h$ with
$Y=h(X)$ on $C$, and $\{c,d\}=\{h(a),h(b)\}$, with the following
allowance. If the source projection of $C$ is a rectangular hyperbola
and $a,b$ lie on it, one may replace either or both by its half-turn
about the center before applying $h$. The isometry with $Y=h(X)$
is unique if it exists. In particular there are at most $O_D(n^2)$
tuples altogether and $O_D(n)$ if $C$ has no such isometry.

### 5. Parameter families and zero fibers

The real parameter set is given by bounded-degree polynomials in a
fixed number of variables with $Q(a-b)Q(c-d)\ne0$. Indeed one may
clear denominators and impose the resulting polynomial on more
distinct points of $C$ than the degree bound from Bézout. No base
line contains an entire projection. We can work with $O_D(1)$
absolutely irreducible parameter varieties $S$ of bounded degree,
defined over the reals and with dense eligible real points. For
clarity, decompose into complex irreducible components, replacing
a nonreal component by its intersection with its conjugate and
a real component without eligible smooth real points by its singular
locus. Discard components entirely in the excluded locus. Iteration
terminates by dimension, with bounded complexity by the degree
bounds in fixed dimension. A smooth eligible real point gives
Zariski density locally.

On the model of $C$ put $A=z_X,B=w_X,D_1=z_Y,E=w_Y$.
For any fixed real eligible base $a,b$, the function $f(X,a,b)$
is nonconstant of bounded degree. A constant nonzero level lies on
the union of at most two circles through the base, and the zero level
lies on isotropic lines. The same holds for $c,d$. For a generic
value $z_a$, at least one of the distinct plane points above
$A=z_a$ differs from $a$. The only point of the line $ab$ with
that $z$-coordinate is $a$, since $z_a\ne z_b$. Thus there is a
zero of $f(X,a,b)$ above this value. The exceptional coordinate
values form a bounded finite set depending only on $C$, using
the finite fibers, leading coefficients and discriminants of the
plane projections, and removing values under points missing from
the affine part of $C$. The same observation holds for each of the
eight anchor coordinates.

In particular for fixed real $a,b$ there are $O_D(1)$ real partners
$c,d$ in (8). Each $z_c,z_d$ must be exceptional or the $D_1$-coordinate
of a zero of a fixed nonconstant function, and each complex value
determines at most one real point. The converse bound holds as well.
Nonconstancy on the fixed side is a Zariski-open condition by
testing proportionality of coefficients after restriction to the
curve. It holds on the dense eligible real locus. For each such
nonconstant function the same argument bounds complex partners
by bounding both isotropic coordinates of each endpoint, including
the finite exceptional sets. Thus each projection of $S$ to a full
base has the same dimension as $S$.

Work at a generic point of $S$, with dependence and independence
over the constant field $\mathbb C$. Every nonconstant anchor
coordinate on one side of (8) is algebraically dependent on some
nonconstant coordinate on the other side. For instance choose a
zero over $A=z_a$ as above. The corresponding $D_1,E$ are both
nonconstant elements algebraic over $\mathbb C(z_a)$, as the point
on $C$ is generic. The target numerator must vanish, even if its
denominator also vanishes, so one of those two values is a coordinate
of $c$ or $d$. Reality pairs each dependence with its conjugate.

### 6. Dimension at least three

Suppose $\dim S\ge3$. The four coordinates $z_a,w_a,z_b,w_b$ have
transcendence degree at least three, and likewise on the other
side. None can be constant, by reality. A pairwise dependence
crossing from $a$ to $b$ would give a disjoint second dependence
by conjugation and is impossible. At most one anchor per side
has dependent coordinates. Relabel so that $z_b,w_b$ are independent.
There is exactly one coordinate on the right dependent on $z_b$.
Indeed two such coordinates and their conjugates, which are dependent
on $w_b$, would have to be disjoint sets and leave total dimension
at most two. Say the unique coordinate is $z_d$, allowing an exchange
of $c,d$ and a reflection of the target plane. Its conjugate $w_d$
is correspondingly paired with $w_b$. Both $b$ and $d$ are generic
plane points. Neither can lie on the corresponding projection of $C$.

Every point over a generic value $A=z_b$ is a zero, with no possible
cancellation. At all such points $D_1=z_d$ is forced by uniqueness,
and the converse holds too. Thus the generic fibers of $A$ and $D_1$
agree on the model of $C$. More precisely $D_1$ is constant over a
generic $A$-fiber, so the plane image $(A,D_1)$ has degree one
over $A$ by separability, and conversely. This gives

$$
 D_1=g(A),\qquad z_d=g(z_b)
$$

for a Möbius transformation $g$. Reality identifies the other coordinate
by the conjugate map. We use $g$ also for the associated transformation
of the extended real plane.

If $z_a,w_a$ are independent the same reasoning gives $c=g(a)$.
Indeed $z_a$ must match one of $z_c,w_c$, and matching $w_c$ would
make $A$ and $E$ Möbius-equivalent. This would make $A,B$
Möbius-equivalent, contrary to the bidegree observation on the
source curve. An affine $g$ is a similarity and (8) makes it an
isometry. A nonaffine $g$ has a pole $r$ and, up to isometries, is
inversion with scale $\kappa>0$. A circle of center $o$ and radius
$R$ then has image radius $\kappa R/|Q(o-r)-R^2|$, by substitution
in its equation. For fixed generic $a,b$ and real $X$ on the source
curve the circles through $a,b,X$ vary in an infinite pencil.
Their powers $Q(o-r)-R^2=Q(o-r)-Q(o-a)$ would belong to
$\{\kappa,-\kappa\}$. This affine function of $o$ must be constant
on the perpendicular bisector of $ab$. Thus $r\in ab$, and computing
at the midpoint gives $(a-r)\cdot(b-r)=\pm\kappa$. For fixed $a\ne r$
these conditions allow only two choices of $b$, contradicting
dimension at least three.

If $z_a,w_a$ are dependent, each coordinate of $c$ must depend on one
of them by §5 and the uniqueness for $b$. Thus $(a,c)$ varies in
dimension one and $b$ is free in the plane over a generic $(a,c)$.
By symmetry of $f$, for a generic fixed $X$ we obtain the rational
identity in a free plane variable $b$

$$
 f(b,a,X)=f(g(b),c,g(X)).
$$

Fix generic real $(a,c)$ and $X$. As the real point $b$ approaches
a generic point of the real line $aX$, the left side diverges. Away
from the pole of $g$, the image of that point must therefore be
on the line $c\,g(X)$. A nonaffine $g$ could map a line to a line only when
its pole lies on that line. This would force its fixed pole onto
all lines $aX$, hence equal to $a$ for generic $a$, impossible.
Thus $g$ is affine and the lines $g(a)g(X)$ contain $c$ for all
generic $X$, forcing $c=g(a)$. Equation (8) again gives an isometry.
Being algebraic identities with a fixed isometry, these conclusions
extend from the generic point to all eligible tuples on $S$.

### 7. The remaining dimensions

A curve of parameter tuples costs $O_D(n)$, by projection onto
any nonconstant anchor and the degree bound. A zero-dimensional
component costs $O_D(1)$. For a two-dimensional component where
one anchor dominates the plane, generic fibers over that anchor
are finite and of bounded size. Only boundedly many values can have
positive-dimensional fibers. Indeed their locus is constructible
of bounded complexity by elimination in fixed dimension, and if
it were positive dimensional the inverse image would occupy a
two-dimensional proper closed subset after closure. For each
exceptional real value there are only $O_D(n)$ tuples by the
fixed-base partner bound.

In the remaining two-dimensional case both anchors in each base
must range independently on two curves by §5. A line or circle
as any such curve gives $O_D(n)$ tuples by general position and
the same partner bound. Otherwise each coordinate pair within
an anchor has transcendence degree one. The dependence in §5
then gives, after exchanging $c,d$ if needed, a one-dimensional
correspondence between $a,c$ and another between $b,d$. They
cannot use the same target anchor because $a,b$ are independent.
The component is the product of those two irreducible projection
closures by dimension. Equation (8) is now exactly the hypothesis
of the product theorem. In the rectangular case absorb the sign
of the first correspondence $(X,Y)$ into the common isometry.
This proves the stated consequence.

### 8. Sharpness of the linear bound

The $O_D(n)$ remainder can occur even for a nonisometric comparison
curve containing linearly many points of $P^2$. Define

$$
 H(t)=(t,1/t),\qquad H'(t)=\rho H(t)+v,\qquad
 \rho^2=3/4,\quad\lambda^2=2/3,\quad\rho,\lambda>0.
$$

Use the curve $(X,Y)=(H(t),H'(\lambda t))$. Its projections are
noncongruent hyperbolas. For any sufficiently large real $u$, choose
the two distinct positive numbers $u'=3u/2$, $v'=6/u$, so that

$$
 u'v'=9,\qquad u'+v'=(u+4/u)/\lambda^2 .
$$

Take

$$
 a=H(\sqrt{u}),\quad b=H(\sqrt{4/u}),\quad
 c=H'(-\sqrt{u'}),\quad d=H'(\sqrt{v'}).
$$

Indeed, the formula of §4 with $x=t^2$ gives the respective sides
of (8) as

$$
 5x+\frac{5}{4x}+\frac54(u+4/u)
 \quad\text{and}\quad
 \rho^2\left(10\lambda^2x+\frac{10}{9\lambda^2 x}
             +\frac{10}9(u'+v')\right),
$$

which agree coefficient by coefficient.

Take $m$ independent generic choices of $u$ and another $m$ independent
generic positive parameters $t$ for the comparison curve, including
all $6m$ points in $P$. On either hyperbola four distinct parameters
give concyclic points exactly when their product equals one. This
follows by restricting a circle equation to $(t,1/t)$ and multiplying
by $t^2$, which yields a monic quartic with constant term one and
arbitrary intermediate coefficients. In each hyperbola the two
parameters for an anchor pair have constant product, respectively
two and minus three. The product of two complete pairs therefore differs
from one. Any other four parameters include a nonconstant singleton
from some independent choice, so their product generically differs
from one too. No line contains three points on either hyperbola.

A generic relative translation $v$ avoids all mixed collinearities
and concyclicities. For mixed quadruples with three points on one
side this follows by fixing their circle. For two points on each
side the two perpendicular bisectors either generically miss one
another or meet in one point. In the latter case translating one
pair along its own perpendicular bisector keeps that intersection
fixed and varies the radius through the moving pair. Hence equal
radii impose a proper condition in both cases. One can use a single translation for all $m$ by taking countably
many independent parameters and avoiding countably many proper
algebraic subsets. This provides $m$ distinct tuples and $m$ comparison pairs with all required
general-position conditions.

In fact all $m^2$ comparisons can be taken to have no common
side length. With $s=\sqrt u$ the squared base lengths are

$$
 Q(a-b)=\frac{5}{4}(s-2/s)^2,\qquad
 Q(c-d)=\frac{5}{4}(s+2/s)^2,
$$

differing by ten. The minus sign in the parameter for $c$ matters
here. For fixed $u$ the other two squared lengths in each triangle
have leading terms $t^2$ on the source and $t^2/2$ on the target
as $t\to+\infty$. Each of the remaining possible cross-equalities
therefore cuts out a proper condition, avoided by generic choices.

## 9. A forbidden product for arbitrary finite configurations

Return to [Erdős 827](https://erdosproblemaday.com/problem/827).
Suppose $P$ has $n$ points, no three collinear and no four concyclic.
Call two distinct unordered triangles a tie if their circumradii
are equal. A tie is **residual** if no side length of one triangle
equals any side length of the other.

**Theorem.** Take three copies of $P^2$. Form a tripartite hypergraph
whose edges are triples of ordered pairs $(p_i,q_i)$, $1\le i\le3$,
for which the triangles on the $p_i$ and on the $q_i$ form a residual
tie. This hypergraph contains no complete tripartite subhypergraph
$K_{s,s,s}$ for an absolute $s$. In contrast, §8 gives arbitrarily large
complete bipartite graphs in this relation if the last two parts
are grouped as one. Its two lists are $(X,Y)$ and $((a,c),(b,d))$.

Suppose there are three lists of $s$ pairs, every choice giving
a residual tie. In any one list each first entry occurs at most
twice. Indeed fix the two other pairs. The radius is prescribed by
the first triangle, and the second must be on one of two circles
through its remaining two vertices. Each circle has room for only
one further point by general position. The same holds for second
entries. Greedy selection therefore leaves a matching of at least
$s/4$ pairs in each list, without repetitions within either coordinate.

Clear the denominators of (1). The resulting polynomial is trilinear
in the three vectors of all monomials of degree at most ten in the
individual pairs, including the constant. In each factor enlarge the
matching to the inverse image of the complex linear span of its
monomial vectors. The polynomial vanishes identically on the product
of the enlarged sets. Each is defined over the reals in four variables
by a bounded number of equations of bounded degree.

Use the decomposition of §5 separately on the three enlarged sets.
In each, a bounded number of irreducible varieties with dense smooth
real points suffices to cover all real points. For large enough
absolute $s$ select one $S_i$ in each factor carrying at least four
matching pairs. Each coordinate projection thus contains four points
in general position. The three selected varieties admit a real triple
of centers, smooth on their respective varieties, giving genuine
triangles with disjoint sets of side lengths. Indeed these are open
polynomial nonvanishing conditions on the product, satisfied by
the original pairs, and the smooth real loci are Zariski dense.

We reduce each $S_i$ to an irreducible curve through its center.
Take local real analytic coordinates near the center given by a
linear projection of full rank. Within every such neighborhood
one can select four points whose two projections each have nonzero
determinant with rows $(1,x,y,x^2+y^2)$. The product of those two
determinants is nonzero somewhere on $S_i^4$ by the original four
pairs, and each open neighborhood of a smooth real point is Zariski
dense. Interpolate the local coordinates of the center and the
four points at five fixed distinct nodes of $[0,1]$ by a polynomial
of degree at most four. By taking the points sufficiently close
to the center, the whole path remains in the coordinate chart,
since the five interpolation functions are bounded on this interval.

Its lift is an analytic arc on $S_i$. It lies on a curve, since
equating the linear projection to the polynomial in one extra
variable gives local complex dimension one by the implicit function
theorem. The irreducible component through a smooth point of the
lift contains the entire arc by analytic continuation. Project back
and take the Zariski closure of the arc, an irreducible curve defined
over the reals, with both plane projections nonlinear and noncircular
by the determinant tests. This also covers $\dim S_i=1$.

The product theorem now applies on the three curves. A common isometry
preserves all three corresponding distances. Even in the rectangular
case at least two of the three signs agree, preserving the corresponding
side length. Evaluating at the centers contradicts the choice of those
centers. This proves the theorem.

## 10. The cost of the other ties

The numbers of ties with a common side length and with four, five
and six vertices, respectively, are bounded by

$$
 O(n^3),\qquad O(n^{7/2}),\qquad O(n^4).
$$

Indeed any radius and prescribed edge give at most two triangles by
the two-circle rule. This bounds all four-vertex ties by $O(n^3)$.
There are $O(n^3)$ choices of two ordered edges of equal length
since any given length occurs at most three times from a fixed point.
For six vertices choose one more point and apply the two-circle rule
to the other triangle.

For five vertices let $X$ be the common vertex. If it is on exactly
one of the two chosen equal-length edges, that triple of choices
(two edges and the role of $X$) already gives a triangle. Complete
the other triangle in at most two ways. If $X$ is on both, the two
edges have only $O(n^2)$ choices. One further vertex and a two-circle
completion give $O(n^3)$ again.

Otherwise we compare $f(X,a,b)$ and $f(X,c,d)$ for four distinct
endpoints, with $Q(a-b)=Q(c-d)$. The functions on the plane are
different, since their real pole lines are distinct by general
position. After clearing, each of $O(n^3)$ tuples gives a plane
curve of bounded degree. Discard lines and circles and components
not defined over the reals at cost $O(n^3)$ by general position
and intersection with conjugates. Likewise components having only
singular real points cost $O(n^3)$.

On each remaining irreducible component, any fixed $a,b$ have
boundedly many partners $c,d$, by §5 applied to the diagonal lift
$(X,X)$ of that component. Thus the weights $w_C$ of these components
are at most $O(n^2)$ and sum to $O(n^3)$. For the weighted incidence
count $I$ with $P$, Cauchy–Schwarz at the points and Bézout give

$$
 I^2 \le n\sum_{C,C'} w_C w_{C'} |P\cap C\cap C'|
 \ll n(n^2 I + n^6).
$$

This proves the five-vertex estimate.

In particular, one can select $\gg n^{1/3}$ points with no tie that
has a common side length. Sample independently at rate $c n^{-2/3}$
and delete one point per surviving such tie. For sufficiently small
fixed $c>0$ the expected cost is below half the expected sample size
for large $n$. Every tie that remains is of the type in §9.
This reduction does not bound the number of residual ties strongly
enough to give a matching general estimate for the Erdős problem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
