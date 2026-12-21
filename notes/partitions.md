# Partition route for close circumradius comparisons

**Exploratory notes.** The calculations below are unreviewed and
do not establish an improved exponent. See the [research log](../RESEARCH.md).

Working notes, 21 December 2026. These are partial, conditional calculations.

## Baseline exponent

Let $m$ be the number of matched pairs, $M=m^2$ the bound for matched quadruples, and $P_*,T_*$ the two sides. With ambient dimensions 4 and 8, even for a fixed forbidden biclique,
[Fox, Pach, Sheffer, Suk and Zahl, Theorem 1.1(3)](https://arxiv.org/pdf/1407.5705#page=2) gives

$$
m^{24/31}M^{28/31} = m^{80/31}
$$

up to a small loss. The exponents in reverse order would incorrectly give $76/31$. Putting $m=n^{1.22}$ gives $n^{3.14839\ldots}$, already too large for the target $n^3$. Optimizing $m$ cannot make the usual transfer work, since $t=n^2/m$ and $t^{5/2}m^{80/31}=n^5m^{5/62}$.

With $x=m^{6/31}$ and $y=m^{7/31}$ one has $m=x^4y$, $M=y^8x$. Write $E=x^4y^8$ and $K_0=x^3y^7$.

## Weaker bound using the parameter-side restrictions

Handle exceptional incidences first. Assume that for each actual tuple $t$ with at least a sufficiently large constant $B$ of its eligible incident pivots in a chosen cell, the components through $t$ of the common dual zero set of these pivots have dimension at most two. Assume each such surface component contains $O(n)$ input tuples and each curve component $O(n^{.621})$. A bounded-degree curve has the latter bound as soon as every bounded-degree plane curve has that population bound, by projecting onto a nonconstant anchor. One may discard components on which an eligibility test fails identically.

In a cell with $p$ pivot points and $T$ partial tuple bands the bound is

$$
O(T + p^8+p^7n^{.621}+p^6n).
$$

Charge tuples with fewer than $B$ eligible neighbors directly. For the others start with any distinguished incident pivot equation, then repeatedly intersect the current irreducible component through $t$ with another incident equation that cuts it properly. Stop when every incident equation contains the component. Each step drops dimension by one. The degrees and number of possible components for a fixed sequence are bounded by Bézout. The chain remembers the first incidence. Its last component has one of the stipulated bounds.

For partition degree $z$, thicken all tests into strict bands preserving the incidence matrix, perturb pivots generically, and count partial bands by their boundary crossings. These cost $O(Mz^3)$ before the local polynomial terms. A cell of size at least $B$ fully covered by a band can be charged by the joint common-neighbor bound $O(n)$ only when its entire pivot set is eligible for that tuple. If using a graph with deleted edges, either retain semialgebraic eligibility in the band membership tests or assume the full zero pattern in a large cell restricts the total number of nonexceptional whole bands to $O(n)$. Under this qualification the cost is $O(mn)$. Wall points and cells of size below $B$ give $O(z^4)$ residual points. With $p=m/z^4$, repartition the residual set of size $m'$ at degree $(m'/p)^{1/4}$, keeping the same capacity. Each round shrinks by a factor $O(1/p)$, so there are boundedly many rounds for the exponents here. At size $\le p$ use the weak bound directly.

Take

$$
z=\max\{m^{6/31},(m^5 n^{.621})^{1/27},(m^4 n)^{1/23}\}.
$$

Then the cost is $O(Mz^3+mn)$, exponent $2.44+3(5.88)/23=3.20696\ldots$ in $n$. This is a fallback estimate under the stated assumptions.

## Conditional paired-curve scheme

Suppose all large bicliques on both sides have only one-dimensional common components after geometric exceptions. Require that the common zero set of any $B$ or more input equations with at least $B$ input solutions has dimension at most one on the eligible locus, and its curve components have $O(n^{.621})$ points. This is stronger than the actual parameter-side bound. All common zero sets of bounded-degree equations have bounded complexity independently of list length, by taking a vector-space basis.

