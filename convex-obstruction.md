# A block obstruction for circumradii in convex position

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ be a set of $n$ points in the real plane. General position
means no three collinear and no four concyclic. For a partition
$\mathcal B$ of $P$, a pivot $x\in P$ and a radius $R>0$, write
$L_{\mathcal B}(x,R)$ for the number of unordered pairs of blocks
containing the two base vertices $a,b$ of some triangle $xab$ of
circumradius $R$. Allow a block paired with itself.

**Theorem.** Fix $1/2<b<3/4$ and $K\ge1$. For every sufficiently
large $n$ there is an $n$-point set in strictly convex and general
position, with three distinct pivots $x_1,x_2,x_3$ and three distinct
radii $R_1,R_2,R_3$, such that every partition into at most $Kn^b$
blocks of size at most $Kn^{1-b}$ satisfies
$$
       \max_{1\le c\le3} L_{\mathcal B}(x_c,R_c)
               \gg_{b,K} n^{4b/3}.
$$
The points can lie arbitrarily close to the unit circle.

At $b=37/59$ the lower exponent is $148/177>3/4$. Thus even
allowing the order and the blocks to depend on the input cannot
give a uniform $O(n^{3/4})$ bound at this scale. This obstruction
concerns a **single partition** used for all pivots and radii.
Section 6 gives separate variants with one pivot or one radius.
The argument leaves open estimates averaged over many pivots
and radii and the general threshold in
[Erdős 827](https://www.erdosproblems.com/827).

We first choose three perfect matchings which cannot simultaneously
occupy too few pairs of blocks. We then realize every matched pair
of color $c$ on a circle through $x_c$ of radius $R_c$.

## 1. Three matchings

Take $N$ even and large. Let $G$ be the colored multigraph of
three independent uniform perfect matchings of $[N]$, with colors
$1,2,3$. We require two properties.

1. For every assignment to at most $K_0 N^b$ labels with at most
   $K_0N^{1-b}$ vertices per label, one color uses at least
   $\eta N^{4b/3}$ unordered label pairs, including possible loops.
   Here $K_0\ge1$ is fixed and $\eta>0$ depends only on $b,K_0$.
2. The girth exceeds $110$, counting parallel edges as a cycle of
   length two. For every $S\subset [N]$ with $|S|\le4$, deleting
   $S$ leaves a connected nonbipartite component $H$ and a set
   $T$ of at most two other vertices. In particular $G[S\cup T]$
   is a forest, and each vertex of $T$ has degree three in it.

### Counting label assignments

Set $q=4b/3<1$. There are at most $(K_0N^b)^N$ assignments.
For each assignment the choices of three supports, each a list of
at most $\eta N^q$ unordered label pairs, number at most
$\exp(O_{K_0}(N^q\log N))=\exp(o(N))$ for $0<\eta\le1$.
For each support at most $\eta K_0^2 N^{q+2-2b}$ vertex pairs
are available. A uniform matching has probability at most
$$
 \frac{\binom{\lfloor\eta K_0^2 N^{q+2-2b}\rfloor}{N/2}}{(N-1)!!}
 \le (C\eta K_0^2 N^{q-2b})^{N/2}
$$
of using only these pairs, by the binomial bound and Stirling's
formula, with $C$ absolute. Cube this bound and sum over choices.
The powers of $N$ cancel since $b+3(q-2b)/2=0$. The failure
probability is at most
$$
 \exp(o(N))\bigl[K_0(C\eta K_0^2)^{3/2}\bigr]^N=o(1)
$$
for sufficiently small fixed $\eta$.

### Local structure after deletions

The probability of girth greater than $110$ stays bounded below by
a positive constant. Here is a counting proof. Let $Z$ count the
unoriented colored cycles of lengths $2$ through $110$ with adjacent
edges of different colors. A fixed specification of $e$ colored
edges, for fixed $e$, has probability zero if incompatible with the
matchings and otherwise probability $(1+O_e(1/N))N^{-e}$, by exposing
the edges of each matching. For a cycle type with $v$ vertices and
$v$ edges, the number of copies is $(N)_v$ divided by its number of
color-preserving automorphisms, with $(N)_v$ a falling factorial.
Thus $\mathbb E Z$ tends to a finite constant $\mu$.
In every fixed factorial moment $\mathbb E (Z)_j$, vertex-disjoint
tuples contribute $\mu^j+o(1)$ by the same count. For the other
tuples the union has more edges than vertices, since some component
contains two distinct cycles. The finitely many union types therefore
contribute $o(1)$. Applying the two inclusion-exclusion bounds at
fixed even and odd truncations and then increasing both truncations
gives $\Pr[Z=0]\to e^{-\mu}>0$.

With probability $1-o(1)$ no set of $100\le t\le N/2$ vertices
has at most twelve edges to its complement. Indeed for any single
fixed matching the number of $t$-sets splitting at most twelve edges
is at most
$$
 \sum_{\substack{0\le j\le12\\t-j\ {\rm even}}}
 \binom{N/2}{j}2^j\binom{N/2-j}{(t-j)/2}
       \ll N^{13}\sqrt{\binom Nt}.
$$
Use $\binom{N/2}{(t-j)/2}^2\le\binom N{t-j}\le\binom Nt$.
By symmetry, dividing the displayed bound by $\binom Nt$ bounds
the probability for each fixed $t$-set and one random matching.
By independence, the expected number of sets splitting at most
twelve edges in each matching is $O(N^{39}/\sqrt{\binom Nt})$
for each $t$. The sum is $o(1)$ since $\binom Nt\ge\binom N{100}$.

After deleting $S$, every union of remaining components has at
most twelve edges to its complement in $G$. Hence one component
has more than $N/2$ vertices. Otherwise all components would have
size below $100$ and we could accumulate between $100$ and $198$
vertices. The remaining set $T$ has size below $100$ as well.
On the girth event $G[S\cup T]$ is a forest. If $T$ is nonempty,
the number of its edges incident with $T$ is
$3|T|-e(G[T])\ge2|T|+1$, at most $|S|+|T|-1$. Thus $|T|\le2$.

Finally with probability $1-o(1)$ no two-coloring of the vertices
has at most eighteen monochromatic edges. For any one matching,
such a coloring must have both class sizes within eighteen of $N/2$.
The number of such colorings of a fixed matching is at most
$N^{O(1)}2^{N/2}$ by choosing the exceptional edges and then the
color of one endpoint of each edge. Dividing by the number of
colorings with prescribed feasible class sizes shows that a fixed
coloring works for one random matching with probability at most
$N^{O(1)}2^{-N/2}$. Cube and sum over the $2^N$ colorings.
A bipartite large component after deleting $S\cup T$ would give
such a coloring by extending arbitrarily to the at most six missing
vertices. This proves property 2 simultaneously with property 1
with positive probability.

## 2. A family of circles

Fix a graph with both properties. Write $u(\theta)=(\cos\theta,
\sin\theta)$ and let $\operatorname{Rot}(t)$ denote rotation by
$t$ about zero. Choose three distinct $\alpha_c\in(\pi/4,3\pi/4)$.
For small $\varepsilon>0$ put
$$
 o_c=(0,\varepsilon c),\qquad R_c=\sqrt{1+\varepsilon^2c^2}.
$$
The circles with centers $o_c$ and radii $R_c$ all pass through
$(1,0)$ and $(-1,0)$. Let $x_c$ be the unique point of the $c$-th
circle on the ray of angle $\alpha_c$. Its distance from zero is
$$
 \varepsilon c\sin\alpha_c+
       \sqrt{1+\varepsilon^2c^2\sin^2\alpha_c}.
$$
For each edge $e$ of color $c$ give its own circle of radius $R_c$
a center depending on a real variable $\lambda_e$,
$$
        o_e=x_c+\operatorname{Rot}(\varepsilon\lambda_e)(o_c-x_c).
$$
This keeps $x_c$ on the circle. Vertex $i$ has position
$p_i=(1+\varepsilon z_i)u(\theta_i)$. For every incidence of a
vertex with an edge impose
$$
 F_c(\theta_i,z_i,\lambda_e;\varepsilon)
      =\frac{|p_i-o_e|^2-R_c^2}{2\varepsilon}=0.                \tag{1}
$$
These equations extend smoothly to $\varepsilon=0$, since the
numerator vanishes identically there. Differentiating it gives
$$
 F_c(\theta,z,\lambda;0)
       =z-c\sin\theta-\lambda\sin(\alpha_c-\theta).
$$
The origin in all the $\theta,z,\lambda$ variables solves (1)
for every $\varepsilon$. At that solution with $\varepsilon=0$
the differential in those variables is
$$
        dz_i-c\,d\theta_i-\sin\alpha_c\,d\lambda_e.             \tag{2}
$$
In a sufficiently small neighborhood, the derivatives in $z$ and
$\lambda$ are both nonzero. We may also assume that for positive
$\varepsilon$ each edge circle misses both pivots of other colors.
Indeed substituting $x_d$ in the normalized equation of color
$c\ne d$ gives limit $(d-c)\sin\alpha_d\ne0$ at $\lambda=0$.

## 3. Freedom on small forests

For any $S$ of size at most four, use $H,T$ from property 2 and
put $A=S\cup T$. The internal equations on $A$ are (1) at both
ends of every edge of $G[A]$. Near the origin every small change
satisfying these internal equations extends to a solution of all
the equations. The extension works with $\varepsilon$ fixed or
varying, and locally around every solution sufficiently near the
origin.

To see this, treat the variables on $A$ and its internal edges as
given. Use the implicit function theorem for the other equations.
At each edge from $A$ to $H$ the equation at its end in $A$
eliminates the edge variable by (2). At each vertex of $H$, two
rows eliminate its two vertex variables since the colors differ.
The remaining row is the combination with weights $(1,-2,1)$
in color order, which annihilates both $dz_i$ and $d\theta_i$.
On internal edges of $H$ the resulting matrix is the unsigned
vertex-edge incidence matrix multiplied by a nonzero constant on
each column. It has full row rank. Indeed any left kernel vector
must have opposite values at adjacent vertices, hence vanish by an
odd cycle and connectivity. This proves the required rank. There
are only finitely many $S$ for the fixed graph, so all these rank
conditions persist in a common neighborhood. Taking $S$ empty
also shows that the full equations have a smooth local solution
space, with $\varepsilon$ free.

The internal solutions have explicit local coordinates. Root each
tree arbitrarily. Choose $\theta_i$ freely at every vertex of $A$,
and choose $z_i$ freely at each root. At an edge directed away from
a root, solve the equation at the parent for $\lambda_e$, then the
equation at the child for its $z_i$. Both steps are possible by the
nonzero derivatives in §2. In particular one may move a leaf along
its incident circle while keeping all other vertices of the forest
fixed. An isolated vertex can move in an open set when
$\varepsilon>0$.

## 4. Convexity and general position

First work at $\varepsilon=0$. For any two vertices, take them
as $S$. Their two angles can be varied freely by §3. Hence equality
of their angles is closed with empty interior in a sufficiently
small solution neighborhood. Avoiding these finitely many
equalities gives a solution with all angles distinct. They are
near zero and different from the three pivot angles. Continue this
solution to sufficiently small positive $\varepsilon$ by §3.
The limiting points are distinct on the unit circle. Strict
convexity and absence of collinear triples therefore hold for
small positive $\varepsilon$ and persist on an open neighborhood
of solutions with that $\varepsilon$ fixed.

We now show that each four-point concyclicity condition has empty
interior in this neighborhood. Take $S$ to consist of the graph
vertices in the chosen four points, the others being pivots.
There is at least one such vertex. By §3 it suffices to vary the
forest $G[A]$ locally. Every isolated vertex and every leaf belongs
to $S$, since vertices of $T$ have degree three in the forest.
An isolated vertex can immediately break concyclicity.

Suppose there are no isolated vertices. If four-point concyclicity
held throughout an open set, varying any leaf along its edge circle
while fixing the other three points would force that edge circle
to equal the unique circle through the other three. Thus the
incident circles of all leaves would agree throughout the open set.
Leaves on edges of different colors have different radii.
For two distinct leaf edges of the same color in different
components, root one component at an endpoint of its leaf edge.
Varying the root height with its angle fixed changes that edge
parameter and leaves the other component fixed. The centers vary
injectively locally for $\varepsilon>0$.

For two distinct leaf edges of the same color in the same tree,
root at the first leaf. The path to the second leaf has at least
three edges, since incident edges have different colors. The parent
of the second leaf can move along the preceding edge circle, keeping
the first edge circle fixed. The preceding circle is of another
color and meets the first circle in at most two points. Thus the
last edge circle cannot stay equal to the first. These variations
use the tree coordinates of §3, allowing any descendant positions
to adjust.

The only remaining forest is one edge. Both endpoints are in $S$,
so two of the four points are pivots. The edge circle misses at
least one of those pivots by §2. This also rules out concyclicity
on an open set. Avoiding the finite union of these closed conditions
gives general position while preserving every required incidence.

## 5. Conclusion

For the given $n$ take the largest even $N\le n-3$, use $K_0=2K$
in §1, and realize the graph by §§2–4. If one more point is needed,
choose it near an unused angle on the unit circle, first reserving
that angle in the limiting configuration. Strict convexity persists,
and a generic choice avoids the finitely many forbidden circles and
lines. All points can be kept as close to the unit circle as desired.

Restrict any allowed partition to the $N$ graph vertices. For
large $n$ it satisfies the label bounds with $K_0$. An edge of
color $c$ between vertices $i,j$ gives a triangle $x_c p_i p_j$
of radius $R_c$. Property 1 therefore proves the theorem.
Omitting same-block pairs would only subtract $O_K(n^b)$.

## 6. One pivot or one radius

In two separate examples the lower bound persists even if all
three pivots coincide, or all three radii coincide.

**One pivot.** Use $x=(0,1)$ for every color,
$o_c=\varepsilon c(1,1)$ and $R_c=\sqrt{1-2\varepsilon c+2\varepsilon^2c^2}$.
The three initial circles go through $(1,0)$ and $x$. Rotate each
center about $x$ as in §2. At zero the normalized equation becomes
$$
       z-c(\cos\theta+\sin\theta-1)-\lambda\cos\theta=0 .
$$
Thus (2) holds with every $\sin\alpha_c=1$. The radii are distinct
for small positive $\varepsilon$. The rank and variation arguments
are unchanged. Each four-set now uses at least three graph vertices,
so the exceptional single-edge forest in §4 is impossible. Take
the largest even $N\le n-1$. This excludes a uniform guarantee
even for partitions chosen separately at each pivot.

**One radius.** Take $R_c=1$ and
$o_c=(1-\sqrt{1-\varepsilon^2c^2},\varepsilon c)$.
Each initial circle still contains $(1,0)$. Take the pivot at
distance
$$
 o_c\cdot u(\alpha_c)+
 \sqrt{1-|o_c|^2+(o_c\cdot u(\alpha_c))^2}
 =1+\varepsilon c\sin\alpha_c+O(\varepsilon^2)
$$
on the same ray as before. The first coordinate of the initial
center is $O(\varepsilon^2)$, so the limiting equation in §2
and (2) are unchanged. Each edge circle still misses the other
colors' pivots by the same nonzero limit. This ensures that circles
of different colors are distinct in §4 and covers the single-edge
case. The remainder of the proof applies verbatim. This excludes
a uniform guarantee even for partitions chosen separately at each
radius.

## 7. Sharpness for three matchings

The exponent in §1 is optimal for the combinatorial problem. Fix
$1/2<b<3/4$ and $K>1$. Given any three matchings on the same $N$
vertices, for all sufficiently large $N$ there is a partition into
at most $KN^b$ blocks of size at most $KN^{1-b}$ in which each
matching uses $O(N^{4b/3})$ unordered block pairs. This assertion
counts only the prescribed edges. A geometric configuration may
have additional triangles of the same radii.

Put $m=\lceil N^{1-4b/3}\rceil$ and $r=\lfloor N^{b/3}\rfloor$.
For each of the three pairs of colors, the union of the two
matchings consists of paths, cycles and isolated vertices, allowing
cycles of length two. Divide each component into consecutive pieces
of at most $m$ vertices, keeping short components intact. A component
of $v>m$ vertices needs $\lceil v/m\rceil$ pieces, so at most
$2v/m$ edges cross between pieces. Over the three unions this
accounts for $O(N/m)$ edges.

Give each piece an independent uniform symbol in $[r]$. Label a
vertex by its three symbols, one from each union. Except for the
edges counted above, both ends of an edge of color $c$ agree in the
two coordinates corresponding to unions containing $c$. The two
common symbols and the two remaining symbols give at most $r^4$
ordered label pairs. Thus each matching uses at most
$r^4+O(N/m)=O(N^{4b/3})$ block pairs when we group equal labels.

There are at most $r^3\le N^b$ labels. To control block sizes,
join vertices that share a piece in any union. This auxiliary graph
has maximum degree at most $3(m-1)$, so it admits a proper coloring
with $d=3m$ colors. For a fixed label let $X$ count its occurrences
and $X_j$ count them in auxiliary color class $j$. Within each class
the indicators are independent Bernoulli variables of mean $r^{-3}$.
Writing $\mu=N/r^3$, Hölder's inequality gives, for $s>0$,
$$
 \mathbb E e^{sX/d}
 \le \prod_{j=1}^d(\mathbb E e^{sX_j})^{1/d}
 \le \exp\bigl((e^s-1)\mu/d\bigr).
$$
Choose $0<\delta<K-1$. Markov's inequality with $s=\log(1+\delta)$
gives
$$
 \Pr[X\ge(1+\delta)\mu]
 \le \exp\bigl(-((1+\delta)\log(1+\delta)-\delta)\mu/d\bigr).
$$
Since $\mu/d\gg N^{b/3}$, a union bound over all labels gives a
choice with every block of size at most $(1+\delta)\mu$.
This is at most $KN^{1-b}$ for large $N$, as required.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed this
argument under Fahd Afwallah's direction. It awaits external review.
