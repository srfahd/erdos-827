# An unconditional energy bound for two fixed pivots

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points, no three collinear and
no four concyclic. Use the bilinear squared distance $Q(v)=v\cdot v$
over $\mathbb C$ and write
$$
      F_x(a,b)=\frac{Q(a-x)Q(b-x)Q(a-b)}{\det(a-x,b-x)^2}.
$$
This is the squared circumdiameter on real triangles. Unless
clearing equations explicitly, require nonzero determinants.

**Theorem 1.** Fix any real pivot $x$ and any $y\in\mathbb C^2$
distinct from $x$. Neither needs to belong to $P$. If $k(r,s)$
counts unordered bases in $P$ with
$(F_x(a,b),F_y(a,b))=(r,s)$, then
$$
                    \sum_{r,s} k(r,s)^2\ll n^{8/3}.             \tag{1}
$$
This includes equal entries. In particular any two fixed distinct
real pivots give $\gg n^{4/3}$ different signatures, by
Cauchy–Schwarz. Indeed at most $O(n)$ bases have zero determinant
at either pivot, by the line bound of general position.

**Theorem 2.** Fix two real points $X,Y$. For each of $M$
distinct ordered pairs of unordered bases $(ab,cd)$ on four
distinct points of $P$ suppose
$$
                       F_X(a,b)=F_Y(c,d).                     \tag{2}
$$
For an alternative ordered pair of complex pivots $(X',Y')$,
the number of these equations holding at that pair after
clearing denominators is

* $O(n^{8/3})$ if both pivots change,
* $O(n^{19/7})$ if exactly one changes.

Thus for $M>Cn^{19/7}$, with $C$ sufficiently large and absolute,
the solution is unique over $\mathbb C$ even for the cleared
equations. There are $\gg M/n^2$ certificates of uniqueness,
each using five records on 20 points, all these prescribed
point sets disjoint. The coordinates of the solution are in the
field generated over $\mathbb Q$ by each certificate's points.

We use the [second derivative argument for two pivots](two-pivot-jets.md),
called J below. The new issue is that an exceptional polynomial
in three endpoints could vanish on most triples when the input
has many points on low-degree curves. We treat separately bases
on two distinct supporting curves, bases on a single curve, and
bases with only one endpoint on a supporting curve. These
statements impose no hypothesis on the size of a rainbow subset.

## 1. Distinct supporting curves

Call an absolutely irreducible plane curve **eligible** if it
has a real arc and is neither a line nor a circle. Its degree
will be bounded by a fixed constant. An eligible curve is
contained in no complex line or complex circle. Indeed an
irreducible complex circle with a real arc has real coefficients
after the quadratic part is normalized to $Q$, by uniqueness
through three noncollinear real points. A zero squared radius
would give a pair of complex lines.

**Lemma.** Let $\Gamma,\Delta$ be different eligible curves.
For distinct complex pivots $u,v$ with $Q(u-v)\ne0$, the map
$$
    \Gamma\times\Delta\longrightarrow\mathbb C^2,\qquad
    (a,b)\longmapsto (F_u(a,b), F_v(a,b))                      \tag{3}
$$
on the determinant open set is dominant and generically finite.

Consider the pencil of circles through $u,v$. Their centers
are $o=(u+v)/2+tJ_0(u-v)$, where $J_0$ is counterclockwise
rotation by a right angle. The squared radius is
$Q(u-v)(1/4+t^2)$ and is nonconstant. For generic $a$ on
$\Gamma$ the circle through $u,v,a$ defines $t$ rationally,
since $a$ misses the line $uv$. This parameter is nonconstant
on the curve, which is not contained in any one member.
The same holds for $\Delta$. Both images contain cofinite
sets by constructibility. Thus at a generic common $t$ take
$a$ on $\Gamma$ and $b$ on $\Delta$ in this circle. We can
use points different from $u,v$ and from each other by
excluding the finite intersection of the supporting curves
and restricting to the open sets just used. The circle is
an irreducible conic for these $t$, so the required determinants
do not vanish. This produces a dense set in the diagonal of
the target of (3).

If the image closure were a curve, it would therefore be the
diagonal by irreducibility. But $F_u=F_v$ cannot hold identically
on this product. Normalize $u,v$ to $(0,0),(1,0)$ by a complex
similarity, possible since $Q(u-v)\ne0$. Such a map scales both
entries by the same nonzero factor. In isotropic coordinates
$(z,w)=(p_1+\mathrm i p_2,p_1-\mathrm i p_2)$ for points $p$,
put
$$
  T_i=\frac{(z_a-i)(w_b-i)}{(z_b-i)(w_a-i)},\qquad i=0,1 .
