# Reconstruction outside a set of size $O(\alpha^{35/9})$

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points with no three collinear
and no four concyclic, and let $\alpha=\alpha(P)$ be the largest
size of a subset whose triangles have pairwise distinct circumradii.

**Theorem.** There is an absolute constant $C$ and a set
$S\subset P$ of size at most $Cn^{9/28}$ such that, with at most
$C\alpha^{35/9}$ exceptions, every point $x\in P$ admits a partner
$y\in P$, possibly $y=x$, and five comparisons of the form
$$
                          R(Xab)=R(Ycd)                         \tag{1}
$$
using 20 distinct points of $S$, none equal to $x,y$. The ordered
pair $(x,y)$ is the unique complex solution for $(X,Y)$ after
squaring and clearing denominators. In particular its coordinates
are in the field generated over $\mathbb Q$ by the 20 input
points. Neither the radii nor any pivot positions are supplied.

For instance if $\alpha\le n^{1/4}$, the exceptional set is
$O(n^{35/36})$. The result gives a reduction beyond exponent
four. To prove $n_k\ll k^{35/9}$ in [Erdős 827](https://www.erdosproblems.com/827),
it suffices to do so on configurations where every vertex outside
a specified sample of size $O(n^{9/28})$ has such a certificate
over the sample, with its partner included in the configuration.
Indeed the construction below can keep both recovered vertices
of every successful certificate. If $n>2C\alpha^{35/9}$, their
union with $S$ has size at least $n/2$ and has rainbow number
at most $\alpha$. The sample bound changes by a constant factor.

This is a conditional route to a threshold, not a proof of
that threshold for the restricted class. The
[tree reconstruction theorem](../sample-trees.md) gives a
smaller sample at $\alpha$ very close to $n^{1/4}$, using
deeper expressions with many inputs. Here we retain five
equations and a common sample up to the range
$\alpha=o(n^{9/35})$. We use no previous bound on the number
of equal-radius pairs sharing a pivot.

## 1. Finding many pairs to recover

On any $H\subseteq P$ of size $m$ call an ordered pair of
pivots $x,y\in H$ rich if at least $C_0m^{19/7}$ distinct
ordered pairs of unordered bases on four distinct points of
$H\setminus\{x,y\}$ give (1) at $x,y$. The constant $C_0$
is sufficiently large for [the unconditional uniqueness theorem](two-pivot-energy.md)
and the five cuts in §2 below. **Allow the diagonal** $x=y$.
The theorem there starts with two real pivots with no
distinctness requirement. It uses distinctness only between
a changed pivot and its proposed replacement.

If fewer than $m/2$ vertices occur in rich pairs, take the
remaining set $B$ of size at least $m/2$. In $B$ the numbers
of pairs of different equal-radius triangles on four, five
and six points are, respectively, at most
$$
             O(m^3),\quad O(m^{26/7}),\quad O(m^{33/7}).      \tag{2}
$$
Indeed a triangle and one of its sides allow at most two
triangles on that side at the same radius. For five points
take the common vertex as both pivots. For six choose one in
each triangle. Apply the definition of $B$ to these choices.

Sample each point of $B$ with probability $p=c m^{-26/35}$.
After deleting a point from each sampled conflict the expected
lower bound on the number left is
$$
     \tfrac12 c m^{9/35}
           - O(c^4 m^{1/35}+c^5+c^6 m^{9/35}).
$$
A sufficiently small absolute $c>0$ gives
$\alpha\gg m^{9/35}$. Consequently whenever
$m>C_1\alpha^{35/9}$, for a sufficiently large absolute $C_1$,
at least $m/2$ vertices of $H$ have rich partners.

## 2. A sample for a constant fraction

For each of those vertices fix one rich pair containing it.
We can take the vertex first by interchanging the sides.
The five-cut argument in [two-pivot energy §5](two-pivot-energy.md#5-counting-alternative-solutions)
makes at least half the records of the pair available at
each step. Indeed any fixed false pair satisfies at most
$C_2 m^{19/7}$ records, and at most $6^4$ such false pairs
need be avoided at any one step. Increase $C_0$ accordingly.
Previously chosen endpoints cost only $O(m^2)$ records apiece.

At a step sample each point of $H$ independently with probability
$\pi=C_3m^{-19/28}$, sharing the sample across the fixed pairs.
The constants can be chosen with $C_1$ large enough that
$\pi\le1$ whenever this step is needed. A fixed set of $j$
prescribed endpoints occurs in at most $O(m^2),O(m),O(1),O(1)$
records for $j=1,2,3,4$ respectively. This follows by fixing
all but one endpoint, then using the two-circle rule.
If $Z$ is the number of available records for a fixed pair with
all four endpoints sampled, then
$$
 \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
 \ll \frac{m^2}{m^{19/7}\pi}+
     \frac{m}{m^{19/7}\pi^2}+
     \frac{1}{m^{19/7}\pi^3}+
     \frac{1}{m^{19/7}\pi^4}.
$$
Indeed disjoint records are independent and overlap in $j$
positions gives joint probability $\pi^{8-j}$. The first
three terms tend to zero and the last is $C_3^{-4}$. Take
$C_3$ sufficiently large. Chebyshev gives probability of failure
at most $1/100$ for each step, using fresh samples conditional
on the previous steps. Choose an available record whenever
possible. After five steps the expected number of failed
vertices among the ones with fixed rich pairs is at most
$m/20$. The expected union size of the five samples is
$O(m^{9/28})$. Markov's inequality for both counts therefore
gives a joint choice with at least $m/4$ vertices recovered
and sample size $O(m^{9/28})$. Each successful pair is
uniquely recovered by the five chosen comparisons.

## 3. Iteration

Begin with $H=P$. Remove both vertices of all successful
pairs, retain their certificates and add all sampled points
to $S$. Repeat on the remaining set until its size is at most
$C_1\alpha^{35/9}$. Since the sizes drop by a factor at most
$3/4$, the sample sizes sum to $O(n^{9/28})$. The certificates
still have their original 20 inputs in $S$. This proves the
theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
