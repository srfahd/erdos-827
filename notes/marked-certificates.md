# Finite lists from the unmarked vertices

**Fahd Afwallah · 23 December 2026 · Research proof for review**

We consider the groups in [marked rank, §§3–4](marked-rank.md#4-cancelling-the-marked-vertices)
with one or two marked positions per triangle. We use
[one marked vertex](one-mark-fiber.md) and
[two marked vertices](two-mark-fiber.md) to obtain many small
certificates for the actual marked positions. A certificate uses
equalities of circumradii. It requires no numerical radii.

## 1. Hypotheses and conclusions

Let $P$ consist of $N$ real plane points with no three collinear
and no four concyclic. Work along a sequence with $N\to\infty$.
Use the constants
$$
    \gamma=1/98,\qquad \lambda=1/3000,\qquad w=7/8+\gamma .
$$
The alternative constants $\gamma=1/300,\lambda=1/1200$
of [marked rank, §6](marked-rank.md#6-alternative-with-earlier-incidence-estimates)
work as well. For two marks assume also $\alpha(P)\le N^{0.251}$,
where $\alpha$ denotes the largest subset with pairwise distinct
circumradii on its triangles.

Here are the precise inputs from the marked comparison construction.
An ordering of the three positions is fixed for each triangle in
a family $\mathcal F$. There are $h=1$ or $2$ fixed marked positions,
and we call the other positions free. Write $m_R,d_{xR},D_x$ for
the counts in $\mathcal F$ at radius $R$, at vertex $x$ and radius
$R$, and at vertex $x$, respectively. We use
$$
 \begin{gathered}
   t=3-q,\quad \mu=7/4+u,\quad -\lambda\le u\le2\gamma,\quad
      0\le q\le u+\lambda,\quad s\le w,\\
      m_R\le N^{\mu+o(1)},\qquad d_{xR}\le N^{s+o(1)}.
 \end{gathered}
$$
A comparison $(A,A',\sigma)$ consists of an ordered pair
of disjoint triangles in $\mathcal F$ of a common radius and
one tuple $\sigma$ of $h$ witness indices in $P$. The comparisons
are distinct. A triangle on either side admits at most
$N^{K+o(1)}$ possible witness tuples. The comparison count is
$N^{p+o(1)}$, where
$$
     p=t+\mu+K,\qquad K\ge\begin{cases}
            \mu-s& (h=1),\\
            \mu& (h=2).
                      \end{cases}
$$
A group fixes $\sigma$ and the ordered tuples $e,e'$ of the
actual marked vertices of $A,A'$. The chosen groups have sizes
in $[D,2D]$ with $D\ge N^{p-h-2hw-o(1)}$. The comparison
count above is for the union of the chosen groups. All subpower errors
are uniform. We will use the additional cross-pair condition of
marked rank (8) only in §5.

**Proposition.** For $h=2$ discard the groups with equal lengths
of the two marked sides. This costs a vanishing fraction of
comparisons. For every remaining group put
$$
     r=4h,\quad f=6-2h,\quad
     \kappa=1-2\lambda-4\gamma,\qquad
     C_1=6^4,\quad C_2=10^8 .
$$
In a group of size $g$ there are $(1-o(1))g^r$ ordered
$r$-tuples of comparisons with the following properties.

* The $rf=16$ free vertices are distinct.
* Given those vertices, the actual $2h$ marked vertices belong
  jointly to a list of at most $C_h$ complex tuples defined by
  a fixed formula over $\mathbb Q$. In particular their joint
  coordinate degree over the field of the 16 inputs is at
  most $C_h$.

Within each group one can pack at least $N^{\kappa-o(1)}$
such certificates with mutually disjoint sets of free vertices.
There is a single sample $S$ containing the free vertices of
one certificate for **every** remaining group, of size
$$
 |S|\ll N D^{-1/f}\log N\ \le\
 \begin{cases}
     N^{9/32+\lambda/2+3\gamma/4+o(1)} &(h=1),\\
     N^{1/2+\lambda+2\gamma+o(1)} &(h=2).
 \end{cases}                                                   \tag{1}
$$
The sample uses only vertices occurring in free positions.
A vertex free in one comparison can be marked elsewhere.
The choices of comparisons and the grouping are combinatorial
data, and the witness indices themselves supply no coordinates.

These are local conclusions given the stated comparison family.
They do not require the failure of a rank estimate. They give no
guarantee that a sequence of point sets reaches either marked
stage, nor do they handle the stage with no marks. Finite lists
need not determine the true tuple uniquely or rationally.

## 2. Group sizes and exceptional equations

The group size lower exponents are
$$
 \begin{aligned}
   h=1:\quad p-1-2w
      &\ge t+2\mu-1-3w \ge 23/8-2\lambda-3\gamma,\\
   h=2:\quad p-2-4w
      &\ge t+2\mu-2-4w \ge \kappa .
 \end{aligned}                                                 \tag{2}
$$
Here $2u-q\ge-2\lambda$. In particular $\kappa>0.95$ for
both choices of constants. Let $\Delta_j$ bound the number of
comparisons in a single group containing any $j$ prescribed
distinct vertices in free positions. We have

| $h$ | $\Delta_1$ | $\Delta_2$ | $\Delta_3$ | $\Delta_4$ |
|---|---|---|---|---|
| 1 | $O(N^{1+s+o(1)})$ | $O(N)$ | $O(1)$ | $O(1)$ |
| 2 | $O(1)$ | $O(1)$ | | |

For one mark, specifying one free vertex leaves at most $N$
choices to complete its triangle and then at most $N^{s+o(1)}$
choices for the other triangle through its marked vertex.
Two free vertices on the same side determine that triangle.
With one on each side, complete the first triangle in at most
$N$ ways. The radius and the prescribed side of the second
allow at most two completions by general position. Three free
vertices already determine one triangle and a side of the other.
For two marks, one free vertex determines a triangle and the
other marked base has at most two completions at that radius.
In particular
$$
                    D/\Delta_1\ge N^{\kappa-o(1)}.             \tag{3}
$$

For two marks consider the comparisons where the two marked
sides have the same length. Fix the first triangle and one
endpoint of the second marked side. The prescribed length leaves
at most three choices on a circle for its other endpoint, and
the radius of the first triangle leaves at most two choices
of the last vertex. This costs $O(N^4)$ ordered pairs of
triangles before counting witnesses, hence $O(N^{4+K+o(1)})$
comparisons. Since $t+\mu\ge19/4-\lambda$, this is negligible.
The equality of lengths is constant on a group, so all surviving
groups retain their sizes.

For each fixed group the unknowns are the $r=4h$ scalar
coordinates of $(e,e')$. Each comparison gives a polynomial
equation by clearing the equality of squared circumdiameters.
Write $d=6$ for $h=1$ and $d=10$ for $h=2$. These bound the
degrees in the unknowns. Let $Z$ be any positive-dimensional
irreducible complex algebraic set through the actual tuple.
The number of comparisons in this group whose polynomial
vanishes identically on $Z$ is at most
$$
                \begin{cases}
                 O(N^2)&(h=1),\\
                 O(N^{251/300})&(h=2).
                \end{cases}                                   \tag{4}
$$
Indeed all required nonvanishings hold at the actual tuple.
They hold simultaneously on a nonempty open subset of $Z$,
giving infinitely many admissible complex solutions to these
particular equations.

For $h=1$ the free data give distinct ordered pairs of disjoint
unordered bases because the marks and $\sigma$ are fixed.
Apply [the one-mark theorem](one-mark-fiber.md). For $h=2$ the
free data give distinct ordered pairs of pivots, with at most
two occurrences of any point on each side. The marked bases
have nonzero unequal squared lengths. By [the two-mark theorem](two-mark-fiber.md)
the pairs admitting infinitely many solutions are covered by
the two exceptional plane equations there. Each contains at
most $O(N^{251/300})$ input points by [the curve bound](../curves.md)
and the hypothesis on $\alpha$. This proves (4), which is
$o(D)$ in both cases.

## 3. Short certificates and their lists

Work in one group. Starting with the full complex affine space
of dimension $r$, successively choose $r$ comparisons. At any
step the common zero set of the equations so far has a bounded
number of irreducible components, by Bézout. For every
positive-dimensional component through the true tuple, avoid
the $o(D)$ comparisons of (4) whose equations vanish identically
there. Avoid also comparisons using any previously used free
vertex, at cost $O(\Delta_1)=o(D)$ by (3). At each step
$(1-o(1))g$ choices remain. Every positive-dimensional
component through the true tuple drops dimension upon cutting.
If the tuple is already isolated, any additional cuts keep it
isolated. Thus after $r$ cuts it is an isolated complex solution.

The list consists of **all isolated solutions** of the chosen
cleared equations. There are at most $d^r=C_h$ by Bézout,
even if there are other components of positive dimension.
The list is defined over the coordinates of the free vertices.
For each coordinate, its possible values form a finite
constructible set over that field by elimination, so they are
algebraic. All conjugates of the whole tuple remain on the
list, giving the joint degree bound in characteristic zero.

For detail on the formula, a common zero $b$ is isolated if
and only if a polynomial of degree at most $d^r$ is nonzero
at $b$ and zero at all other common zeros. The reverse
implication follows from the open set where the polynomial
does not vanish. For the forward implication, the sum of
component degrees is at most $d^r$ by successive intersections,
keeping any component on which a cut is identically zero.
For each other component of dimension $j$ a generic linear
projection into $j+1$ coordinates separates $b$ from its image
closure. Indeed one can choose the projective center at infinity
so the fiber through $b$ misses the projective closure of that
component, by the dimension count for a general codimension
$j+1$ linear space through $b$. Such a projection is finite
on the component and the image hypersurface has degree at most
its degree. Pull back the defining equation and multiply over
the other components. Quantifying the coefficients gives the
claimed bounded formula over $\mathbb C$ with rational constants.
The choice to avoid components through the true tuple in the
construction need not be encoded in this formula.

The successive choices prove the count of certificates. For
packing, a given free vertex occurs in at most
$r\Delta_1 g^{r-1}$ ordered tuples. Greedily taking certificates
and forbidding their free vertices gives $\gg g/\Delta_1$
disjoint ones. This is a separate packing for each group.

## 4. A common sample

At any step of the construction at least $D/2$ comparisons
are still eligible. Sample vertices occurring in free positions
independently with probability $p_0=C D^{-1/f}$ for a sufficiently
large absolute constant $C$. Let $Z_0$ count eligible comparisons
whose $f$ free vertices are all sampled. Then
$$
        \frac{\operatorname{Var}Z_0}{(\mathbb E Z_0)^2}
               \ll \sum_{j=1}^f \frac{\Delta_j}{D p_0^j}.
$$
Indeed disjoint free sets give independent events, and for
each first comparison there are at most $\binom fj\Delta_j$
second comparisons sharing exactly $j$ free vertices. Their
joint inclusion probability is $p_0^{2f-j}$.

For one mark the first three terms tend to zero by (2) and
the table, since $3(23/8-2\lambda-3\gamma)/4>1+w$ and
$(23/8-2\lambda-3\gamma)/2>1$. For two marks the first term
tends to zero. The last term in either case is $O(C^{-f})$.
Thus a trial succeeds with probability at least $1/2$.
Use $O(\log N)$ independent trials at each of the $r$ steps.
Choose the comparison in each group using only the samples
seen so far. Conditional on the earlier choices the next
trials are fresh, and the same bounds apply. A union bound
over the at most $N^{3h}$ groups and all steps gives success
with probability tending to one. The expected size of the
union of samples is $O(ND^{-1/f}\log N)$, so Markov gives
a joint choice proving (1).

## 5. Including the free vertices of most comparisons

Suppose in addition that for each comparison and any two
free vertices $x,y$ on opposite sides,
$$
        b_{xy}=\sum_R d_{xR}d_{yR}
                  \le (D_x+D_y)N^{\mu-w}.                     \tag{5}
$$
This is the stopping test in [marked rank, §3](marked-rank.md#3-comparing-triangles-with-marked-positions).
We can enlarge the sample within (1) so that **every vertex**
in all but a vanishing fraction of comparisons has a bounded
list over at most 38 sampled vertices. This assertion counts
comparisons with their witnesses.

Write $M=N^{t+\mu+K+o(1)}$ for the remaining comparison count.
Consider each free vertex $x$ occurring in at least
$M/(N\log N)$ comparisons. Other vertices in free positions
account for at most $M/\log N$ comparisons. For a fixed such
$x$, regard its triangle as the first one, at the cost of at
most a factor two in counts. Each comparison gives a test
using the other $f-1$ free vertices. The tests may repeat
the same set of free vertices and are counted with multiplicity.

The numbers of tests containing any $j$ prescribed other free
vertices are at most
$$
 \begin{array}{c|c}
 j&\text{upper bound}\\ \hline
 1&N^{2+\mu-w+K+o(1)}\\
 2&N^{1+s+K+o(1)}\\
 3&N^{1+K+o(1)} .
 \end{array}
$$
Only $j=1$ is needed for two marks. For another free vertex
on the same side as $x$ there are at most $N$ ways to complete
the triangle and $N^{\mu+o(1)}$ choices of the other triangle.
Across the two triangles use (5) and $D_x,D_y\le N^2$. For
$j=2$ one of the two free pairs is complete, hence has at most
$N$ possible marked vertices. The other triangle has a fixed
free vertex and a prescribed radius. For $j=3$ both free pairs
are given and choosing one marked vertex fixes the radius,
allowing at most two choices for the other. In every case the
witness count contributes at most $N^{K+o(1)}$.

Use the preceding second moment argument now with probability
$N^{-3/4}$, dividing the table entries by the number of tests
and multiplying by $N^{3j/4}$. The resulting terms tend to
zero, since
$$
    w-q>3/4,\qquad t+\mu-2-s>3/2,\qquad t+\mu-2>9/4 .
$$
Find two successful tests per such $x$, requiring different
triangles on its side. After the first success, excluding
that triangle removes at most $N^{\mu+K+o(1)}$ comparisons,
negligible against $M/(N\log N)$. Again take fresh trials
in the second step and $O(\log N)$ repetitions per step.
This adds $O(N^{1/4}\log N)$ sample vertices. It fits within
(1) since $D\le N^{2+s+o(1)}$ for one mark and $D\le 2N$
for two, by fixing the first triangle in a group and counting
the choices for the second.

For each of the two tests the joint list for its marked
vertices is already available from 16 inputs. All free vertices
other than $x$ in that test are sampled. Each candidate tuple
therefore specifies a squared circumdiameter from the other
triangle and a base for $x$. Require nonzero side squares and
determinants, nonzero squared circumdiameters, and distinct
witness circles in the two tests. The true two circles differ
by general position because the triangles through $x$ differ.
For each choice from the two lists there are at most two
circles on each base and at most two intersections per pair
of distinct circles, also over $\mathbb C$ with the bilinear
squared distance. Thus $x$ belongs to a list of at most
$8 C_h^2$ points over at most $2(16+f-1)\le38$ inputs.

The covered comparisons involve at least $N^{t-o(1)}$ distinct
triangles, since a fixed triangle appears at most
$N^{\mu+K+o(1)}$ times, and hence at least $N^{t-2-o(1)}$
vertices. This gives individual bounded-degree descriptions
over small parts of a common sample. It gives no bound independent
of $N$ on the joint degree of all recovered vertices.

For the version obtained by pruning all ties directly, see
[finite recovery in both directions](all-fibers.md). That argument
does not require a fixed witness tuple and uses a stronger
curve estimate at its lower threshold for the number of pivot pairs.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
