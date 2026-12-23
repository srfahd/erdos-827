# One side of a triangle, by length or direction

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. Write $u=4R^2$ for the squared
circumdiameter of a triangle. We use the genus-five input U5
of [the arithmetic paper](../arithmetic.md) and the transfer and
counting results of [the label-degree proof](../label-degree.md),
abbreviated LD.

Fix an integer $D\ge1$, a purely transcendental base
$K=\mathbb Q(\mathcal T)$ with $\mathcal T\subset\mathbb R$
algebraically independent, and a common tuple $t$ of at most
$D$ real parameters. As in LD a real number $s$ is admissible
if it solves
$$
          F(t,s)=0,\qquad F(t,Y)\not\equiv0 ,
$$
for a polynomial of total degree at most $D$ whose coefficients
are individually algebraic over $K$ of degree at most $D$.
The polynomial and its coefficients can vary from one record to
another.

**Theorem under U5.** Let $\mathcal H$ be any family of triangles
on $P$. Suppose each has a side for which at least one of the
following is admissible.

* The squared length of the side.
* The direction of its line, represented by either finite slope
  $\Delta y/\Delta x$ or $\Delta x/\Delta y$.

Write $m_u(\mathcal H)$ for the label multiplicities within the
family. Then
$$
                 \sum_u m_u(\mathcal H)^2\ll_D n^{14/3}.      \tag{1}
$$
Neither the side nor the type of information needs to be the
same across triangles. A vertical line can use the second
chart. Admissibility of the length itself suffices by taking
the product of the polynomial at $Y$ and $-Y$ and writing it
as a polynomial in $Y^2$, at the cost of a bounded change of
$D$.

This criterion complements [one angle, area or side ratio](one-angle.md).
Here the known datum on a side gives no direct information on
the opposite vertex. We first recover a large pool of endpoints.
Then repetitions of an **unspecified** circumdiameter allow
recovery of the opposite vertex.

## 1. Recovering a pivot from disjoint bases

**Lemma.** Fix three pairwise vertex-disjoint bases in $P$.
Away from zero determinants there are only boundedly many
complex pivot positions at which all three triangles have the
same squared circumdiameter.

Use $Q(v)=v_1^2+v_2^2$ over $\mathbb C$. For a base
$e=\{a,b\}$ set
$$
        N_e(X)=Q(X-a)Q(X-b),\qquad
        D_e(X)=\frac{\det(X-a,X-b)^2}{Q(a-b)} .
$$
The squared circumdiameter is $N_e/D_e$. Take all comparisons
$F_{e,f}=N_eD_f-N_fD_e$. In isotropic coordinates
$z=X_1+\mathrm i X_2$, $w=X_1-\mathrm i X_2$, write
$z_a=a_1+\mathrm i a_2$ for a real endpoint and similarly for
the others. Each comparison has degree at most four separately
in $z,w$ and total degree at most six. For $a\in e$ and
$f=\{c,d\}$ we have
$$
        F_{e,f}(z_a,w)=C(w-\bar z_a)^2
                              (w-\bar z_c)(w-\bar z_d),
              \qquad C\ne0.                                 \tag{2}
