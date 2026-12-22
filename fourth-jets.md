# Fourth derivatives at seven common points

**Fahd Afwallah · 22 December 2026 · Research proof for review**

For a regular real analytic graph branch $y=f(x)$ put
$j^4 f=(x,f,f',f'',f''',f^{(4)})$.

**Theorem.** Fix degree bounds $D,b$. Given any nonzero real polynomial
$H$ of degree at most $b$ in six variables, one may remove $O_{D,b}(1)$
points on each regular graph branch of an absolutely irreducible plane
curve of degree at most $D$, independently of the other branches.
On each remaining piece the fourth jet stays on $H=0$ or in one
connected component of $H\ne0$. Pieces on distinct curves sharing
seven distinct points have the same component or are both on the wall.

Consequently, after a generic rotation of the coordinate axes,
$N$ distinct such curves admit cuts of total cost
$O_{D,\epsilon}(N^{6/5+\epsilon})$ into open graph pieces having at most
six meetings per pair from different curves. We use the result in
[the threshold application](seven-jet-threshold.md) to Erdős 827 and 831.

The proof uses [seven-meetings.md](seven-meetings.md), called J, and
the transition argument of [five-meetings.md](five-meetings.md), called M.
Here we must handle one further derivative. The new points are a
weighted estimate for a dominant third derivative, a count of clusters
where two different power profiles can nearly agree, and a local test
when several meetings are much closer than either center distance.

## 1. Scales and conventions

Use the compactness construction in J §1 with seven meetings
$x_1<\cdots<x_7$ and different wall labels for two curves $f,g$.
Assume the theorem fails. Thus the closed interval $I=[x_1,x_7]$,
of length $L$, has one abscissa type over each of the individual
real closed fields $A_f,A_g$ containing the wall field $A$.
All signs and algebraic functions are taken on the indicated types,
with the uniformity, real representatives and limiting conventions
of J. In particular a finite nonzero constant here may be infinitesimal
in magnitude unless stated to be standard. Write $h=f-g$.

Recall the following facts from J §§1, 4. Each graph is on an additive
scale, or has a center $c_i$ in its individual field at distance $O(L)$
from $I$ and outside it. With $z_i=|x-c_i|$, any nonzero algebraic
expression $k_i$ on that individual graph has a profile
$$
     k_i\sim C_i z_i^{p_i},\qquad (x-c_i)k_i'/k_i=p_i+o(1),
     \qquad p_i\in\mathbb Q,                                      \tag{1}
$$
where $\sim$ means ratio $1+o(1)$ and the coefficient belongs to the
individual field. A constant profile means $p_i=0$, or the additive
case where $k_i$ is constant to relative $o(1)$ throughout $I$.
Each centered distance has a multiplicative gap over its individual
field. All such estimates persist on fixed-factor enlargements on that
side of the center, and on fixed additive enlargements in the additive
case. Let
$$
             \tau(x)=\min(L,\{z_i:\text{center present}\}).
$$
Hence on intervals of length $\tau(x)/8$ adjacent to $x$ inside $I$
nonzero individual expressions vary in magnitude by bounded factors,
also when applied to their nonzero derivatives. Real subintervals
with lengths bounded below by a fixed positive multiple of $\tau(x)$
give the same local normal estimates as J (9) on a smaller fixed
fraction of this scale. In particular $h$ normalized by its supremum
on such a short one-sided interval has a nonzero analytic limit on a
neighborhood in the variable $(t-x)/\tau(x)$, with convergence of all
fixed derivatives. We use the disk of scaled radius $1/2$ of J §6.

On an interval with two additive scales or common centers we need only
five meetings. Common means both centers are present with separation
$o(\min_I z_1)$, using index 1 here for the first graph. On these scales
J §5 holds also for $m=4$ and five marks, with the following details.

* Begin with the shared independent type and equivalence for first jets
  from J §2. Induct at orders $m=2,3,4$. If all lower expressions are
  equivalent, apply J (3) to an algebraic threshold $R$ in the lower
  coordinates with base $A(x)^{\rm rc}$. Its proof in J §3 is an
  induction in the number of coordinates with no dimension restriction.
  This gives J (5) with forcing the difference of the two residuals
  $y^{(m)}-R$. On additive scales the normalized limit from J §5 is
  a nonzero polynomial solving a nonzero constant coefficient equation
  with constant forcing, so has degree at most $m$.
