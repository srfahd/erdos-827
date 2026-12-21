# A power gain for heavy balls of the random circumdisk metric

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ be a planar set of $n$ points, no three collinear and no
four concyclic. Write $\alpha(P)$ for the largest size of a subset
with all triangle circumradii distinct. Determining the least
$n_k$ forcing $\alpha(P)\ge k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

Use N for [nested partitions](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/nested.md), J for [joint partitions](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/joint.md),
and S for [shared groups](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/shared.md). For a collection $\mathcal C$
of triangles let $E(\mathcal C)$ be the sum of squared radius
multiplicities in $\mathcal C$. Write
$e=1018/205$ and $\beta=43/205$. Use $\lesssim$ for logarithmic
losses.

## Main result

For a nonempty collection $\mathcal T$ of unordered triangles on
$n$ points $P$, write

$$
 d_{\mathcal T}(a,c)=\Pr_{\triangle\in\mathcal T}
 [\text{exactly one of }a,c\text{ lies inside the open circumdisk of }
 \triangle].
$$

The triangle is uniform. In particular this uses **one circle**
and no auxiliary cuts, and the distribution may be chosen
from the actual subcollection being tested.

Fix $0<\varepsilon\le1$, $t=n^\tau$ with $0<\tau\le1/1000$,
ignoring rounding. Call a label heavy if

$$
 |\{c:d_{\mathcal T}(a,c)\le 1/t\}|\ge n/t^{2-\varepsilon}.
$$

Let $\mathcal H$ contain the triangles of $\mathcal T$ with at
least one heavy vertex. Then

$$
 E(\mathcal H)\lesssim n^e t^{-\beta\varepsilon/100}.             \qquad (1)
$$

This gives a power gain for **any** positive dimension deficit
below two. For instance, if $\mathcal T$ is the full triangle
set and every label is heavy, this improves the general
selection exponent, by N §7. The condition on the metric is essential to this argument. It gives the following unconditional inverse
theorem. On any sequence with $\alpha(P)\le n^{212/1025+o(1)}$,
all but at most $n t^{-\beta\varepsilon/(200e)}$ points are
nonheavy for the full triangle metric. Indeed otherwise take the
induced set on the heavy points. Its size $N$ exceeds the
displayed threshold, and by (1) its energy is at most
$N^e t^{-\beta\varepsilon/200}$ up to logarithms. Hence
$N^6/E\gtrsim n^{212/205}
t^{(1-(212/205)/e)\beta\varepsilon/200}$, contradicting
the sampling estimate N §7, since the transfer stays well below
the one-quarter exponent on $N$. The same property holds upon
recomputing the metric on any induced subset of size $n^{1-o(1)}$.

## 1. Saving from sparse sign classes

Take one list of polynomial tests per endpoint role. The sum
of the degrees of all tests in each list is $O(t)$ and all
signs on the labels are strict. Consider
some of the sign classes in the first role, disjoint groups
of sizes at most $C n/m_A$, and some of those in the second
role with sizes at most $C n/m_B$. There must be at most
$C m_A,C m_B$ chosen groups, respectively. It suffices that
each represented sign vector determines its group uniquely.
Use $1\le m_A,m_B\le t^3$, put $M=m_A m_B$,

$$
 Z=\max(1,t M^{1/4}/\min(m_A,m_B)).
$$

Suppose each counted triangle has one designated pivot and a
designated order of anchors belonging to the respective listed
groups. Suppose for each pivot and radius at most $Mw$ ordered
group pairs are occupied. Then the counted energy satisfies

$$
 E\lesssim n^e M^{1/4} Z^{3/205}w.                              \qquad (2)
$$

At $m_A=m_B=t^{2-v}$ this amounts to $t^{1-101v/205}w$ in
place of J's $t^{(2-v)104/205}w$. Even one role with a saving
suffices. For $m_A=t^{2-v}$ and $m_B=t^2$ it amounts to
$t^{1-49v/205}w$.

Here are details of the modification of J §§1–3. Set

$$
 D=n^{66/205}Z^{1/205},\qquad R=D/M^{1/4},\qquad
 S_0=(D/Z)^{1/3}.
$$

