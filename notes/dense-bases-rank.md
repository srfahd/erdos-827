# Eliminating a dense family of bases from the motion equations

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points, no three collinear and
no four concyclic. As in [the star rank bound](../star-rank.md),
let $J_P$ be the Jacobian of all equalities of squared circumradii
between disjoint triangles at $P$. Write $\pi_U$ for restriction
to the velocity coordinates of the vertices of $U$.

Use a set of $T$ distinct records $(e,z)$, where $e$ is an unordered
pair in $P$ and $z\in P\setminus e$. Call $e$ the base and $z$ the
pivot. The same triangle may appear with up to three different
pivots. Let $B$ be the number of used bases and $L$ the number
of radii of the records. Put
$$
       h_{zR}=\#\{e:(e,z)\text{ is a record of radius }R\},
       \qquad H=\sum_{z,R}h_{zR}^2 .
$$

**Theorem.** If $T\ge 10000 n(n+L)$, there is a nonempty
$U\subseteq P$ with
$$
       |U|\gg T/B,\qquad
       \dim\pi_U(\ker J_P)
           \ll \frac{(n+L)^2}{T^2}(H+B^2).                    \tag{1}
$$
The constants are absolute. This estimate uses no incidence
theorem. The restricted incidence estimate in §3 gives the
following consequence.

**Corollary.** Assume
$$
    T\ge n^{23/8-\theta},\qquad B\le n^{15/8+\theta},\qquad
    L\le n^{1+\theta},\qquad 0\le\theta\le 1/128 .
$$
For sufficiently large $n$ one can take
$$
 \begin{aligned}
       |U|&\gg n^{1-2\theta},\\
       \dim\pi_U(\ker J_P)
          &\le n^{1/16+5\theta+o(1)}
           \le |U|\,n^{-15/16+7\theta+o(1)} .                \tag{2}
 \end{aligned}
$$
The subpower losses are uniform in this interval. In particular
when $\theta=o(1)$ the relative exponent is $-15/16+o(1)$,
improving $-7/8$ by any fixed amount below $1/16$ for large $n$.
No rainbow hypothesis or lower bound on each individual
multiplicity is needed. The conclusion projects motions on $P$.
It does not bound the full motion space on the induced set $U$.

## 1. Five pivots on one base

Let $g_{ez}$ be the gradient row of the squared circumradius of
the triangle on $e,z$. A side and a radius allow at most two
triangles by the two possible circles and general position.
Consequently at most $n$ distinct triangles of a given radius
contain a specified vertex.

Discard radii with at most $20n$ records, costing at most $20nL$.
For each retained radius the original records represent more
than $6n$ distinct triangles. Any two of them have a third one
of this radius disjoint from both. Thus for $v\in\ker J_P$
all their gradient evaluations are equal, by comparing both
with that third triangle. Denote the common scalar by $\tau_R$.
It is a linear function of $v$ and can be treated as an extra
unknown in equations $g_{ez}v-\tau_R=0$.

Also discard records with $h_{zR}>8H/T$, costing at most $T/8$,
and those with a right angle at $z$, costing at most $B$ by
the circle with diameter $e$. Finally discard all bases with
fewer than $T/(4B)$ records left. This costs at most $T/4$.
At least $T/2$ records remain, and each remaining base $e$
has $d_e\ge T/(4B)\ge 16$ of them.

For each such $e$ take all ordered five-tuples of remaining
records on it with pairwise distinct radii. There are at least
$(d_e/2)^5$ choices, since each previously chosen radius excludes
at most two records. Their pivots $z_i$ are distinct. Choose any
nonzero real vector $c=(c_i)_{i=1}^5$ satisfying
$$
                   \sum_i c_i(g_{ez_i})_e=0 ,
$$
where the subscript restricts to the four coordinates at the two
endpoints of $e$. There are only four equations. Use the resulting
row
$$
        \sum_{i=1}^5 c_i
                \big((g_{ez_i})_{z_i}v_{z_i}-\tau_{R_i}\big)=0
                                                               \tag{3}
$$
with weight $d_e^{-4}$. It holds for every motion with its
associated $\tau_R$. We use separate blocks for all vertices
(size two) and radii (size one). A row uses a block if its entry
there is nonzero.