* On common centers J (6) has a nonzero Euler polynomial of degree at
  most $m$, since the falling factorials of orders $0,\ldots,m$ are
  independent. The Laurent coefficient and Descartes argument of J §5
  bounds the number of meetings by $m$ for zero forcing or opposite
  weak signs with one strict. This excludes algebraic dependence of the
  new derivative, or a difference of types, respectively. If the
  residuals have the same strict sign but are not equivalent, at most
  one extra variation is allowed, as in J §5 alternative 3. Indeed
  there are just two forcing powers. Equal exponents could cancel to
  leading order only if the residuals were equivalent throughout.
  Five meetings therefore give equivalence also at orders two and
  three. As in J §7, factor polynomials in the new derivative and
  use the shared type and coefficient ratios for algebraic functions.
  This supplies the induction. At order four equality of types already
  contradicts the differing wall labels.

It remains to consider separated and intermediate scales. Separated
means just one center, or two at distance at least a fixed positive
multiple of $L$. In the intermediate case the distance $d$ between
centers is $o(L)$ but the centers are not common. Reflect the axis if
necessary so both are to the left. Write $z=x-\max(c_f,c_g)$ so the
distances are $z,z+d$. Near means $z=O(d)$, far means $z/d$ infinite.
Five far marks are impossible by the argument just given. On
restricting to their span the centers either become common or both
scales are additive by the gap argument of J §2. Thus there are
at least three near marks, allowing also five or six near marks.

The first jets have a single independent type over $A$ as in J §2.
Every nonzero first-jet expression has constant profiles agreeing
on both graphs. Indeed its two values have at least six equality
positions and at least two near ones in the intermediate case,
by the crossing argument of J §2. Three equalities exclude a
varying profile on only one side and exclude unequal nonzero
exponents by the logarithmic derivative test there. For equal
nonzero exponents a zero of the logarithmic ratio derivative
requires equivalent signed distances by (1). This is impossible
on separated scales, and impossible between two near positions
in the intermediate case.

## 2. A constant-coefficient comparison through order four

Consider an order $2\le m\le4$ at which all nonzero lower jet
expressions have common constant leading values, on a shared
algebraically independent type. Use a smooth algebraic threshold
$R(x,y,\ldots,y^{(m-1)})$ over $A$. With $k_1,k_2$ the values
of $y^{(m)}-R$, the linearization of J §3 gives
$$
          \sum_{j=0}^m b_j(x) h^{(j)}=k_1-k_2,\qquad b_m=1.    \tag{2}
$$
As in J §6, the coefficients $b_j$ for $j<m$ are equivalent to
$-R_{y^{(j)}}$ or identically zero. Distribute the linearization
error among the nonzero terms as there. Take measurable coefficients
on representatives. Each nonzero $b_j$ is thus equivalent uniformly to
a constant $B_j$ with $B_m=1$. At each centered graph one may choose
representatives for these constants in its individual field.
At all scales $t=\tau(x)$ and at $t=L$ the same term $l$ strictly
dominates in the sense
$$
          |B_j|t^{-j}=o(|B_l|t^{-l})\quad(j\ne l).             \tag{3}
$$
This is J (8). Each center distance ranges up to a quantity
comparable to $L$. Two different powers cannot be comparable anywhere
on that range by the gap. This works also for intermediate centers.

We prove that on $I$ we cannot have zero forcing or strict forcing
of one sign with no leading cancellation. This includes opposite
weak signs of the residuals with one strict and includes distinct
constant leading profiles separated in ratio. We also record what
is needed for possibly cancelling residuals.

**Dominant order zero.** On $J_x$ of length $\tau(x)/8$ adjacent to
a zero $x$ of $h$, let $M=\sup_{J_x}|h|$. By J (9) and (3),
uniformly on $J_x$,
$$
             k_1-k_2=B_0 h+o(|B_0|M).
