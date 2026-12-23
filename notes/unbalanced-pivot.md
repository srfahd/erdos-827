# Unequal input sizes at a fixed pivot

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Use the hypotheses of [pivot lists](pivot-lists.md). Let $A,B$
have sizes $m,n$ on two irreducible plane curves of degree at
most $D$, each with a real arc, neither a line nor a circle.
The curves may coincide. For any real pivot $x$ let $k(r)$
count ordered pairs $(a,b)\in A\times B$ giving noncollinear
triples with squared circumdiameter $F_x(a,b)=r$.

**Proposition.** For a list of $L$ distinct positive labels,
$$
\begin{aligned}
 T=\sum_{r\ \mathrm{listed}}k(r)
   &\ll_D (mnL)^{4/7}
      +\min\{\sqrt m(n+L),\sqrt n(m+L),\sqrt L(m+n)\},\\
 \sum_r k(r)^2&\ll_D (mn)^{5/4}.
\end{aligned}
$$
No general position assumption is needed. The energy bound
improves the exponent $4/3$ in [one pivot and two components](one-pivot-components.md).

## 1. Permuting the three coordinates

Assume all three sizes are positive. As in [pivot lists §1](pivot-lists.md#1-the-exceptional-parameter-pairs)
use scalar coordinates $s,t$ injective on the endpoint samples.
Denote the sizes of the three coordinate sets in any order
by $u,v,w$. Count comparisons of actual triples $(s,t,r)$
sharing their coordinate on the side of size $u$.

The exceptional-curve argument there applies in every order.
The irreducible surface involves all variables, and its failure
of the local additive alternative is unchanged by permutation.
Any two coordinates of an actual triple allow $O_D(1)$ choices
of the third. For two endpoints the label is unique, and for
an endpoint and a label the partner lies on at most two circles,
each meeting its supporting curve in $O_D(1)$ points.
At each fixed shared coordinate, the actual pairs on the other
two sides lie on a bounded-degree locus of dimension at most one.
For a fixed label this is [pivot lists §2](pivot-lists.md#2-a-count-of-nearby-comparisons).
For a fixed endpoint it follows by projecting the graph of the
measurement on the other curve, excluding zero determinants.

Remove the $O_D(1)$ exceptional first coordinates on the $v,w$
sides as in that proof. This loses $O_D(u)$ triples. Let $T_0$
be the remaining count. For $1\le h\le\min(v,w)$ use at most
$h$ consecutive blocks on each side, of sizes at most
$\lceil v/h\rceil,\lceil w/h\rceil$. Count comparisons in
common block products, including repetitions. Their number $I$
satisfies
$$
  T_0^2\ll_D uhI,\qquad
  I\ll_D T_0+(vw/h)^{4/3}+(v^2+w^2)/h .
$$
Indeed each shared coordinate visits $O_D(h)$ block products.
The exceptional comparisons cost $O_D(T_0)$ by bounded fibers.
The colored incidence argument of pivot lists §2 now has
$O(v^2/h)$ curve indices and $O(w^2/h)$ points. Each counted
incidence lifts to $O_D(1)$ comparisons by fixing the two
coordinates of the first triple to recover the shared one.

If $T_0>Cu$ choose $h=\lfloor T_0/(Cu)\rfloor$, with $C$
sufficiently large depending only on $D$. This is allowed by
$T_0\ll_D u\min(v,w)$. Absorbing the term $O_D(uhT_0)$ yields
$$
      T_0^2\ll_D u(vw)^{4/3}(u/T_0)^{1/3}+u(v^2+w^2).
$$
Consequently $T\ll_D (uvw)^{4/7}+\sqrt u(v+w)+u$ in either
case. Since also $T\ll_D vw$, the final $u$ can be replaced
by $\min(u,vw)\le\sqrt{uvw}$. This proves the list bound.

## 2. Summing by rank

Suppose $1\le m\le n$. For $m\le n^{1/3}$ the trivial energy
bound $O_D(m^2 n)$ suffices since $k(r)\ll_D m$. Otherwise
order the positive multiplicities decreasingly. Ranks $[L,2L)$
for dyadic $L$ contribute at most $T_L^2/L$, with $T_L$ the
sum of the first $L$ counts. Use $T_L\ll_D\min(mL,mn)$ to
cap each term from the list bound separately.

The main term costs
$\min((mn)^{8/7}L^{1/7},(mn)^2/L)$ per block, summing to
$O((mn)^{5/4})$ by splitting at $L=(mn)^{3/4}$.
For $L\le\sqrt{mn}$ use the error $\sqrt n(m+L)$.
The resulting costs sum to
$$
 \sum_{L\le\sqrt{mn}}\big(\min(m^2 L,m^2n/L)+nL\big)
          \ll m^2\sqrt n+n\sqrt{mn}.
$$
For $L>\sqrt{mn}$ use $\sqrt m(n+L)$, giving
$$
 \sum_{L>\sqrt{mn}}\big(mn^2/L+\min(mL,(mn)^2/L)\big)
          \ll n\sqrt{mn}+m^{3/2}n.
$$
The two minima switch at $\sqrt n$ and $n\sqrt m$ respectively.
All sums are geometric and all three errors are $O((mn)^{5/4})$
since $n^{1/3}\le m\le n$. This proves the proposition.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