$$
Here the index $i$ is real. At a generic pair all factors are
nonzero, and the entry at $(i,0)$ equals
$-4Q(a-b)T_i/(T_i-1)^2$. Equality implies either $T_0=T_1$
or $T_0T_1=1$. The respective alternatives say that the
following functions agree at the two independent points.
$$
           \frac{z(w-1)}{w(z-1)},\qquad
           \frac{z(z-1)}{w(w-1)} .                           \tag{4}
$$
One alternative must hold identically by irreducibility.
It makes the corresponding function constant with the same
value on both curves. A level after clearing is a nonzero
polynomial of degree at most two and cannot contain two
different nonlinear irreducible curves. This proves dominance
and thus generic finiteness by dimension.

If $Q(x-y)\ne0$ take $u=x,v=y$. If $Q(x-y)=0$, then $y$
is nonreal and we take $u=y,v=\overline y$. This time
$Q(u-v)=-4Q(\operatorname{Im} y)\ne0$. In both cases use
the **full** map with coordinates $F_x,F_y,F_{\overline y}$,
on the open set where all three are defined. Equality of
original signatures $(r,s)$ on real bases forces equality of
the full values $(r,s,\overline s)$ by conjugation.

The full map has bounded fiber size except at boundedly
many values. Indeed on the smooth loci differentiate (3) in
the tangent directions given by the rotated gradients of the
two curve equations. The determinant of the two derivatives
is nonzero generically by the lemma and characteristic zero.
After clearing denominators this gives a bounded-degree proper
cut of the surface. Every positive-dimensional fiber of the
full map has a curve in this cut or in the singular locus.
The latter is covered by the products of either curve with
singular points of the other. There are boundedly many
curve components in this union by Bézout, and each can account
for at most one constant full value on the open set.
Zero-dimensional fibers have bounded size by the same degree
bound. All constants here depend only on the two degrees.

For $m$ input points on $\Gamma$ and $l$ on $\Delta$, let
$k_{\Gamma,\Delta}$ count original signatures of bases
with one endpoint in each of these sets. We have
$$
                    \|k_{\Gamma,\Delta}\|_2^2\ll ml .          \tag{5}
$$
Indeed the nonexceptional values give bounded multiplicities.
At each exceptional full value the fixed real entry at $x$
allows $O(\min(m,l))$ bases. Given one endpoint and a squared
diameter, there are at most two circles through $x$ and that
endpoint, each containing at most two further points of $P$.

## 2. Decomposition of the points

Fix a large absolute degree $D_0$ as specified below. While
an eligible curve of degree at most $D_0$ contains at least
$n^{2/3}$ remaining points, remove all remaining points on it
as a block. This gives $N\le n^{1/3}$ blocks of sizes $m_i$
on **distinct** supporting curves. Call the removed points
heavy, and the residue $L$ light. Each nonzero polynomial
of degree at most $D_0$ has $O_{D_0}(n^{2/3})$ zeros in $L$.
Indeed a component with no real arc has boundedly many real
points by Bézout with its conjugate, or by the singular point
bound for a real component. Lines and circles have bounded
population, and the other components were tested in the
removal rule.

We bound the $\ell^2$ norm of the signature multiplicity
vector by $O(n^{4/3})$, adding bounds for subfamilies by
the triangle inequality. Bases with both endpoints light
are covered by J Theorem 1 on $L$, taking $D_0$ at least its
degree bound. For heavy endpoints in different blocks, (5)
gives the total norm bound
$$
        O\left(\left(\sum_i\sqrt{m_i}\right)^2\right)
                    \ll N n\le n^{4/3}.
$$
For endpoints in one block the squared norm is at most the
energy at the single real pivot $x$, since the two entries
refine the first one. By [the fixed-pivot estimate on curves](one-pivot-components.md)
this costs $O_{D_0}(m_i^{8/3})$ per block, uniformly even
when $x$ lies on the curve. Summing the norms costs
$O_{D_0}(\sum_i m_i^{4/3})=O_{D_0}(n^{4/3})$.

## 3. Bases with one light endpoint