$$
Thus the forcing is comparable to $|B_0|M$ in supremum norm
but negligible at the zero, excluding the stated alternatives
by (1). When both residuals are nonzero this also proves
$k_1(x)\sim k_2(x)$ by bounding the supremum of the forcing
by a constant times $\max_i|k_i(x)|$.

**Dominant highest order.** On rescaling $I$ to unit length
the lower coefficients are uniformly infinitesimal. As in J §6
choose fundamental solutions $Y_i$ of the homogeneous equation
with initial data of $t^i/i!$ at zero, $0\le i<m$. Through derivative
$m-1$ these are uniformly close to their respective polynomials by
integration and Gronwall's inequality. Divide by $Y_0$ and differentiate,
then divide by the new first solution $(Y_1/Y_0)'$ and differentiate,
continuing until order one remains.
At each step the new divisor is uniformly equivalent to one,
since the same operations on the initial polynomials give the
constant one. More precisely, substituting a solution times a new
unknown in the monic equation cancels its zeroth term, leaving a
monic equation for the derivative after dividing both sides by the
solution. The last order-one division gives a final derivative
equal to the forcing times a continuous positive factor. With
measurable coefficients this identity initially holds almost
everywhere for an absolutely continuous function and hence holds
everywhere by continuity of its right hand side. Thus $m+1$ zeros
of $h$ exclude strict one-sign forcing by Rolle, and in the zero
forcing case imply $h=0$ identically by back substitution.
More generally, on the span of any $m+1$ meetings the forcing has
a zero in the interior, and seven meetings give at least $7-m$
distinct forcing zeros by successive applications of Rolle.

**Intermediate dominant order.** Take any $l+1$ zeros of $h$
and write $J$ for their span, of length $\Delta$. Suppose
$\tau(x)=O(\Delta)$ somewhere on $J$, hence everywhere there by
the Lipschitz bound. Replacing $\tau$ by $\min(\Delta,\tau)$
changes it by bounded factors at most. Then (2) cannot have zero or
strict one-sign forcing on $J$, even if the residuals nearly cancel.

To see this rescale $J$ to $[0,1]$ and transform all derivative
coefficients accordingly. We use a nonnegative bounded weight $W$
with
$$
      \int W h^{(l)}=0,\qquad
      \int W|h^{(j)}|\ll\int W|h^{(l)}|\quad(j<l).           \tag{4}
$$
For $l=1,2$ take the weights and proof of J (10). For $l=3$
let the zeros be $0,a,b,1$ in increasing order and put
$$
 W(t)=\frac{t}{b}U(t)+\frac{1-t}{1-a}V(t),
$$
where $U,V$ are triangular hats of height one with respective
knots $(0,a,b),(a,b,1)$, extended by zero. Indeed $W'=2U/b-2V/(1-a)$
and the means of $h''$ against both hats vanish by integration by
parts. Thus the first identity holds. The outer pieces are
$t^2/(ab)$ and $(1-t)^2/((1-a)(1-b))$. The middle piece is
concave, so $\sqrt W$ is concave throughout, using the matching
derivatives at $a,b$. Also $0\le W\le1$ and $W\ge \min(t,1-t)^2$.
Concavity gives $W(s)\le4W(t)$ for $s\le t\le1/2$ and the
reflected bound on the right. Consequently
$$
      \int W|u-u(1/2)|\le 4\int W|u'|
$$
by integration in either direction and Fubini.

For $u=h''$ use a probability density proportional to $U$ if
$b\ge1/2$ and to $V$ otherwise. For $u=h'$ use the uniform
probability on $[a,b]$. Both give mean zero for the indicated
function. The left tail up to $t\le1/2$ and the right tail from
$t\ge1/2$ are bounded by $O(W(t))$. For the uniform law this
follows on the middle interval since the two tails there are
$V(t),U(t)$, respectively. If the relevant tail is one, the outer
formula gives $W(t)\ge1/4$. For the first hat law the density is
at most four, the left tail on $[0,a]$ equals $t^2/(ab)$, and
$W(t)\ge\min(t,1-t)$ in $[a,b]$. Any remaining nonzero tail
outside that middle interval has $W(t)\ge1/4$. Reflection proves
the second hat case.
Integrating $u-u(1/2)$ against these laws now shows
$|u(1/2)|\ll\int W|u'|$. Finally $h(a)=0$ gives
$$
     |h(1/2)|\le |h'(1/2)|+
             \int_{\min(a,1/2)}^{\max(a,1/2)} |t-a|\,|h''(t)|\,dt.
