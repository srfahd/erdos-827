# Distinct circumradii from balanced paths at several scales

**Fahd Afwallah · 21 December 2026 · Research note for review**

For planar sets in general position (no three collinear and no four
concyclic), let $n_k$ be the least size forcing a $k$-subset whose
unordered triangles have distinct circumradii. Let $h(n)$ be the
minimum number of distinct circumradii on $n$ points. These are
[Erdős 827](https://www.erdosproblems.com/827) and
[Erdős 831](https://www.erdosproblems.com/831). Fix any $\kappa\ge1$
valid for degree six in
[Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
Put

$$
 \gamma=562/545,\quad A=144\kappa/545,\quad \Lambda=\log(2n),\quad
 K_*=k^{2725/562}(\log(2k))^{(144\kappa-545)/562}.
$$

**Theorem.** We have $n_k=O(K_*)$, $h(n)\gg n^\gamma\Lambda^{-A}$
and an exact algorithm for $n_k$ using $\exp(O(K_*))$ bit operations.
This is partial progress. The matching order is unknown.

We give the changes to [the simultaneous path paper](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/output/pdf/paths.pdf).
We call its first part the [application](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/tangent.md)
and its second part the [path lemma](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/paths.md).
The new argument balances feasible paths by assigning fractions
of each matched pair to several lifts. It avoids projecting a
distribution of strategies and controls the losses at all scales.

## 1. Cutting the planar strips

Recall the setup of the path lemma, §2. For a polynomial
$P(u,y,\alpha)$ of degree at most $d$, two points in one chamber
of a planar obstruction polynomial admit graphs whose heights
approximate the prescribed endpoints arbitrarily well and whose
lifts $(u,g,g')$ lie in a chamber of $P$. The derivative is Lipschitz.
We can reduce the obstruction degree from $O(d^5)$ to $O(d^4)$.

Only the vertical cuts for the boundary sign tests need to change.
For each nonvertical irreducible boundary $B(u,y)$ the test compares
a slope root at height $y+e$ with $-B_u/B_y$ at the boundary, for
small inward shifts $e$. We must stabilize the signs over compact
subintervals between cuts, including zero signs. All other
projection costs in that proof are already $O(d^4)$.

We work over $\mathbb C$ for the count, carrying out the same real cuts as in §2 of the path lemma. Let $F(u,y,\alpha)$ be the product without repetitions of the factors of $P$ that depend on $\alpha$. Then $F$ is primitive as a polynomial in $\alpha$ over $\mathbb C[u,y]$, and $F,F_\alpha$ have no common factor by squarefreeness in characteristic zero. In the case $F$ is constant there are no slope roots to test. Include all boundaries arising from the factors independent of $\alpha$, rectangle sides and the leading coefficient of $F$ in one exceptional product of degree $O(d)$. These require only $O(d^3)$ sign cuts by the original estimate, since $\sum a^2\le(\sum a)^2$ over their degrees $a$.

The remaining boundary curves are irreducible factors $B(u,y)$ of the discriminant of $F$ in $\alpha$ on which the leading coefficient does not vanish identically. This includes the resultants between different factors, by the product formula for the discriminant. Restrict to $B$ depending on $y$ since vertical boundaries already appear in the earlier projection. For each such $B$, pick one irreducible curve $C$ in
$$
 F=F_\alpha=0
$$
whose projection is dense in $B=0$. Such a curve exists because the specialized polynomial has a multiple root at generic points of $B=0$ and has constant degree there. These $C$ are distinct for distinct $B$. Each projection contains an open dense subset of $B$ and in fact covers all points of $B$ where the leading coefficient is nonzero. For the latter assertion, on this open set $F$ can be made monic, so its root space is finite over the base, and the image of the relatively closed curve is closed. Alternatively, intersect $C$ with a sequence of fibres above generic points tending to the target, use the local bound for roots of monic polynomials and take a converging subsequence.

### Multiplicity accounting

For the selected $C$, let $r\ge2$ be the generic multiplicity of the corresponding root and set $Q=\partial_\alpha^{r-1}F$. On a neighborhood of a generic point of $C$, the zero set $Q=0$ is a smooth sheet over $(u,y)$ since $Q_\alpha\ne0$. Let $m_C$ be the smaller of the two orders of vanishing of the restrictions of $F,F_\alpha$ along $C$ in this sheet, assigning order $+\infty$ to an identically zero restriction. This smaller order is finite since the two polynomials have no common surface. These orders can be read in local coordinates $(u,B)$ because $B_y\ne0$ generically. Explicitly, an order $m$ means a factor $B^m$ times a locally nonvanishing analytic function at a generic point. The order is constant on a dense open part of the curve, as is also seen by differentiating along the sheet with respect to $y$ and taking the first nonzero restriction.

We have
$$
 \sum_C m_C\deg C \le d(d-1).
$$
Indeed cut by a generic affine plane $L$. It meets every selected curve at $\deg C$ distinct generic points and meets properly the full common zero set of $F,F_\alpha$. At each selected intersection the restriction to $Q=0$ of the section $L$ is a smooth curve transverse to $C$. Its defining equation on the sheet has nonzero derivative in the direction along $C$, so $B$ is a local coordinate on the section. The restrictions of $F,F_\alpha$ on that curve generate the ideal $(B^{m_C})$ in the one-variable local analytic ring. Thus the local intersection multiplicity of $F,F_\alpha$ on $L$ is at least $m_C$: the quotient defining the multiplicity surjects onto the quotient obtained by also setting $Q=0$, of length $m_C$. Plane Bézout gives the sum bound.

### Counting sign changes

Use the polynomial vector fields
$$
 V_y=Q_\alpha\partial_y-Q_y\partial_\alpha,\qquad
 V_u=Q_\alpha\partial_u-Q_u\partial_\alpha.
$$
On the sheet they act by $Q_\alpha$ times the two ordinary partial derivatives. Let $J$ be the member of $\{F,F_\alpha\}$ of order $m_C$, choosing either in a tie. Then
$$
 A=V_y^{m_C-1}J
$$
has degree $O(m_C d)$, and its restriction to the sheet vanishes to first order on $C$ since $Q_\alpha B_y\ne0$ generically. In particular $V_y A$ is nonzero at generic points of $C$, and there
$$
 -B_u/B_y= -V_u A/V_y A.
$$
This is an identity of rational functions on $C$.

For each slope factor $G$ of degree $f$ form the polynomial
$$
 (V_y A)^f G(u,y+e,-V_u A/V_y A)
$$
in the ambient coordinates and the shift $e$. Its coefficients as a polynomial in $e$ have degree $O(m_C d f)$. If all vanish on $C$, the original sign test vanishes identically along the boundary by density, as in §2 of the path lemma. Otherwise cut at the $u$-coordinates of the zeros on $C$ of the first coefficient nonzero on $C$. Also cut at zeros of $V_y A$ on $C$ and of the leading coefficient of $F$ on the boundary. All choices of the slope factor together require only
$$
 O\left(\sum_C m_C d^2\deg C\right)+O(d^3)=O(d^4)
$$
vertical cuts by Bézout and $\sum f\le d$. Take every real $u$-coordinate of the exceptional complex points, even when $y$ or $\alpha$ is nonreal. The rational identity and the coverage of the indicated part of the boundary imply that on every remaining strip the first nonzero coefficient in the original sign test never vanishes. The compact-subinterval sign argument of §2 applies unchanged. This proves the claimed obstruction degree.

## 2. Balancing all the feasible lifts

In each of two planes take at most $n$ points with distinct horizontal
coordinates in a bounded open axis-parallel rectangle. A fine partition
of degree at most $D$ gives $O(n/D^2)$ points per open chamber.
A matched pair consists of two points in one such chamber ordered by
increasing horizontal coordinate. Ignore points on the wall. Put
$N=n^2/D^2$. There are $O(N)$ matched pairs in each plane.

Use the weighted partition and simultaneous zero theorem as in
§1 of the path lemma, based on [Guth, Theorem 1.2](https://arxiv.org/pdf/1410.8871#page=3)
and [Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3).

Let $K\ge 2$ and $D\ge K^4$. Fix an endpoint tolerance $\tau>0$.
In one plane there are $O(N)$ matched pairs, $N=n^2/D^2$. There is a nonzero polynomial $P$ of degree $O(K)$ in the three coordinates $(u,y,\alpha)$ together with the following fractional assignment.

* Except for $O(N K^4/D)$ matched pairs, each pair distributes unit mass among a finite collection of graphs as in §2 of the path lemma, with each endpoint error strictly less than $\tau$.
* Each assigned graph has its entire lift in an open chamber of $P$. The total mass assigned to each chamber is $O(N/K^3)$.

Here the allowed graphs are all continuously differentiable graphs on the prescribed horizontal interval with Lipschitz derivative and positions inside the rectangle. This class is independent of the polynomial.

To prove this choose $s$ with $2^s\asymp K^3$ and parameterize the product $P=P_1\cdots P_s$ by a product of coefficient spheres as in §1 of the path lemma. The $i$-th sphere has dimension $2^{i-1}$, the degree of $P_i$ is $O(2^{i/3})$, and no factor can be zero identically. Give this compact parameter space an antipode-invariant metric.

For each matched pair $a$ and each $\sigma\in\{\pm1\}^s$, let $U_{a,\sigma}$ be the event that at least one such graph exists with endpoint errors strictly below $\tau$ and its entire lift in the strict region $\sigma_i P_i>0$ for every $i$. This is open by compactness of the lifted graph and continuity in the coefficients, keeping a witnessing graph fixed. Let $d_{a,\sigma}$ be distance to its complement, capped at one, using one for an empty complement.

At each parameter all but $O(N K^4/D)$ matched pairs have some $d_{a,\sigma}>0$. Indeed the degree-$O(K^4)$ planar obstruction from §1 above meets at most $O(K^4 D)$ fine chambers by Barone–Basu, and any fine chamber holds at most $O(n^2/D^4)$ matched pairs. Here we may raise the cutting degree upper bound to a sufficiently large constant times $D$. For each coefficient parameter the lower bound on the number of successful pairs persists on a neighborhood with each positive witness distance bounded away from zero since we need only finitely many chosen witnesses. A finite subcover therefore gives a single $\eta>0$ such that at every parameter all but $O(N K^4/D)$ pairs have at least one $d_{a,\sigma}\ge\eta$.

Set
$$
v_{a,\sigma}=\min(1,d_{a,\sigma}/\eta),\qquad
w_{a,\sigma}=v_{a,\sigma}/\max(1,\textstyle\sum_{\sigma'} v_{a,\sigma'}).
$$
These are continuous and equivariant under each individual coefficient antipode, which flips the matching coordinate of $\sigma$. Each pair contributes at most one unit in total, and all but $O(N K^4/D)$ contribute one unit. By Guth's simultaneous zero theorem as in §1 of the path lemma, the sums $\sum_a w_{a,\sigma}$ are simultaneously equal at some parameter. Indeed the nonconstant Fourier coefficients of these sums are continuous functions changing sign under exactly the associated antipodes. At this parameter each sum is $O(N/2^s)$. Discard the pairs of total weight less than one. For each remaining positive weight choose one actual witnessing graph. Its lift is connected, and any chamber is contained in a single strict sign region. This proves the claimed assignment.

## 3. Products of lifts

Consider a nonzero polynomial $H$ of degree at most $h\ge2$ in
the two triples of lifted coordinates and a positive relative speed
$\rho$. In a simultaneous motion the velocity in the two planes
is $(1,\alpha,\rho,\rho\beta)$ with $\alpha,\beta$ the two graph
slopes. As in §3 of the path lemma, eliminating $\rho$ gives a
nonzero polynomial $W(p,q)$ of degree $O(h^2)$ in six variables.
Whenever two compact graph lifts have product avoiding $W=0$,
the shooting argument there synchronizes their motions in one
open chamber of $H$ with arbitrarily small extra endpoint error.
Assume $D\ge h^8$ and set $K=(h^2D)^{1/5}$, so $K\ge h^2$ and
$K^4\le D$.

Use the assignment separately for $p$ and $q$, obtaining $P_A$ and $P_B$. Products of open chambers are the open chambers of $P_A(p)P_B(q)$ in six variables. By Barone–Basu, $W=0$ meets only $O(h^2K^5)$ of them. In fact if the real dimension is $e\le5$ the bound is $O((h^2)^{6-e}K^e)=O(h^2K^5)$, with the cutting degree upper bound a sufficiently large multiple of $K$. An empty zero set costs nothing.

In the product assignment the total mass in these chambers is at most
$$
 O(h^2K^5)(O(N/K^3))^2 = O(N^2 h^2/K).
$$
A product of two retained pairs that admits no product of chosen lifts missing $W=0$ contributes its full unit of mass here. For every other product choose a pair of avoiding lifts and apply the synchronization in §3 of the path lemma. Only the existence of one successful choice per product is needed. Together with discarded pairs this proves that the number of exceptions is
$$
 O\big(N^2(K^4/D+h^2/K)\big)=O\big(N^2(h/D^{1/8})^{8/5}\big).
$$
Take tolerances tending to zero and a subsequence on which the successful pair products and assigned $H$ chambers are fixed, using their finiteness. The extra endpoint errors from synchronization can tend to zero independently. If $D<h^8$ the same bound follows trivially by enlarging the constant.

## 4. Counting the comparisons

Use the notation of the application, §§1–3. The $n$ anchors are in
general position, and there are $q$ pivots, $n\le q\le n^{1.01}$,
either the anchors themselves or a disjoint set individually
extending them in general position. The $O(t)$ planar chambers
in a partition of degree $D=\lceil\sqrt t\rceil$ of generic anchor
copies are used to group triangles at each pivot by the two endpoint
cells, the list radius and the sign of the signed inverse diameter.
Take $n^{0.642}\le t\le n^{0.667}$ and now use $W=n^4/t^2$
for the bound up to constants on the number of ordered quadruples
of distinct anchors in comparisons inside groups.

The sextic estimate (1) of the application with $r$ pivots and
$w$ curves remains valid for

$$
 n^{0.95}\le r\le n^{1.02},\qquad n^{2.35}\le w\le n^{2.8}.
$$

Indeed for $r=n^a,w=n^b$ the partition and target exponents are
$e=5b/36-a/9$ and $v=4a/9+17b/18$. We have $e>0$,
$v-b=(8a-b)/18>0$, $v-a-7e=(8a-b)/36>0$ and
$v-8e-a/2=(5a-b)/6>0$. These strict margins absorb logarithms in
the secondary terms uniformly. The smaller components estimate
(2) uses the original $q,W$ and requires no change.

In the tangent partition of the application, §2, replace the
single parameter $S$ by the dyadic sequence $S_j=S 2^{-j}$
starting with $S=t^{1/16}$. Stop at the first scale below a fixed large constant exceeding
the degrees of the band walls, using the unfiltered estimate there. Recall why the chamber size
matters. A simultaneous motion in one seven-dimensional chamber
yields, for each pivot with an equality of signed inverse diameters,
a mean-value witness inside its derivative band. The witness can
depend on the pivot. Complete bands at a reference point cost
at most 30 pivots per absolutely irreducible sextic by the uniform
tolerance in that paper. The other pivots are in a list of size
$O(q/S_j)$ per chamber. The endpoint accuracy can be imposed
before the fine partition, as in §3 there. The lower horizontal
separation needed for the argument is ensured by discarding
quadruples with overlapping horizontal intervals at cost $O(W/D)$.
Use (1) on these, padding to $W/S$ if necessary.

At each level attempt only the quadruples still unassigned.
The number entering is $O(W_j)$, where $W_j=W2^{-8j/5}$.
This follows from §3 at the preceding scale with $h=O(S_{j-1})$
and $D\ge S^8$, in each of four orientations. No independence
is required. The bound also holds trivially at $j=0$.
Assign each success to one chamber. For chamber counts $w_i$
of successful quadruples pad to $w_i^*=\max(w_i,W_j/S_j^7)$.
There are $O(S_j^7)$ chambers and $\sum w_i^*=O(W_j)$.
The padded bounds are in range since

$$
 W_j/S_j^7\ge W/S^7=n^4/t^{39/16}>n^{2.35},
 \qquad q/S_j\ge n^{1-0.667/16}>n^{0.95},
$$

with strict margins in the exponents. The top bounds have room
for constants as well. Hölder and estimate (1) of the application
therefore bound the cost at scale $j$ apart from complete bands by

$$
 O(q^{4/9} W_j^{17/18} S_j^{-1/18}\Lambda^{\kappa/3})
 =O(q^{4/9} W^{17/18} S^{-1/18}\Lambda^{\kappa/3}2^{-131j/90}).
$$

The final bounded scale also fits by the unfiltered estimate.
Summing and including the $O(W)$ cost of complete bands gives
estimate (3) of the application with $S=t^{1/16}$.

## 5. Balancing the list bounds

Write $T_X(L)$ for the count of ordered triangles with first
vertex a pivot in $X$, other vertices anchors, and radius on a
list of $L$ distinct positive numbers. Let $T$ denote the case
where $X$ is the anchor set. For $L\ge\sqrt t$ the grouping
inequality (4) of the application now reads

$$
 T_X(L)\ll qnt+
 \sqrt{q L t^{3/2}(T_X(L)+B_0+Wu_0+n^{2.94})},\qquad
 B_0=q^{4/9} n^{34/9} t^{-545/288}\Lambda^{\kappa/3}.
$$

In both balances put $u_0=B_0/W$. With $q=n$ use

$$
 n^{415/432}\Lambda^{\kappa/3}\le L\le
 L_0=n^{562/545}\Lambda^{-144\kappa/545},
 \qquad t=n^{928/977}L^{-288/977}\Lambda^{96\kappa/977}.
$$

Here $B_0=nLt^{3/2}$ and $n^2t\ll B_0$, so

$$
 T(L)\ll n^{2369/977}L^{545/977}\Lambda^{144\kappa/977}.
$$

This extends trivially below and above the interval by
$O(n^2L)$ and $O(n^3)$ respectively, which match at the endpoints.
For general $q$ take

$$
 t=n^{512/545}q^{-160/545}\Lambda^{96\kappa/545}.
$$

Now $B_0=qn^2$. Use $T_X(L)\le qn^2$ inside the square root,
and for $L<\sqrt t$ use $O(qnL)$ from the two-circle rule.
As before $T_X(L)\ll J\sqrt L$ with $J=qnt^{3/4}$.

The endpoint powers for $t$ range from $350.4/545$ to $2/3$,
those for $u_0$ lie strictly between $0.291$ and $0.297$,
and $B_0$ has exponent at least $2+415/432>2.94$.
These checks at the two endpoints of $L$ or $q$ suffice by
affine dependence on their exponents. All smaller component
estimates apply.

Rearrange both radius multiplicity sequences in decreasing order
as in the application, §4. The low-rank exponent is
$-432/977-1/2>-1$ and the high-rank exponent is $-3/2$, so
the total number of equal-radius comparisons between the two
lists of triangles is

$$
 O(J n^3/\sqrt{L_0})=
 O\left(n^{6-\gamma}\Lambda^A(q/n)^{85/109}\right).
$$

For $q=n$ the distinct-radius bound follows by Cauchy–Schwarz.
Use the unchanged [density transfer and recursive filter, §§2–3](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/filter.md).
A set lacking a rainbow $k$-subset with $k\le n^{0.209}$ must
have $\gg (n/k)^5 n\log n$ six-point supports of equal-radius disjoint triangles, giving
$n^\gamma\ll k^5\Lambda^{A-1}$, hence $n\ll K_*$.
Here $0.209>\gamma/5$ handles larger $k$ and permits sampling
at the large sizes of the algorithm. The exponent in the
candidate count becomes $\gamma/(1-85/109)=281/60$, a fixed
constant. Thus the same binomial bound and geometric summation
give $\exp(O(K_*))$ bit operations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
and checked these arguments at Fahd Afwallah's request. They
await external review.
