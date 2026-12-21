# Simultaneous paths in a polynomial partition

**Fahd Afwallah · 21 December 2026 · Research note for review**

In each of two planes take at most $n$ points with distinct horizontal
coordinates in a bounded open axis-parallel rectangle. In each plane fix a nonzero
polynomial of degree at most $D$, the fine partition, with at most
$C n/D^2$ points in each chamber. A chamber is a connected component
of the complement of the zero set. Include the rectangle restriction
if desired, by adding its sides to the polynomial. A matched pair
consists of two points in one such open chamber, ordered by increasing
horizontal coordinate. Points on the wall are unused. Write $N=n^2/D^2$.
There are $O(N)$ matched pairs in each plane. Constants can depend on $C$.

Consider a nonzero polynomial $H$ of degree at most $h\ge2$ in
seven variables $(p,q,\rho)$ with $p=(u,y,\alpha)$ and $q=(v,z,\beta)$.
Use only $\rho>0$. A simultaneous path has lift

$$
p=(u,g(u),g'(u)),\qquad q=(v(u),j(v(u)),j'(v(u))),\qquad
\rho=v'(u)>0,
$$

with positions in the rectangles and continuously differentiable motions.
Its velocity in the two planes is $(1,\alpha,\rho,\rho\beta)$.

**Path lemma.** If $D\ge h^{126}$, all but $O(N^2/h)$ choices
of one matched pair in each plane admit simultaneous paths whose
initial and final positions approach the prescribed endpoints
arbitrarily closely, with the entire lift in a single chamber of
$\{H\ne0,\rho>0\}$ fixed for this choice of pairs.
There are $O(h^7)$ possible chambers. We may reflect the two horizontal
axes independently before applying the lemma.

We prove the lemma here. The application allows different points of a
single path to serve as mean-value witnesses for different functions.

## 1. Two partition facts

**Open projection.** For a nonzero real polynomial of degree at most
$d\ge2$, eliminate its last variable by factoring over the reals,
ignoring multiplicities. Multiply the factors independent of that
variable, the leading coefficients and discriminants of the remaining
factors, and the pairwise resultants of the latter. The product is
nonzero by primitivity, separability and distinctness. It has degree
$O(d^2)$, since the total degree of the factors is at most $d$ and
two degrees $a,b$ cost $O(ab)$ in a resultant. For positive root
sectors first remove any powers of the last variable and include
the remaining nonzero constant coefficients as well.

On any connected open set avoiding the projection wall the real
roots are globally ordered analytic sheets by simplicity and
local constancy of their number. The open sectors between them,
including the exterior sectors, are connected and project onto
the entire base. Repeating for $j$ variables costs $O_j(d^{2^j})$.
Over any open chamber of the final projection, successive open
sectors cover a dense subset of the cylinder, by induction since
at each step only finitely many heights per retained base point
are removed. Each sector at the last step projects all the way
onto the initial chamber. The original polynomial never vanishes
on these sectors. With positive heights the same statements
apply in the positive half-cylinder.

**Weighted partition.** In fixed dimension $m$, take a finite list
of nonzero polynomials of degree at most $d\ge 1$ with nonnegative
weights summing to at most one. For $K\ge d$ some nonzero polynomial
of degree $O_m(K)$ has the following property. For every open chamber,
the total weight of input polynomials vanishing somewhere in that
chamber is $O_m(d/K)$.