$$
Here $|t-a|\ll W(t)$, using the middle formula or $W(t)\ge1/4$
on the relevant outer piece. Combining proves (4).

The estimate for $j>l$ is J (11) in the rescaled coordinate, with
$\tau_*=\min(\Delta,\tau)/\Delta$. In the local normal estimate
use the middle half of the interval of length $\tau_*/8$ on the
available side. There $W$ stays at least a constant times its value
at the starting point by concavity of $\sqrt W$ and nonnegativity.
The Lipschitz and Fubini argument gives
$\int W\tau_*^{j-l}|h^{(j)}|\ll\int W|h^{(l)}|$. By (3) at $L$
for the lower terms and at $\tau$ for higher terms, the weighted
integral of the absolute error relative to $B_l h^{(l)}$ in (2)
is $o(|B_l|\int W|h^{(l)}|)$ in rescaled units. This last leading
norm is positive, since a polynomial of degree below $l$ with
$l+1$ zeros must vanish. By (4) the forcing must take **both**
signs in the open span. In particular we may take $J=I$ using
$l+1$ of the marks including its ends.

Thus the two graphs have the same algebraically independent jet
type through order $m$, by exclusion of a separating threshold
or an algebraic root. If all residuals have constant profiles,
then these agree to leading order and the full extended field has
constant common profiles by the factorization argument of J §7.

## 3. Clusters of almost equal profiles

We next show that on the scales still under consideration all
second-jet expressions have common constant profiles. Apply §2
with $m=2$, using §1. Suppose a residual has a variable profile
on at least one side. Both residuals are nonzero of the same
sign by the shared type. Write $q=k_1-k_2$.

For $l=0$ we have $k_1\sim k_2$ at all seven zeros of $h$.
For $l=2$ there are at least five distinct zeros of $q$, with a
zero inside the span of any three meetings. This holds also for
$l=1$. Indeed the homogeneous equation can be written
$Y''=aY+bY'$ where $b\sim b_*\ne0$ with constant leading value
and $|a|=o(b_*^2)$ by (3) at scale $L$. Substitute
$Y=\exp(b_*x/2)V$. The coefficient of $V$ in the equation for
$V''$ is $a+bb_*/2-b_*^2/4>0$. Starting at the left endpoint
with $V=1,V'=0$, a positive integrating factor on $V'$ shows
that $V$ remains positive. Division of $h$ by this positive
homogeneous solution $Y$ and the integrating factor on the
first derivative give the asserted Rolle conclusion as in J §7.

For $l=0$, a variable profile on just one side is impossible,
since the two endpoint ratios are equivalent to one while the
variable distance changes by a factor bounded away from one.
For $l>0$, J §2 applied to three zeros of $q$ excludes a variable
profile on just one side and excludes different variable exponents.

We give a cluster estimate covering in particular the possibility
of unequal exponents at $l=0$. Both exponents $p_1,p_2$ are
nonzero. Let the test positions be all seven meetings for $l=0$
and five distinct forcing zeros for $l>0$.
At each such position $x$,
$$
        D(x)=\log|C_1/C_2|+p_1\log z_1-p_2\log z_2=o(1).
$$
Suppose the scales are separated or the exponents differ.
There are at most two monotonicity intervals for $D$, since its
derivative has linear numerator. Put at least three test positions
in the same such interval. Their span has $D=o(1)$ throughout.

At the first of them, say $x$, put $u=\tau(x)$ and take standard
parts $\rho_i$ of $u/(x-c_i)$. At least one is nonzero. On the
local scale $x+ut$ the profile ratio normalized at $x$ has limit
$$
                  (1+\rho_1 t)^{p_1}/(1+\rho_2 t)^{p_2}.        \tag{5}
