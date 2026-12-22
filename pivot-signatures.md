# Distinguishing bases by circumradii at several pivots

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ be $n$ points of the real plane with no three collinear and
no four concyclic. For an ordered tuple of distinct pivots
$X=(x_1,\ldots,x_j)$ from $P$ and an unordered pair $e=\{a,b\}$
in $P\setminus X$ put
$$
      c_X(e)=(4R(x_iab)^2)_{i=1}^j,\qquad
      k_X(r)=\#\{e:c_X(e)=r\}.
$$
Here $R$ denotes circumradius. We ask how often the *same* two
bases give a tie at every pivot. The entries of each vector may all be different.

**Theorem.** Uniformly in the points and pivots,

* For four pivots $k_X(r)\le648$.
* For three pivots, prescribing the length of the base as well
  gives $O(1)$ possibilities. With unrestricted lengths the maximum
  can grow linearly, but the second moment satisfies
  $$\sum_r k_X(r)^2\ \lesssim\ n^{20/9}.$$

The convention $\lesssim$ permits a factor $n^\epsilon$ for
each fixed $\epsilon>0$. The first two finiteness assertions
apply even with arbitrary real candidate bases subject to general
position with the pivots. They do not require a fixed finite set
of candidate endpoints.

## 1. Recovering a base from four entries

Write $R_i=\sqrt{r_i}/2$, $m=(a+b)/2$, $u=|a-b|^2/4$ and let
$\nu$ be a unit normal to the base. The centers are $m+t_i\nu$
where $t_i^2=R_i^2-u$. The centers are distinct since otherwise
a circle would contain the two endpoints and two pivots.
Thus a value of $r_i$ occurs at most twice, with opposite
$t_i$ for the two occurrences.

Use isotropic coordinates $(x+iy,x-iy)$ and complexify. Write
$m=(A,B)$, $\nu=(v,1/v)$ and $x_i=(z_i,w_i)$. Then
$$
 (A+t_i v-z_i)(B+t_i/v-w_i)=R_i^2.                       \tag{1}
$$
Within each of the two coordinate lists of the real pivots all
entries are distinct.

First fix $u$ and use three pivots. Fix one of the boundedly
many lists of distinct $t_i$. For fixed $v\ne0$, (1) gives
irreducible conics in $(A,B)$, at least two distinct. Otherwise
all the translated centers $(z_i-t_iv,w_i-t_i/v)$ agree and the
pivots lie on one line. Thus the fibers over $v$ are finite.
An infinite complex solution set would project onto a cofinite
subset of the punctured line by constructibility. As $|v|$ tends
to infinity at least two of the three first factors have modulus
$\gg |v|$, by pairwise separation, with constants allowed to depend
on the fixed data. The second factors would force $B$ to be
within $O(1/|v|)$ of two distinct $w_i$. This proves finiteness.
The midpoint, normal and length determine the unordered base.

Now suppose there are infinitely many admissible bases for four
prescribed entries. Infinitely many $u$ occur. Consider the complex
curve in $u,t_i$ given by the square equations and the specified
oppositions at repeated radii. It is irreducible. Indeed one
radicand $R_i^2-u$ per distinct radius gives independent square
classes in $\mathbb C(u)$, by the simple zeros at different
places. The monomials with exponents zero and one in the
corresponding roots are a basis over $\mathbb C(u)$. They also
span the coordinate ring over $\mathbb C[u]$, so that ring embeds
in the field. The projection of (1) onto the parameter curve
is constructible and infinite and hence contains all but finitely
many points of the curve.

Take $u=-L^2$ for arbitrarily large positive $L$, with two
$t_i=+\sqrt{L^2+R_i^2}$ and two $t_i=-\sqrt{L^2+R_i^2}$.
This choice respects the required oppositions by putting
repeated radii in different groups. Interchanging the isotropic
coordinates when necessary, take $|v|\ge1$. The first factors
in different sign groups are separated by $\gg L|v|$. In one
group both have modulus $\gg L|v|$. For its two indices (1) gives
$$
      w_i-w_j=(t_i-t_j)/v+O(1/(L|v|))=o(1),
$$
again impossible. The bounds on all finite fibers are uniform
by Bézout, restricting to distinct $t_i$ and $v\ne0$ and using
one extra variable to invert the product of those inequations.
Indeed the fixed-$u$ calculation gives finite fibers there even
over the complex numbers, and the argument with $L$ rules out
an infinite projection there.