Use the motion schedule of N starting with a special dyadic
$k_1\asymp t$, then continue the usual schedule with scale $S_0$
and prefix $P_1=k_1$. Thus $Q=P_J\asymp S_0$ up to absolute
constants. In the positions the first step merely takes the
given sign groups (generic perturbations preserve all these
strict tests). **One group can be disconnected**. Only subsequent
steps are ordinary chamber partitions independently on each list,
with the remaining degrees $k_i$ for $i\ge2$ and the final
local degree

$$
 R_0=\lceil R k_1/Q\rceil .
$$

Thus the product of those ordinary local degrees is comparable
to $R$. Each group has $\lesssim R^2$ leaves and loses
$\lesssim R^2$ wall points, as in J. In the first plane each
leaf holds $\lesssim n/(m_A R^2)$ labels, so the matched pair
budget is $N_A=n^2/(m_A R^2)$, likewise $N_B$ and
$W=N_A N_B=n^4/D^4$. Horizontal overlaps cost
$\lesssim W/R$ quadruples, by straddling in the ordinary
position trees separately.

Use one common motion tree per plane and orientation on all its
matched pairs. After the first step the number of compatible
position group and motion chamber pairs is $O(k_1^4)$,
**without any factor for the number of groups**. Indeed the
initial endpoint of the witnessing lift, with its tolerance
below the distances to all test walls, lies in the correct
strict signs. A chamber of the product of the motion polynomial,
clock coordinate and all pulled-back first tests in four
dimensions determines both the motion chamber and at most
one chosen position group. The total degree is $O(k_1)$. Later
ordinary steps give $C^i P_i^4$ compatible histories as in N (5).

For any step after the first with prefix $P'=P_{i-1}$, the
failure estimate of N (6), normalized by $N_A$, is bounded up
to logarithms by

