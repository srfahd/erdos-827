# A second incidence count for three fixed pivots

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points of the real plane with no three
collinear and no four concyclic. Fix three distinct pivots
$X=(x_1,x_2,x_3)$ in $P$. For an unordered base $e=\{a,b\}$
in $P\setminus X$ write
$$
 c_X(e)=(4R(x_iab)^2)_{i=1}^3,\qquad
 k_X(r)=\#\{e:c_X(e)=r\},
$$
where $R$ denotes circumradius. We call $c_X(e)$ the signature of
the base. Write $\lesssim$ for a bound allowing a factor $n^\epsilon$
for every fixed $\epsilon>0$, with constants allowed to depend on
$\epsilon$.

**Theorem.** Uniformly in $P$ and $X$,
$$
                    \sum_r k_X(r)^2\lesssim n^{24/11}.             \tag{1}
$$
Consequently the bases give at least $n^{20/11-o(1)}$ different
signatures, by Cauchy–Schwarz and $\sum_r k_X(r)=\binom{n-3}{2}$.

This improves the exponent $20/9$ in
[the first count, §§2–4](pivot-signatures.md). We use the endpoint
polynomial and its multiplicity bound from that argument. We first
group the bases of each signature by the position of one endpoint.
For bases $ab,cd$ in the same group, we then count the incidences
of $b$ with a second family of curves, parametrized by $a,c$.
The key is to control the multiplicity in this second family.

## 1. The endpoint polynomial and the second family