For a curve $D$ of the tuple side, common to many pivots, take the primal common zero set of all $t\in D$. Its many input points lie on boundedly many curves $C$, apart from boundedly many points. Conversely intersecting all dual equations indexed by $C$ recovers $D$ as one among boundedly many components. In such mutual pairs each $C$ or $D$ occurs in boundedly many pairs. Equations on any sufficiently large subset of one curve force the full curve identity by Bézout. The lists are finite of polynomial size.

If one has partitions of the pivot and tuple sets with capacities $y,x$ into $O(x^4),O(y^8)$ cells and each $C,D$ visits $O(x),O(y)$ cells respectively, the following quick argument is useful. Write $q,r$ for the richnesses on $C,D$. On a primal cell of size $y$, each dense $C$ determines $D$ by a chain of seven enclosing equations. The sum of squares of local richnesses is $O(y^7)$ for dense curves. Indeed after the first arbitrary equation, all except boundedly many pivots of $C$ cut each current component properly until dimension one, by the common-component hypothesis and Bézout. Thus a dense curve with $s$ local points accounts for $\gg s^7$ possible chains. The dual version uses three equations. Cauchy over crossed cells gives

$$
\sum_{q\gg x}q^2\ll x^5 y^7,\qquad
\sum_{r\gg y}r^2\ll y^9x^3.
$$

All pairs with $q\gg x,r\gg y$ cost at most $\sqrt{x^5y^7 y^9x^3}=E$. Those with $r\gg y,q\lesssim x$ cost at most $O(x/y)$ times the second sum. Small $r$ can be paid by the primal weak bound. The difficulty is that cells with these crossing and capacity properties need not exist for curves on partition walls.

## Concentration peeling as a possible repair

Work recursively with the subgraph supported on pure-dimensional complex varieties $V,W$ of dimensions $i,j$, degrees

$$
v=x^{4-i}/U,\qquad w=y^{8-j}/H,\qquad U,H\ge1.
$$

The initial case is ambient space. The target is $O_\epsilon(E n^\epsilon)$ uniformly. Dimension zero is trivial by the degree bound. When $i=1$, each tuple cuts the noncontained components in $O(v)$ points. On contained components with many primal points there are at most $O(n^{.621})$ tuples per component by taking $B$ pivots, and one may assign each pivot to one component. Components with few points can be paid by $O(vM)$. This gives $O(vM+mn^{.621})$. For $j=1$ the symmetric estimate $O(wm+Mn^{.621})$ suffices for $m=n^{1.22}$.

For $i,j\ge2$ assign each tuple to one irreducible component of $W$. Every such component carrying at least $B$ input tuples is contained in at most $B-1$ pivot equations by hypothesis. Discard these incidences at cost $O(M)$, and the small components at cost $O(mw)$. Partition the primal points at degree $x$ and capacity $O(y)$ as above. For partial bands, use the same local chain argument starting inside the assigned component of $W$. Isolated stopping components cost $O(w y^j)$ per cell. Curves with $r=|D\cap T_*|\le yH$ cost $O(w y^{j-1} yH)$ per cell. Both fit. Since $D$ lies on an ambient one-dimensional common component it has bounded degree even when $w$ grows. Remaining edges can be covered, apart from $O(1)$ per active tuple per cell, by the bicliques

$$
(C\cap P_*\cap V)\times(D\cap T_*),\qquad D\subset W,\quad r>yH.
$$

Count each edge only once when covering it, even if it lies on several such products. For bounding by the sum of product sizes list distinct mutual curve pairs only.

Split the list by dyadic $q=|C\cap P_*\cap V|=xQ$, $r=yR$ with $R\gtrsim H$, and according to $C\subset V$ or $C\not\subset V$. Ignore $q$ below a constant in the local covering step. Write $K=K_0 L$ for the current number of curve pairs. The desired product estimate is $LQR\lesssim n^\epsilon$.