For a numerical bound take the eight scalar variables of $m,\nu$
and $t_1,\ldots,t_4$. Use the four quadratics $\nu\cdot\nu=1$
and $t_i^2-t_1^2=R_i^2-R_1^2$ for $i=2,3,4$, and the four cubics
$$
   (m-x_i)\cdot(m-x_i)+2t_i\nu\cdot(m-x_i)+t_i^2-R_i^2=0.
$$
The solutions with distinct $t_i$ are isolated in this system
by the argument above, recovering $u=R_1^2-t_1^2$. The isolated
point bound is $2^4 3^4=1296$ even if components outside that
open set have positive dimension. Each real base contributes
two solutions from its two unit normals. Thus there are at most
648 unordered bases.

## 2. A curve of endpoints for three prescribed entries

Use three pivots. For the variable endpoint $a$ put
$u_i=x_i-a$, $D_i=u_i\cdot u_i$ and let $J$ denote rotation
through a right angle counterclockwise. Twice the displacement
of a candidate center from $a$ is
$$
             v_i=u_i+w_i J u_i,\qquad
             w_i^2=(r_i-D_i)/D_i .
$$
Here $w_i$ is a new variable. The three centers are collinear.
With cyclic indices $(i,j,k)$ this gives
$$
 0=\sum_{\rm cyc}\det(v_i,v_j)
  =C+\sum_{i=1}^3 A_i w_i+\sum_{\rm cyc} B_{ij}w_iw_j,       \tag{2}
$$
where $C=\det(x_2-x_1,x_3-x_1)\ne0$,
$A_i=u_i\cdot(x_k-x_j)$ and $B_{ij}=\det(u_i,u_j)$.
All the $A_i,B_{ij}$ are nonconstant affine functions.

Form $F_r(a)$ by multiplying the expression on the right of (2)
over the eight choices of signs of the radicals, then multiplying
by $(D_1D_2D_3)^4$. Only even powers occur, each at most eight.
Consequently $F_r$ is a polynomial of degree at most $32$ in $a$
with coefficients polynomial in $r$. It vanishes at every eligible
endpoint. It is not the zero polynomial. In the complex rational
function field of the plane each $r_i-D_i$ gives a distinct
irreducible circle polynomial, relatively prime to all the $D_j$.
Thus the three radical classes are independent. In each factor
the constant term $C$ cannot cancel.

## 3. Multiplicity of the endpoint curves

We show that an absolutely irreducible plane curve $\Gamma$ with
a real arc, other than a line or circle, can divide $F_r$ for
only $O(1)$ positive real triples $r$. For fixed $\Gamma$ the
divisibility conditions are polynomial equations in $r$ of
bounded number and degree. Indeed membership in the space of
multiples of the equation of $\Gamma$ in degree at most 32 is
linear in the coefficients. It suffices to exclude a nonconstant
semialgebraic arc of positive triples, by the uniform bound on the
number of components of semialgebraic sets of fixed complexity.

Take such an arc, restricting it so that each entry is either
constant or strictly monotone. Use the fixed field
$K=\mathbb C(\Gamma)$. All $D_i$ are nonconstant there, since
a real arc of constant distance lies on a circle. Also none
of $A_i,B_{ij}$ vanishes identically. For each triple on the arc,
some choice of the roots in an algebraic closure of $K$ satisfies
(2). We use linear independence over $K$ of radicals representing
distinct square classes, including the trivial class. This follows
by choosing a basis for the subgroup of square classes and using
the squarefree monomial basis of the multiquadratic extension.
The classes here are those of $(r_i-D_i)/D_i$.

On the smooth projective model of $\Gamma$ the fiber of $D_i$
over a general value has at least two distinct points. Indeed
degree one would give a rational inverse defined over the reals
by uniqueness. Applying that inverse to a generic negative real
value would then give a real affine point with negative squared
distance. For each moving $r_i$ we can exclude finitely many
parameters to ensure that its fiber is simple, consists of
distinct smooth affine points, and avoids the following fixed
finite set: the zeros and poles of the $D_j$ and the zeros and
poles of every constant-entry radicand. The same exclusions
apply to the preimages of singular points and points at infinity.
In particular the class of each moving entry is nontrivial and
not a product of classes of constant entries, by odd valuation
at any of these moving points. If two moving classes are equal,
their moving fibers agree as sets by that same parity test.

**Three moving entries.** The nonzero constant in (2) forces two
classes to agree. If the third differs, its linear term is alone
in its class, which is impossible. Thus all three moving fibers
agree. But three squared distances to noncollinear pivots determine
at most one affine point even over the complex numbers, by
subtraction. This contradicts the fiber size.