Write $Q(z)=z_1^2+z_2^2$, also over the complex numbers, and let
$J$ be counterclockwise rotation through a right angle. Recall
[the endpoint construction](pivot-signatures.md#2-a-curve-of-endpoints-for-three-prescribed-entries).
At a candidate endpoint $z$, set
$$
 u_i=x_i-z,\qquad D_i(z)=Q(u_i),\qquad
 v_i=u_i+w_iJu_i,\qquad w_i^2=r_i/D_i(z)-1 .
$$
The candidate centers $o_i=z+v_i/2$ have to lie on a common line,
the perpendicular bisector of the base. With cyclic indices this
condition is
$$
 E=\sum_{\rm cyc}\det(v_i,v_j)
   =C+\sum_i A_iw_i+\sum_{\rm cyc}B_{ij}w_iw_j=0,\qquad
 C=\det(x_2-x_1,x_3-x_1)\ne0.                                  \tag{2}
$$
Here $A_i=u_i\cdot(x_k-x_j)$ and $B_{ij}=\det(u_i,u_j)$.
The polynomial $F_r(z)$ is the product of $E$ over all eight sign
choices, multiplied by $(D_1D_2D_3)^4$. Its degree in $z$ is at
most 32 and its degree in each $r_i$ is at most four. We use the
following facts from [§§2–3 of the first count](pivot-signatures.md#3-multiplicity-of-the-endpoint-curves).

* For every positive real triple $r$, $F_r$ is nonzero and vanishes
  at both endpoints of every base with that signature.
* Any absolutely irreducible plane curve with a real arc, other
  than a line or circle, divides $F_r$ for only $O(1)$ positive real
  triples $r$.

We include the proof of these facts in the appendix.

Call a plane curve *eligible* if it is absolutely irreducible,
has a real arc and is neither a line nor a circle. All curve
degrees below are bounded by absolute constants unless specified
otherwise. A nonzero polynomial of bounded degree has only $O(1)$
input zeros outside its eligible components. Indeed, lines and
circles have bounded population. A component not defined over the
reals has its real points on its intersection with its conjugate,
and a real component without an arc has only singular real points.
Bézout bounds both exceptional sets.

For $a\in P\setminus X$ define
$$
 G_{a,i}(b)=
 \frac{Q(a-x_i)Q(b-x_i)Q(a-b)}{L_i(a,b)^2},\qquad
 L_i(a,b)=\det(a-x_i,b-x_i).
$$
Thus $G_a(b)=(G_{a,i}(b))_i=c_X(\{a,b\})$ for an actual base.
For $a,c\in P\setminus X$ put
$$
 H_{ac}(b)=\left(\prod_i L_i(a,b)^8\right)F_{G_a(b)}(c).       \tag{3}
$$
This is a polynomial of bounded degree by the degree bounds on
$F_r$. If $ab,cd$ have the same signature, $H_{ac}(b)=0$.
For fixed $a,c,b$ there are at most two choices of $d$, since the
first pivot, $c$ and the first radius specify at most two circles,
each with room for at most one more input point.

In using (3) we exclude the following pairs $a,c$.
$$
 a=c,\qquad D_i(a)=D_i(c)\text{ for some }i,\qquad
 D_i(c)=D_j(c)\text{ for some }i\ne j.                         \tag{4}
$$
There are $O(n)$ such pairs by the circle bound at each pivot
and the line bound on each perpendicular bisector. Even without
grouping they give $O(n^2)$ ordered comparisons since $b$ can be
chosen first and $d$ then has at most two choices.

**Nonvanishing.** Outside (4), $H_{ac}$ is nonzero. Work over the
complex rational function field in the two coordinates of $b$.
The radicands in (2) at $z=c$ are $G_{a,i}(b)/D_i(c)-1$.
Put $U_i=(b-a)\cdot(b-x_i)$ and choose a complex number $\chi_i$
with $\chi_i^2=D_i(c)/D_i(a)-1$. By the dot product and determinant
identity,
$$
 G_{a,i}(b)/D_i(c)-1
 =\frac{D_i(a)}{D_i(c)L_i(a,b)^2}
     (U_i+\chi_i L_i(a,b))(U_i-\chi_i L_i(a,b)).
$$
The two factors are distinct since $\chi_i\ne0$. Completing the
square gives complex circles of squared radius
$D_i(a)(1+\chi_i^2)/4=D_i(c)/4\ne0$, hence absolutely irreducible
conics. Different indices give different squared radii by (4).
The three square classes are therefore independent, by taking
orders at the conic factors. The squarefree monomials in the three
roots form a basis of the resulting multiquadratic extension.
In particular $C$ in (2) cannot cancel for any choice of signs.
This proves the assertion.

## 2. A component restricts the first endpoint

**Lemma.** Fix an eligible curve $\Gamma$ of degree at most the
degree bound in (3). Consider pairs $a,c$ outside (4) for which
$\Gamma$ divides $H_{ac}$. For each fixed $a$ there are $O(1)$
possible $c$ in $P$. All the possible $a$ lie in the zero set of a
nonzero real polynomial of degree at most an absolute constant $K$.

For the first assertion keep $a$ fixed and vary $b$ on a real
arc of $\Gamma$, avoiding the pivots, $a$ and the three denominator
lines. Infinitely many positive signatures $G_a(b)$ occur. Even
the first entry cannot be constant, since a fixed radius through
$x_1,a$ allows at most two circles. Every possible $c$ is a common
zero of $F_{G_a(b)}$ over this arc. Their common zero set is defined
by a basis of their linear span in degree at most 32. By the
multiplicity bound of §1 no eligible curve is a common component.
The remaining curves and isolated points contain only $O(1)$
points of $P$, by Bézout and general position. This proves the
first assertion.

For the second assertion complexify the parameters $a,c$ and work
on the open set excluding (4) and the additional zeros of
$$
                  Q(a-c)\prod_i D_i(a)D_i(c).
$$
Every real pair under consideration belongs to this open set.
Divisibility by $\Gamma$ is a bounded list of polynomial equations
in the parameters, since membership in the space of multiples of
its equation is linear in the coefficients of $H_{ac}$. We will
show that no irreducible component meeting this open set projects
dominantly onto the $a$-plane. This suffices by elimination in fixed
degree and dimension. More explicitly, one can invert the product
of all the excluded factors by an extra variable, take the closure
of the projection, and enclose it in a proper hypersurface of
bounded degree. Multiplication by the conjugate equation in the
original Cartesian coordinates if needed gives a real polynomial.
Its degree bound $K$ is independent of the pivots and of $\Gamma$.

Suppose to the contrary that a component projects dominantly.
Let $\Omega$ be an algebraic closure of its function field over
$\mathbb C$, and take its generic point with coordinates in
$\Omega$. In the isotropic coordinates
$(Z,W)=(z_1+{\rm i}z_2,z_1-{\rm i}z_2)$ write
$$
       x_i=(p_i,q_i),\qquad a=(u,v),\qquad c=(u',v').
$$
The two coordinates $u,v$ are algebraically independent over
$\mathbb C$. We make no assumption of independence about $u',v'$.
We have $u'\ne u$, $v'\ne v$, $u'\ne p_i$, $v'\ne q_i$ by our
open conditions. The $p_i$ are pairwise distinct and so are the
$q_i$ because the pivots are distinct real points. The letter
$\mathrm i$ denotes the imaginary unit.

### 2.1. Directions at the zero signature

For distinct complex numbers $s_1,s_2,s_3$ let $\ell_s(t)$ be the
projective line in the space of directions $[h_1:h_2:h_3]$ given by
$$
 \ell_s(t)=\{[(t-s_i)(A+Bs_i)]_{i=1}^3:[A:B]\in\mathbb P^1\}.
                                                                    \tag{5}
$$
Brackets on a list denote its projective class. We claim that if a
formal arc of signatures in $\Omega[[\tau]]^3$ satisfies
$r_i(\tau)=\tau h_i+O(\tau^2)$ with $h\ne0$ and $F_{r(\tau)}(c)=0$,
then
$$
                      [h]\in\ell_q(v')\cup\ell_p(u').           \tag{6}
$$

Indeed, for each index the two square roots in (2) have expansions
$$
             w_i=\pm{\rm i}\left(1-\frac{r_i}{2D_i(c)}
                                           +O(\tau^2)\right).
$$
They are power series over our field since $D_i(c)\ne0$. Some
sign choice makes the determinant vanish as a series, by the
product formula for $F_r$ and the absence of zero divisors.
Rotation by $J$ acts on the two coordinates by $\mathrm i,-\mathrm i$.
At $\tau=0$ the two centers for index $i$ are therefore
$(u',q_i)$ for the plus sign and $(p_i,v')$ for the minus sign.
Mixed signs cannot give collinearity. Two centers of the same type
determine a coordinate line and the third center is off it.

With three plus signs the first coordinates of the centers are
$$
                    u'-\frac{\tau h_i}{4(v'-q_i)}+O(\tau^2).