Here are details on degree dependence. We use
[Guth's simultaneous zero theorem, Theorem 1.2](https://arxiv.org/pdf/1410.8871#page=3)
on a product of spheres of dimensions $2^{i-1}$, $1\le i\le s$,
with $2^s\asymp K^m$. Realize each sphere as the unit sphere in a
linear space of polynomials of degree $O_m(2^{i/m})$, possible by
monomial count. Their product has degree $O_m(K)$. Each input
zero set of real dimension $e\le m-1$ meets
$O_m(d^{m-e}K^e)=O_m(d K^{m-1})$ chambers by
[Barone and Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3),
applied with one cutting polynomial and an upper degree bound
at least $d$. Empty sets need no accounting. This component estimate
also gives the chamber count in the path lemma by cutting the ambient
space with $\rho H$.

For each strict sign vector of the sphere polynomials and each input
zero set, the event of meeting that sign region is open on the
sphere product, by retaining a witness. Approximate its indicator
from below by the distance to the complement divided by $\eta>0$,
capped at one (one for the full space). Use a metric invariant under
coordinate antipodes. For each sign vector take the weighted sum of
these continuous functions. Each nonconstant Fourier coefficient
on the sign cube changes sign exactly under flips in its indexing
subset. Guth's theorem makes them all zero simultaneously. Thus all
sums are equal and bounded by $O_m(dK^{m-1}/2^s)$ by the preceding
component count. Along a convergent subsequence as $\eta\to0$, every
actual hit at the limit is counted fully eventually by openness.
The resulting bound for each sign region implies the chamber bound.

## 2. Steering a graph in one plane

For any nonzero polynomial $P(u,y,\alpha)$ of degree at most $d\ge2$
there is a nonzero planar polynomial of degree $O(d^5)$ with the
following property. For two points in one of its open chambers
inside the rectangle, with $u_0<u_1$, graphs on $[u_0,u_1]$ can
approximate their heights arbitrarily well while the entire lift
$(u,g,g')$ lies in one chamber of $P$. The derivative is Lipschitz.

Project out $\alpha$ as above and include the horizontal sides of the
rectangle, costing $O(d^2)$. Project out $y$ and include the vertical
sides, costing $O(d^4)$. Inside the rectangle we obtain strips

$$
u\in I,\qquad l(u)<y<b(u),\qquad
q_1(u,y)<\cdots<q_m(u,y),
$$

where $l,b$ are analytic boundary roots and the $q_i$ are the
analytic slope roots of the reduced factors of $P$, possibly none.
We further cut $I$ so that on any compact subinterval $J$ each of

$$
q_i(u,l(u)+e)-l'(u),\qquad q_i(u,b(u)-e)-b'(u)
$$

has constant sign for $u\in J$ and all sufficiently small $e>0$.
The sign may be zero.

Indeed, for each irreducible boundary factor $B(u,y)$ of degree
$a$ depending on $y$ and each irreducible slope factor $F$ of
degree $f$ depending on $\alpha$, expand in $e$

$$
 B_y^f F(u,y+e,-B_u/B_y).
$$

If all coefficients are divisible by $B$, the boundary derivative
agrees with a slope root throughout the thin shifted strip. The index
is fixed there by simplicity and connectedness. Otherwise take the
first coefficient not divisible by $B$ and cut at the real zeros
of its resultant with $B$ in $y$. This nonzero resultant has degree
$O(a^2 f)$ since the coefficient has degree $O(af)$. At boundary
heights over $J$ that coefficient is bounded away from zero and
$B_y\ne0$. For small positive or negative shifts the test therefore
never vanishes, uniformly on $J$. Continuity gives the claimed signs
for every root. These cuts work simultaneously on all boundary
branches, at total cost $O(d^5)$ since $\sum a=O(d^2)$ and
$\sum f\le d$. Multiply the two earlier projection polynomials,
rectangle sides and all new vertical cuts for the planar polynomial.

### Shooting in a strip

Fix the two endpoints $(u_0,y_0),(u_1,y_1)$ in this strip and put $J=[u_0,u_1]$. Choose $e>0$ small enough for all the sign tests just stated and so the endpoints lie strictly between $L=l+e$ and $U=b-e$, with $L<U$ throughout $J$. On this compact smaller strip all the root sheets are smooth with bounded first derivatives. Append two constant knots $q_0=-M$ and $q_{m+1}=M$ with $M$ larger than all the absolute root values, the absolute boundary derivatives and $|y_1-y_0|/(u_1-u_0)$.

For each $u$, construct a continuous strictly increasing interpolation in a scalar parameter $r\in[0,m+1]$ of the values $q_i(u,L(u))$ at the integer knots $i$. If $L'(u)$ lies strictly between knots $i,i+1$, insert it as the value at $i+1/2$. If equal to a knot no insertion is needed. The index is independent of $u$ by the stabilized signs. Use piecewise linear interpolation. Equivalently, on each parameter interval $[i,i+1]$ this prescribes an interpolation weight $w_L(u,r)$ for the upper of the two neighboring knots. It varies from 0 to 1 and is strictly increasing there. Define $w_U$ in exactly the same way using $U'$ and the upper boundary values. The knot differences are bounded below on the compact strip, so these weights are uniformly Lipschitz on each interval of parameters and in $u$.

For $L(u)\le y\le U(u)$ put $t=(y-L(u))/(U(u)-L(u))$ and $w=(1-t)w_L+t w_U$. Define the slope field on each parameter interval by

$$V(u,y,r)=(1-w)q_i(u,y)+wq_{i+1}(u,y).$$

Extend in $y$ outside the strip by clamping to $[L(u),U(u)]$. This gives a continuous bounded field, uniformly Lipschitz in $(u,y)$ on the clamped domain. At both boundaries, the signs of $V(u,L(u),r)-L'(u)$ and $V(u,U(u),r)-U'(u)$ are each constant in $u$ for fixed $r$. The two signs need not agree.

Solve $g'=V(u,g,r)$ from $(u_0,y_0)$. Existence, uniqueness and continuous dependence on $r$ hold on $J$. For $r=0,m+1$ the final heights are $y_0\mp M(u_1-u_0)$, bracketing $y_1$. Thus some $r$ reaches the required endpoint. Any solution with both endpoints strictly inside the smaller strip remains strictly inside. For instance, while $g<L$ the derivative of $g-L$ has the fixed sign prescribed at the lower boundary. A strictly positive sign prevents a first exit, a strictly negative sign prevents reentry, and for sign zero uniqueness prevents touching the boundary from the interior. The strict-sign cases also exclude touching without crossing by differentiability. The upper boundary is identical.

A noninteger $r$ gives a lift in one open sector. If the required parameter is an integer, approach it by nonintegers from just one side. The final heights converge to $y_1$, hence are strictly inside for all sufficiently late terms. The same no-exit argument applies. The lifts then lie in one fixed open sector. The bounded Lipschitz field on the compact strip also makes the derivative Lipschitz.

## 3. Synchronizing the graphs

Project $\rho$ out of $H$ using the positive-root version of §1.
Let $W(p,q)$ denote the resulting nonzero polynomial of degree $O(h^2)$.
Suppose the product of two compact graph lifts from §2 misses $W=0$.
Over their closed parameter rectangle $[u_0,u_1]\times[v_0,v_1]$
the positive speed roots are continuous, bounded and separated
from zero. They are uniformly Lipschitz in $v$ by the local analytic
sheets near the compact product and the Lipschitz lifts.

Append knots zero and $M$ exceeding all roots and
$(v_1-v_0)/(u_1-u_0)$. Interpolate linearly between successive
knots with a scalar parameter $r$ as before, clamping $v$ to its
interval in the coefficient functions. Shoot $v'=V(u,v,r)$ from
$v_0$ to reach $v_1$. The chosen parameter is positive and the
motion strictly increasing. If it is a root knot, approach from
below by nonintegers. Strict pointwise order of fields implies
strict order of final heights by scalar ODE comparison, so the
approximating endpoints stay below $v_1$ and tend to it. In all
cases the synchronized path lies within the two graphs with at
most an arbitrarily small extra endpoint error, by continuity of
the second graph. Its lift stays in one chamber of $H$ with
$\rho>0$ by connectedness.

## 4. Finding compatible graph lifts

Any polynomial $P$ of §2 with $d^5=O(D)$ costs at most
$O(Nd^5/D)$ exceptional matched pairs in its plane. Indeed its
planar polynomial meets $O(d^5D)$ fine chambers by Barone and Basu,
and each holds $O(n^2/D^4)$ pairs. The fine chambers untouched
by it lie in single planar chambers of §2. All constants are uniform
in the coefficients, including the sides of the rectangles.

Fix a positive endpoint tolerance $\tau$ for the individual graphs.
All lifts used below are compact and have the regularity of §2.
Call $p$ generic when $W(p,\cdot)$ is nonzero as a polynomial.
Such points form an open dense set.

### A finite set in the first plane's tangent space

For $K=C_0 h^{25}$, with a sufficiently large absolute constant
specified by the degree estimates below, there is a finite nonempty
set $A$ of generic $p$ with the following property, **simultaneously**
for every nonzero polynomial $P(p)$ of degree at most $K$.
All but $O(N K^5/D)=O(N/h)$ first matched pairs have a graph
within endpoint tolerance $\tau$ in an open chamber of $P$ meeting $A$.

To prove this, normalize the coefficients of $P$ to norm one. At any
point of this coefficient sphere choose one lift from §2 per successful
pair and join one point of each lift by a short segment to a generic
point inside its chamber. The finite union of compact lifts and
segments avoids the zero set. The choices persist on a neighbourhood
of this polynomial. Use a finite subcover of the sphere and retain all
the generic points chosen, adding one if necessary. No bound on the
size of this finite set is needed.

### Selection in the second plane

For any probability measure on $A$, apply the weighted partition of
§1 to the polynomials $W(p,\cdot)$ with these weights and parameter
$h$ times the degree bound $O(h^2)$. This gives a polynomial $P_B(q)$
of degree $O(h^3)$. For every chamber $C$ of $P_B$, the points of $A$
in conflict with $C$, meaning that $W(p,\cdot)$ vanishes somewhere
in $C$, have total mass $O(1/h)$.

Choose a graph within tolerance $\tau$ in one chamber of $P_B$
for each successful second matched pair, marking the remaining
$O(N h^{15}/D)=O(N/h)$ pairs. Call the partition with these choices
a strategy. Its cost at $p\in A$ is the number of marked pairs plus
the number of unmarked pairs assigned to chambers in conflict with
$p$. By summing over the pairs the mean cost is $O(N/h)$.

Only finitely many cost vectors are possible, since their coordinates
are integers bounded by the number of second pairs. Keep one strategy
for every attained vector, with the same uniform degree bound.
By finite minimax there is a probability distribution on these
strategies with expected cost $O(N/h)$ **at every point of $A$**.

### Projecting a strategy back to the first plane

For each retained strategy we construct a nonzero polynomial $R(p)$
of degree $O(h^{24})$. If $p_0\in A$ lies in its open chamber $U$,
every unmarked second pair whose assigned chamber does not conflict
with $p_0$ satisfies

$$
 W\ne0 \quad\text{on }U\times\{\text{points of its chosen lift}\}.
$$

Trim each chamber $C$ of $P_B$ to the open part where
$P_B(q)^2>e^2$ and $\|q\|<M_0$. Choose $e>0$ small and $M_0$
large so as to preserve all chosen lifts. If $P_B$ is constant, take $e<|P_B|$. Each trimmed closure
is compact in its original chamber, because it stays off the wall.
On such a nonempty closure, $|W(p_0,\cdot)|$ has positive minimum
whenever $p_0$ is not in conflict with $C$. Choose $\lambda>0$
below all these finitely many positive minima for $p_0\in A$,
avoiding an identically zero last factor in the following product.
Project the three coordinates of $q$ out of

$$
 P_B(P_B^2-e^2)(\|q\|^2-M_0^2)(W^2-\lambda^2)
$$

by §1. The result $R$ has degree $O((h^3)^8)=O(h^{24})$.
A zero on the stated product of $U$ with a lift would give a
nonempty open region over $U$ in the trimmed chamber with
$|W|<\lambda$. A full-projection open sector meets this region
by density. Throughout that sector all strict tests persist, and
its second coordinate stays in the same original chamber $C$ by
connectedness. The sector projects onto $p_0$, contradicting the
choice of $\lambda$.

### Final partition and count

Apply §1 to the polynomials $R$ with the minimax weights, using
parameter $h$ times their degree bound. The resulting polynomial
has degree $O(h^{25})$, fixing $C_0$ above independently of the
finite set or tolerances. For each successful first pair take its
lift in a chamber $V$ meeting $A$, with $p_0\in V\cap A$.
Strategies with an $R$ zero in $V$ have mass $O(1/h)$ and can
lose at most $O(N)$ second pairs each. For every other strategy
$V$ lies in a single chamber of $R$ and the cost at $p_0$ bounds
all unsuccessful second pairs by the product assertion. The total
expected number lost is $O(N/h)$. Choose a strategy separately
for each first pair with at most this many losses.

Including unsuccessful first pairs gives $O(N^2/h)$ exceptions.
Apply §3 to every successful product, allowing another $\tau$
of endpoint error. As $\tau$ tends to zero, pass to a subsequence
with the same successful products and same $H$ chamber for each,
possible by finiteness. This proves the path lemma.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