**Two moving entries.** Write $i,j$ for these and $k$ for the
constant one. If the class for $k$ is nontrivial, $C$ forces
the moving classes to coincide, leaving $A_k w_k$ isolated.
Thus $w_k\in K$. Now if the two moving classes differ, the term
$B_{ij}w_iw_j$ is alone in its class, which is impossible.
Hence the moving classes agree. There are at most two choices
for $w_k$.
The trivial class part of (2) gives
$$
                  w_i w_j=-(C+A_k w_k)/B_{ij}.
$$
The right side has only finitely many possibilities independent
of the moving entries. The left side is nonzero and its square
has zeros at the moving fiber of $D_i$, a contradiction.

**One moving entry.** Say $i$ moves. Its independent sign can
be reversed in (2) while holding both other centers fixed.
Those two centers cannot agree identically. Otherwise a single
circle of prescribed radius through $x_j,x_k$ would contain
the variable point $a$. There are at most two such complex
centers, obtained by intersecting the perpendicular bisector with
a circle, since $x_j-x_k$ is real and nonzero. Thus the center
would be constant and $\Gamma$ circular. The same reasoning
applies if the two choices for center $i$ lie on the line of
the other two centers. These choices are distinct over the
function field and span the perpendicular bisector of $a,x_i$.
Center $j$ would then be equidistant from $a,x_i,x_j$ with fixed
radius, again impossible. This proves the multiplicity claim.

## 4. Counting the repeated signatures

Fix a triple $r$. An endpoint $a$ participates in at most two
bases with that signature. Indeed for the first pivot there are
at most two circles of the given radius through it and $a$, and
each contains at most one more input point. Linear and circular
factors of $F_r$ account for $O(1)$ endpoints by general position.
Absolutely irreducible components not defined over the reals
contribute only their intersections with their conjugates.
Real components without real arcs have only singular real points,
again $O(1)$ by Bézout. Thus for $k_X(r)\ge t$ above an absolute
constant, some remaining component contains $\gg t$ points of $P$.

For each fixed component degree, the projective coefficients of
these factors lie on a complex algebraic variety of bounded degree
and dimension at most three. To see this, separate the possible
total degrees $d$ of $F_r$, exclude zero polynomials, and impose
$[F_r]=[GH]$ on the parameter and projective factor spaces with
$\deg G+\deg H=d$. For each parameter the projective factorizations
are finite by unique factorization. The dimension bound follows by
projection to the factor $G$ and taking the closure. All degrees
are bounded by elimination in fixed dimension and degree.

Consequently, by §3 and the
[harmonic incidence bound](harmonic-incidence.md) with $s=3$,
$$
  \#\{r:k_X(r)\ge t\}
  \ \lesssim\ n^3 t^{-11/2}+n^2 t^{-3}+ n/t .                 \tag{3}
$$
Indeed, for $w$ distinct selected components of one degree the
incidence upper bound is
$\lesssim w+n+n^{2/3}w^{2/3}+n^{6/11}w^{9/11}$, and there are
$\gg tw$ incidences. In absorbing the first term take the
arbitrarily small power loss smaller than the power in the
threshold $t\ge n^{2/9}$ used below. For smaller $t$ the
trivial count $n^2/t$ suffices for (3).

Use $\sum_r k_X(r)\le n^2/2$ below $T=n^{2/9}$ and sum (3) on
dyadic scales $t\ge T$, using $k_X(r)\le n$. This gives
$$
      \sum_r k_X(r)^2
      \lesssim n^2T+n^3T^{-7/2}+n^2/T+n^2
      \lesssim n^{20/9}.
$$

For any collection of $M\ge1$ allowed bases, denote its counts by
$k'_X(r)$. With $B$ the largest population on a nonzero polynomial
of degree at most 32, the same proof at $T=(n^3/M)^{2/9}$ gives
$$
      \sum_r k'_X(r)^2\ \lesssim\
      M^{7/9}n^{2/3}+M^{2/9}n^{4/3}+n\min(B,M).
$$
Use $k'_X(r)\le\min(B,M)$ by §2 and the degree-two bound at
each endpoint. A singleton collection may of course be bounded
directly.


## 5. Three entries really can have linear multiplicity

There exist *fixed* noncollinear pivots and three distinct radii
such that for every $m\ge1$ a set in general position of size
$2m+3$ contains $m$ disjoint bases giving these radii in order.
The lengths of the bases can all be different.

