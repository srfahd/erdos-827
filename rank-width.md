# A rank condition below the fourth power

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ be $n$ planar points with no three collinear and no four
concyclic. Let $m_R$ count unordered triangles with circumradius
$R$, and let $\alpha(P)$ be the largest size of a subset with
no repeated circumradius. We give a sufficient condition for
the exponent $59/15=3.9333\ldots$ in [Erdős 827](https://erdosproblemaday.com/problem/827).
The condition remains open on arbitrary inputs. It uses
[four pivots](pivot-signatures.md) for the sparser lists
and [five pivots](five-columns.md) for the denser ones.

## 1. The test

Take a nonempty list $\mathcal L$ of $L$ distinct realized radii.
Its records are pairs $(x,e)$ of a pivot and an unordered base
in $P$ disjoint from it, with $R_x(e)\in\mathcal L$.
Write their number as $un^3$. For $u\ge n^{-3/10}$ do the following.

* Partition the pivots into at most $un/16$ cells of size at most
  $64/u$. Such partitions exist for large $n$ by rounding.
* At each pivot give the list any ordering, with ranks $1,\ldots,L$.
  One may take numerical order at every pivot. The choices can depend
  on the list and the pivot, and must be fixed across bases.
* For each cell $C$ and base $e$ take the largest minus smallest
  rank on its records in $C$. Set this width $w(C,e)$ to zero when
  there are no such records.

We say the list passes at $V\ge1$ if some choices satisfy
$$
                  \sum_{C,e} w(C,e)\le V n^2 L .             \tag{1}
$$
This is a finite test. Numerical order, for instance, measures
the total number of list separators crossed inside the cells
by all the bases combined.

Write $\lesssim$ for a bound allowing a factor $n^\epsilon$
for each fixed $\epsilon>0$. Use the canonical dyadic lists
of radii with $M\le m_R<2M$, $M$ a power of two.

**Theorem.** Suppose each dyadic list with $u\ge n^{-3/10}$
passes at $V$. Then
$$
   \sum_R m_R^2\lesssim n^{279/59}V^{43/59},\qquad
   \alpha(P)\ge n^{15/59-o(1)}V^{-43/295}.                   \tag{2}
$$
In particular $V=n^{o(1)}$ suffices for a threshold
$k^{59/15+o(1)}$, and $V\le n^{5/172-\eta}$ for fixed
$\eta>0$ gives a power improvement on $k^4$.
Independently, if the full list passes at $V$, then
$$
              |\{R:m_R>0\}|\gtrsim n^{50/39}V^{-28/39}.       \tag{3}
$$

## 2. Selecting pivot tuples

Let a list pass, with $u\ge n^{-3/10}$. Set $H=VL/(un)$.
We have $H\ge 1/2$ since at any base a given radius occurs
at most twice by the two-circle rule. For each $(C,e)$
write $p$ for its number of records. Discard $p<5$, losing
at most $4(un/16)n^2$ records. Also discard $w(C,e)>4pH$,
losing at most $Vn^2 L/(4H)=un^3/4$ by (1).

In a dyadic class $q\le p<2q$ of remaining pairs we keep
$\gtrsim un^3$ records. For $j=3,4,5$ form every ordered
$j$-tuple of distinct recorded pivots in such a pair, keeping
the base. This gives $\gtrsim un^3q^{j-1}$ choices since
$p\ge5$. There are at most $n(64/u)^{j-1}$ pivot tuples,
so some tuple has at least
$$
                         \gtrsim n^2u^j q^{j-1}               \tag{4}
$$
distinct bases. A base and the pivot tuple determine the cell.
The tuple can be different for the different values of $j$.

For each of those bases all $j$ ranks are in a common interval
of length $8qH$. Split the ranks into consecutive blocks of
size $\lceil8qH\rceil$ with a possible shorter last block, and
allow unions of two adjacent blocks. Including a single block
when appropriate, this covers all these records in $O(L/B)$
boxes of list sizes at most $2B$, $B=\min(L,\lceil8qH\rceil)$.
Each interval of ranks defines its own list in each column.
In particular $B\ll qH$.

## 3. Two list estimates

For $j=5$ the [five-list bound](five-columns.md), summed over the
boxes, gives
$$
      n^2 u^5 q^4\lesssim (L/B)B^{39/11}
                    \ll L(qH)^{28/11}.
$$
Cancel $q$ using $28/11<4$ to obtain
$$
                  L\gtrsim n^{50/39}u^{83/39} V^{-28/39}.     \tag{5}
$$
This already proves (3), since the full list has $u\asymp1$.

For $j=4$ each signature allows at most 648 bases by the
[four-entry theorem](pivot-signatures.md#1-recovering-a-base-from-four-entries).
Thus
$$
           n^2 u^4 q^3\lesssim (L/B)B^4\ll L(qH)^3.
$$
This time the full power of $q$ cancels, giving
$$
                  L\gtrsim n^{5/4}u^{7/4} V^{-3/4}.          \tag{6}
$$

## 4. Energy and selection

For a dyadic list with $u<n^{-3/10}$ its energy is
$O(un^5)=O(n^{47/10})$ since $m_R=O(n^2)$. Otherwise combine
(6) to power $20/59$ with (5) to power $39/59$. The powers of $u$
average to two, giving
$$
                   L\gtrsim u^2 n^{75/59} V^{-43/59}.         \tag{7}
$$
Since the dyadic energy is $O(u^2 n^6/L)$, summing proves
the first part of (2).

The number of conflicts on four vertices is $O(n^3)$ by
the two-circle rule. Those on five vertices are bounded by
$\sum_{x,R} m_{x,R}^2\lesssim n^{34350/8747}$ by the
[unconditional estimate](harmonic-threshold.md), with
$m_{x,R}$ counting triangles at $x$ of radius $R$.
This exponent is less than $5-4(15/59)$. The number of
six-vertex conflicts is bounded by the energy in (2).
For small fixed $\epsilon>0$ sample independently with probability
$p=n^{15/59-1-\epsilon}V^{-43/295}$. The expected number
of conflicts is $o(np)$ by these three estimates, taking
smaller losses than $\epsilon$ in the incidence bounds.
Removing one point per surviving conflict proves (2).

## 5. A variant for larger widths

The following variant gives a second estimate and improves the
energy bound when $V>n^{2/57}$.
$$
           \sum_R m_R^2\lesssim n^{298/63}V^{29/42}.           \tag{8}
$$

For $j=3$ there are at most $O(L B^2)$ possible signatures
in all boxes together. Put $W=L(qH)^2$.
The number of bases with any of these signatures is
$$
        \lesssim n+W+(nW)^{2/3}+n^{6/11}W^{9/11}.             \tag{9}
$$
For details, use the [endpoint polynomial](three-pivot-refinement.md#1-the-endpoint-polynomial-and-the-second-family)
of degree at most 32 in the endpoint coordinates. Both endpoints
of each base of a signature lie on its polynomial zero set. For
each signature and one endpoint there are at most two choices
of partner by the first radius. There are $O(1)$ input zeros
per signature outside the absolutely irreducible real components
having a real arc and different from lines and circles. Each
remaining component occurs for $O(1)$ signatures by the
[endpoint multiplicity lemma](three-pivot-refinement.md#appendix-the-two-facts-about-the-endpoint-polynomial).
Their coefficient families have dimension at most three and
bounded degree by the factorization argument of
[five lists, §4](five-columns.md#4-counting-the-bases).
Apply [Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
to the **union** of these components, separately by degree.
This proves (9).

Combine (4) and (9) and divide by $q^2$. The powers of $W$
are at most one, so one obtains
$$
  n^2u^3\lesssim n+W_0+(nW_0)^{2/3}+n^{6/11}W_0^{9/11},
       \qquad W_0=L H^2 .
$$
The first term is negligible since $n^2u^3\ge n^{11/10}$.
Substituting $W_0=L^3 V^2/(u^2 n^2)$ gives
$$
        L\gtrsim V^{-2/3}\min(n^{4/3}u^{13/6},
                                 n^{34/27}u^{17/9}).         \tag{10}
$$
The term linear in $W_0$ would give $n^{4/3}u^{5/3}$ inside
the minimum, which is at least the first displayed term.

In (10), the first term divided by $u^2$ is at least
$n^{4/3-1/20}V^{-2/3}$ since $u\ge n^{-3/10}$. If the second
term is smaller, combine it to power $15/28$ with (5) to power
$13/28$. Thus in either case $L\gtrsim u^2 n^{80/63}V^{-29/42}$.
Summing the energy as before proves (8).

## 6. Scope

For numerical order a sufficient test for (1) is that each
base and each separator between successive list values split
at most $V$ cells. In fact only the average over these choices
is needed. Even that stronger test can be replaced by taking
a common pivot ordering with at most $V$ changes of side at
each base and separator on the subsequence of list records,
then using consecutive cells. The proof of (2) also permits
independent reordering of the radii at each pivot.

The standard [planar partition](paired-pivots.md#1-nearby-pivots-and-ranks)
at this scale only ensures $V=O(\sqrt{un})$ in general.
Indeed take degree $O(c\sqrt{un})$ with $c$ small enough to
make the cell count at most $un/32$, then divide each cell
into parts of size at most $\lfloor64/u\rfloor$. This adds
at most $un/63$ parts and multiplies the separator cost by
$O_c(1)$ since each initial cell has size $O_c(1/u)$. Neither that argument nor
the five-pivot theorem gives the hypothesis needed here for
all $P$. The structural consequence is that a sequence with
$\alpha(P)\le n^{1/4+o(1)}$ must have, for each fixed $\eta>0$
small enough and all sufficiently large $n$, at least one such
dyadic list failing (1) at $V=n^{5/172-\eta}$, even allowing
each pivot its own permutation.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