Use [Walsh, Theorem 1.2 and §6.1](https://arxiv.org/pdf/1906.05843#page=31), with $D_\ell$ the maximum degree of the listed curves contained in an $\ell$-dimensional variety divided by its degree. A variant needed here replaces $k$-freeness by

$$
I(S',\mathcal L')\ll |\mathcal L'|+c |S'|^k
$$

on all sublists of either input. Point sampling yields $O(|\mathcal L'|+c^{1/k}|S'||\mathcal L'|^{1-1/k})$ when $c\le|\mathcal L'|$ and the remaining case is trivial. In Walsh's proof replace $|S|$ by $c^{1/k}|S|$ everywhere in §6.1, including the partition capacity after weighting every point by the same factor. The uses of Lemma 6.1 are exactly the small-case and open-cell estimates, with the other steps unchanged. This predicts, for $K$ distinct bounded-degree curves each with $s\gg1$ incident points out of $N$, some $\ell\ge1$ satisfying

$$
s^{\ell(k-1)+1}\ll c N^k D_\ell^{k-1}/K^k.
$$

For $k=1$ use the weak bound directly.

For the $D$ list take $k=i-1,c=v$ if $C\subset V$. Indeed among $h$ tuple points a $D$ with sufficiently many incident tuples forces $C$ as a common curve component. Chain cuts from each component of $V$ containing $C$, remembering a distinguished tuple, cost $O(v h^{i-1})$. At most $B-1$ initial equations can be identically zero on a given component of $V$ with many input points, so they can be ignored in the count for a dense $D$. Every resulting $C$ recovers boundedly many $D$. For the $C$ list take $k=j-1,c=w$ symmetrically since $D\subset W$.

Fix small $\delta>0$. Remove from the $D$ list concentrations on any $\ell$-dimensional variety $Z$ containing more than

$$
n^\delta K H y^{\ell-8}\deg Z
$$

listed curves, using the original size of the list in this threshold. For any one dimension the union of removed supports has degree $\ll y^{8-\ell}/(H n^\delta)$. The corresponding edges may therefore be paid by recursion with $W$ replaced by that union and $H$ increased by a factor $\gg n^\delta$. Do the analogous removal on the $C$ side when $C\subset V$, with $U,x,4$ instead. If less than half the list remains, repeat for the remainder at the smaller threshold. This needs only logarithmically many passes. The recursive depth is $O(1/\delta)$ by the degree conditions.

On a surviving list of comparable size the concentration parameters are at most $O(n^\delta K H y^{\ell-8})$ and $O(n^\delta K U x^{h-4})$. Suppressing factors $n^{O(\delta)}$, Walsh gives in the contained case

$$
L R^{\ell(i-2)+1}\lesssim H^{i-2}/U,\qquad
L Q^{h(j-2)+1}\lesssim U^{j-2}/H.
$$

If the indices and dimensions are all at least two and three respectively, the first inequality suffices for $Q\le U$ since $R\gtrsim H$. Otherwise take geometric means. For concentration index one, $D_1=O(1)$ and the linear terms $K r\ll v^{1/(i-1)}M$ or $K q\ll w^{1/(j-1)}m$ need separate treatment. The $k=1$ case likewise needs an extra check.

For $C\not\subset V$ the hoped-for weak bound for the $D$ list is $k=i,c=v/q$. Formally this yields

$$
L R^{\ell(i-1)+1}\lesssim H^{i-1}/(UQ),
$$

which suffices. A chain to an isolated point of $C\cap V$ need not recover $C$ up to bounded multiplicity, so this part is still open. One must avoid counting that point once for each curve passing through it.

## Scope

The unconditional numerical correction is the generic exponent $80/31$. The weak estimate needs the stated geometric exclusions. The Walsh analysis identifies a possible way to exploit the one-dimensional paired structure, but it does not yet resolve all concentration or component issues. In particular a genuine parameter surface in the rigidity argument cannot be treated as a curve solely from its $O(n)$ input population.