$$
This is nonconstant since equality of the two nonzero signed
rates would require center distance $o(L)$, and for identical
nonzero rates constancy would also require equal exponents.
In fact the ratio minus one has a zero of order at most two at
zero by its logarithmic derivative. Thus the span has length
$o(u)$, for otherwise (5) would equal one on a standard interval.

On a fixed short one-sided neighborhood toward the interior,
$q(x+ut)/k_2(x)$ converges to the difference of the two powers
in (5), a nonzero function. For $l=0$ the same holds for
$B_0 h(x+ut)/k_2(x)$ by §2, since the forcing bounds the normalized
supremum there. The convergence in this latter case holds also
with derivatives by J §4. Hence the three coalescing zeros would
force order at least three, a contradiction. For $l>0$ the
separated or unequal case was already excluded by the logarithmic
derivative test at three actual equalities as in §1.

In the intermediate case with equal nonzero exponents, the
$l=0$ near and far endpoint equivalences contradict one another.
For $l>0$ four near meetings would give at least two distinct
near equalities, impossible by (1) at a critical point of the
ratio. If exactly three are near, we have a near equality and
a far equality using the spans of the near and far meetings
respectively. These too contradict the two identical powers
based at different centers. This proves the claimed constancy.

## 4. A variable third-derivative residual

