# Reusing the endpoint partitions for two simultaneous equalities

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ have $n$ points in general position in the real plane.
For distinct unordered bases $e,f$ (pairs of distinct points),
let $d(e,f)$ count the pivots $x\in P$ outside both bases with
$R_x(e)=R_x(f)$, where $R_x(ab)$ is the circumradius of $xab$.
Put
$$
 d=2703/8747,\quad s=d/3,\quad \kappa=d-1/9,\quad
 Z=11/3+2\kappa=319811/78723.
$$
Write $\lesssim$ for a bound allowing a factor $n^\epsilon$
for each fixed $\epsilon>0$.

**Theorem.** Uniformly for arbitrary $P$ as above,
$$
    \sum_{e\cap f=\varnothing}d(e,f)(d(e,f)-1)\lesssim n^Z.
$$
Consequently one can retain $n^{152527/393615-o(1)}$ points on
which any two distinct bases have equal radii at at most one
pivot, even for bases sharing an endpoint.

The exponent for this selection rises from $8429/21780$ to
$(6-Z)/5=0.387503\ldots$. The result concerns simultaneous
agreements, a relaxation of the rainbow condition in
[Erdős 827](https://www.erdosproblems.com/827).
The general threshold estimate is unchanged.

We use [two pivots](paired-pivots.md), denoted by P2,
[the harmonic threshold proof](harmonic-threshold.md), denoted
by H, and [nested partitions](nested.md), denoted by N. The
first moment in P2 §4 was obtained separately at each level.
To use the sharper motion estimate we build the levels so that
the early endpoint partitions also serve for motion compatibility.
Points on their walls require a different argument.

## 1. Schedule

Fix a large integer $J$, followed by a much larger integer $M$.
Use a mesh $0=a_0<a_1<\cdots<a_{M+J}=\kappa$ dividing $[0,s]$
into $M$ equal steps and $[s,\kappa]$ into $J$ equal steps. Set
$$
 K_i=n^{a_i},\quad T_i=n^{a_i/(3\kappa)},\quad
 S=n^s,\quad D=n^d,\quad k=2^{\lceil (s/M)\log_2 n\rceil} .
$$
Make the two trees of P2 §3 on the actual points with nominal local
degrees $\lceil K_i/K_{i-1}\rceil$ for endpoints and
$\lceil T_i/T_{i-1}\rceil$ for pivots. Round the first $M$ endpoint degrees up to $k$ so
the halving procedure of N §5 ends at degree one. Thus endpoint parts
include open chambers, singular singletons and consecutive pieces
of regular wall arcs. The two-entry occupation estimate of P2
§3 applies at every step. Constants may depend on $M,J$.
In all exponents below $O(1/J+J/M)$ denotes a loss bounded by
an absolute constant times this expression. We may first choose
$J$ and then $M$ to make it arbitrarily small. All applications
of incidence estimates allow a further arbitrarily small loss.

Let $I_i$ be the sum of $d(e,f)$ over matched bases at level
$i$ as in P2 §4, including identical bases by the convention
$d(e,e)=n-2$. Match the two first endpoints in one part and the
two second endpoints in another, counting ordered bases. We need
$$
        T_i K_i^2 I_i\lesssim n^{Z+O(1/J+J/M)} .               \tag{1}
$$
For $a_i<3/20$ use P2 §4 directly. With $d_0=901/2904$ the
exponent on the left is at most
$$
   3+3d_0+(1/(3\kappa)-1)\cdot 3/20 < Z.
$$
That proof needs only the numbers and capacities of the parts.
For larger $a_i$ we will show
$$
                 I_i\lesssim n^{3+3d+O(J/M)}/K_i^3.            \tag{2}
$$
This suffices since $3+3d+1/3-\kappa=Z$ and $1/(3\kappa)>1$.

## 2. At least one part comes from a wall

Call a level-$i$ endpoint part a wall part if its history
includes any step on a wall. It is contained in a singleton or
in a regular arc of one polynomial of degree at most
$O(n^{1/J})$. Order it along that arc, making one cut on a loop.
Any consecutive subdivision then has at most $O(n^{1/J})$
blocks split by a closed disk or half-plane, by Bézout. If the
circle or line contains the entire arc there is no split.
A smooth connected wall arc lies on just one irreducible
component, since intersections of factors are singular.

Set $K=K_i$, $a=a_i$, $L=n^{5/16}/K$. For one wall part and
one other part, subdivide all wall parts into $O(L^{4/3})$
consecutive subparts of capacity $O(n/(K^2L^{4/3}))$ each.
Subdivide the other parts by P2 §3 at degree $\lceil L^{4/3}\rceil$,
giving $O(L^{8/3})$ subparts per part of capacity
$O(n/(K^2L^{8/3}))$. The latter subdivision has $O(L^{4/3})$
splits per disk or half-plane within each parent. Indeed the
boundary crosses that many open chambers and meets the wall in
that many points unless contained in it. In case of containment
other components meet the boundary only at singular points,
which are singletons.

For each fixed pivot, radius and ordered pair of original parts,
the [center sweep, §2](center-sweep.md) bounds the number of
realized pairs of subparts by
$$
 O(L^{4/3}L^{4/3}+L^{8/3}n^{1/J}).
$$
In fact the two lists of intervals have sizes $O(L^{4/3})$ and
$O(L^{8/3})$, and depths $O(n^{1/J})$ and $O(L^{4/3})$.
Charge an intersection to the later left endpoint and use
the depth of the opposite list. With two wall parts use
$O(L^2)$ consecutive subparts of capacity $O(n/(K^2L^2))$
in each instead. The cost is $O(L^2 n^{1/J})$.

By Cauchy–Schwarz within each group the cost in $I_i$ is thus
at most $O(L^{8/3}n^{1/J})$ times the sum for bases matched
in the finer subdivisions, still restricted to the indicated
types. We bound that sum by $\lesssim n^3$. Shared endpoints
including identical bases cost $O(n^3)$ by the two-circle rule.
The largest subpart in either case has size at most
$$
 O(n/(K^2L^{4/3}))=O(n^{7/12-2a/3})=O(n^{29/60}),
$$
so [proper factors](proper-factors.md) cost $O(n^3)$ as well.
Use a separate partition for the two-wall calculation and
add unused points as singletons. The number of ordered
quadruples of the indicated types is at most
$$
 O(n^4/(K^4 L^4))=O(n^{11/4}),
$$
by choosing a first base and using the product of the two
capacities for its partner. Ordinary comparisons, i.e. absolutely
irreducible sextics, have bounded multiplicity and family dimension
at most eight by H §2. Estimate (2) of H therefore costs
$\lesssim n^3$ since $(280+726\cdot 11/4)/761<3$.
For sufficiently large $J$ this proves (2) for the wall cases,
since
$$
         (8/3)(5/16-a)+1/J<3(d-a)
                    \quad(3/20\le a\le\kappa).
$$

## 3. Two parts with open histories

Keep only level-$i$ endpoint parts with open histories throughout.
Use the same original points for pivots, allowing all of $P$.
Take generic copies of the retained endpoints as in H §2 and
N §§2–3, preserving **all** their open chambers so far. Finitely
many strict requirements and arbitrarily small perturbations
suffice. Add a last local partition on these copies at degree
$\lceil D/K\rceil$ in each retained part. Only this last
partition uses genericity to lose $O(D^2)$ points on its walls.
Their contribution before subdivision is $O(n^2D^2\cdot n/K^2)$
by the two-circle rule as in P2 §4, acceptable since $K\le D$.

For each pivot and ordered pair of retained original parts,
split the bases of each radius by their two final subparts
and by the sign of the signed reciprocal diameter from H §2.
There are $O((D/K)^3)$ groups for that radius by the sweep,
since the additional partition splits $O(D/K)$ subparts per
disk or half-plane in each original part. The copied positions
preserve strict representatives of all disk and half-plane
traces. Cauchy–Schwarz reduces (2) to bounding the sum for
these finer groups by $\lesssim n^{3+O(J/M)}$.

The full endpoint tree used here has degree product comparable
to $D$, final capacities $O(n/D^2)$ and $O(D^2)$ leaves.
It uses only open chambers on all retained paths. Hence H §§2–3
give the same bounds for shared endpoints, proper factors and
overlapping horizontal intervals. For the latter, any vertical
line meets $O(D)$ leaves in the sense required there, multiplying
the local crossing bounds. The matched pair and quadruple
budgets are respectively $O(N_1)$ and $O(W)$, with
$$
                     N_1=n^2/D^2,\qquad W=N_1^2 .
$$
We detail the change to the motion calculation for the other
ordinary comparisons.

### Uniform motion steps

Run the motion assignments of N §§3–5 at parameter $k$ for
each of the first $M$ steps. Their product $Q=k^M$ is comparable
to $S$. No motion step is needed in the subsequent at most $J+1$
position levels. Before a step with completed product $P'$, there
are $O((P')^4)$ compatible position and motion nodes by N (5),
because these initial levels have the same local position and
motion parameter. Compatibility only uses an initial lifted point
in its open chambers. Choose the motion endpoint tolerances after
making the copies and the final partition as in N §3.

Each motion node has an obstruction polynomial of degree at most
$b=O(k^{10})$ from N §4. A failed pair forces this polynomial to
meet **every** local position chamber containing both copies.
Indeed, in the limiting-polynomial proof of N §4, two copies
in the same component of the complement have a strictly feasible
sign. The finite tail choice there can be made for all such
pairs. Any one connected chamber missing the obstruction would
place the two copies in the same component.

For each compatible node pair there are $O((Q/P')^2)$ candidate
position descendants at depth $M$. From each such descendant
we count only the later children whose local open chambers meet
the obstruction. A nonzero polynomial of degree $b$ meets
$O(b l+b^2)$ open chambers of a partition of degree $l$, by
Bézout and the component bound, ignoring components in the
partition wall. Take $M$ large enough that
$10s/M<(\kappa-s)/J$ and $10s/M<d-\kappa$. Then $b=O(l)$
for every step after depth $M$, including the last. Multiplying
gives $O(b^{J+1}D/Q)$ possible final leaves per descendant
(using $b\ge1$). The failed mass at this step in one plane
is consequently at most
$$
 O\left((P')^4(Q/P')^2 b^{J+1}(D/Q)n^2/D^4\right)
 \ll N_1 n^{O(J/M)}(P'/S)^2 ,
$$
since $S^3=D$. This replaces N (6).

### Counting the pivot lists

The remaining summation of H §3 applies with the additional
factor $n^{O(J/M)}$. In detail, stop a product of assignments
at its first failure in either plane or after $M$ successes.
For a fixed stopping depth and loss indices of sum $v$ in the
completed steps, the pivot cutting argument of N §5 gives
$O(H_0^7)$ labels with lists of size $O(n/H_0)$,
where $H_0=P'2^{-v}$. The labels cover the signed equalities
apart from $O(M)$ exceptions per outcome by N §3. Summed with
weights these exceptions cost $O(MW)$. The crossing bound on
mass gives $O(W2^{-v})$ as in N §5. Taking its geometric mean
with the preceding failure estimate times $O(N_1)$, or the
trivial mass bound at full depth, gives at most
$$
          O(W n^{O(J/M)} E_0),\qquad
          E_0=2^{-v/2}(P'/S)^{1/6}.
$$
We have weakened the available exponent on $P'/S$, using
$P'\le Q\asymp S$. There are only $O_M((1+\log n)^M)$ schedules.

Pad curve weights to at least $WE_0/H_0^7$ per label.
These bounds are $\gg W/S^7$ as in H §3. Each label has
actual weight $O(W)$ and the padding is also $O(W)$.
Thus the same incidence range applies, with bounded total
weight per curve within a label. Writing $A=280/761$,
$B=726/761$, Hölder and H (2) give at most
$$
 \lesssim n^{O(J/M)}(n/H_0)^A H_0^{7(1-B)}(W E_0)^B
 \ll n^{3+O(J/M)}
$$
per schedule, using $A-7(1-B)=35/761$ and
$n^A W^B S^{-35/761}=n^3$. This completes (2).

## 4. Second moment and selection

We specify the changes to P2 §§5–6. Write $F_i$ for the sum of
$d_C(e,f)(d_C(e,f)-1)$ for ordinary comparisons matched at
level $i$, summed over pivot cells $C$ at the same level,
where $d_C$ counts agreeing pivots in $C$. All other comparisons
including identical bases cost $O(n^4/T_i^2)$ in summed squares
by P2 (5), since $T_i\le K_i^2$. With $t_i=T_i/T_{i-1}$,
$h_i=K_i/K_{i-1}$, P2 (6) gives
$$
 F_{i-1}\ll t_i\left(n^2+I_{i-1}
                     +h_i^2(n^4/T_i^2+F_i)\right).
$$
Indeed ordinary curves visit $O(t_i)$ child pivot parts unless
contained in the local wall, whose curves cost $O(t_i n^2)$.
After Cauchy–Schwarz in those parts the repeated pivot costs
the first moment. For distinct pivots, bases of a prescribed
signature use $O(h_i^2)$ products of endpoint children by
P2 §3, giving the second Cauchy–Schwarz step.

Up to constants the accumulated multiplier is $T_i K_i^2$.
Thus the repeated-pivot terms are acceptable by (1) and
$t_i\le n^{O(1/J)}$. The other error terms fit since
$n^4 K_i^2/T_i\le n^Z$ and $n^2 T_i K_i^2\le n^Z$.
At the last level $l=M+J$ we have $T_l=n^{1/3}$.
As in P2 §5 the terminal eight-mark estimate gives
$$
 F_l\ll I_l+T_l^2(n^{1/3})^8=I_l+n^{10/3}.
$$
The second term times $T_l K_l^2$ is $n^Z$. Sending the allowed
loss to zero proves the theorem's moment bound after adding
the nonordinary terms at level zero.

Finally apply P2 §6 to pass to a subset of size $\gg n$
on which pairs of bases sharing an endpoint contribute
$O(n^{13/4})$ in summed squares. For
$\theta=(6-Z)/5=152527/393615$ we have $4\theta<7/4$.
Sampling there at rate $p=n^{\theta-1-\delta}$ for any fixed
sufficiently small $\delta>0$ costs at most
$O(p^5 n^{13/4})+p^6 n^{Z+o(1)}=o(np)$ unwanted agreements
in expectation. Deleting one point per agreement proves
the selection assertion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
