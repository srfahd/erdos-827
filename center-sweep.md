# Sweeping the centers of circles through a point

**Fahd Afwallah · 22 December 2026 · Research note for review**

For $n$ planar points $P$, no three collinear and no four concyclic,
let $\alpha(P)$ be the largest size of a subset with pairwise
distinct circumradii on unordered triples. [Erdős 827](https://www.erdosproblems.com/827)
asks for the least $n_k$ guaranteeing $\alpha(P)\ge k$.

## 1. Statement

Partition $P$ into $B=\lceil n^b\rceil$ blocks of size at most
$Cn/B$, where $b=11/17$. One can instead take $b=37/59$ using the
extra incidence estimate in §3. Only this second choice depends
on the [four-mark estimate](four-threshold.md) under review.

A closed disk or closed half-plane *splits* a block if it contains
some but not all of its points. Let $H\ge 1$ bound the number of
blocks split by any closed disk. This also covers half-planes, by
slightly shifting their boundaries outwards and then approximating
by disks on the finite set. Put $G=BH$, and assume $G\le n$.

**Theorem.** With $m_R$ counting triangles of radius $R$ and
$m_{x,R}$ counting those containing $x$,
$$
 E'=\sum_{x,R}m_{x,R}^2\le n^{3+o(1)}G,\qquad
 E=\sum_R m_R^2\le n^{4+o(1)}G,\qquad
 \alpha(P)\ge (n^2/G)^{1/5} n^{-o(1)}.                         \tag{1}
$$
For $H\le n^h$ and $h<3/4-b$, the restricted upper exponent
is at most $5/(2-b-h)<4$, up to $o(1)$. For $b=11/17$ one can
take any $h<7/68$. With a bounded number of splits the resulting
exponents are $85/23$ and, with the extra input, $295/81$.

A sufficient test is an ordering with $O(H)$ changes between inside
and outside each disk. Use consecutive blocks, since each split
consumes a different change. The proof does not need a continuous
path through the points or a supporting algebraic curve.

## 2. A sweep with a local exception rule

Fix $x\in P$ and $R>0$. We count ordered block pairs supporting
a realization $R(xab)=R$. Ignore $a=x$ and all $a$ further
than $2R$ from $x$, and likewise for $b$. The centers in question
are $x+R(\cos t,\sin t)$. For an eligible $a$ with polar angle
$\phi_a$ about $x$ and $r_a=|a-x|$, put
$$
             t_a^\pm=\phi_a\pm\arccos(r_a/(2R)).
$$
The closed disk at time $t$ contains $a$ precisely between these
two times modulo $2\pi$. Its boundary contains $a$ exactly at the
two times, with coincidence allowed.

Cut the polar angles into four half-open quadrants, using real
representatives in $[0,2\pi)$. For each nonempty eligible part of
a block in a quadrant use two closed intervals, the span of its
minus times and the span of its plus times. Include translates by
$0,2\pi,-2\pi$ and restrict to $[0,2\pi]$. This gives at most
$24B$ intervals. A realized block pair gives two intervals
intersecting at the actual center time.

At time $t$ let $D_t$ be the closed radius-$R$ disk at that center
and $L_t$ the line through $x$ and the center. If $D_t$ and both
closed half-planes of $L_t$ each split at most $H$ blocks, the
interval depth at $t$ is $O(H)$.

Indeed, fix one quadrant, one translate and one sign.
Undo the translation to obtain a time $u$. If the time is an
actual endpoint at some point in a part, charge that part to a point
on the boundary of $D_t$. There are at most two such points other
than $x$. Otherwise there are two endpoint times strictly straddling
$u$. If the polar angles straddle $u$, the line $L_t$ splits the
block since the quadrant has width $\pi/2$. Polar angles equal to
$u$ can also be charged to at most one point besides $x$ on $L_t$.
For minus times, absent these cases, all polar angles in the part
are greater than $u$ since some minus time is greater than $u$.
One point has entered the disk and another has yet to enter.
For plus times all polar angles are smaller than $u$, and one
point has left while another is still inside. There is no wrap
ambiguity since the endpoint span and polar angles lie together
in a real interval of length at most $\pi$ for each sign and
quadrant. Thus $D_t$ splits the block. Summing proves the claim.

Even when the depth is large elsewhere, the number of interval
pairs meeting at **some** time of depth at most $K$ is at most
$K$ times the number of intervals, up to the singleton self-pairs.
Charge a pair to the interval with later left endpoint, breaking
ties by a fixed order. For each charged pair choose one such time.
At the earliest chosen time for one charged interval, all its
partners contain that time. Consequently at most $O(BH)$ ordered
block pairs are needed for all realizations at the low-depth
times, including pairs with coinciding block labels.

In particular the conclusion of §1 still holds under the following
weaker condition. Initially take each triangle with all three
choices of pivot. One can set aside

* at most $O(nG)$ exceptional pairs $(x,R)$, and
* at most $O(n^2G)$ further triangles with a specified pivot,

and require the three split bounds only at the centers of the
remaining triangles with their specified pivots. One may also
replace the split bounds by the direct condition of $O(G)$
realized ordered block pairs per remaining $(x,R)$. In that direct
test $G$ can be any parameter between $B$ and $n$.

## 3. Paying for the comparisons

Group surviving pivoted triangles by $(x,R)$ and ordered pair of
blocks, ordering the two base endpoints by any fixed convention.
We claim that the sum of squared group sizes is $n^{3+o(1)}$ or
less. Terms sharing a base endpoint cost $O(n^3)$ since at most
two triangles have a prescribed side and radius. Indeed at most
two circles are possible, each allowing one further point.

Two triangles $xab,xcd$ in the same group with distinct anchors
give an ordered quadruple $(a,b,c,d)$ where $a,c$ share a block
and so do $b,d$. The number of available quadruples is at most
$$
             \left(\sum_i |P_i|^2\right)^2\ll_C n^4/B^2 .
$$
Here $P_i$ are the blocks. For $b=11/17$ the exponent is
$46/17$, so the [weighted estimate in incidences.md §3](incidences.md)
gives the claim directly. Its incidence input is
[Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5).

For the optional $b=37/59$, write $W=n^{162/59}$ and
$u_0=n^{15/59}$, so $Wu_0=n^3$. For the absolutely irreducible sextics of
bounded multiplicity the [four-mark estimate, (1)](four-threshold.md)
gives $n^{12/31+o(1)}W^{59/62}=n^{3+o(1)}$. For clarity we detail
the other components. As in that note §2 the dimension and power
of the multiplicity in the richness are bounded by
$(s,j)=(7,0),(6,1),(5,2)$. Components with at most $u_0$ points
cost $O(Wu_0)$ including bounded populations.

For each degree and $(s,j)$ start dyadic levels at $u_0$.
Take a class with richness in $[u,2u)$ and $w$ distinct
components. For $u\le10\sqrt n$ and $w<n^{48/37}$ its cost
is $O(wu^{1+j})=O(n^{48/37+3/2})$. Otherwise in this richness
range use the four-mark estimate with $A_s=37s/12-4$. Since
$w\ll W<n^s$, we get $uw\le n^{s/A_s+o(1)}w^{1-1/A_s}$.
The weighted cost is at most
$$
          n^{s+o(1)}u^{-(A_s-1-j)}
          \le n^{s-(15/59)(A_s-1-j)+o(1)}.
$$
All three exponents are below three. Above $10\sqrt n$, by
Cauchy–Schwarz on point degrees and Bézout,
$(wu)^2\le n(2uw+36w^2)$, so $w=O(n/u)$ and the cost is
$O(nu^j)=O(n^3)$. This proves the claimed group bound.

Cauchy–Schwarz on the $O(G)$ groups at each $(x,R)$ gives the
bound for $E'$ on the retained triangles. The exceptional pairs
cost $O(nG\cdot n^2)$, and the further exceptions $O(n^2G\cdot n)$,
since $m_{x,R}\le n$ by the two-circle rule. Adding the three
parts costs at most a factor of three in squared counts.
Now $9E\le nE'$ by Cauchy–Schwarz.

Sample points independently at probability $k/n$, with
$k=(n^2/G)^{1/5}n^{-\delta}$ for arbitrarily small fixed
$\delta>0$. Equal-radius conflicts on four, five and six vertices
number $O(n^3),O(E'),O(E)$, respectively, the first by completion
along a common side. Dividing the expected number of sampled
conflicts by $k$ gives at most
$$
          O(k^3/n)+n^{o(1)}(k^4+k^5)G/n^2=o(1).
$$
Here $G\ge B$ and $b>1/3$. Deleting one point per conflict proves
(1). The argument also covers $B$ comparable to $n^b$.

## 4. A limitation even for strictly convex sets

For $n=t^2$ put $t$ points at distinct angles in each of $t$ disjoint
angular intervals in the first quadrant of the unit circle. Label
each point $(i,j)$ by its interval and an index $1\le j\le t$
inside that interval. Change its radial distance to $1+\epsilon j$.
For sufficiently small positive $\epsilon$ strict convexity persists,
and each prefix in $i$ is still cut out by a vertical half-plane.
Concentric disks give the prefixes in $j$. All the tests can be
made strict, so a further sufficiently small generic perturbation
preserves the tests and convexity and ensures general position.
The half-planes can also be implemented by disks.

In any partition a block of $m$ points represents $p$ first and
$q$ second indices, with $pq\ge m$. Among those $2(t-1)$ tests at
least $p+q-2\ge 2\sqrt m-2$ split the block. Under the size cap,
$\sum_i\sqrt{|P_i|}\ge n/\sqrt{Cn/B}$. Since $B=o(n)$, some test
therefore splits $\gg_C\sqrt B$ blocks. For the two exponents
in §1 this exceeds the allowed $n^{3/4-b}$ by a power.

The [matching construction](convex-obstruction.md) goes further.
It rules out even a uniform $O(n^{3/4})$ bound on **realized**
block pairs for these exponents, since $4b/3>3/4$. The local
criterion in §2 allows exceptions. Neither obstruction forces
enough of them to rule out that criterion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
