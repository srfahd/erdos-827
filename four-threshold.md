# Four common points and the threshold for distinct circumradii

**Fahd Afwallah · 22 December 2026 · Proposed partial result for [Erdős 827](https://erdosproblemaday.com/problem/827)**

For $n$ points $P$ of the real plane with no three collinear and
no four concyclic let $m_R$ be the number of unordered triangles
of circumradius $R$. Write $n_k$ for the least size forcing a
$k$-point subset whose triangles all have different radii.

**Theorem.** We propose the bounds
$$
 \sum_R m_R^2\le n^{390/79+o(1)},\qquad
 |\{R:m_R>0\}|\ge n^{84/79-o(1)},\qquad
 n_k\le k^{395/84+o(1)} .
$$
Here $395/84=4.70238095\ldots$. The general value and even its
order of growth remain open. The count of distinct radii also
addresses [problem 831](https://erdosproblemaday.com/problem/831).

## Proof dependencies

The main new input is the [four-meeting lemma](four-meetings.md)
and its cutting consequence. For the proof of that lemma read
[seven](seven-meetings.md), [five](five-meetings.md), then
[four](four-meetings.md). The present proof uses the partitions,
notation, and earlier geometric inputs listed in the
[five-point application](five-threshold.md), called **F** below.
We give all changes. The derivative scales of the two labeling
steps stay fixed. The allowable number of distinct pairs in the
coefficient lists increases. We also need the improved estimate
for coefficient dimensions below eight.

For comparison, the earlier [six-point estimate for problem 831](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/incidence.md)
would give $n_k\le k^{1145/242+o(1)}$ by the same sampling argument.
Its [external review](https://erdosproblemaday.com/submission/phr8fb)
left the geometry unverified. The four-point proof does not assume
that estimate. The [verified seven-cube value](https://erdosproblemaday.com/submission/ame9zv)
is used in the separate [three-layer construction](orbit/three.md).

## 1. The incidence calculation in dimensions five to eight

Write $\lesssim$ for a bound allowing arbitrary fixed positive
power losses as in F. Retain the geometric hypotheses of F Theorem 2 with
coefficient dimension at most $s\in\{5,6,7,8\}$. In particular
$r,w$ are upper bounds for the point and curve counts. Put
$$
 \rho=37/12,\qquad A_s=s\rho-4.
$$
Replacing the range in F, for $r^{48/37}\le w\le r^s$ we claim
$$
 I\lesssim r^{s/A_s}w^{1-1/A_s}.                               \tag{1}
$$
In dimension eight this is $I\lesssim r^{12/31}w^{59/62}$.

Set $T=(r^s/w)^{1/A_s}$ and $K=(w/T^4)^{1/s}$, both at least one.
Then $r=KT^\rho$, $w=K^s T^4$ and the right side is $wT$.
Apply the planar and coefficient partitions in F §1 with **seven**
consecutive marks per block. The coefficient recursion in
[neighbors.md §1](neighbors.md) works in dimension $s$, giving
leaf size at most $T^4$ and total used pair count over leaves
at most a subpower factor times
$$
               B=r^2 K^{s-2}/T^2=wT^{1/6}.
$$
Each block uses all 21 pairs. The cost of the planar partition and
discarded blocks is $\lesssim wT+B$. Run the three operations of
F §1. The new cuts to at most three meetings cost
$\lesssim \sum m^{5/4}\le wT$ on lists of sizes $m\le T^4$,
making any **four** marks determine their block in its leaf.
After the same discards, first labels are determined within a leaf
by pairs, second labels by triples. They have respectively
$\lesssim T^2$ and $\lesssim T$ curves per open label, and
$\lesssim wT$ curves in total for each kind. Second wall terminals
have triple uniqueness.

Take any subcollection of remaining blocks and choose four marks
per block. Let $U$ count distinct triples of these choices summed
over leaves. We claim the number of chosen blocks is
$$
                   \lesssim wT+T^{1/4}U.                      \tag{2}
$$
As in F §2, charge wall terminals to $U$ and work with the distinct
triples as hyperedges in each open second label. At a vertex of
degree $a$ each chosen four-set through it gives a distinct triangle
in its link graph with $a$ edges. There are $O(a^{3/2})$ triangles,
since six times their count is the sum of cubes of the adjacency
eigenvalues, at most $(2a)^{3/2}$ by the sum of squares. Hence
degrees up to $T^{1/2}$ cost $O(T^{1/4}U)$ in total, leaving at
most $3U/T^{1/2}$ high-degree vertices over all these labels.

For $p$ such vertices and $q$ curves in one label, four-sets
entirely on these vertices cost $O(q+p q^{3/4})$. Use $p^4\le q$
when $p\le q^{1/4}$, and the curve-pair count $O(p+q^2)$
for $p\ge q^2$. Otherwise use F §2 at planar degree $O(L)$ with
$L=(p^4/q)^{1/7}$, between one and $q$. The cost on wall divisors
and arcs touching the wall plus the chamber count is
$$
 O(p+L^2+qL+p^4/L^6)=O(p+p^{4/7}q^{6/7})=O(p q^{3/4}).
$$
Since $q\lesssim T$, summing proves (2).

Now work over first labels as in F §3, and set $M=T^{7/12}$.
Among the seven marks there are four with pair degree at most $M$
or four with degree above it. For the former choices the triple
count is $\lesssim MB$ by counting neighbor pairs at low-degree
vertices. Equation (2) gives the desired bound since
$T^{1/4}MB=wT$.

The total number of high-degree vertices over first labels is
$\lesssim B/M$. For a label with $p$ such vertices and $q\lesssim T^2$
curves, charge all its high choices directly to $O(p+q^2)$ when
$p>MT^2$, costing $\lesssim pT^{17/12}$. Otherwise take
$D=\max(1,(p/M)^{3/5})\le T^{6/5}$. For $D>1$ cut as in F §3
at degree $O(D)$. This costs $O(p+D^2+qD)\lesssim pT^{17/12}$
since $D\le p/M$. For $D=1$ use the whole plane without cuts.
The remaining triple count is $O(p^3/D^4)$ and
$$
          T^{1/4}p^3/D^4\le T^{1/4}p M^2=pT^{17/12}.
$$
Apply (2) once to the surviving high choices, using the sum of
these triple counts as an upper bound for $U$. The high costs
total $\lesssim wT+T^{17/12}B/M\lesssim wT$, proving (1).

## 2. Application to the comparison curves

Use the construction and group counts in F §4 with
$$
 d=74/237,\quad D=\lceil n^d\rceil,\quad S=D^{1/3},\quad
 W=n^4/D^4,\quad u_0=n^{4d-1}=n^{59/237}.
$$
Then $Wu_0\asymp n^3$ and
$$
              n^{12/31} W^{59/62} S^{-3/62}\asymp n^3.        \tag{3}
$$

For proper components the dimensions and multiplicity powers
$(s,j)$ remain $(7,0),(6,1),(5,2)$. Richness $u$ counts incident
points in all of $P$, and repeated components with richness below
$u_0$ cost $\lesssim Wu_0$. As in F §4 lines, circles and components
splitting over the complex numbers have bounded richness.

Consider a dyadic class with richness between $u$ and $2u$, where
$u_0\le u\le10\sqrt n$, containing $w$ distinct components of a
fixed degree. If $w<n^{48/37}$ then $wu^{1+j}=O(n^{207/74})$. Otherwise $w\lesssim W<n^s$ for large $n$, so (1)
and $uw\le I$ give $w\lesssim n^s/u^{A_s}$. With multiplicities
the cost is at most a subpower factor times $n^s/u^{A_s-1-j}$.
Its largest exponents, taken at $u_0$ in the order above, are
$$
          8167/2844,\quad 1369/474,\quad 8261/2844,
$$
all below three. For $u>10\sqrt n$ let $a_x$ count the distinct
curves of this class containing $x\in P$. By Cauchy–Schwarz and
Bézout,
$$
 (wu)^2\le n\sum_x a_x^2\le n(2uw+36w^2).
$$
Indeed the off-diagonal terms count ordered pairs of distinct
curves at their common points. Absorbing the last term gives
$w=O(n/u)$, hence $wu^{1+j}=O(nu^j)=O(n^3)$. This calculation
avoids applying (1) outside its range.

For the absolutely irreducible sextics, horizontal overlap costs
$\lesssim n^{12/31}(W/D)^{59/62}\lesssim n^3$ since $W/D$ has
exponent $578/237$. In the remaining schedules retain F §4's notation
$$
 H=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6},\qquad
                  1\le H\le P'\le S .
$$
Here $u$ is the schedule loss index. The minimum padded mass
$WE/H^7\ge W/S^7$ has exponent at least $1438/711+o(1)>2$.
The maximum is at most $n^{652/237+o(1)}$. The pivot bounds have
exponents between $637/711$ and $1$ up to $o(1)$. Thus (1) applies
to the padded weights, with rounding and bounded curve weights as
in F §4. The number of labels, pivot bound per label and summed
padded masses are at most $H^7,n/H,WE$ respectively up to subpower
factors. Hölder gives
$$
 \begin{aligned}
 \text{cost}
 &\lesssim n^{12/31} W^{59/62} H^{-3/62} E^{59/62}\\
 &= n^{12/31} W^{59/62} S^{-3/62}
       2^{-53u/124}(P'/S)^{41/372}\lesssim n^3
 \end{aligned}
$$
by (3). Summation and the shared-anchor and exceptional-pivot
bounds of F §4 give squared group sum $\lesssim n^3$.

## 3. Energy, sampling and the bottleneck

For $L\ge D$ radii the number of ordered triangles is therefore
$\lesssim n^2D^2+\sqrt{nLD^3\cdot n^3}\lesssim n^2D^{3/2}\sqrt L$
by Cauchy–Schwarz on the groups. For $L<D$ use $O(n^2L)$ by the
two-circle rule. Taking the $L$ most frequent radii bounds the
$L$-th multiplicity by $\lesssim n^2D^{3/2}/\sqrt L$. Summing
squares gives $\sum_R m_R^2\lesssim n^4D^3\lesssim n^{390/79}$.
With $\gamma=2-3d=84/79$, Cauchy–Schwarz yields at least
$n^{\gamma-o(1)}$ different radii. For fixed $0<\delta<\gamma/5$
sample with probability $p=n^{\gamma/5-1-\delta}$. The expected
number of conflicts on four, five and six vertices from F §5 is
$$
      O(n^3p^4+n^4p^5)+n^{6-\gamma+o(1)}p^6=o(np)
$$
since $4\gamma/5<1$. Deleting one vertex per conflict gives a
sample retaining at least $np/2$ points. Letting $\delta$ decrease
gives the claimed threshold.

As long as the proof charges the full $W=n^4/D^4$ to a comparison
budget $n^{3+o(1)}$, we must take $D\ge n^{1/4-o(1)}$. Then the
estimate $n^4D^3$ used above has exponent at least $19/4$, so
this calculation alone cannot reduce the upper exponent below four.
This is a constraint on the argument and gives no quartic lower
bound on the threshold.

[Exact checks](experiments/four_threshold.py) verify the exponents.
OpenAI Codex (GPT-6) and its subagents developed the argument and
checked it under Fahd Afwallah's direction. No separate human review
is claimed.