$$
Their second coordinates start at $q_i$. Since the first
coordinates agree at zero, the coefficient of $\tau$ in the
collinearity determinant vanishes exactly when the three values
$h_i/(v'-q_i)$ are affine in $q_i$. For three minus signs the
second coordinates are $v'-\tau h_i/(4(u'-p_i))+O(\tau^2)$
and the first coordinates start at $p_i$. This gives the other
line in (6). The argument uses only the first order condition on
each sign choice, even if the product has a multiple zero.

### 2.2. The two dual conics are distinct

As $t$ varies, the lines (5) trace a nonsingular conic in the
dual projective plane. Their coefficient vectors are
$$
             \left[\frac{\prod_{j\ne i}(t-s_j)}
                              {\prod_{j\ne i}(s_i-s_j)}\right]_{i=1}^3 .
                                                                    \tag{7}
$$
Indeed, for fixed $t$ the dot product with a vector in (5) evaluates
the interpolant of $(t-s_i)(A+Bs_i)$ at $t$. This interpolant is
the polynomial $(t-T)(A+BT)$ in $T$, so the dot product vanishes.
The three quadratics in (7) form a basis, since at $t=s_i$ the
value is the $i$-th coordinate vector. On homogenizing they give
the degree-two embedding of $\mathbb P^1$ up to a change of basis.
Thus each parameter gives a different line. Equivalently, if $h$
is a vector and $P_h$ is the polynomial of degree at most two
interpolating $P_h(s_i)=h_i$, membership in $\ell_s(t)$ means
$P_h(t)=0$ for finite $t$.

If the conics for $q$ and $p$ coincided, their parametrizations
would differ by a fractional linear map
$M(t)=(\alpha t+\beta)/(\gamma t+\eta)$ taking $q_i$ to $p_i$.
In (7) for $p$ substitute $M(t)$ and use $p_j=M(q_j)$. The
$i$-th entry becomes the $i$-th entry for $q$ multiplied by
$$
                        \frac{(\gamma q_i+\eta)^2}
                             {(\gamma t+\eta)^2}.
