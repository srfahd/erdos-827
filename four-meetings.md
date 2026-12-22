# Separating third jets at four common points

**Fahd Afwallah · 22 December 2026 · Research proof for review**

This note uses the [seven-point proof](seven-meetings.md), called
**J**, and the [five-point proof](five-meetings.md), called **M**.
Section numbers with those prefixes refer to the linked proofs.

**Theorem.** Let $H$ be a nonzero polynomial of degree at most $b$
in $(x,y,y',y'',y''')$. On each regular real analytic open graph
of an absolutely irreducible real plane curve of degree at most $D$,
one can remove $O_{D,b}(1)$ points independently of the other graphs.
The third jet of each remaining piece lies on $H=0$ or in a single
component of $H\ne0$. Two pieces from distinct curves sharing four
distinct points have the same component or both lie on the wall.

Consequently $N$ such distinct curves admit cuts of total cost
$O_{D,\epsilon}(N^{5/4+\epsilon})$ leaving at most three meetings
per pair of pieces from different curves. Use the partition and
perturbation argument of J §8 with four in place of seven. At four
putative wall meetings the two perturbation signs give at least
eight meetings in total.

The new issue is the transition from distances comparable to the
separation of two centers to distances much larger than that
separation. We compute the limiting differential operators on the
larger scales. Some of their roots lie below the exponents still
available after the first meetings. We need this information also
when the first derivative has a varying residual, a possibility
excluded by the extra mark in M.

## 1. Reduction and conventions

Use the compactness construction of J §1 with four meetings
$x_1<\cdots<x_4$, assuming different labels. Retain the notation
$A,A_f,A_g$ for the wall field and the two individual fields, all
real closed. On $I=[x_1,x_4]$ put $h=f-g$ and $L=x_4-x_1$.
Write $U\sim V$ for $U/V=1+o(1)$ and $U\asymp V$ for nonzero
quantities comparable in absolute value up to standard factors.
We use the individual monomial profiles and derivative estimates
of J §1. All limits and integrals use the conventions of that section.

For two additive scales, common centers or separated scales,
J §§2–8 already give the contradiction on these four marks.
In the remaining case the centers lie on the same side, their
separation is $d=o(L)$, and they are not common. Reflect the axis
and the jet coordinates if needed, so both centers lie to the left.
Write $z=x-\max(c_f,c_g)$. The distances are $z,z+d$.
A mark is near if $z=O(d)$ and far if $z/d$ is infinite. The first
mark is near and the last far. We also use these terms for positions
other than marks.

The first jets have one algebraically independent type over $A$
by J §2. Put $v=y'$, $s=y''$, and
$$
 B_0=A(x,y)^{\rm rc},\qquad B_1=A(x,y,v)^{\rm rc}.
$$
Each nonzero expression in $B_1$ has at least three distinct equality
positions by J §2. Thus either both profiles are constant and agree
to leading order, or both vary with the same nonzero exponent. Indeed
the exclusion of one varying profile and of unequal varying exponents
in J §2 uses only two critical points of the logarithmic quotient.
Those arguments precede the use of separation for equal exponents.
In the latter case a critical point gives equivalent distances and
hence is far. Of two equalities bracketing that point the farther
one matches the leading coefficients. Therefore the values have
profiles $C(x-c_i)^p$ with common $C\ne0$ and $p\ne0$. In particular
there is no near equality. Every nonzero expression in $B_0$ has
common constant profiles since it agrees at the near meeting.

We distinguish the following cases.

* Some $K=v-R$, $R\in B_0$, has a varying profile. We call this
  the first derivative case.
* Otherwise all nonzero expressions of $B_1$ have common constant
  profiles. This follows by factoring polynomials in $v$ over
  $B_0[\mathrm i]$ and then using the coefficient comparison of J §7.
  In this case we use the second derivative comparison of M §2.

Throughout, a derivative with a subscript on an algebraic expression
means the partial derivative in its indicated coordinates, at the
specified smooth branch. Algebraic independence on the type ensures
these partial derivatives exist. An identically zero expression
and its partial derivatives contribute zero in the estimates below.

## 2. Two tools for the larger scales

### Derivatives of algebraic expressions

