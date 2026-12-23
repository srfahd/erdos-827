# Radius lists through a fixed pivot on two curves

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $A,B$ be finite sets of at most $N$ real points each, lying
respectively on irreducible plane curves $\Gamma,\Lambda$ of
degree at most $D$, each with a real arc, neither a line nor a
circle. They need not be distinct. Fix a real pivot $x$ and count
ordered pairs $(a,b)\in A\times B$ giving noncollinear triples.
Write $k(r)$ for their multiplicities by squared circumdiameter
$r=F_x(a,b)=4R(xab)^2$.

**Theorem.** For every nonempty list $\mathcal L$ of $L$ distinct positive labels,
$$
  T=\sum_{r\in\mathcal L} k(r)
         \ll_D (N^2 L)^{4/7}+N\sqrt L,\qquad
                   \sum_r k(r)^2\ll_D N^{5/2}.                 \tag{1}
$$
In particular this improves the balanced exponent $8/3$ in
[one pivot and two components](one-pivot-components.md).
The first bound gives the list estimate needed on each
hyperbola in [two-pivot energy §4](two-pivot-energy.md)
without a separate test for the hyperbola formula.

This is an application of the [Solymosi–Zahl proximity method](https://arxiv.org/pdf/2211.13294#page=5)
and the [Raz–Sharir–de Zeeuw popular-curve theorem](https://arxiv.org/pdf/1504.05012#page=8).
We give the reduction in detail for this particular rational
measurement. We count only actual finite pairs and incidences
they witness. Extra points on the Zariski closures of images
need not satisfy the measurement equations.

## 1. The exceptional parameter pairs

Use real linear coordinates $s(a),t(b)$ on the two plane factors,
generic and injective on the respective samples. Project the
graph of $F_x$ to the three coordinates $(r,s,t)$. Its complex
image closure is a surface with irreducible equation $f=0$ of
bounded degree by Bézout and linear projection, using a graph
equation with denominators inverted. The projection to any two
coordinates is dominant, since $s,t$ are nonconstant on the
two curves and a fixed endpoint and nonzero label allow only
boundedly many partners. Indeed the partner lies on one of
at most two circles by the center equation. In particular
$f$ involves all three variables. The curves are absolutely
irreducible by their real arcs.

The additive alternative in [Raz–Sharir–de Zeeuw, Theorem 1.2(ii)](https://arxiv.org/pdf/1504.05012)
would give a local identity
$$
                \phi_1(F_x(a,b))+\phi_2(s(a))+\phi_3(t(b))=0
$$
at a generic preimage, with invertible analytic changes of
coordinates. There the two linear projections on curves are
unramified. Differentiating and dividing would separate the
ratio of the two partial derivatives into a product of functions
of the individual endpoints. This is impossible by
[the moving zero proof](one-pivot-components.md#2-a-moving-zero-of-the-derivative-ratio).
Inverting the two endpoints separately and replacing $F_x$ by
its reciprocal as in that proof preserves local separability
of the ratio, since the nonzero factors from changes of
parameters are themselves separated.

For each $(s,s')$ take the closure of the locus of $(t,t')$
with $f(r,s,t)=f(r,s',t')=0$ for some complex $r$. Use also
the dual construction interchanging the $s$ and $t$ variables.
By [Lemma 2.3 and Proposition 2.5](https://arxiv.org/pdf/1504.05012#page=8)
of the same paper there are bounded-degree exceptional plane
curves in the two parameter-pair spaces. Off them, the sets
just defined are empty or bounded-degree curves, and each
irreducible component occurs for only boundedly many parameter
pairs. All constants here and below may depend on $D$.

Remove the $O(1)$ first-coordinate values corresponding to
vertical line components of either exceptional curve from the
appropriate sample. Each removed endpoint costs $O(N)$ pairs
in a list and $O(N^2)$ ordered equal-label comparisons overall,
since each label occurs $O(N)$ times. For every remaining $s$
there are only $O(1)$ exceptional partners $s'$, and similarly
for $t$. Thus among the ordered equal-label comparisons
$(a,b),(a',b')$ on the reduced sets using a list of total count
$T_0$, the exceptional comparisons cost $O(T_0)$. For instance,
choose $(a,b)$ first. In the first exception there are $O(1)$
choices of $a'$ and then $O(1)$ choices of $b'$ at the fixed
label. The same applies with the factors interchanged.

## 2. A count of nearby comparisons

Let $1\le h\le N$ be an integer. Divide each reduced projected
sample in increasing order into at most $h$ consecutive blocks,
each of size at most $\lceil N/h\rceil$. Count comparisons at
the listed labels in which $s,s'$ are in a common block and
$t,t'$ are in a common block. Their number $I$ satisfies
$$
          I\ll T_0+(N^2/h)^{4/3}+N^2/h .                       \tag{2}
$$

To see this, keep only the nonexceptional comparisons of §1.
There are $O(N^2/h)$ possible curve indices $(s,s')$ and
$O(N^2/h)$ possible points $(t,t')$. A comparison gives an
incidence with its curve, and dually with its dual curve. Each
incidence counts at most one comparison since the projections
are injective on the finite samples. Color the curve indices
with boundedly many colors so that in a color class no two
curves share a component. This is possible greedily by the
bounded repetition in §1. Color the points the same way using
their dual curves. Within any two fixed colors each two curves
meet in $O(1)$ points, and each two points lie on only $O(1)$
common curves **in the counted incidences**, by applying Bézout
also to the dual curves.

For clarity, the usual crossing argument applies to these
selected incidences. Split each real locus into boundedly many
simple arcs and points, at the singularities, vertical tangencies
and ends of smooth pieces, using separate arcs for vertical
lines. Nonreal components give only boundedly many real points
by conjugation. This decomposition has bounded complexity by
Bézout and the fixed degree bound.


Join consecutive selected incidences on each arc. For $p$
points and $c$ curves the resulting graph loses $O(c)$ edges
relative to the incidence count. It has bounded edge multiplicity
by the dual bound. Its crossing number is $O(c^2)$, since each
pair of curves intersects boundedly often. Indeed in disjoint
small disks around intersections, including vertices lying on
unselected curves, one can reconnect the arcs by chords or
segments to the vertex, with bounded cost per pair of local
branches. This also handles tangencies. After keeping just one
edge per pair of vertices, the crossing lemma gives
$O(p^{2/3}c^{2/3}+p+c)$ incidences. This proves (2) after
summing colors and restoring the exceptional comparisons.

For each label the actual pairs occupy only $O(h)$ block
products. Indeed the locus at fixed label on the two curve
factors has dimension at most one by the finite fibers in
each coordinate. Its open part with nonzero determinants
projects into a union of boundedly many points and curves of
bounded degree in $(s,t)$, by the graph and projection argument.
The lines in the gaps separating the blocks cut its real arcs
into $O(h)$ pieces by Bézout. A component contained in a gap
line contains no sample pair. Thus Cauchy–Schwarz at each
label, then on the list, gives
$$
      \sum_{r\in\mathcal L} k_0(r)^2\ll hI,\qquad
                  T_0^2\ll LhI,                               \tag{3}
$$
where $k_0$ denotes multiplicities on the reduced sets.

## 3. Choosing the scale

For energy take all labels and $h=\lceil\sqrt N\rceil$.
The right side of (2) is $O(N^2)$ and (3) gives the second
bound of (1). For lists we may take $L\le N^2$, since for
larger lists the asserted bound is trivial. If $T_0\le C L$,
use $L\le N\sqrt L$. Otherwise take
$h=\lfloor T_0/(CL)\rfloor$ with $C$ sufficiently large. This
is at most $N$ since each label occurs $O(N)$ times. The
$O(LhT_0)$ term in (3) can be absorbed on the left. We get
$$
      T_0^2\ll L N^{8/3}(L/T_0)^{1/3}+LN^2 .
$$
The larger term gives either $T_0\ll(N^2 L)^{4/7}$ or
$T_0\ll N\sqrt L$. Restoring the removed endpoints costs
$O(N)$ on the list and $O(N^2)$ in energy. This proves (1).

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