$$
 \frac{(P')^4 (Q/P')^2 k_i^{10} R_0
          (n/(m_A R^2))^2}{N_A}
 \ll \frac{(P')^2 Q t k_i^{10}}{m_A R}
 \ll (P'/S_0)^{1/3},
$$

using $S_0^3\le m_A R/t$ and
$k_i^{10}\le(S_0/P')^{5/3}$. For the first step instead count
$O(m_A)(Q/k_1)^2$ depth-$J$ position histories up to logs,
so the normalized cost is $\lesssim k_1^{10}/R_0\ll S_0^{-1/3}$.
The same estimates hold on the second side. All obstruction
degrees are $O(R_0)$.

The remaining weighted product argument of N §5 is unchanged,
including the pivot degree reduction, since any pair belongs to
a unique group, the two full motion trees are independent, and
the normalized failure bounds just established hold. Thus the
cost of all irreducible sextics is at most

$$
 \lesssim n^{4/9}W^{17/18} S_0^{-1/18}
 = n^{38/9}D^{-205/54}Z^{1/54}=n^3 .
$$

For numerical room, $1\le Z\le t^{5/2}$, so for large $n$,
$n^{0.320}<R\le D<n^{0.323}$ and
$n^{0.106}<S_0<n^{0.108}$. In particular $R_0\gg n^{0.212}$,
$W/S_0^7>n^{1.94}$, $W<n^{2.72}$ and $n/S_0>n^{0.89}$.
N (3) and J's direct overlap estimate apply with slack. Smaller
components cost $\lesssim n^3$ by N §6 since
$W\le n^{556/205}$.

Finally apply the last paragraph of J §2 within each first
position group pair, using residual degree $R$ in place of its
$D$. The group may be disconnected because only the ordinary
**subsequent** local chambers enter separator counting here.
Exceptional radii cost $O(n^3R)$ in pinned energy by the
two-circle rule and the wall losses $\lesssim n^3 R^2$.
The sum of squared counts over pivot, original groups and radius
is thus $\lesssim n^3R^3$. Cauchy over $nMw$ possible keys
per radius gives $n^4MwR^3$ up to logs, proving (2).

## 2. Sampling circumdisks

Sample $\lfloor t\rfloor$ independent triangles of $\mathcal T$
and test membership in their open disks. Each test can be made
strict on all labels by shrinking the disk slightly while preserving
every label's membership. There are $O(t^2)$ occupied sign classes,
by the planar arrangement bound. With probability at least
$1-n^{-10}$ all classes have $d_{\mathcal T}$-diameter at most
$30\log n/t$, by the pair union bound. Moreover each heavy point
has probability bounded below of lying in a class of size at least
$c n/t^{2-\varepsilon}$ for an absolute $c>0$. Indeed each point of
its metric ball remains in the same class with probability at
least $(1-1/t)^{\lfloor t\rfloor}$, and the number retained in
the ball cannot exceed its original size. Consequently $O(\log n)$
trials suffice to have the diameter bound for all trials and to
put each heavy point in such a large class in some trial.

For the other anchor role we can use standard rank tests as in
J §4. Use $F_x$ for the right cumulative radius distribution among
all valid pairs through $x$ and $f(x,a,b)=F_x(R(xab))$, assigning
zero on invalid triples. Set

$$
 d_*(b,b')=\mathbb E_{x,a}|f(x,a,b)-f(x,a,b')|.
$$

There is a list of $O(t)$ strict bounded-degree tests with
$O(t^2)$ classes of $d_*$-diameter at most $30\log n/t$. Take
independent cuts $f(x,a,b)>r$ at uniform $x,a$ and uniform real
$r\in[0,1]$. Each nonconstant test is just a radius test at a
threshold strictly between consecutive attained values, admitting
an extra small positive threshold below the least positive value.
Clear denominators in the squared-radius test and treat invalid
labels as excluded by strict signs, shifting the resulting polynomial
by a sufficiently small negative constant if needed. Constant tests
may be omitted. The same union bound gives the claim.

## 3. Transferring a circumdisk rank to the radius distribution

Write $\delta=\varepsilon/100$, $u=t^{-1+3\delta}$,
$\eta=t^{-1+2\delta}$. Fix one successful disk sample and choose
a replacement $a'$ uniformly from the sign class of $a$,
independently given its class. Let $\mathcal T_{xb}$ be the set
of $z$ with $xbz\in\mathcal T$, for each ordered pair $x\ne b$.
Write $r_{xb}=|\mathcal T_{xb}|$. Call a row long when
$r_{xb}\ge n t^{-\delta}$. Short rows together support at most
$n^3 t^{-\delta}$ ordered triples from the collection.
For positive rows put

$$
 d_{xb}(a,a')=\Pr_{z\in\mathcal T_{xb}}[
          \text{the open disk of }xbz\text{ separates }a,a'].
$$

The weighted mean over ordered rows with weights
$r_{xb}/(6|\mathcal T|)$ is precisely $d_{\mathcal T}(a,a')$.
Thus for every pair in a common class,

$$
 n^{-2}\sum_{x,b\text{ long}} d_{xb}(a,a')
 \le t^\delta d_{\mathcal T}(a,a')
 \lesssim t^{-1+\delta}.
$$

Summing also over uniform $a$ and its replacement, the mass
with $d_{xb}(a,a')>\eta$ is $\lesssim t^{-\delta}$.
Here and below masses are normalized by all $n^3$ ordered
draws before any restriction to witnesses. Triples where the
replacement equals $x$ or $b$ cost $O(1/n)$ because replacement
preserves the uniform distribution.

Fix a long row. With $v=b-x$ and $J_0$ the quarter turn write

$$
 \lambda_y=\frac{|y-x|^2-v\cdot(y-x)}
                    {2\det(v,y-x)} .
$$

The circle through $x,b,y$ has center
$x+v/2+\lambda_y J_0 v$ and radius
$|v|\sqrt{1/4+\lambda_y^2}$. Its pencil parameter is viewed on
the real projective line, with endpoints at infinity identified.
The disk of $xbz$ contains $y$ exactly when
$\det(v,y-x)(\lambda_y-\lambda_z)<0$.
The empirical measure of $\lambda_z$ on this row has distinct
atoms of mass $1/r_{xb}$, by general position.

Thus if $d_{xb}(a,a')\le\eta$, **one of the two arcs** joining
$\lambda_a$ to $\lambda_{a'}$ has measure at most
$\eta+2/r_{xb}$ including endpoints. If the determinant signs
agree, use the ordinary interval. If they differ, use the
complementary arc through infinity. The equal parameter case
is trivial. In particular for any fixed threshold on radius,
the fraction of $a\in\mathcal T_{xb}$ admitting any such $a'$
on the opposite side of the threshold is $O(\eta+1/r_{xb})$.
Indeed a separating arc must meet one of at most two boundary
points of the threshold on the pencil. On either side of such
a point there are at most $r_{xb}\eta+O(1)$ eligible atoms
before that mass is exceeded.

For each $x$, take $O(1/u)$ radius separators whose rank levels
form a mesh of width at most $u$, possible with gaps $O(1/n)$
in the attained ranks by J (4). Equivalently, test the ranks
against all integer multiples of $u/2$ and realize each
nonconstant test by an intermediate radius threshold. Thus
$|f(x,a,b)-f(x,a',b)|>u$ forces at least one such crossing.
For the low-$d_{xb}$ events their fraction among this row's
true witnesses is at most $O((\eta+1/r_{xb})/u)=O(t^{-\delta})$.
Combining the rows proves that on the ordered triples of
$\mathcal T$ the number of failures in expectation over the
first replacement is $\lesssim n^3t^{-\delta}$, including short
rows as failures.

## 4. Counting support

Independently replace $b$ by $b'$ in its class from the second
test list. Since under the full unconditioned sample $a'$ is
uniform and independent of $x,b$, the second replacement
has mean absolute rank error $O(\log n/t)$ over all ordered
draws. Thus errors above $u$ count $\lesssim n^3t^{-3\delta}$
in expectation, also when restricted to the true witnesses.
Except for $\lesssim n^3t^{-\delta}$ ordered triples from
$\mathcal T$, at least half the products of replacements are
therefore within $2u$ in rank of the original triple. Apply
Markov and sum over all trials.

For each triangle of $\mathcal H$ designate any heavy point as
$a$, order the others as $x,b$, and take a successful trial
where $a$ lies in a class of size at least
$c n/t^{2-\varepsilon}$. Discard the exceptional triples just
bounded. Also discard $b$ labels in classes smaller than
$n/t^{2+\delta}$, costing $O(n^3t^{-\delta})$ triples by the
arrangement count. S (1) bounds the energy of all discarded
triangles by the right side of (1).

At a fixed trial, bucket the two class sizes dyadically, writing
them as comparable to $n/m_A$ and $n/m_B$ respectively. For
each pivot and radius every supporting product in this bucket
has at least half of its pairs within $2u$ in rank of that
radius. These products are disjoint, each with mass
$\gg 1/M$, and by J (4) all near pairs together have mass
$O(u+1/n)$. Thus (2) applies with $w=O(u)$.

Ignoring harmless constant factors, write $m_A=t^{2-v}$ and
$m_B=t^{2-w_0}$ with $v\ge\varepsilon$ and $w_0\ge-\delta$.
Then

$$
 M^{1/4} Z^{3/205}
 = t^{1-(52(v+w_0)-3\max(v,w_0))/205}
 \ll t^{1-(49\varepsilon-52\delta)/205}.
$$

Here $Z\ge1$ without the maximum, and
$(49\varepsilon-52\delta)/205-3\delta>\beta\delta$.
Cauchy over the logarithmically many buckets and trials finishes
the proof.

## Variations

1. The proof with $d_{\mathcal T}$ replaced by $d_*$ is simpler,
using J §4 and Markov for both replacements. This gives a
power gain for any deficit in empirical radius-rank dimension
below two at these scales. The full-sample ranks in
[the digit examples](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/notes/digits.md) do not show such a deficit.
2. One can choose only some of the ordered rows, and only a
subset of labels within each row, for the sampling distribution.
The uniform distribution on the resulting ordered triples
works with $6|\mathcal T|$ replaced by their count, provided
each counted triangle has an orientation $(x,b,a)$ among
these sampled triples with the heavy vertex in the $a$ role,
opposite the sampled row $(x,b)$. Count each triangle once. This permits testing
a product subcollection in isolation. If the multiplicity
per unordered triangle is bounded, all mass estimates still
hold up to a constant.
3. No common metric or chart is required between a subset and
its parent set. On the other hand, the argument needs a
quantitative lower bound on ball populations at a polynomial
scale to deduce a better selection exponent in general.

The script `experiments/disks.py` checks the pencil argument
and sampling identities on finite examples. It does not test
the asymptotic incidence estimates.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