$$
Proportionality for generic $t$ would make the three numerator
values equal. Since the $q_i$ are distinct, this forces $\gamma=0$.
Then $p_i$ is affine in $q_i$, making the pivots collinear under
the invertible isotropic coordinate change. This is impossible.
In particular $\ell_q(v)$ is different from every line of the
$p$-family, since the two dual conics intersect in a finite set
over $\mathbb C$ and $v$ is transcendental. The symmetric assertion
holds for $\ell_p(u)$.

### 2.3. The two isotropic fibers of the component

On the smooth projective model of $\Gamma$, the functions $Z,W$
are nonconstant and have the same degree, since complex conjugation
of the real plane interchanges them. That degree is at least two.
Otherwise the irreducible equation in $Z,W$ would have degree at
most one in each variable and its real locus would be a line or
circle, given that it has a real arc. Thus the fiber $Z=u$ contains
at least two distinct affine smooth points $(u,w)$, unramified
for $Z$. This uses the transcendence of $u$ to avoid the finitely
many exceptional fibers in characteristic zero. Similarly $W=v$
has at least two such points $(z,v)$. Each $w$ is algebraic over
$\mathbb C(u)$ and nonconstant, and each $z$ is algebraic over
$\mathbb C(v)$ and nonconstant. In particular $w\ne v$ and $z\ne u$.

For $b=(Z,W)$ the explicit formula is
$$
 G_{a,i}(b)=
 \frac{-4(u-p_i)(v-q_i)(Z-p_i)(W-q_i)(u-Z)(v-W)}
      {((u-p_i)(W-q_i)-(Z-p_i)(v-q_i))^2}.                    \tag{8}
$$
At $(u,w)$ the denominator is $(u-p_i)^2(w-v)^2\ne0$.
Taking $\tau=Z-u$ as a local parameter gives
$$
             G_{a,i}(b)=\frac{4\tau}{v-w}(v-q_i)(w-q_i)
                            +O(\tau^2).
$$
Since $\Gamma$ divides $H_{ac}$, the series $F_{G_a(b)}(c)$
vanishes identically by (3). Hence every such $w$ gives a point
$$
       [(v-q_i)(w-q_i)]_i
       \ \in\ \ell_q(v)\cap\big(\ell_q(v')\cup\ell_p(u')\big).     \tag{9}
$$
Different $w$ give different points by (5). Similarly, using
$\tau=W-v$ in (8) gives the coefficient
$4(u-p_i)(z-p_i)/(u-z)$ and the distinct points
$$
       [(u-p_i)(z-p_i)]_i
       \ \in\ \ell_p(u)\cap\big(\ell_q(v')\cup\ell_p(u')\big).     \tag{10}
$$