Take $x_1=(0,0),x_2=(1,0),x_3=(0,1)$, $a_0=(2,1)$,
$b_0=(3,3)$. The five points are in general position. Put
$r=(50,130,65/4)$ and solve
$$
 |a-b|^2|a-x_i|^2|b-x_i|^2
       -r_i\det(a-x_i,b-x_i)^2=0\qquad (1\le i\le3)
$$
with $a=(2+t,Y)$, $b=(U,V)$. At $t=0$, $(Y,U,V)=(1,3,3)$
is a solution with Jacobian determinant $-3301200$ in these
three variables. There is a local real analytic solution by the
implicit function theorem. The determinant is a unit modulo 11.
The Taylor polynomials of that solution through degree three,
reduced modulo 11, are
$$
 Y=1+7t+2t^2+4t^3,\quad U=3+8t+8t^2+4t^3,\quad
 V=3+5t+2t^3 .
$$
These finite certificates can also be checked by substitution
modulo $(11,t^4)$, since the same invertible linear system
determines each new coefficient. The derivative of the squared
length at zero is $6$ modulo 11.

Write $L(p)=(p_1,p_2,|p|^2,1)$ and let $A_i,B_i$ be the
coefficients of $t^i$ in $L(a(t)),L(b(t))$. The determinants
with rows
$$
   (A_0,A_1,A_2,A_3),\quad (B_0,B_1,B_2,B_3),\quad
   (A_0,B_0,A_1,B_1)
$$
are respectively $1,1,9$ modulo 11. The first two prove that
neither endpoint arc lies in any line or circle. The last is the
quadratic coefficient in the determinant of the four lifted points
of the bases at $0,t$. Thus two independently chosen bases are
not identically concyclic.

Choose $m$ independent real parameters in a sufficiently small
interval about zero. Distinct parameters give distinct lengths
after shrinking the interval. Any pair of points is generically
distinct. In testing collinearity of three or concyclicity of four,
if a parameter occurs only once, vary it after fixing the other
points in general position. The arc avoids identical containment
in the required line or circle. This argument first excludes
collinearity and then tests circles. The cases involving only
pivots and one complete base hold by continuity from the seed,
and two complete bases are covered by the last determinant.
All forbidden events are therefore contained in finitely many
proper analytic zero sets. Their complement is nonempty.

[The check using rational arithmetic](experiments/pivot_signatures.py)
recovers the Taylor coefficients independently before reducing them.

## 6. Scope for the rainbow problem

For any two distinct bases $e,f$ let $d(e,f)$ count the pivots
outside their union with $R(xe)=R(xf)$, writing $R(xe)$ for
the radius with base $e$. Double counting gives
$$
   \sum_{e\ne f}\binom{d(e,f)}{j}
       =\sum_{|X|=j}\sum_r k_X(r)(k_X(r)-1),
$$
using ordered base pairs and one fixed ordering per pivot set.
The bounds are $\lesssim n^{47/9}$ for $j=3$ and $O(n^6)$ for
$j=4$. These statements remain true when only compatible
disk traces are counted on the left. The sums on the right can
also be restricted to a prescribed collection of pivot sets,
paying the corresponding per-set estimates.

The local estimate for three pivots is useful for restricted
collections of pivot sets. The [second count](three-pivot-refinement.md)
sharpens the per-triple exponent to $24/11$. For the unrestricted
sum there is a separate, sharp $O(n^5)$ bound at $j=3$.
Indeed $\sum d(e,f)=O(n^4)$ by fixing one triangle and using
the two-circle rule at a pivot. Thus $d\le60\sqrt n$ fits the
bound on the sum of cubes. For overlapping bases the first
moment is $O(n^3)$, so all of them fit by $d\le n$. For the
remaining comparisons use [proper factors, §§1–4](proper-factors.md).
The $O(n^2)$ real line cases fit directly. For $d>60\sqrt n$
one component contains at least $d/6>10\sqrt n$ input points.
Among such components the sum of populations $u$ over distinct
curves is $O(n)$ and each has multiplicity $O(u^2)$, so the cost
is $O(\sum u^5)=O(n^5)$. On the [signed hyperbola](paired-pivots.md#7-a-sharp-test-of-the-two-pivot-condition)
there are $\gg n^2$ pairs $e,-e$ with $d=n-4$, proving sharpness.

In [the disk trace reduction](trace-candidates.md), a comparison
can contribute at just one pivot. Both factorial moments then
vanish. A high count of such comparisons scattered among different
base pairs remains possible under these estimates. Consequently
these results do not lower [the general threshold](harmonic-threshold.md)
or settle [Erdős 827](https://erdosproblemaday.com/problem/827).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