If $y$ is nonreal, write the two bases in each comparison as
$ab,cd$ with $b,d$ light. Use [J §6](two-pivot-jets.md#6-a-nonreal-second-pivot).
Outside $O(n)$ pairs $a,c$, a matching $b$ satisfies a nonzero
bounded-degree polynomial in $b$, so there are $O(n^{2/3})$
choices. There are then at most four choices of $d$ using $x$.
This costs $O(n^{8/3})$ comparisons including the $O(n^2)$
from excluded pairs, as needed for the squared norm.

For real $y$ order the bases instead with $a,c$ light and
$b,d$ heavy. Entries $r=s$ cost $O(n^{8/3})$ comparisons.
For each heavy $b$ outside the line $xy$, the equality of
the entries is a nonzero polynomial condition on $a$ after
clearing, by [J §1](two-pivot-jets.md#1-exceptional-sets-and-equal-entries).
This bounds the number of such bases by $O(n^{5/3})$ and
each permits $O(n)$ partners. The at most two $b$ on the
line also fit this bound.

For $r\ne s$, recall the exact form of the exceptions in
[J §§2–5](two-pivot-jets.md#2-the-real-incidence-problem).
Up to $O(n^2)$ comparisons for the equal-distance tests,
the number of comparisons **outside** the zero set of a
nonzero bounded-degree polynomial
$$
                               H(a,c,b)                        \tag{6}
$$
is $O(n^{8/3})$ independently of any curve population.
Indeed the exceptional parameter sets of J §5 project to
proper hypersurfaces in these three endpoints by J §3.
Multiply their equations, pulling back the normalization of
the pivots, to form $H$. The partition and isolated intersection
count of J §2 applies to the remaining incidences alone.
In particular it applies unchanged to any restriction of the
endpoint sets. The degree bound for $H$ is absolute.

Expand $H$ in $a,c$ and take a nonzero polynomial coefficient
$H_0(b)$. First consider the vector counting mixed bases with
$H_0(b)\ne0$. At each such $b$ the polynomial (6) is nonzero
in $a,c$. It has $O(n^{5/3})$ zeros in $L^2$ by the polynomial
count of J §1. With four choices of $d$ this gives
$O(n^{8/3})$ exceptional comparisons in this vector's
squared norm. It remains to bound the norm from heavy $b$
on $H_0=0$.

This last set is supported on only **boundedly many** eligible
curves of bounded degree, plus $O(1)$ points as in §2. The
latter give $O(n)$ bases. Use the triangle inequality over
these curves. Thus fix one such curve $\Gamma$ and count
comparisons with both $b,d$ on $\Gamma$ and both $a,c$
light. For an eligible real anchor $a$ let
$$
       C_a=\overline{\{(F_x(a,b),F_y(a,b)): b\in\Gamma\}}
$$
denote the complex Zariski closure, taking nonzero determinants
before closure. This is an irreducible curve of bounded degree
by taking the graph, inverting denominators, and applying
Bézout and linear projection. It is a curve because even
$F_x(a,b)$ cannot be constant on $\Gamma$. For a fixed value
the possible $b$ lie on a union of at most two complex circles,
possibly degenerate, by solving for the centers through $x,a$.

When $C_a\ne C_c$, Bézout gives $O(1)$ common entries and
therefore $O(1)$ choices of $b,d$ by the real two-circle
rule. For $C_a=C_c$ we claim that at fixed $c$ the possible
$a$ lie on a nonzero plane polynomial of bounded degree.
Choose once a real $b_0$ on $\Gamma$ off $xy$. The rational map
$$
              a\longmapsto (F_x(a,b_0),F_y(a,b_0))            \tag{7}
$$
is dominant. Indeed outside the two determinant lines and the
proper condition of equal entries it has finite fibers, by
choosing circles of two different radii through the respective
fixed pairs and intersecting them. This argument works over
$\mathbb C$ on the open set with nonzero entries, where each
circle is irreducible and the fixed pairs have nonzero squared
lengths. The open set is nonempty by the pole argument of J §1.
Thus substituting (7) in the equation of $C_c$ and clearing
gives a nonzero polynomial. Multiply by the two determinant
line equations to cover undefined evaluations as well. If
$C_a=C_c$, this polynomial vanishes at $a$ by the definition
of $C_a$.

Consequently only $O(n^{5/3})$ pairs $a,c$ can have $C_a=C_c$.
Choosing $b$ freely and then $d$ in at most four ways costs
$O(n^{8/3})$ comparisons. There is no sum here over the $N$
original heavy blocks. Only the bounded number of components
of $H_0$ occurs. In choosing $D_0$ include the degree bounds
in J, (6), and the last substitution. These bounds are fixed
before the decomposition, since the $\Gamma$ used in the
substitution has degree at most the absolute bound for $H_0$.
This completes the proof of (1).

## 4. One changed pivot and a list of levels

Let $X$ be real and $X'\ne X$ complex. For any list of at
most $n$ positive real numbers we claim that
$$
 \#\{ab:F_X(a,b)=F_{X'}(a,b)\text{ on the list}\}
                          \ll n^{12/7}.                        \tag{8}
$$

**The two possible loci.** For a point $p$ use the original
isotropic coordinates $(z_p,w_p)$. Positivity of the common
value ensures that each of $a,b$ differs from both pivots in
each coordinate. The same computation as for (4), now with
the original pivots, shows that at least one of the functions
$$
 \frac{(z-z_X)(w-w_{X'})}{(w-w_X)(z-z_{X'})},\qquad
 \frac{(z-z_X)(z-z_{X'})}{(w-w_X)(w-w_{X'})}                   \tag{9}
$$
has equal values at $a,b$. This computation does not need
$Q(X-X')\ne0$. Indeed the entry at either pivot $u$ uses
$T_u=(z_a-z_u)(w_b-w_u)/((z_b-z_u)(w_a-w_u))$ as in §1.
Neither $T_u$ equals one by the determinant condition.

A level of the first function is a complex circle, a line
or a degenerate circle after clearing. The equation is nonzero
since the pivots are distinct. These levels have $O(1)$ real
input points each by general position. The second function
partitions its input domain by levels of the form
$$
       (z-z_X)(z-z_{X'})-\lambda(w-w_X)(w-w_{X'})=0,
                     \qquad \lambda\ne0.
$$
This has nonsingular quadratic part. A reducible level is
supported on lines. An irreducible level with more than four
real points is proportional to its coefficient conjugate in
Cartesian coordinates by Bézout and has a real representative.
Its center, given by the unique zero of its gradient, is
$(X+X')/2$. This forces $X'$ real as well. The quadratic part
has trace zero, so the level is a nondegenerate rectangular
hyperbola with $X,X'$ opposite on it. Each of the two functions
in (9) is single valued on the points under consideration.
Hence all levels of bounded population together contribute
only $O(n)$ pairs. The populations $m$ of the remaining
hyperbolas sum to at most $n$, counting just the input points
in the domain of (9).

**Counting on each hyperbola.** For a level with $m$ input
points apply [the fixed-pivot list bound](pivot-lists.md)
with both sets equal to those points, $N=m$, $L\le n$
and pivot $X$. Its proof uses the coordinatewise analytic
alternative of Raz, Sharir and de Zeeuw and a count of
nearby comparisons. The hyperbola is irreducible of degree
two and has a real arc. It is neither a line nor a circle.
Thus the number of ordered pairs it contributes is
$$
          O\left((m^2 n)^{4/7}+m\sqrt n\right).
$$
Summing costs
$$
             O\left(n^{4/7}\sum m^{8/7}
                         +\sqrt n\sum m\right)=O(n^{12/7}).
$$
Together with the bounded populations this proves (8).

## 5. Counting alternative solutions

For any alternative pair, $O(n^2)$ records suffice to cover
the cases of zero alternative determinants. Indeed for any
fixed complex pivot at most $O(n)$ input bases lie on a line
with that pivot, even if it is itself in $P$. The opposite
base has $O(n)$ choices by the other true entry and the
two-circle rule.

Suppose first that both pivots change. The remaining records
match two signatures, at $(X,X')$ and $(Y,Y')$ respectively.
Cauchy–Schwarz and (1) give $O(n^{8/3})$ such records.

If only $X$ changes, let $a_r$ count the bases realizing
$F_X(a,b)=F_{X'}(a,b)=r$ and let $b_r$ count the bases
with $F_Y(c,d)=r$. Then $b_r=O(n)$ and $\sum b_r\le n^2$.
Order the $a_r$ decreasingly and pad by zeros. By (8) the
sum of the first $n$ counts is $O(n^{12/7})$. Their contribution
to $\sum a_r b_r$ is $O(n^{19/7})$ and every remaining $a_r$
is $O(n^{5/7})$, giving the same bound on the tail. The case
where only $Y$ changes is symmetric.

These uniform counts give the uniqueness and certificates in
Theorem 2 by [J §7](two-pivot-jets.md#7-unique-recovery-and-certificates).
Specifically, in each of five cuts forbid the records satisfied
at one alternative point per remaining component other than
the true singleton. There are at most $6^4$ such components
by Bézout and each alternative forbids $O(n^{19/7})$ records.
Every positive-dimensional component drops dimension in a cut
and every false isolated point disappears. Hence after four
cuts the fifth selects the unique solution. Forbidding previously
used prescribed vertices costs $O(n^2)$ records apiece, giving
the asserted packing for large enough $C$. Uniqueness over
$\mathbb C$ gives the field assertion by invariance under
automorphisms fixing the prescribed coordinates.

In particular the $n^{2.748}$ records at any pivot pair of
[all-fibers](all-fibers.md) suffice since $19/7<2.748$.
The conclusion concerns recovery of pivots from comparisons
of prescribed bases. It does not assert uniqueness in the
opposite direction or improve the unrestricted rainbow
threshold on its own.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