We record a finite version of a derivative estimate. Let $E$ be a
subfield of the ambient complex field of J §1, and $u\ne0$ algebraic
over $E$. There is a finite list of nonzero elements of $E$ such that
for any derivation $\delta$ extended algebraically,
$$
 |\delta a|=O(|a|)\quad\text{on the list}
 \quad\Longrightarrow\quad |\delta u|=O(|u|).                 \tag{1}
$$
The corresponding assertion holds with $o$ throughout. Derivations
may take values in the ambient field, so multiplication by an
arbitrary scalar is allowed.

Induct on the degree of $u$ over $E$, the degree-one case being
immediate. Write $P$ for its minimal polynomial and $r$ for the
distance from $u$ to the nearest other root. If $|u|=O(r)$ set
$\beta=0$. Otherwise choose a root $\beta$ of $P'$ at distance
$O(r)$ from $u$. To see that one exists put
$$
 Q(t)=\frac{P(u+rt)}{rP'(u)}
     =t\prod_{\gamma\ne u}\left(1+\frac{rt}{u-\gamma}\right).
$$
Its coefficients are bounded, $Q'(0)=1$, and $Q$ has a root of
modulus one. Hence some coefficient of degree at least two is
bounded away from zero in absolute value. Factoring $Q'$ at zero
shows that some root of $Q'$ has bounded modulus.

In both cases $w=u-\beta$ is nonzero, $|w|=O(\min(r,|u|))$,
and $|\beta|=O(|u|)$. Write $P(\beta+T)=\sum b_j T^j$.
The elements $\beta,b_j$ belong to a field of degree strictly
smaller than $\deg P$ over $E$. Apply induction to the nonzero
ones and combine their lists. Factoring $P$ gives
$$
 \sum_j |b_j w^j|\le |\operatorname{lc} P|
       \prod_{\gamma}(|\beta-\gamma|+|w|)
       =O(|wP'(u)|).
$$
Indeed the factor for $u$ is $2|w|$, and each other factor is
$O(|u-\gamma|)$. Differentiate $\sum b_j w^j=0$ to bound
$\delta w$ and add $\delta\beta$. This proves both estimates.

In particular, suppose $K$ is in a multiplicative gap over a
real closed field $B$ containing the standard reals, and
$E=B(K)^{\rm rc}$. A scaled derivation small in the sense
$|\delta U|=o(|U|)$ on $B^*$ and killing $K$ is small on $E^*$.
Indeed every polynomial in $K$ has a single dominant term by the
gap, so the estimate passes to quotients and then by (1) to
algebraic elements. The same proof works on adjoining $\mathrm i$.
We also use $K U_K/U=r+o(1)$ if $U\sim C|K|^r$ over $B$,
by the gap calculation of J §1.

### Laurent limits and counts

We will choose a scale $Z$ with $Z/d$ infinite and $Z$ infinitesimal
relative to the distance of the first far mark. On
$[Z,z(x_4)]$ the centers are common. The annulus, normalizations and
ordering of exponents of J §§4–5 apply, including at the scale $Z$.
Write $E_z=z\,d/dz$. At each scale $z_0$ divide $h(z_0 t)$ by
$M(z_0)=\sup_{1\le t\le2}|h(z_0t)|$. Its nonzero limit $P(t)$
is a finite sum of rational powers with derivatives converging
on compact positive intervals.

We will obtain a fixed nonzero real polynomial $D$ such that
$D(t\,d/dt)P$ is the limit of a normalized forcing with at most
two monomial profiles. All divisions for the forcing use positive
factors up to a single overall sign, fixed across scales. We use
the following consequence of J §5. If every exponent active at
the far marks is at least $s_0$, their number of meetings is at most
the number of real roots of $D$ in $[s_0,\infty)$ counted with
multiplicity, plus at most one if the two forcing powers have
opposite signs. The same bound with all real roots applies without
a lower bound on the exponents. Indeed unequal forcing powers have
bounded normalized coefficients by evaluating at two distinct
positive arguments. Equal powers are combined whenever used below,
with no relative cancellation. Away from the roots of $D$ the
coefficient signs are then prescribed by the forcing signs and
$D$. The variation count of J §5 on the restricted list charges
only roots in this range. Descartes' rule, persistence of coalescing
zeros and ordering between scales give the stated count.
If the least exponent at $Z$ is at least $s_0$, every exponent
at a far mark is at least $s_0$ by that ordering.

For clarity about differentiated errors, suppose $U_f-U_g$ is a
difference of fixed algebraic expressions on the individual graphs.
If on each compact interval in $t>0$ its absolute value divided by a
scale-dependent positive constant tends uniformly to zero, then so
do all fixed $t$ derivatives after the same division. Indeed each
individual expression has a bounded-degree algebraic relation over
its individual field and continues on the annuli of J §1 after a
fixed covering, enlarging the covering degree if necessary. The
exceptional radii are again in the individual field. Normalize the
difference by its own supremum on $[1,2]$ and apply J §4, with
identically zero differences omitted. The same argument gives
derivative convergence for bounded normalized differences having a
specified real limit. This observation lets us differentiate the
limits of differences without differentiating any measurable
coefficients of a linearization.

## 3. A varying second derivative residual

Assume all lower expressions in $B_1$ have common constant profiles.
As observed in M §2, J §6 works verbatim with $\tau=\min(L,z)$.
The comparisons at each individual distance agree at scale $L$,
so there is a single dominant derivative order. We infer the common
algebraically independent second-jet type as in J §7. If every
$s-R$, $R\in B_1$, has constant profiles, these agree by J §6
and factorization gives common constant profiles for every
second-jet expression. Applying J §6 at order three finishes this
case. Thus fix a varying residual $K=s-R$, with values $k_i$.

The magnitude of $K$ is in a gap over $B_1$ since a comparison with
a nonzero lower expression would force a constant profile. Take a
separating third derivative threshold $S$ and put
$$
 F(x,y,v,K)=S(x,y,v,R+K)-R_x-vR_y-(R+K)R_v .
$$
Order the graphs so $k_1'\ge F_1$, $k_2'\le F_2$, with one strict.
We recall precisely the part of M §2 needed with four marks.
If at any position
$$
 k_1/k_2\sim1,\qquad k_1'\le(k_1/k_2)k_2',                    \tag{2}
$$
then $F\ne0$, $F\sim C_0 |K|^r$ for $C_0\in B_1^*$, and the two
outer bounds $F_1,(k_1/k_2)F_2$ are equivalent. Thus $k_i'\sim F_i$
there and throughout the individual types. A constant $k_i$ profile
would now have constant derivative profile and $L|k_i'/k_i|=o(1)$,
incompatible with the other profile at (2). The powers satisfy
$p_i-1=rp_i$ and hence coincide at $p\ne0$. The signed distances
are equivalent at (2) by the logarithmic derivatives. This matches
the coefficients there, giving
$$
 k_i\sim C(x-c_i)^p,\qquad k_i'\sim F_i,\qquad r=1-1/p.       \tag{3}
$$

Use the linearization of J §§3,6 in the form
$$
 h''=a h+b h'+k_1-k_2,\qquad a\sim R_y,\quad b\sim R_v,       \tag{4}
$$
retaining zero coefficients, and write $l$ for the dominant index.
For $l=0$ the two endpoint zeros give $k_1/k_2\sim1$ by the local
estimate of J §7. If this fails in the interior, the two-level
argument of J §7 gives (2), and (3) contradicts the near endpoint.
If it holds throughout, comparison at $z$ and $2z$ in the far
region forces the same nonzero power on both sides and matches
the coefficients, giving the same contradiction.

For $l=1,2$ the positive homogeneous solution and integrating
factor in J §7 give a function with at least three zeros and
derivative a positive multiple of $k_1-k_2$. In particular there
are at least two distinct zeros of this difference, one in the
open span of each triple of consecutive meetings. Some zero has
nonpositive derivative, since strictly positive crossings cannot
follow one another without an intervening zero. Thus (2) and (3)
hold. There are at most two near marks, since (3) precludes
an equality of $k_1,k_2$ anywhere between near marks.

### The operators on the far region

For $U\in B_1^*$ write $D_0=\partial_x+v\partial_y+R\partial_v$.
At either graph on far scales, $z(D_0 U+K U_v)=o(U)$ by the
constant profile. The gap prevents cancellation between these
two terms, so separately
$$
 zD_0 U=o(U),\qquad zK U_v=o(U).
$$
Apply the bounds to $D_0 U$ and $U_v$ when nonzero. Since
$[\partial_v,D_0]=\partial_y+R_v\partial_v$ we obtain
$$
 z^2 K U_y=o\big((1+z|R_v|)|U|\big).
$$
By §2 the last two partial derivative bounds pass to $F$ at fixed
$K$. Using (3) and the gap derivative for $F$ gives
$$
 F_v=o(z^{-2}),\qquad
 F_y=o\big((1+z|R_v|)z^{-3}\big),\qquad
 F_K=(p-1+o(1))/z.                                            \tag{5}
$$
Here and below estimates of signed quantities in little-oh terms
are in absolute value.

On the far interval all algebraic expressions in $B_1(K)^{\rm rc}$
are equivalent between the graphs, by (3), the gap and the
coefficient comparison of J §7. Write $\Delta$ for the first
evaluation minus the second. The equation to use is
$$
 (\Delta K)' - \Delta F = (k_1'-F_1)-(k_2'-F_2).               \tag{6}
$$
The right side has one sign with the two indicated individual
profiles. Linearize $\Delta F$ by J §3 in $y,v,K$ with (5).
For $l=2$, $z^2|R_y|+z|R_v|=o(1)$, so after scaling $z=z_0t$
and dividing by $M(z_0)/z_0^2$, $\Delta K=h''-\Delta R$ tends
to $P''(t)$ by J §3. For $l=1$, write $B$ for the nonzero common
constant leading value of $R_v$. Then $z|B|$ is infinite and
$z|R_y|=o(|B|)$. Dividing $\Delta K$ by $-B M(z_0)/z_0$ gives
limit $P'(t)$. Both statements hold with derivatives by §2.
Consequently (6) gives the respective operators
$$
 \begin{array}{ll}
 l=2:&D(E_z)=E_z(E_z-1)(E_z-p-1),\\
 l=1:&D(E_z)=E_z(E_z-p).
 \end{array}                                                 \tag{7}
$$
Indeed multiply (6) by $z^3/M(z_0)$ or by $-z^2/(B M(z_0))$,
respectively. The terms in $F_y,F_v$ vanish in the limit by (5).
These normalizations preserve the single sign up to a fixed reversal.

For $l=1$ there can be only one near mark. At a near zero of $h$
use the disk of J §6 scaled by $\tau$ and normalize by the supremum
of $|h|$ on a one-sided interval of length $\tau/8$ inside $I$.
The nonzero local limit vanishes at the zero. In (4) only the first
derivative survives on the operator side by dominance. On the other
side $k_1-k_2$ has a fixed strict sign at all near positions by (3),
with no leading cancellation there. On a sufficiently short such
interval its absolute value is comparable to its value at the zero,
by the individual powers and the near distance ratio bounded away
from one. Thus the limiting first derivative is nonzero at the zero,
since otherwise it vanishes on the interval and the limit is zero.
All near zeros are therefore simple with the same crossing direction.
Two are impossible. The three far marks now contradict (7) and §2.

### The starting exponent for $l=2$

For two near marks, M §3 applies with the first far mark $x_3$.
In detail, choose $Z/d$ infinite so slowly that $Z/z(x_3)=o(1)$
and the relative errors in (3) times $Z/d$ are infinitesimal.
Up to an overall sign, $q=\pm(k_1-k_2)\sim |C|\,|(z+d)^p-z^p|$
through $2Z$. For the positive homogeneous solution $Y\sim1$
of (4) with left initial data $1,0$, there is $\mu\sim1$ with
$(\mu u')'=\mu q/Y$ for $u=\pm h/Y$. Convexity in the coordinate
with differential $dz/\mu$ and the two near zeros give
$0<u(tZ)/u(Z)\le t+o(1)$ for fixed $0<t<1$. Thus the least
Laurent exponent at $Z$ is at least one. For $p>0$, integrating
from a zero of $u'$ between the two marks gives
$\mu u'(tZ)\sim |C|d(tZ)^p$ and
$u(tZ)\sim |C|d(tZ)^{p+1}/(p+1)$ as in M §3.
The least exponent is therefore at least $\max(1,p+1)$.
Only one root of the cubic in (7) is in this range, excluding
the two far marks.

Suppose there is just one near mark. We prove that the starting
exponent is strictly above $\min(0,p+1)$. Write $t=z/d$,
$a_0=z(x_1)/d$, $a=\operatorname{st}(a_0)$ and take a standard
$t_0>a+1$. Choose signs as above. Put
$$
 Q(t)=|(t+1)^p-t^p|,\qquad
 N=\max\{|u(dt_0)|,d|u'(dt_0)|, |C|d^{p+2}\}.
$$
Here $u$ is a function of $z$. On every fixed compact subinterval
of $a<t<\infty$ the scaled functions $u(dt)/N$ have a limit $H$
with
$$
 H''=\lambda Q,\qquad \lambda=\operatorname{st}(|C|d^{p+2}/N).
$$
Indeed integrate the equation for $\mu u'$ from $dt_0$ using
$\mu,Y\sim1$ and the uniform profile comparison there. The
normalization gives a nonzero limit, since at least one of the
two initial data or $\lambda$ survives. It is also the limit of
$\pm h(dt)/N$ and is algebraic by J §4 on a disk about $t_0$. Indeed the limit
is nonzero on any such interval as a function, so the supremum of
$|h|$ there is comparable to $N$. The polynomial relation given
by J §4 extends to all $t>a$ by real analyticity.
Convexity from the initial zero yields, for every $t>a$,
$$
                         H(t)\le (t-a)H'(t).                   \tag{8}
$$
This follows by bounding the secant slope by the final derivative
in the coordinate with differential $dt/\mu(dt)$.

For $p\ge-1$ one has $H(a)=0$ by continuous extension.
Indeed integrate twice backwards from $t_0$ to $a_0$.
The integral kernel at a point $w$ in this interval is bounded
by a standard multiple of $w-a_0$, using $\mu,Y\sim1$.
The normalized forcing is bounded by a fixed multiple of $Q(w)$
even up to $a_0$, since the leading powers do not cancel on a
bounded $t$ interval. The bound $wQ(w)$ is integrable at zero
for $p\ge-1$, so passage to the endpoint is valid by truncation.

If $\lambda=0$ the nonzero affine limit has nonzero slope for
$p\ge-1$, and for $p<-1$ even a constant has exponent above $p+1$.
For $\lambda>0$, $H''\sim\lambda|p|t^{p-1}$ as $t\to\infty$.
For $p>0$ twice integrating gives leading exponent $p+1$.
For $-1<p<0$ the derivative tends to a finite limit, giving
exponent one if that limit is nonzero, and exponent $p+1$ otherwise.
For $p=-1$ two primitives of $1/t-1/(t+1)$ contain a nonzero
logarithmic growth term at infinity, impossible for an algebraic
function. Explicitly, subtracting an affine function leaves
$-\lambda\log t+O(1)$, whereas the leading term of a nonzero
algebraic function at infinity is a nonzero constant times a
rational power, by balancing the largest terms of its polynomial
relation. For $p<-1$, both affine terms at infinity exist, since
$\int_{t_0}^\infty t Q(t)\,dt$ is finite. They cannot both vanish.
Otherwise $H(t)=\lambda\int_t^\infty(w-t)Q(w)\,dw>0$ with
$H'(t)<0$, contradicting (8). This proves the claimed strict bound
for the leading exponent $s_0$ at infinity in every case.

Choose an infinite $T$ growing sufficiently slowly that $Z=dT$
still satisfies $Z/z(x_2)=o(1)$ and the limit of $\pm h(Zt)$,
after normalization, is a nonzero multiple of $t^{s_0}$ on
$1\le t\le2$. To justify the choice, first take each fixed large
integer $n$ and use uniform convergence of $\pm h(dnt)/N$ to
$H(nt)$ there. Require error at most $n^{s_0}/n$ and
$dn/z(x_2)<1/n$ on the representatives. Each fixed finite set
of requirements holds on an ultrafilter-large set. A slow diagonal
choice gives the assertion from $H(nt)/n^{s_0}\to c t^{s_0}$,
$c\ne0$. The same diagonal convention applies below.
At least one root of the cubic in (7) lies strictly below $s_0$,
so the three far meetings are impossible by §2.

## 4. A varying first derivative residual

Now let $K=v-R$, $R\in B_0$, have a varying profile. By §1,
$$
          k_i\sim C(x-c_i)^p,\qquad C\ne0,\qquad p\ne0.       \tag{9}
$$
In this section and the next put $J_1=K'$ along a graph, so
$J_1=s-R_x-(R+K)R_y$ as a jet coordinate. We use $J_1$ to avoid
confusion with the reference J. The quantity $K$ occupies a gap
over $B_0$ by variation against constant lower profiles.

Write $h'=b h+\Delta K$ using the position linearization, with
$b\sim R_y$ or $b=0$ when $R_y=0$. The coefficient $R_y$ has
constant leading value. If nonzero this leading value can be
represented in either individual field by J §1. Consequently
$L|R_y|=o(1)$ or $z|R_y|$ is infinite throughout, by the gap
comparison of J §6. The latter is impossible at the near zero.
Indeed the local normalization there as in J §6 would leave
only the order-zero term on the left. The forcing $\Delta K$
does not cancel to leading order at a near position and stays
comparable on a sufficiently short interval of length a fixed
multiple of $z$. Its normalized value must vanish at the zero,
hence on that interval, forcing the nonzero limit to vanish.
Thus $L|R_y|=o(1)$. Also there is only one near mark, since
$\Delta K$ has fixed strict sign between any two near marks
and multiplication by a positive integrating factor would give
strict monotonicity.

We need the starting exponent at a scale $Z$ before the three
far marks. As in §3 put $t=z/d$, $a=\operatorname{st}(z(x_1)/d)$,
$t_0>a+1$ standard, $Q(t)=|(t+1)^p-t^p|$. Use the sign making
$\pm\Delta K$ positive on every fixed bounded range from the near
mark. Set $u=\pm h\exp(-\int_{x_1}^x b)$, so the exponential is
equivalent to one, and normalize by
$N=\max(|u(dt_0)|,|C|d^{p+1})$, writing $u$ as a function of $z$.
On compact subintervals of $t>a$ the limit $H$ of $u(dt)/N$ is
nonzero, nonnegative and nondecreasing, with $H'=\lambda Q$,
$\lambda=\operatorname{st}(|C|d^{p+1}/N)$. This follows by
integration from $t_0$ and positivity from the near zero.
For $p>0$, $Q$ is integrable at zero, so integration from the
near zero shows $\lambda>0$. Then $H$ has leading exponent $p$
at infinity. For $p<0$, $Q$ is integrable at infinity and $H$
tends to a positive constant, even if $\lambda=0$. The diagonal
choice at the end of §3 now gives least exponent
$$
                        s_0=\max(0,p)                          \tag{10}
$$
at $Z$, with $Z/d$ infinite and $Z/z(x_2)=o(1)$.

### Matching the second jets on the far interval

All nonzero expressions of $B_0(K)^{\rm rc}=B_1$ have equivalent
values on the two graphs for $Z\le z\le z(x_4)$, by the gap,
(9) and the coefficient comparison of J §7. Hereafter work on
this interval and its fixed multiplicative enlargements.
For $U\in B_0^*$ the constant profile and the gap give
$$
 z(U_x+R U_y+K U_y)=o(U),\qquad zK U_y=o(U).
$$
Indeed $U_x+R U_y$ and $U_y$ are in $B_0$, so cancellation
between the two terms is impossible. By §2, for $U\in B_1^*$
we still have $zK U_y=o(U)$ at fixed $K$. Moreover if
$U\sim C_0 |K|^r$ over $B_0$, then $K U_K/U=r+o(1)$.
The exponent of $U$ in $z$ is $pr$.

By J §3 and $L|R_y|=o(1)$ the difference $\Delta K=h'-\Delta R$
divided by $M(z_0)/z_0$ tends to $P'(t)$ at each scale. With
derivatives by §2, the successive limits for $\Delta J_1$ and
$\Delta J_1'$ divided by $M(z_0)/z_0^2$ and $M(z_0)/z_0^3$
are $P''(t)$ and $P'''(t)$. Also the individual profiles give
$$
 J_1\sim pK/z,\qquad J_1'=(p(p-1)+o(1))K/z^2.                \tag{11}
$$
For the second formula apply the derivative estimate of J §1 to
$J_1$, including when its exponent $p-1$ is zero.

Take a threshold $T\in B_1$ for $J_1$. As in J §5 we exclude
opposite weak residual signs with one strict, two identically
zero residuals, and same strict signs without equivalence across
the interval. In any of these alternatives one must have
$T\sim J_1$ on both graphs. Indeed $J_1$ has equivalent values
by (11) and $T$ has equivalent values when nonzero. At a point
where $T/J_1$ does not tend to one the residuals are nonzero and
equivalent there. For the third alternative use a point of failed
equivalence instead. An equivalence $T\sim J_1$ at one point
persists on the individual types. Thus
$$
 T_y=o(z^{-2}),\qquad T_K=(p-1+o(1))/z ,
$$
since the power of $T$ in $K$ is $(p-1)/p$. Linearize
$\Delta J_1-\Delta T$ in the coordinates $y,K$ for the second
term and multiply by $z^2/M(z_0)$. The limiting operator is
$E_z(E_z-p)$. Only one of its roots is at least $s_0$.
Even allowing a change of forcing sign, §2 permits at most two
far meetings. As in J §5, in the third alternative equal forcing
powers cannot cancel to leading order, since that would give
equivalence throughout the far interval.

This proves that the second jets have the same algebraically
independent type, by the ordered threshold and homogeneous tests.
Moreover every nonzero algebraic expression in those jets has
equivalent values on the far interval by factorization as in J §7.
The equivalences persist on fixed enlargements by the profiles.
In particular we may use the coordinates $y,K,J_1$ at fixed $x$
in the linearization of J §3, or replace $J_1$ by $J_1-T$ with
any $T\in B_1$. The triangular coordinate changes are invertible
and preserve algebraic independence and the matched expressions.

## 5. The third derivative when the first residual varies

A separating threshold for $y'''$ now gives a threshold
$F(x,y,K,J_1)$ for $J_1'$ by subtracting the total second derivative
of $R(x,y)$ along a graph. That derivative depends only on the
second jet. Thus $J_1'-F$ has opposite weak signs with one strict.
Set
$$
        F_0=\frac{p-1}{p}\frac{J_1^2}{K},\qquad W=F-F_0 .
$$
We have
$$
                         W=o(|K|/z^2).                        \tag{12}
$$
Indeed both evaluations of $J_1'-F_0$ are of this size by (11).
If $W$ is nonzero its two values are equivalent, so a failure
of (12) would give the same strict residual sign on both graphs.

Small values alone do not control the partials of $W$ at fixed
$J_1$. We choose a translation $V=J_1-T$ that gives the required
bounds at fixed $V$. If $W=0$ identically, take $T=0$ and omit
all terms involving $W$ below.

### Choosing the translation

If $|J_1|$ lies in a gap over $B_1$, take $T=0$. Then
$$
 zK W_y=o(|W|),\qquad K W_K=O(|W|),\qquad
 J_1 W_{J_1}=O(|W|).                                         \tag{13}
$$
For the first two bounds apply (1) with the corresponding scaled
partials, using the gap in $J_1$ to pass from $B_1$ to rational
expressions in $J_1$, as in §2. The last bound is the gap
derivative estimate. By (11)–(12), $zW_{J_1}=o(1)$.

Otherwise a nonzero expression of $B_1$ is comparable to $J_1$.
Multiplication by a standard real constant gives $T_*\sim J_1$.
This holds on both graphs throughout by the common second-jet
type. For $W$ use the finite list from (1) over $B_1(J_1)$.
Take the numerator and denominator polynomials in $J_1$ of all
entries. Form a finite set of elements of $B_1$ consisting of
$T_*$ and the real parts of all roots of these polynomials.
Choose $T$ minimizing $|J_1-T|$, breaking ties in a fixed order.
The choice is made once on the type. In particular $T\sim J_1$.
With $V=J_1-T$, we claim
$$
 zK W_y\big|_V=o(|W|),\qquad K W_K\big|_V=O(|W|).              \tag{14}
$$

To see this, use the derivation $zK\partial_y$ or $K\partial_K$
on $B_1$, with the other coordinates fixed, extending it by
$\delta J_1=\delta T$. On $B_1[\mathrm i]$ the first derivation
has relative $o(1)$ bounds and the second relative $O(1)$ bounds
by §4, taking real and imaginary parts. For each root $U$ in the
list, $|T-U|\le2|J_1-U|$, by the minimizing property. Thus
$\delta(J_1-U)=\delta(T-U)$ satisfies the desired bound relative
to $J_1-U$, also when $T-U=0$. Factoring the list polynomials
and treating their leading coefficients in $B_1$ proves the bounds
on the list, hence (14) by (1). It suffices to make the finite
choices and prove (14) at one evaluation. Indeed in both ratios
in (14) we can replace $z$ by $pK/J_1\sim z$ by (11), so the
assertions concern only algebraic expressions on the common
second-jet type. They therefore persist on both graphs and all
the fixed enlargements in use. This argument only requires finitely
many roots, even if $J_1$ has arbitrarily accurate approximations
over the lower field. In the translated case the estimate for
$T\sim J_1$ from §4 gives
$$
                T_y=o(z^{-2}),\qquad T_K=(p-1+o(1))/z .        \tag{15}
$$

### Limiting equation

At each far scale $z_0$ linearize the differences of $F_0$ and
$W$ separately by J §3, the latter in the coordinates $y,K,V$.
Use the equation
$$
     \Delta J_1'-\Delta F_0-\Delta W=\Delta(J_1'-F).
$$
After multiplication by $z^3/M(z_0)$ the first two terms have
limiting operator
$$
 \begin{aligned}
 E_z(E_z-1)(E_z-2)-2(p-1)E_z(E_z-1)+p(p-1)E_z
       &= E_z(E_z-p)(E_z-p-1).
 \end{aligned}
$$
Indeed $(F_0)_{J_1}=(2(p-1)+o(1))/z$ and
$(F_0)_K=(-p(p-1)+o(1))/z^2$ by (11). The $y,K$ terms of
$\Delta W$ at fixed $V$ vanish in this normalization by
(12)–(14). In the gap case the $J_1$ term also vanishes by (13).

In the translated case $z^2\Delta V/M(z_0)$ tends to
$E_z(E_z-p)P$ in the scaled variable by (15) and §4.
The coefficient multiplying it in the equation is
$-z W_{J_1}$ up to a relative $o(1)$ when nonzero.
Here $W_{J_1}$ is evaluated on the first graph. The product
$z W_{J_1}$ either has a fixed finite standard part $c$ or is
infinite in absolute value throughout. Indeed replace $z$ by the
equivalent individual distance, then use the individual profile
and gap. A finite nonzero standard part requires exponent zero.
In the infinite case divide the whole equation additionally by
$z|W_{J_1}|$, which has a positive monomial profile. The errors
from linearization still tend to zero, since
$z^2\Delta V/M(z_0)$ is bounded on compact scaled intervals.
Thus up to an overall sign the fixed limiting operator is either
$$
          E_z(E_z-p)(E_z-p-1-c)
          \qquad\text{or}\qquad E_z(E_z-p),
$$
including $c=0$ for the gap case or $W=0$. The forcing terms
retain their monomial profiles and a single sign.

In both operators at least one root lies strictly below
$s_0=\max(0,p)$, since $p\ne0$. At most two roots counted with
multiplicity remain available. By §2 they cannot account for
the three far marks. This contradiction finishes the first
derivative case and proves the theorem.

The main points for review are the passage from one near zero to
the initial exponent in §3, the finite derivative estimate in §2,
and the change of last coordinate before linearization in §5.

OpenAI Codex (GPT-6) and its subagents developed the proof under
Fahd Afwallah's direction. No separate human review is claimed.