Apply §2 at $m=3$. The third jets have one independent type.
If all residuals have constant profiles, the lower expressions for
$m=4$ have common constant profiles. A separating threshold of
order four is then impossible by §2. Thus some
$K=y'''-R(x,y,y',y'')$ has a varying profile on at least one
side. Again write $k_1,k_2$ for the values of $K$. With $S$ a
separating algebraic threshold for $y^{(4)}$, order the two graphs
so that
$$
          k_1'\ge F_1,\qquad k_2'\le F_2
$$
with one strict, where
$$
 F=S(x,y,y',y'',R+K)-R_x-y'R_y-y''R_{y'}-(R+K)R_{y''}.
$$
For $l=0$ the seven meetings give equivalent residuals there, so
the $l=0$ proof of §3 applies verbatim using (2) at $m=3$.
Assume $1\le l\le3$.

Call a position special if $k_1\sim k_2$ there and either
$$
       k_1'\le(k_1/k_2)k_2'
       \quad\text{or}\quad
       k_1'\sim k_2'\ne0.                                      \tag{6}
$$
Exactly as in M §2, such a position forces
$$
      k_i\sim C z_i^p,\qquad p\ne0,\qquad
      F_i\sim k_i',\qquad (K F_K/F)_i= 1-1/p+o(1),             \tag{7}
$$
where $C$ is common. It can occur only in the intermediate case
at a far position. Here are the details. $|K|$ has a multiplicative
gap over the field of the lower jet. Otherwise the shared type would
give constant relative leading value against a nonzero expression
of that field, contrary to variation. If $F=0$, (6) is impossible.
Otherwise (1) in this variable gives $F\sim C_0 |K|^r$ for some
lower expression $C_0$ with common constant leading value, and
$K F_K/F=r+o(1)$. At the special position $F_1\sim F_2$, so either
comparison in (6) gives $k_i'\sim F_i$ by squeezing. This persists
on each individual type. Both profiles vary, since a constant one
would have derivative with constant leading value and
$L|k_i'/k_i|=o(1)$, whereas for the varying one this quantity is
bounded below. Comparing the powers of $z_i$ in $k_i'$ and $F_i$
gives $p_i-1=rp_i$ at both graphs by (1). Thus the powers agree,
and equivalence of the logarithmic derivatives requires equivalent
signed distances. This proves (7) and the restriction on the
position by (1).

We prove existence of a special position. If $l=3$, §2 provides
at least four forcing zeros. A zero of $k_1-k_2$ with nonpositive
derivative must occur, since two strictly positive crossings force
a zero between them with nonpositive derivative. This gives (6).

Suppose $l=1$ or $2$. Consider the two spans of four meetings
$[x_1,x_4]$ and $[x_4,x_7]$. If both have length at least a fixed
positive multiple of the local $\tau$ at some point in each span,
apply §2 with the endpoints and $l-1$ interior zeros in each span.
The forcing takes both signs in each open span and (6) follows as
before. We need a local argument if a span is shorter.

**Short spans.** Suppose $l+2$ or more meetings lie in a span of
length $o(u)$, where $u=\tau(x)$ at the first one $x$. Put
$q=k_1-k_2$ and
$$
      N_0=\max(|q(x)|,u|k_1'(x)|,u|k_2'(x)|)>0.
$$
The variable profile has nonzero derivative. On the local scale
$x+ut$, each nonzero $k_i'$ stays bounded by a fixed multiple of
its initial magnitude on a one-sided interval of scaled length
$1/8$ inside $I$. Its derivative in $t$ obeys the same bound,
by applying (1) to $k_i'$ or by the additive version of J §2.
Thus $q(x+ut)/N_0$ is bounded with first two derivatives there.
The interval can point either way from $x$.

Let $M$ be the supremum of $|h|$ on that one-sided interval.
In this paragraph put $Y(t)=h(x+ut)/M$, and take a nonzero
analytic limit $Y_*$ by J §4. Its zero at zero has order at
least $l+2$ by Rolle, since the convergence holds in a disk.
In particular $Y_*^{(l)}$ is not identically zero. By (2), (3)
and the local derivative bounds,
$$
       \frac{q(x+ut)}{B_l u^{-l}M}
                 =Y^{(l)}(t)+o(1)
$$
uniformly on the interval. Therefore $|B_l|u^{-l}M=O(N_0)$.
Any limit of $q(x+ut)/N_0$ is a scalar multiple of $Y_*^{(l)}$,
possibly zero. The uniform second derivative bound gives convergence
of first derivatives after taking a subsequence, including at the
endpoint. Thus $q(x)=o(N_0)$ and $u q'(x)=o(N_0)$. By (1),
$N_0=O(\max_i |k_i(x)|)$, so $k_1(x)\sim k_2(x)$ and the two
nonzero derivatives are equivalent by the maximum defining $N_0$.
This proves (6).

The same argument with just $l+1$ meetings and normalization
$\max_i |k_i(x)|$ shows $k_1(x)\sim k_2(x)$, since now one
only needs $Y_*^{(l)}(0)=0$.

We have obtained (7). Thus the case is intermediate, and no near
point has $k_1\sim k_2$. For $l=1,2$ there are at least $l+1$
near meetings. On their span the forcing has strict constant sign
by (7), contradicting §2 unless the span is short. A short span
was just excluded. For $l=3$ four near meetings are impossible by
the highest-order Rolle argument of §2. There are exactly three
near meetings and four far ones.

## 5. From three near to four far meetings

Now $l=m=3$ in (2) and $p$ is as in (7). Write $z_i^*=z(x_i)$
for mark positions to distinguish them from the two center
distances. Choose a scale $Z$ as in M §3 with $d=o(Z)$,
$Z=o(z_4^*)$ and $\epsilon Z/d=o(1)$ for an infinitesimal
uniform bound $\epsilon$ on the relative errors of the first
formula in (7). Thus throughout $[z_1^*,2Z]$, after an overall
sign choice, the forcing is
$$
          Q(z)\sim |C|\,|(z+d)^p-z^p|>0 .                     \tag{8}
$$
Indeed the power difference relative to the larger power is bounded
below by a positive constant times $\min(1,d/z)$.

Using the divisions of §2 on the original length scale gives
positive functions $a_0,a_1,a_2\sim1$ such that
$$
      v_0=\pm h/a_0,\qquad v_1=v_0'/a_1,\qquad v_2=v_1'/a_2,
      \qquad v_2'=Q/(a_0a_1a_2).
$$
For this normalization take the fundamental solution of index $i$
on the unit interval multiplied by $L^i$ before undoing the
change of variable. The three zeros of $v_0$ up to $z_3^*$ give
two zeros of $v_1$ with a zero of $v_2$ between them. Hence after
the second zero $\xi$ of $v_1$ and up to $2Z$, $v_1$ is positive,
increasing and
convex as a function of $s=\int_\xi^z a_2$. In particular $v_0$
is positive and increasing for $z_3^*<z\le 2Z$.

For $0<t<1$ standard,
$$
                  0<v_0(tZ)\le (1+o(1))t^2 v_0(Z).
$$
Indeed in its integral from $z_3^*$ to $tZ$ substitute $w=tu$.
For $z_3^*/t\le u\le Z$ we have $s(tu)/s(u)\le (1+o(1))t$
since $\xi\ge0$. Use convexity from $s=0$ and $a_1\sim1$.
Thus the nonzero normalized Laurent limit of $h$ at scale $Z$
in J §§4–5 has least exponent at least two. To see this, normalize
by the supremum of $|h|$ on $[Z,2Z]$. The limiting value at one
cannot vanish by the inequality, since then the entire limit would
vanish on $(0,1)$.

For $p>0$, start integrating $v_2'$ at the specified zero of
$v_2$, a point of size $O(d)$. By (8) and the primitive used
in M §3 we get $v_2(tZ)\sim |C|d(tZ)^p$ for each standard
$0<t\le2$. Integrating next from $\xi$ and then from
$z_3^*$ gives
$$
          v_0(tZ)\sim |C|d(tZ)^{p+2}/((p+1)(p+2)).
$$
The estimates are uniform away from zero in $t$, and truncation
below $\eta Z$ costs a vanishing fraction as standard $\eta$
decreases to zero by monotonicity of the integrands apart from
factors equivalent to one. Thus in all cases the least exponent
at $Z$ is at least $s_*=\max(2,p+2)$.

On $Z\le z\le z_7^*$ all third-jet expressions have equivalent
values on the two graphs. Indeed the lower ones have common
constant profiles, $k_1\sim k_2$ there, and the gap of $K$ makes
one power dominate for each polynomial in $K$ with lower-field
coefficients. The passage to algebraic functions is J §7.
The equivalences persist on fixed-factor enlargements as in M §4.
Apply the common-center computation J §5 at order four with
threshold $S$ and opposite weak residual signs. The computation
of active exponents requires no zero at $Z$. Every exponent
active at the four far marks is at least $s_*$ by the ordering
of active exponents across noncomparable scales in J §5.

If the limiting polynomial $P(E)$ of J (6), with $E=z\,d/dz$,
has degree at most three it allows at most three variations.
If it has degree four normalize it to be monic. At fixed lower
coordinates, $S_{y'''}=R_{y''}+F_K$. Since $l=3$ in (2), we
have $zR_{y''}=o(1)$ by (3). Equations (1) and (7) now give
$z S_{y'''}=p-1+o(1)$. The two highest terms of $P$ therefore
come from
$$
          E(E-1)(E-2)(E-3)-(p-1)E(E-1)(E-2).
$$
The sum of its four roots counted with multiplicity is $p+5$.
But $4s_*>p+5$ for every $p\ne0$. At most three real roots
counted with multiplicity lie in $[s_*,\infty)$. The variation
argument in J §5 on the list restricted to these exponents
charges only such roots, because the forcing powers have a
single sign. Thus at most three variations are available for
the four far meetings. As in J §5 coalescing marks count with
multiplicity. This is the final contradiction.

## 6. Cutting consequence

Apply the partition argument of J §8 in dimension six to the
fourth-jet lifts. At each step with large fixed degree $b$,
the $O(b^6)$ open cells have $O_D(m/b^5)$ curves for an input
of $m$ distinct curves. The comparison just proved ensures that
pieces meeting seven times stay together. For pieces on the wall
use the two perturbations by a strictly positive polynomial of
degree at most four, with the five derivatives of orders zero
through four at one point giving invertible coordinates on those
polynomials. The two signs together give at least fourteen meetings
at seven putative uncut common points as in J §8.
Here we use the same avoidance of finitely many proper algebraic
sets of perturbations and the same compact interval around the
common abscissae as in J §8. The degree after shear is at most
$4D$. Apply the comparison on the full regular graphs, then
restrict cuts to the incoming pieces. The cost at a node is
$O_{b,D}(m)$. Because $6-5(6/5+\epsilon)<0$, choosing $b$ large
makes the sum of child counts to the power $6/5+\epsilon$ at most
half the same power of the parent count. This proves the claimed
total.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. The power saving and
the geometric inputs await external review.