By [the gradient calculation](../motion-rank.md#1-choosing-usable-rows)
the pivot gradient vanishes only at a right angle and otherwise
is parallel to the radius vector there. Thus for each nonzero
$c_i$ both corresponding blocks of (3) are used. They receive
no other terms in that row. In particular every row uses a
vertex and has at most ten blocks in its support.

The total weight of rows is at least $T/64$. Each record belongs
to tuples of weight at most five, by fixing its position and
choosing the four others. Each pivot is therefore used with
weight at most $5B$. At any pivot, rows whose block is parallel
to a prescribed direction have weight at most $5n$. Indeed
fixing one base endpoint fixes at most one center on the
prescribed line through the pivot by the perpendicular bisector.
That center allows at most one further endpoint.

For any two distinct blocks the weight of rows using both is
$$
                     O\big((H+B^2)/T\big).                    \tag{4}
$$
Two blocks from the same record must be its pivot and radius.
These cost at most $5\cdot 8H/T$. For different records on
the same base, each specified block allows at most two records
on that base. Fixing both records and both slots leaves at
most $d_e^3$ choices, giving $O(1/d_e)$ weight per base.
Summing and using $d_e\ge T/(4B)$ proves (4).

## 2. Balancing the vertex and radius columns

Repeatedly delete blocks with remaining incident weight below
$D=T/(256(n+L))$, deleting their incident rows as well. This
costs at most $T/256$, so weight at least $3T/256$ survives.
Write $U$ for the remaining vertices. Every surviving row uses
a vertex, and the bound $5B$ per vertex gives $|U|\gg T/B$.

Multiply the weights by a common integer $q$ clearing denominators
and take that many copies of each row. At each surviving block
$x$ of size $b_x$ choose $k=\lfloor qD/4\rfloor$ disjoint groups
of $b_x$ incident rows whose entries there are independent.
For a scalar block take singletons. For a vertex choose pairs
greedily, since at least $qD/2$ copies remain at each choice
and a direction has weight in copies at most $5qn<qD/4$.
Make the choices separately at each block, using a fresh copy
for each selection of a row at a different block. Restrict
to the surviving blocks and denote the selected matrix by $A$.
Each original copy is selected at most ten times, so two
distinct blocks occur together in at most
$$
                    t=O\big(q(H+B^2)/T\big)
$$
rows of $A$. Every motion on $P$ extends by its $\tau_R$ values
to a solution on these blocks, since surviving rows use only
surviving blocks. In particular $\dim\pi_U(\ker J_P)\le\dim\ker A$.

Here are the details of the [block balancing argument](../star-rank.md#2-selecting-rows-and-bounding-rank)
with both block sizes. For invertible real $b_x$-by-$b_x$
matrices $C_x$ minimize
$$
  \Phi=\sum_i\log d_i-2k\sum_x\log|\det C_x|,\qquad
  d_i=\sum_x\|A_{ix}C_x\|^2 .
$$
The infimum is finite. For each selected group at $x$ the
product of its $d_i$ is at least a fixed positive multiple
of $(\det C_x)^2$ by the determinant inequality, and every row
belongs to just one assigned group. Along a minimizing sequence
take a subsequential limit $F$ of the matrices with blocks
$A_{ix}C_x/\sqrt{d_i}$. It keeps unit row norms and all zero
blocks, and has rank at most that of $A$ by continuity of minors.
Varying $C_x$ alone by right multiplication by $\exp(sZ)$
for symmetric $Z$ gives a limiting change in $\Phi$ of
$$
 \sum_i\log(1-\|F_{ix}\|^2+\|F_{ix}\exp(sZ)\|^2)
                  -2ks\,\operatorname{tr}Z .
$$
This is nonnegative for each $s$ and zero at zero. Differentiating
there gives $(F^{\mathsf T}F)_{xx}=kI_{b_x}$.

Put $G=F^{\mathsf T}F$. By Cauchy–Schwarz on the at most $t$
terms of each off-diagonal block,
$$
 \begin{aligned}
 k^2\dim\ker A
    &\le k^2\dim\ker F\le \|G-kI\|_F^2\\
    &\le t\sum_i\left(\sum_x\|F_{ix}\|^2\right)^2
      = t k\sum_x b_x .
 \end{aligned}
$$
The second inequality uses the action of $G-kI$ on $\ker F$.
Since $\sum_x b_x\le 2n+L$ and $k\gg qD$, this proves (1).

## 3. Pinned energy restricted to the used bases

Under the size bounds of the corollary we claim
$$
                          H\le n^{61/16+\theta+o(1)}.         \tag{5}
$$
We use [the shorter harmonic threshold proof](../harmonic-threshold.md#5-a-shorter-route-to-a-slightly-weaker-exponent),
with partition degree $O(D_0)$ for $D_0=\lceil n^{5/16}\rceil$.
Partition arbitrarily close generic copies of the anchors,
preserving strict disk tests representing all original disk
and half-plane traces. Keep the original incidences and pivots.
As in that proof there are $O(D_0^2)$ wall anchors and
$O(D_0^2)$ open chambers of occupancy at most
$M=O(n/D_0^2)=O(n^{3/8})$. Records touching a wall anchor
in the base cost $O(n^3D_0^2)$ in pinned energy, using at most
$O(n^2D_0^2)$ such records and $h_{zR}\le n$.

Orient each base once. Group the remaining records by $z,R$
and the ordered chambers of the base. Each closed disk splits
$O(D_0)$ chambers, by the circle crossing argument on the
strict representatives. Thus [the center sweep, §2](../center-sweep.md#2-a-sweep-with-a-local-exception-rule)
gives $O(D_0^3)$ groups per $z,R$. By Cauchy–Schwarz it
suffices to bound the sum of squared group sizes by
$n^{23/8+\theta+o(1)}$. Terms sharing a base endpoint cost
$O(T)\le O(nB)$ by the two-circle rule.

For the other terms write the ordered bases as $ab,cd$.
Both are used bases, and $a,c$ and $b,d$ respectively lie
in common chambers. The number of available ordered
quadruples is at most
$$
                     BM^2\ll n^{21/8+\theta}.
$$
The pivot lies on the comparison
$Q_aQ_b\ell_{cd}^2-Q_cQ_d\ell_{ab}^2=0$, with $Q_a$ squared
distance to $a$ and $\ell_{ab}$ signed distance to the base
line. For absolutely irreducible sextics the multiplicity
is bounded since the four endpoints are singular. Their
coefficient points belong to the fixed variety of dimension
at most eight described in [harmonic threshold, §2](../harmonic-threshold.md#2-grouping-by-pivot).
Use [the harmonic incidence bound](../harmonic-incidence.md)
with $r=n$ and upper bound $w\asymp n^{21/8+\theta}$,
in its range $r^{980/503}\le w\le r^8$. The exponent is
$$
 \frac{280}{761}+\frac{726}{761}(21/8+\theta)
        =\frac{23}{8}-\frac{17}{6088}+\frac{726}{761}\theta
        \le \frac{23}{8}+\theta .
$$

For clarity, two terms of [the proper-factor estimate](../proper-factors.md#4-counting-the-comparisons)
must use the restriction to our bases. Add wall anchors as
singleton parts for this estimate.

* In the line cases, after reordering endpoints as in
  [proper factors, §1](../proper-factors.md#1-line-components),
  $a,c$ lie on the line and $b,d$ are reflections. The
  midpoint of $ac$ is the projection of $b$ onto the line.
  Thus $|b-c|=|b-a|$, giving at most three choices of $c$
  per used $ab$, and then $d$ is fixed. Even counting all
  pivots costs $O(nB)$.
* For the nonlinear absolutely irreducible real components
  with more than $10\sqrt n$ input points in the remaining
  exceptional comparisons, §4 of that proof gives total
  population $O(n)$ over the distinct curves. Each component
  contains one entire base, and fixing that base and the
  component leaves boundedly many partner bases. Since
  either base belongs to our set of $B$ choices, a component
  with $u$ points costs $O(Bu)$. The total is $O(nB)$.

The remaining costs in that proof are
$O(n^{5/2}M+n^2M^2)=O(n^{23/8})$. This completes the group
bound. Multiplying by $D_0^3$ and adding the wall contribution
with a constant factor proves (5).

Finally $B^2\le n^{15/4+2\theta}\le n^{61/16+\theta}$.
Substituting (5) in (1) gives $n^{1/16+5\theta+o(1)}$.
The lower bound $|U|\gg T/B$ gives the relative version in (2).
The incidence input enters only in this application of (1).

## 4. A version without the harmonic incidence bound

For $\theta=o(1)$ one can still save $13/544-o(1)$ over the
relative exponent $-7/8$ using [the Sharir–Zahl bound as stated
in the comparison estimate, §3](../incidences.md#3-incidences-with-repeated-components).
Use partition exponent $177/544$ in §3. This gives
$M=O(n^{95/272})$ and $w\le BM^2\le n^{175/68+o(1)}$ available
quadruples, writing $w$ for their number. The absolutely
irreducible sextics cost at most
$$
      n^{o(1)}\big(n^{4/9}w^{17/18}+n^{2/3}w^{2/3}+n+w\big)
          \le n^{23/8+o(1)} ,
$$
since $4/9+(17/18)(175/68)=23/8$. The proper-factor costs
in §3 only decrease in their dependence on $M$. The resulting
pinned exponent is $23/8+3(177/544)=2095/544$, up to $o(1)$.
By (1) the absolute dimension exponent is at most $55/544+o(1)$,
and the relative one is at most $-489/544+o(1)$.

One can also avoid the proper-factor classification in this
version. Use the multiplicity table of [the comparison estimate,
§2](../incidences.md#2-multiplicity-and-dimension) for all
nonlinear, noncircular absolutely irreducible real components.
Lines, circles and real irreducible factors splitting over
$\mathbb C$ cost $O(w)$ by general position and Bézout. Curves
with at most $n^{41/136}$ points cost $O(w n^{41/136})$,
within the desired group bound. Above $10\sqrt n$ the total
population is $O(n)$ as in §3. For each curve any fixed first
base has boundedly many partners by the fixed-base argument
of the same §2, giving cost $O(nB)$.

In the intervening dyadic ranges $[u,2u)$ the table gives
family dimension $s$ and multiplicity $O(u^j)$ with
$(s,j)=(8,0),(6,1),(5,2)$. Put $q_s=(5s-4)/2$. The
Sharir–Zahl estimate there bounds the number of distinct curves
in a range by
$$
          n^{o(1)}(n^s u^{-q_s}+n^2u^{-3}+n/u).
$$
Multiply by $O(u^{1+j})$. The first exponents are at most
$s-(q_s-1-j)41/136$, respectively $23/8,365/136,745/272$.
The other two terms cost at most $O(n^2)$ before subpower
losses, since $j\le2$ and $u\le10\sqrt n$. This gives the
same $n^{23/8+o(1)}$ group bound after summation.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
