# Repeated motions and distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $n_k$ be the least size forcing a $k$-subset of a planar point
set whose unordered triples have pairwise distinct circumradii,
as in [Erdős 827](https://erdosproblemaday.com/problem/827).
Write $h(n)$ for the minimum number of different radii on $n$
points, as in [Erdős 831](https://www.erdosproblems.com/831).
Throughout we assume that no three points are collinear and no
four lie on a circle.

**Theorem.** For an absolute constant $A$ we have

$$
 h(n)\gg n^{94/91}(\log(2n))^{-A},\qquad
 n_k=O(k^{455/94}(\log(2k))^{91(A-1)/94}).
$$

The exact algorithm of [the extension note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/filter.md) runs in
$\exp(O(k^{455/94}(\log(2k))^{91(A-1)/94}))$ bit operations.

Use the graph lemma with planar obstruction of degree $O(d^4)$
for a polynomial of degree $d$ in [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §1,
the projection and shooting arguments of [the path lemma](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/paths.md) §§1–3,
and the derivative bands, accuracy and comparison setup of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §§1–3.
This note supplies all changes needed to those inputs. The two endpoints move for one unit of time on independently
chosen paths. A product of two classes of paths can then certify
a single chamber in position and velocity space. We retain only
the pivots whose tests can change in that chamber, along with
a bounded number of exceptions for each comparison. This leaves
another product on which the argument can restart. Each round
uses new paths.

## Paths of duration one

Work in one oriented endpoint plane, with the same fine partition as in
[the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md). Write $D=\lceil\sqrt t\rceil$ and $N=n^2/D^2$.
A matched pair consists of two distinct anchor copies in the same open fine
chamber, in increasing order of their horizontal coordinate $u$. Give
any sublist nonnegative weights at most one per pair and let $a$ be
their sum, so $a=O(N)$. Fix a positional tolerance $\tau>0$.

For every $K\ge 2$ there is a partition of the region $c>0$ in
$(u,y,\alpha,c)$ by a polynomial of degree $O(K)$, and a fractional
assignment of all but $O(NK^8/D)$ weight, with these properties.

1. Each assigned fraction has a continuously differentiable motion
   $u\mapsto (u,g(u))$ in the fixed rectangle, with Lipschitz derivative,
   and a positive continuous clock density $c(u)=dt_{\mathrm{time}}/du$.
   Its ends are within $\tau$ of the pair, with the initial and final
   horizontal coordinates in the prescribed closed interval. The integral of
   $c$ over the motion is one.
2. The lift $(u,g,g',c)$ stays throughout in one open chamber, and each
   chamber receives at most $O(a/K^4)$ weight.

Indeed, for any nonzero polynomial $P(u,y,\alpha,c)$ of degree $O(K)$
project out $c$ using positive sectors as in [the path lemma](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/paths.md) §1. Discard factors
$c$, remove repetitions, include factors independent of $c$, the
leading and constant coefficients of the remaining factors, their
discriminants and pairwise resultants. The product is nonzero and of
degree $O(K^2)$. The graph lemma of [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §1 applied to this product
costs a planar obstruction of degree $O(K^8)$. In the proof of that
lemma the remaining real boundary arcs satisfy $B_y\ne0$ for the
squarefree boundary equation. Each arc therefore belongs to one
complex factor locally, and to the same factor throughout by
connectedness. This justifies using the complex component count
for these arcs. For sufficiently large
$D/K^8$, it meets $O(K^8D)$ fine chambers, each holding
$O(n^2/D^4)$ pairs. For bounded $D/K^8$ the exception estimate is
trivial. Thus except for weight $O(NK^8/D)$ a graph approximating both
endpoint heights strictly within the tolerance exists over the full
horizontal interval $[u_0,u_1]$, avoiding this projected wall.

On that graph all positive roots of the reduced product in $c$ are
simple in their respective factors and pairwise distinct. Their number
is constant, since no leading or constant coefficient vanishes. They are
continuous ordered sheets $c_1<\cdots<c_m$ by local simplicity. Append
$c_0=0$ and $c_{m+1}=M$ above all roots with
$M(u_1-u_0)>1$. Interpolate linearly between consecutive sheets using
a *constant* scalar parameter $r\in[0,m+1]$. The integral over the full
interval is continuous strictly increasing in $r$, from zero to a value
above one. If the solution of integral one is nonintegral, the chosen
density stays throughout one positive open sector. If it is integral,
take nearby larger nonintegral parameters. Truncate the horizontal
interval on the right when the integral reaches one. Its right endpoint
converges to $u_1$ by uniform convergence and positivity of the original
density. Take a sufficiently close approximation. The motion stays in
a single chamber by continuity and achieves the strict tolerance. Inverting
the time integral gives a continuously differentiable position on the
common time interval $[0,1]$.

For balance use exactly the equivariant fractional argument in [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §2,
in dimension four. More explicitly take a product of coefficient spheres
of dimensions $2^{i-1}$, $1\le i\le s$, where $2^s\asymp K^4$.
The degrees of the sphere polynomials are $O(2^{i/4})$ and $P$ is
their product. For a pair and sign vector the event that *some* motion
as above with endpoint error strictly below $\tau$ has lift in the
corresponding strict sign region is open, by fixing that compact lift.
Here the admissible class consists of all motions satisfying item 1,
independently of the projection or its coefficients. Use a metric on the
sphere product invariant under every coordinate antipode.
At every parameter such events cover pairs of total weight at least
$a-CNK^8/D$. Use distances to the complements, capped at one, with
the empty complement given distance one. By finiteness of the pairs
and compactness, one positive $\eta$ works uniformly so that pairs
with some distance at least $\eta$ have at least this weight. Divide
each distance by $\eta$, cap at one, and normalize per pair by the
maximum of one and the sum over its signs. The resulting fractions are
continuous and equivariant under each antipode. Guth's simultaneous zero
theorem applied to the nonconstant Fourier coefficients of the weighted
sums makes the mass equal among signs, at most $a/2^s$ each. Drop pairs
of total fraction less than one. For each retained fraction take one
witness motion and assign it to its chamber in $c>0$. There are $O(K^4)$
chambers, by including $c$ in the partition polynomial. This proves
both claims, including for weights on a sublist.

## Products give one pivot list

Use the notation of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md), with four orientations as there.
The two horizontal coordinates may be reflected independently so
that both advance from the first base to the second. Write $q$
for the number of pivots, either the $n$ anchors themselves or a
disjoint set whose points individually extend the anchors in general
position. Let $\Delta$ be the minimum horizontal gap of the original
anchors and take the generic copies preserving gaps at least $3\Delta/4$. Discard
overlapping horizontal intervals temporarily. On a product of two lifted
chambers the map

$$
 (u,y,\alpha,c;v,z,\beta,e)
 \longmapsto (u,y,\alpha;v,z,\beta;\rho=c/e)
$$

is continuous. It is the relative speed map for simultaneous motion on
$[0,1]$, because the horizontal velocities are $1/c,1/e$. For any
nonzero degree-$O(h)$ tangent partition polynomial $H$ in seven
variables as in [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §2, its pullback after clearing denominators
is nonzero of degree $O(h)$, since the map covers the whole positive
speed region. By Barone–Basu only $O(hK^7)$ products of the two sets of
four-dimensional chambers meet that wall when $1\le h\le K$. Indeed
their products are open chambers of the product polynomial, and in
dimension $j\le7$ the bound is $O(h^{8-j}K^j)$. Every remaining
product maps into just one open chamber of $H$ in $\rho>0$.

As in [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) take a pivot list of size $r$ and choose $H$ such that
each chamber meets the derivative band walls of at most $O(r/h)$
members of this list. For bounded $h$ we may just retain the whole
list with one label. If $r=0$ use the same one-label convention.
The wall test uses the same fixed uniform tolerance $\epsilon$ from
[the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §2 for all stages. There are $O(h^7)$ possible labels.

For each successful product and each pair of motions there, parameterize
both by the first horizontal coordinate (in its oriented axes).
The velocity becomes $(1,\alpha,\rho,\rho\beta)$. In the original axes
there is a horizontal gap at least $\Delta/2$ throughout, since both
horizontal intervals remain inside the original intervals on the copies.
The first horizontal length is at least $\Delta/2$ for sufficiently small
$\tau$. Use the same uniform accuracy choice as in [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §3,
allowing horizontal as well as vertical endpoint error. The derivative
calculation there uses only the gap, the length, the compact positions
and a velocity norm at least one. None depends on the clocks or on the
later partitions. Every pivot on the original absolutely irreducible
comparison sextic giving the signed equality therefore has a band witness
on the simultaneous lift, including the case of coincidence with a moving
endpoint. If a band wall misses the label's whole chamber, the membership
test has constant sign there. At one reference lift point of positive
gap in the chamber, at most 30 pivots of this sextic can be in the band
by [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §2. Hence all but 30 of its incident signed-equality pivots
from the current list are on the new list of at most $O(r/h)$ for the
label. A chamber containing no relevant lift needs no reference point.
This conclusion only uses one motion in this round. Another motion in
the next round can filter the new list independently.

## One round on a rectangle

Run the construction on a product $A\times B$ of weighted matched-pair
sublists. The weight of a product is the product of its one-plane weights,
each still at most one per pair. All pairs may be carried in the construction,
including those for which the horizontal intervals overlap or the sextic
is inadmissible. We use the pivot conclusion only on relevant quadruples.
Let $a,b$ be the two masses and let $M>0$ be a common lower bound for
them. The root can take $M\asymp N$ by Cauchy–Schwarz on the $O(D^2)$
fine chambers containing $n-O(D^2)$ copies with $D^2=o(n)$. The orientations fix a single ordering for every
pair. At the root all pairs carry unit weight. Set

$$
 T=DM/N,\qquad K=2^{\max(0,\lfloor(\log_2 T)/8\rfloor)} .
$$

When $K=1$, keep the rectangle with no change, $l=s=d=0$,
$k=h=1$ and $M'=M$.
Otherwise use the assignment in both coordinates at $k=K2^{-l}$
starting with $l=0$. Retain the product of the assigned masses for
processing at this $k$. If the two residual lists are $A_-,B_-$,
the remaining mass is the disjoint union in the weighted sense of
$A_-\times B$ and $(A\setminus A_-)\times B_-$. Treat these at
$l+1$ with the same original $K,M$, splitting repeatedly. At $k=1$
keep everything in one block on each side.

At retry $l$ there are at most $2^l$ rectangles, each with masses
at most $a,b$. For $l\ge1$ each has one side of mass at most
$O(N(2k)^8/D)=O(M2^{-8l})$, by the preceding failure. The total
product mass processed at retry $l$ is therefore $O(ab\,2^{-7l})$,
also for $l=0$.

Here and below the dyadic parameter $k$ in a round is local,
independent of the target subset size in the theorem.
For each retained product the two chamber decompositions are fixed.
Use the seven-dimensional partition on the current pivot list with
successive parameters $h=k2^{-s}$, $s=0,1,\ldots,\log_2 k$, stopping
for each product of chambers at the first successful label. Use the
trivial label when $h=1$. At $s\ge1$ every product still under
consideration met the preceding pulled-back wall. In a retry rectangle
of masses $a',b'$, at most $O(2h k^7)$ such products, each of mass
$O(a'b'/k^8)$, contribute. Over all rectangles the total for $l,s$
is thus $O(ab\,2^{-7l-s})$. Crucially, failure or success here is tested
on *whole products of chambers*. Each resulting child is still a rectangle.

In particular let $A_U,B_V$ be the assigned weights per chamber
and $A_+=\sum_U A_U$, $B_+=\sum_V B_V$. The identity

$$
 A\otimes B=A_-\otimes B+A_+\otimes B_-+
             \sum_{U,V} A_U\otimes B_V
$$

holds at each individual pair of pairs. Fractional allocations
to different chambers may overlap in their underlying supports.
The two residual terms are precisely the two retry rectangles.

Classify nonempty children further by the least integer $d\ge0$ such
that both masses are at least

$$
 M'=M k^{-4}2^{-d}.
$$

For $d\ge1$, one side has mass less than $2M k^{-4}2^{-d}$.
There are $O(k^4)$ chambers per side. Summing that small side first
and using the entire opposite mass gives at most $O(ab\,2^{-d})$ per
retry rectangle and $O(ab\,2^{l-d})$ altogether. This last estimate
is also trivial for $d=0$. Taking the geometric mean with the preceding
bound gives the following cost for one round, uniformly in all labels,
sizes and sublists.

$$
 O(ab\,2^{-3l-s/2-d/2}) .
$$

For a given current label and $h$ the same polynomial $H$ is used
for all rectangles with that pivot list. This ensures just $O(h^7)$
new pivot labels regardless of how many four-dimensional chambers
occurred. The next round uses $M'$ in place of $M$.

## Iteration and sextic incidences

Take $J=\lceil\log_2\log_2(2D)\rceil$ rounds, retaining the trivial
steps when needed. Fix a sequence of the three integer parameters
$l_i,s_i,d_i$ at each round. The values $M_i,k_i,h_i$ are
fixed along this sequence, since the initial $M$ is fixed.
Put

$$
 P=\prod_i h_i,\qquad z=\sum_i(l_i+s_i+d_i),\qquad W=n^4/t^2 .
$$

The product mass for that sequence is at most $C^J W 2^{-z/2}$.
Here and below $C$ may increase by an absolute factor. The number of
pivot labels is at most $C^J P^7$, and each list has at most
$C^J q/P$ pivots for $q$ initial pivots.

The scale bounds are

$$
 c D^{1/4}2^{-J-z}\ \le\ P\ \le\ C D^{1/4}.
$$

Indeed $T_{i+1}=T_i k_i^{-4}2^{-d_i}$ and $T_1\asymp D$.
As long as $T_i\ge1$ one has $k_i^4\le\sqrt{T_i}$, and after
$T_i<1$ all $k_i=1$. This proves the upper bound by telescoping
up to and including the last nontrivial step, omitting the final
factor $2^{-d_i}$ from that telescope. For the lower bound,

$$
 \log_2 T_{i+1}\le \tfrac12\log_2 T_i+4+4l_i
$$

when $T_i\ge1$, and the same inequality holds for $T_i<1$ as
then $T_{i+1}=T_i$. Hence
$\log_2 T_{J+1}\le O(1)+4J+4\sum_i l_i$.
The exact identity

$$
 4\log_2 P=\log_2 T_1-\log_2 T_{J+1}
              -\sum_i d_i-4\sum_i s_i
$$

now gives the lower bound.

To pass from fractional weights to incidences, each quadruple begins
with weight one, fully distributed among outcomes. At each step each
outcome is a rectangle, so the next splitting is valid and total mass
is preserved. For a fixed sequence and label let $w_j$ be the total
weight of relevant quadruples there. Each original sextic has bounded
multiplicity in quadruples, and each quadruple has weight at most one
after aggregating into this label. Incidence estimate (1) of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md)
therefore holds with $w_j$ padded to any admissible upper bound and
with an absolute constant factor. In detail the weighted sum is at most
a constant times the sum over the most incident $\lceil w_j\rceil$
distinct curves, since the total weight is $w_j$ and each individual
weight is bounded. Complete-band losses sum to $O(JW)$, since each
outcome loses at most $30J$ pivots per quadruple and total mass over
all outcomes is $O(W)$.

Use

$$
 n^{.641}\le t\le n^{.667},\quad n\le q\le n^{1.01},\quad
 n^{.91}\le r\le n^{1.02},\quad n^{2.0}\le w\le n^{2.8}.
$$

The sextic estimate (1) of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) remains valid over these wider
$r,w$ ranges by the same calculation as [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §4. In terms of
$a=\log_n r,b=\log_n w$ use $e=5b/36-a/9$ and
$v=4a/9+17b/18$. Then $e>0,v-b>0$,
$v-a-7e=(8a-b)/36>0$, $v-8e-a/2=(5a-b)/6>0$. All margins
are uniform and absorb logarithms in secondary terms.

For $z>(\log_2 n)/32$, summing all the weights gives at most
$C^J W n^{-1/128}$. Indeed retain $2^{-z/4}$ for summing the
three geometric series per round. Use the unfiltered sextic estimate
on this weight with $r=q$. It fits the target below since
$17/128>.667/8$. The $O(W/D)$ quadruples with overlapping
horizontal intervals also fit, padding if necessary. Indeed a
chamber containing a pair straddling a fixed horizontal coordinate
meets that vertical line. There are $O(D)$ such chambers containing
$O(N/D)$ pairs altogether. For overlap, one of the four endpoints
lies in the other interval.

For $z\le(\log_2 n)/32$, pad each $w_j$ to at least
$W2^{-z/2}/P^7$ and take $r=C^J q/P$. All these upper bounds
are in the stated ranges for sufficiently large $n$, since $C^J$
is polylogarithmic,

$$
 1-.667/8>.91,\qquad
 4-2(.667)-7(.667)/8-1/64>2.0.
$$

The total padded weight is at most $C^J W2^{-z/2}$. Hölder therefore
gives, for this sequence apart from complete bands, at most

$$
 C^J q^{4/9}W^{17/18}P^{-1/18}2^{-17z/36}\Lambda^{\kappa/3}
 \ll C_1^J q^{4/9}W^{17/18}D^{-1/72}2^{-5z/12}\Lambda^{\kappa/3}.
$$

Summing the geometric series per round and absorbing $O(JW)$ gives,
for some absolute $B$, the estimate

$$
 B_0=q^{4/9} n^{34/9} t^{-91/48}\Lambda^{B},\qquad \Lambda=\log(2n).
$$

Here $D^{-1/72}\asymp t^{-1/144}$ accounts for the change in
exponent, and all factors $C_1^J$ are powers of $\log(2n)$ up to absolute factors.

## Balance and transfer

For clarity we record the remaining steps of the proof.
For a list of $L$ positive radii, $T_X(L)$ counts ordered triangles
$xab$ with $x$ among the $q$ pivots $X$ and $a,b$ anchors, of radius
on the list. Write $T$ for $X$ the anchor set. The grouping by
pivot, cells of the endpoints, radius and sign in [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) §§3–4
gives, when $L\ge \sqrt t$,

$$
 T_X(L)\ll qnt+
 \sqrt{qLt^{3/2}\left(T_X(L)+B_0+Wu_0+n^{2.94}\right)}.
$$

Here the first term counts triples using copies on the fine
partition wall. The expression inside the parentheses bounds
the sum of squares in groups. The sextic contribution is $O(B_0)$
by the preceding argument. Shared endpoints cost $O(T_X(L))$
by the two-circle rule.

The smaller component estimate (2) of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) is valid down to
$u_0=n^{.289}$ by the same table as in [the extension note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/filter.md). The new first
exponents for $s=7,6,5$ are $7.07-14.5(.289)=2.8795$,
$6.06-11(.289)=2.881$ and $5.05-7.5(.289)=2.8825$,
all below $2.94$. The second column remains below $2.03$, and
the large-richness case is unchanged. The new upper bound on
$W$ is $n^{4-2(.641)}<n^{2.73}$.

Put $\gamma=94/91,\ A=72B/91,\ L_0=n^\gamma\Lambda^{-A}$.
Use (4) of [the original application](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/tangent.md) with this $B_0$ and $u_0=B_0/W$.
For $q=n$ and $n^{23/24}\Lambda^B\le L\le L_0$ take

$$
 t=n^{464/489} L^{-48/163}\Lambda^{48B/163}.
$$

Then $B_0=nLt^{3/2}$, yielding

$$
 T(L)\ll n^{395/163} L^{91/163}\Lambda^{72B/163}.
$$

The trivial $O(n^2L)$, $O(n^3)$ estimates extend this below and
above the range by matching at the endpoints. For general $q$ take

$$
 t=n^{256/273}q^{-80/273}\Lambda^{48B/91}.
$$

Now $B_0=qn^2$ and $T_X(L)\ll qnt^{3/4}\sqrt L$ as in [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §5.
Indeed use $T_X(L)\le qn^2$ inside the root when $L\ge\sqrt t$.
For smaller lists use $T_X(L)\ll qnL$ from the two-circle rule.
Across both choices the exponent of $t$, ignoring logs, ranges from
$175.2/273$ to $2/3$, and the exponent of $u_0$ lies between
$79/273$ and $.294$, by evaluating at the endpoints. Here
$79/273>.289$, $175.2/273>.641$ and $B_0\ge n^{2.94}$
for large $n$. The other conditions on $L$ and $n^2t$ are automatic
in the first balance.

Rearrangement as in [the multiscale note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/scales.md) §5 gives

$$
 O\left(n^{6-\gamma}\Lambda^A(q/n)^{71/91}\right)
$$

equal-radius ordered comparisons, using $91/163>1/2$ at low ranks.
More explicitly, with $J_0=qnt^{3/4}$ from the mixed bound,
multiplicity at rank $i$ there is $O(J_0/\sqrt i)$. For the
anchor list, divide the bound on $T(i)$ by $i$ up to $L_0$
and use $n^3/i$ above it. The sum of products is
$O(J_0 n^3/\sqrt{L_0})$, the estimate displayed above.
The same hypergraph density and algorithmic transfer in [the extension note](https://github.com/srfahd/erdos-827/blob/8c098a5deee515ce5adc9330a5c433fec608c735/filter.md) §§2–3
now give the claims since $0.209>\gamma/5$ and
$\gamma/(1-71/91)=47/10$. The distinct-radius estimate follows
by Cauchy–Schwarz.

This gives the exponent $455/94=4.84042553\ldots$ for the
threshold up to logarithmic factors. The exact order remains open.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
