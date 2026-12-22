# Large pair agreements after excluding arbitrary additional pivots

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ planar points with no three collinear and
no four concyclic. Write $R_x(e)=R(xab)$ for an unordered base
$e=\{a,b\}$ disjoint from $x$, and say that $e,f$ agree at $x$
if both entries are defined and equal. Let $m_R$ count unordered
triangles of radius $R$, and $\mathcal E=\sum_R m_R^2$.

We derive a necessary configuration at high energy. It may help
in improving the [unconditional bound](harmonic-threshold.md) in
[Erdős 827](https://erdosproblemaday.com/problem/827). The proof
combines a [joint tail over triples](notes/three-exceptions.md)
with the rank argument from [two pivots](paired-pivots.md).
We do not exclude the resulting configuration.

## 1. Statement

Suppose along a sequence
$$
      \mathcal E\ge n^{6-g-o(1)},\qquad 1\le g\le 5/4.
$$
After passage to a subsequence there is a dyadic class of radii
$M\le m_R<2M$ such that its list of $L$ radii gives $t=un^3$
records $(x,e)$ with $R_x(e)$ on that list, where
$$
  u=n^{-c+o(1)},\qquad 0\le c\le g-1,\qquad L\le u^2n^{g+o(1)} .
$$
Indeed some class has energy at least $n^{6-g-o(1)}$. Its energy
is at most $O(u^2n^6/L)$ by comparability, and at most $O(un^5)$
by the two-circle rule. These inequalities give the assertions
on choosing a convergent subsequence of $-\log_n u$.

Write $D=9H_9-1=6849/280$ with $H_j=\sum_{i=1}^j 1/i$.
Fix exponents $0<r\le b\le1/4$ satisfying
$$
        \tau=\frac{6+c-b}{D},\qquad
        \tau+b+\frac32 r < \frac52-2g+\frac32 c.               \tag{1}
$$
Put $m=\lfloor n^r\rfloor$.

**Theorem.** For $\gg un^2$ distinct central bases $e$, there
are $\gg un/m$ disjoint groups of $m$ pivots for $e$. In each
group $A$ the entries of $e$ are distinct radii on the list.
For each unordered pair $x,y$ of $A$ prescribe any set
$Z_{xy}\subseteq P\setminus\{x,y\}$ of at most $\lfloor n^b\rfloor$
points. The choices can be made after seeing $A$ and $e$, and
can differ for every pair. One can choose at least
$$
                        \lfloor n^{\tau+b-r}\rfloor             \tag{2}
$$
other bases **per pair** such that

* each agrees with $e$ at $x,y$ and nowhere else in $A\cup Z_{xy}$,
* both its endpoints avoid $A$, $Z_{xy}$ and $e$,
* all chosen bases for all pairs in this group have disjoint endpoints.

The last condition applies within one group. There is no claim of
disjointness across different groups or central bases.

For instance if $\mathcal E\ge n^{4.92-o(1)}$, we may take
$r=b=0.038$ and get more than $n^{0.243}$ disjoint witnesses
per pair. Alternatively $r=0.02,\ b=0.06$ gives more than
$n^{0.282}$ per pair and permits a larger forbidden set.
These conclusions are uniform in the density exponent $c$.
Taking $r=b$ gives a positive range whenever $g<10295/9132$,
including $g=9/8$. At $g=5/4$, (1) gives a positive range
only if $c>3360/19987$. The denser case is still open, as is
the exclusion of these configurations even when (1) holds.

## 2. A simultaneous exceptional count

Fix $\eta>0$ sufficiently small in terms of the slack in (1)
and $r$. Put $T=n^{\tau+\eta}$ and $U=n^{\tau+b+2\eta}$.
Write $k_X(\rho)$ for the number of bases of signature $\rho$
at the ordered triple $X$ of distinct pivots. We can use
either radii or four times their squares. By the
[joint tail (6)](notes/three-exceptions.md#5-a-joint-tail-over-all-pivot-triples),
$$
       \sum_{X,\rho:\ k_X(\rho)\ge T} k_X(\rho)^2
            \lesssim n^9 T^{2-9H_9}+n^2 .                     \tag{3}
$$
Here $\lesssim$ permits an arbitrarily small fixed power of $n$.
Indeed, sum the tail dyadically up to $O(n)$ by the two-circle
rule. The $j=1$ term costs $O(n^2)$ up to that loss. For $j\ge2$,
the sum for each $j$ is dominated by its first term. The powers
of $n$ at the first term increase up to $j=9$, since
$(\tau+\eta)(H_8+1)<1$ even for $c=1/4$ and $b=0$.

Call $(x,y,e)$ with distinct pivots outside $e$ spoiled if
for some set of at most $2n^b$ other
pivots, at least $U$ bases agree with $e$ at $x,y$ and also at
one or more points of that set. We require no list condition in
this definition. For each spoiled record, agreements at triples
of multiplicity below $T$ explain at most $2n^b T<U/2$ of the
bases. The others contribute to (3), by counting $e$ and the
agreeing base in that order. Thus the number of spoiled records
is
$$
  \lesssim (n^9 T^{2-9H_9}+n^2)/U=o(t).
$$
The first exponent after division is
$9-D\tau-b-9H_9\eta=3-c-9H_9\eta$. The estimate includes a
power saving and allows the excluded set to vary with the record.

## 3. Grouping pivots and controlling small pair multiplicities

Take $h=n^{r+\eta}/u$. Use the
[planar partition for list ranks](paired-pivots.md#1-nearby-pivots-and-ranks)
with $O(n/h)$ cells of size $O(h)$. For a base and a cell
write $p$ for the number of records there and $w$ for the span
of their ranks in numerical order, zero when empty. The separator
bound gives $\sum w\ll n^2L\sqrt{n/h}$. Discard each base and cell
for which
$$
      p<n^{r+\eta/2}\quad\text{or}\quad
      w>n^\eta pL/(u\sqrt{nh}).
$$
The respective losses are $O(t n^{-\eta/2})$ and $O(t n^{-\eta})$
records. This step precedes counting pairs, so we can charge
the entire remaining range of rank differences directly.

Among records in any surviving group of $p$ pivots, a pair with
different entries is light if fewer than $4U$ bases agree with
$e$ at both. Give each ordered pair weight $1/p$. In a dyadic
range $q\le p<2q$ the weight of all light pairs is at most
$$
        O\left(\frac{nh}{q}\,L\,
                   \frac{n^\eta qL}{u\sqrt{nh}}\, U\right).
$$
Indeed, the factors count the possible pivot pairs with their
weight, first ranks, second ranks and bases. The ranks are
distinct so an interval of radius less than one gives no pairs.
Summed over all ranges and divided by $t$, this is at most
$$
 n^{2g-5/2-3c/2+\tau+b+r/2+7\eta/2+o(1)}=o(n^{-r})
$$
by (1). The weight of spoiled pairs is $o(t/m)$ because of
the lower bound on $p$. Pairs of identical entries also have
weight $o(t/m)$, since each radius occurs at most twice on a
given base. Hence the sum, over surviving groups, of the numbers
of bad pairs divided by $p$ is $o(t/m)$. A bad pair is light,
spoiled or has identical entries.

In each group take disjoint independent sets of size $m$ in
the graph of bad pairs until none remains. If $\ell$ vertices
remain and the original graph had $a$ edges, the independent
set bound gives $\ell^2\le m(2a+\ell)$, for example by ordering
the vertices randomly and taking those preceding every neighbor.
Thus $\ell\le m+\sqrt{2ma}$. Summing the first term costs
$o(t)$ by the lower bound on $p$. The sum of the second terms is
at most $\sqrt{2m\sum p\sum(a/p)}=o(t)$ by Cauchy–Schwarz.
This packs all but $o(t)$ records. At most $n^2$ central bases
have any groups and each uses at most $n$ records. The bases
using at least $un/4$ records in the packing must therefore
number $\gg un^2$. The packing was performed separately for each
base and each cell, so the groups for a base use disjoint pivots.

## 4. Simultaneous disjoint witnesses

For one group $A$ and one pair $x,y$, at least $4U$ bases
agree with $e$ there. Excluding any further agreement in
$(A\setminus\{x,y\})\cup Z_{xy}$ removes fewer than $U$ since
the pair is unspoiled. Removing all bases meeting $A\cup Z_{xy}$
or $e$ costs $O(n^b)=o(U)$ by the two-circle rule at $x$.
This leaves at least $2U$ bases for each pair.

A base now belongs to only one pair, since it agrees with $e$
at exactly those two pivots within $A$. At any fixed endpoint
there are at most $2m$ bases over **all** the pairs, since for
each pivot the endpoint and the prescribed radius permit at most
two partners. Consequently each candidate meets at most $4m$
others.

For every pair split its candidates into batches of $B=64m$,
dropping remainders. There are at least as many full batches
as required by (2), since $U/m\ge n^{\tau+b-r+2\eta}$.
Choose one candidate independently and uniformly from each
batch. For any two intersecting candidates in distinct batches
the event of choosing both has probability $1/B^2$. It depends
on two batches, so it is independent of the family of all events
except at most $8mB$ others involving those batches. Since
$\exp(1)(8mB+1)<B^2$, the
[symmetric Lovász local lemma, Theorem 6.1.7](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec10-14.pdf#page=3)
gives a choice with no intersections. This proves the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