In (10) at most one point lies on $\ell_q(v')$ by §2.2. Hence
some point lies on $\ell_p(u')$. The interpolating polynomial
from (7) is then a multiple of $(u-t)(z-t)$, so $u'=z$ since
$u'\ne u$. In particular $u'$ is algebraic over $\mathbb C(v)$.
In (9) at most one point lies on $\ell_q(v')$ since $v'\ne v$.
Another must be the intersection of the distinct lines
$\ell_q(v)$ and $\ell_p(u')$. It is defined over the algebraic
closure of $\mathbb C(v)$, so its parameter $w$ is algebraic over
$\mathbb C(v)$ as well, by interpolation of $(v-t)(w-t)$.
But $u$ is algebraic over $\mathbb C(w)$ since the projection
to $W$ on $\Gamma$ is nonconstant. This would make $u$ algebraic
over $\mathbb C(v)$, contradicting dominance. The lemma follows.

## 3. Grouping by the first endpoint

Put $D=\lceil n^{2/11}\rceil$, $B=n^{7/11}$. Mark all
eligible curves of degree at most $K$ containing more than $B$
points of $P$, with $K$ from §2. There are $O(n^{4/11})$ such
curves, and the sum of their populations is $O(n)$. Indeed for
large $n$ their list is finite by Bézout since more than $K^2$
points determine such a curve among the candidates. If $s$ is
the list size and $I$ its number of incidences, Cauchy–Schwarz
on point degrees gives
$$
          I^2\le n(I+K^2s^2),\qquad s\le I/B.
$$
Since $n/B^2=o(1)$ this proves the claims. Write $P_*$ for
the input points on the marked curves.

Separate the bases into two classes. If at least one endpoint
lies outside $P_*$, order the base with such an endpoint first.
Otherwise both endpoints are in $P_*$. Resolve any remaining
choice of order arbitrarily, choosing just one order per base.
We prove the bound separately on each class. This suffices by
$(u+v)^2\le2u^2+2v^2$. Write $k(r)$ for the counts in the
current class.

Apply the [planar polynomial partition theorem](https://arxiv.org/pdf/1410.8871#page=1)
to the set of first endpoints at degree $O(D)$, with $O(n/D^2)$
points per open chamber. By §1 only $O(D)$ signatures have
an eligible component of $F_r$ dividing the partition polynomial.
Charge their squared counts in full to $O(n^2D)$ using
$k(r)\le n$, by the two-circle rule at each endpoint.
For every remaining signature, discard every base whose first
endpoint lies outside the eligible components or on the partition
wall. This costs $O(D)$ bases per signature by §1, Bézout and
the bound of two bases per endpoint per signature. The squared
counts of the discards sum to $O(n^2D)$ since the maximum is
$O(D)$ and their sum is $O(n^2)$.

The remaining first endpoints of one signature occupy $O(D)$
chambers, by cutting the boundedly many algebraic arcs of $F_r$
at the wall. Let $S$ count ordered pairs of remaining bases
$ab,cd$ in the class of equal signature with $a,c$ in a common
chamber. Cauchy–Schwarz within each signature gives
$$
                    \sum_r k(r)^2\ll n^2D+DS.                 \tag{11}
$$

## 4. Counting the second endpoints

There are $O(n^2/D^2)=O(n^{18/11})$ possible pairs $a,c$
in common chambers. Pairs in (4) cost $O(n^2)$ in $S$. For
the others count incidences of $b$ with $H_{ac}$ as in (3),
allowing the factor two for $d$.

**Both endpoints in $P_*$.** For each $a,c$ every marked
curve not dividing $H_{ac}$ contributes $O(1)$ possible points
$b$ by Bézout. This costs $O(n^{18/11}n^{4/11})=O(n^2)$.
A fixed marked curve divides $H_{ac}$ for at most $O(n)$ pairs
$a,c$, by the first assertion of §2. Multiplying by the population
of each such curve and summing costs $O(n^2)$ as well.

**The first endpoint outside $P_*$.** Noneligible components
cost $O(1)$ input points per polynomial. The total number of
occurrences of eligible components is $O(n^{18/11})$.
Each distinct component has multiplicity $O(B)$. Indeed §2
confines the possible $a$ to a polynomial of degree at most $K$.
Its eligible factors have at most $B$ points outside $P_*$
each by construction, and its other factors contribute $O_K(1)$
points. For each such $a$ there are only boundedly many $c$.

For each fixed component degree, the projective coefficients
of the components lie in a bounded-degree complex variety of
dimension at most four. As in
[the first count, §4](pivot-signatures.md#4-counting-the-repeated-signatures),
separate the degrees of the nonzero $H_{ac}$ and impose the
projective factorization identity on the parameters $a,c$ and
the two projective factors. There are finitely many factorizations
over each parameter by unique factorization. The dimension bound
survives projection to the first factor and taking the closure,
and the degrees are bounded by elimination in fixed format.

Order the distinct components of each degree by decreasing
incidence count. With weight at most $O(B)$ per component and
total weight $O(n^{18/11})=O(Bn)$, their weighted incidence
cost is bounded by $O(B)$ times the unweighted cost on the
first $n$ such components, or on all if fewer. This follows
by putting the permitted weight on the most incident curves
first and increasing the implicit constant if necessary.

Apply the full [harmonic incidence theorem](harmonic-incidence.md)
with $s=4$, $n$ points and the upper bound $n$ for the number
of curves. Including all the boundedly many degrees gives
$$
 \begin{aligned}
 S &\lesssim n^2+B\left(n+n^{4/3}+n^{15/11}+n^{34/25}\right)\\
   &\lesssim n^2+n^{18/11}+n^{65/33}+n^2+n^{549/275}
     \lesssim n^2 .
 \end{aligned}
$$
The third order is tight in this calculation. Equation (11)
now proves (1) after summing the two classes. This is a local
bound for **every** fixed triple of pivots. It gives no control
of how many base pairs agree at just one pivot.

## Appendix. The two facts about the endpoint polynomial

The sign product in §1 is even in each $w_i$ and of degree at
most eight in that variable. After clearing denominators the
degree in each $r_i$ is at most four. The eight affine coefficients
in any product term contribute at most eight to the degree in $z$,
and the three groups of four quadratic factors contribute at most
24 more. For a real base, its actual centers supply a vanishing
factor. For fixed positive $r$ the three square classes of
$(r_i-D_i)/D_i$ in $\mathbb C(z_1,z_2)$ are independent. Indeed
the numerator circles are irreducible and distinct, and the
denominators factor into lines. This proves nonvanishing as in §1.

Now fix an eligible curve $\Gamma$ of degree at most 32. The
positive triples for which $\Gamma$ divides $F_r$ form a
semialgebraic set of bounded complexity, by the linear conditions
on coefficients used in §2. By semialgebraic cell decomposition,
if the asserted uniform bound fails, some such set contains a
nonconstant arc along which each entry is either constant or
strictly monotone. We rule out any such arc.

Work in $L=\mathbb C(\Gamma)$. The $D_i$ are nonconstant, since
$\Gamma$ has a real arc and is not circular. The coefficients
$A_i,B_{ij}$ are nonzero in $L$ since their zeros are lines.
For each triple on the arc one choice of radicals in an algebraic
closure of $L$ satisfies (2). Terms in distinct square classes
cannot cancel each other, by the squarefree monomial basis for a
maximal independent subset of the classes.

On the smooth projective model of $\Gamma$, each $D_i$ has
degree at least two. A degree-one map would have a unique inverse,
defined over the reals by conjugation, giving real affine points
of negative squared distance at general negative real values.
For every moving entry $r_i$, its fiber $D_i=r_i$ consists of
simple points away from singularities, infinity, zeros and poles
of the $D_j$ and zeros and poles of the constant-entry radicands,
after deleting finitely many parameters. At such a point the
moving radicand has order one. Its class is therefore outside
the subgroup of constant-entry classes. Two moving radicands
of equal class have identical fibers, by applying this parity
test in both directions.

If all three entries move, the constant $C$ in (2) forces two
classes to agree. If the third differs, its linear term is alone
in its class. Thus all three fibers agree, whereas subtraction of
three squared-distance equations determines at most one affine
point for noncollinear pivots.

If just $i,j$ move and the remaining class $k$ is nontrivial,
$C$ again forces the moving classes to agree, leaving $A_kw_k$
alone in its class. Hence $w_k\in L$. The moving classes must
still agree, since otherwise $B_{ij}w_iw_j$ is alone in its
class. The trivial class in (2) now gives, in cyclic order,
$$
              w_iw_j=-(C+A_kw_k)/B_{ij}.
$$
The square of the left side vanishes on the changing fiber
$D_i=r_i$. The right side has at most two possible nonzero
values as functions on $\Gamma$, whose zeros form a fixed
finite set. This is impossible along the arc.

Finally suppose only $i$ moves. Its independent sign may be
flipped while leaving the other two centers fixed. Those two
centers cannot coincide identically. A common center would be
at a prescribed distance from both $x_j$ and $x_k$, giving
at most two constant choices even over $\mathbb C$, since the
real pivots are distinct. Then $z$ would lie on a fixed circle.
The two choices for center $i$ are distinct and span the
perpendicular bisector of $z,x_i$. Collinearity for both signs
puts center $j$ on this bisector, hence at prescribed distance
from $x_i$ and $x_j$. This again forces a fixed circle, proving
the second fact.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