$$
Indeed $N_e$ vanishes there and the base line of $e$ restricts
to a nonzero multiple of $w-\bar z_a$. This is the restriction
used in [proper factors §3](../proper-factors.md#3-two-factors-of-bidegree-22).
There is a symmetric formula on $w=\bar z_a$.

Suppose a nonconstant complex irreducible polynomial $G$
divides all the comparisons. For every endpoint $a$, use
two different bases $f$ other than the one containing $a$.
The two right sides of (2) have gcd proportional to
$(w-\bar z_a)^2$. Thus $G(z_a,w)$ is a nonzero divisor of
that square, and $G(z,\bar z_a)$ divides $(z-z_a)^2$.

The degree in $w$ of the right side of (2) is exactly four,
the full $w$-degree of $F_{e,f}$. Neither $G$ nor its cofactor
can lose degree in $w$ at $z=z_a$, by additivity of degree
in their product. Hence the divisibility gives $\deg_w G\le2$.
The symmetric argument gives $\deg_z G\le2$. If $\deg_w G=2$,
its discriminant in $w$ is a polynomial in $z$ of degree at
most four. It is nonzero by irreducibility and characteristic
zero. Yet $G(z_a,w)$ is a nonzero multiple of
$(w-\bar z_a)^2$ at each endpoint, giving six distinct zeros
of that discriminant. This is impossible. Interchanging the
variables now gives bidegree at most $(1,1)$. At least one
partial degree is one, so using that variable the divisibility
and preservation of degree imply $G(z_a,\bar z_a)=0$ at
all six endpoints.
This contradicts general position, since four such rows
$(1,z_a,\bar z_a,z_a\bar z_a)$ have nonzero determinant
by the four-point circle test.

There is therefore no common curve. For example factor one
comparison and for each of its components choose another
comparison not divisible by that component. Bézout bounds
the common point set by $6\cdot6$. This proves the lemma.

## 2. A weighted graph on the marked sides

Delete triangles on rich curves as in LD §2. Their energy
is $O(n^{14/3})$ by that argument, independently of U5.
In every remaining triangle mark one qualifying side, fix
its type and choose a witnessing polynomial. For a list of
$L$ labels with $1\le L\le n^{4/3}$ let $T$ count the
remaining triangles on that list. We prove
$$
       T\ll_D n^2\left(n^{2/3}+n^{1/25}L^{18/25}\right).      \tag{3}
$$
Set $k=\lfloor T/(2n^2)\rfloor$. Assume $k\ge C n^{2/3}$
for a sufficiently large absolute constant $C$.

Give each marked side weight equal to the number of these
triangles marking it. The weight is at most $n$. Delete
vertices of current weighted degree below $nk$, removing
their incident edges. This costs at most $n^2 k\le T/2$.
The remaining nonempty graph has weighted minimum degree
at least $nk$ and ordinary minimum degree at least $k$.
Each retained edge keeps its original witnesses, even if a
triangle on that edge has its opposite vertex outside the
remaining graph. Fix just **one** admissible datum per
remaining edge from any of its witnesses. All triangles
marking the edge can be counted using this same datum.

Two vertices $y,z$ have at least $k(k-1)/n$ common neighbors
by averaging the numbers of paths of length two. Use $y,z$
as seeds, and let $U_0$ be their common neighborhood.
For each vertex there, the two edge data give a bounded list
of positions. Each datum from a known parent gives a circle
with that parent as center or a line through it. Two circles
have distinct centers. Two actual lines are distinct by no
three collinear. In either chart a slope fixes the direction
by a linear equation. In the complex witness formulas require
distinct parents, nonzero squared radii for circles, and
distinct curves. Every listed circle is then irreducible,
so two distinct curves intersect in at most two points.
All these tests have bounded format. In particular lengths
and directions can be mixed at the same vertex.

Form $U_{i+1}$ from $U_i$ by adding every vertex with at
least two distinct neighbors in $U_i$. Each new vertex uses
two fixed witnesses for exactly the same finite-list argument.
For the directed records $(x,B,C')$ in which $B\in U_i$,
$BC'$ is an edge and $x$ is the opposite vertex of a counted
triangle marking it, the weighted minimum degree gives at
least $nk|U_i|$ records. Discard records for $C'$ with only
one neighbor in $U_i$. This costs at most $n^2$ and all
remaining records have $C'\in U_{i+1}$.
Since $k|U_0|\ge k^2(k-1)/n\ge2n$ for $C$ large, at least
$nk|U_i|/2$ records survive in every round. A fixed $C'$
accounts for at most $n|U_i|$, so $|U_1|\ge k/2$.

Multiplying the six successive growth ratios from $U_1$
to $U_7$ gives a round $1\le i\le6$ with
$$
          M=|U_i|\ge k/2,\qquad M'=|U_{i+1}|,\qquad
                    M'/M\le(2n/k)^{1/6}.                     \tag{4}
$$
Keep its surviving records. An unordered triangle is counted
at most twice, by reversing its marked edge.

## 3. Recovering the opposite vertices and counting

Discard any pivot $x$ with at most $12L$ surviving records.
This costs at most $12 nL$, which is at most $nkM/4$ for
large $C$ since $kM\ge k^2/2$ and $L\le n^{4/3}$. At any
remaining $x$ one label occurs on more than 12 directed
records, hence on more than six distinct bases. The graph of
these bases has maximum degree two by the two-circle rule
at a fixed side and label. Greedily taking an edge removes
at most three edges, so choose three disjoint bases.

All their endpoints have bounded lists over the four seed
coordinates and $t$, from the initial step and at most
seven further rounds. Apply §1 to recover $x$, imposing the
comparisons between these three bases and the nonvanishings
for the denominators. In the complex witness formula require
also nonzero squared distances, triangle determinants and
four-point circle determinants among the endpoints.
The proof of §1 still works with these conditions over
$\mathbb C$. Indeed put $z_a=a_1+\mathrm i a_2$,
$w_a=a_1-\mathrm i a_2$ independently. Both sets of six
coordinates are pairwise distinct by the nonzero squared
distances. Use $w_a$ for $\bar z_a$ throughout (2) and the
argument that follows. Thus every admissible placement of
the endpoints supplies only boundedly many possible $x$.
This use of the lemma requires no prescription of the
common label.

Consequently each coordinate in our records has a finite
list of bounded format over the same bounded tuple of
parameters, with only boundedly many coefficients of
individually bounded degree over $K$ per formula. Expand
witness trees independently if needed. Apply
[LD §4](../label-degree.md#4-simultaneous-specialization-of-finite-lists)
to the coordinates. The labels of the records are rational
functions of these coordinates. Preserve their entire equality
and inequality pattern by clearing denominators in pairwise
comparisons, without prescribing their numerical values.
Preserve the general-position and nonisotropic conditions
and the absence of a rich irreducible curve of degree at most
six through any pair used in a triangle, exactly as in LD §4.
The resulting complex vertices have individually bounded
degrees over $K$ and our records use at most $L$ labels.

For clarity apply [LD §5](../label-degree.md#5-counting-with-different-pools)
to these records with first vertex $A=x$, second vertex $B$
and third vertex $C'$. For each $A$ the two latter pools
have sizes at most $M,M'$ respectively. In the terminology
of LD, a record is determined if the field of the three
vertices equals the field of $A$ and the label, both taken
over $K$. This is where U5 enters. The determined count at
$A$ is
$$
                O_D(M^{3/4}(M')^{1/4}L^{3/4}+L).
$$
Indeed the proof there uses the smaller pool within each
ordered pair of coordinate fields and sums by Hölder.
For the undetermined count, the ordered pairs $(B,C')$
now number at most $MM'$ in total over all $A$. The
comparison sextics of LD §5 give $O_D(MM'n^{3/5}+n^2)$
records, including the coincident-line cost. The proof
applies to the directed records since an ordered triple is
used only once and all its pairs passed the rich-curve test.

Combining the two estimates and dividing by $nM$ gives
$$
 k\ll_D (n/k)^{1/24}L^{3/4}
              + L/M + (M'/n)n^{3/5}+ n/M .
$$
Here $M\ge k/2$, $M'\le n$, $k\ge n^{2/3}$ and
$L\le n^{4/3}$. Thus the last three terms are
$O(n^{2/3})$. If the first term dominates then
$k\ll_D n^{1/25}L^{18/25}$, proving (3).

Finally order the remaining label counts decreasingly.
Use $O(n^2)$ per label up to index $n^{2/3}$, (3) divided
by the index $j$ through $n^{4/3}$ and $n^3/j$ beyond that.
The sum of squares in the middle range is at most
$$
 O_D\left(n^{16/3}\sum_{j>n^{2/3}}j^{-2}
        + n^{4+2/25}\sum_{j\le n^{4/3}}j^{-14/25}\right)
                       =O_D(n^{14/3}).
$$
Both outer ranges have the same upper bound. Add back the
deleted family by the triangle inequality in $\ell^2$. This
proves (1).

## 4. Changes of frame and simultaneous embeddings

For the data test alone one may first apply a fixed real
projective transformation taking every vertex to a finite
point. The triangle labels in (1) are still measured in the
original Euclidean plane. Indeed adjoin the entries of the
transformation to the common parameters, use the lines and
circles of §2 on the transformed endpoints and recover the
original positions by the inverse projectivity, requiring
nonzero denominators. Distinctness and noncollinearity persist
in the transformed plane. The pivot lemma and the counting
argument use the original coordinates.

For the original side data there is a further consequence
under U5. Use the algebraic realizations, field and independent
embedding choices of [Galois labels](galois-labels.md). For
a family of configurations with $E/n^{14/3}\to\infty$, give
each triangle $T$ of label $u$ weight $w_T=m_u/E$, with
$m_u$ counting all triangles of its label. Let $J(T)$ contain
the three squared side lengths and every finite slope of each
side in both charts. For fixed $m,d$, write
$X_m(s)=(\sigma_1s,\ldots,\sigma_ms)$. Then
$$
 \sup_{0\ne F\in\mathbb C[Y_1,\ldots,Y_m],\ \deg F\le d}
     \sum_{T:\ \exists s\in J(T),\ F(X_m(s))=0} w_T
                        \longrightarrow0
                    \quad\text{in probability}.               \tag{5}
$$
This includes choices of side and of scalar depending on the
triangle and on the embeddings.

To see this, choose $T$ with the displayed weights and then
an entry of $J(T)$ uniformly, obtaining a scalar distribution
$\nu$. For any subset of its values described with fixed
bound $D$ in the sense of Galois labels §2, take the family
$\mathcal H$ of triangles having at least one entry in that
subset. Its entries meet the hypothesis of (1), using the
common anchors as parameters and taking real or imaginary
parts of the defining polynomials as in Galois labels §4.
The mass of the subset under $\nu$ is at most
$$
           \frac{\sum_u m_u m_u(\mathcal H)}E
               \ll_D \sqrt{n^{14/3}/E}
$$
by Cauchy–Schwarz and (1). Galois labels §3 applies to
$\nu$, and (5) follows since each list has at most nine
entries. This argument uses the orbit lemmas independently
of the separate angle and area application.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
