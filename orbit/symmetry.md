# Why the two original searches retain an orbit representative

**Supplement to [sxx72z](https://erdosproblemaday.com/submission/sxx72z), finite claim only.**
The files [cubes67.cpp](../experiments/cubes67.cpp) and
[cubes67_alt.cpp](../experiments/cubes67_alt.cpp) are unchanged from
[the submitted revision](https://github.com/srfahd/erdos-827/tree/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac).
The [new computation](README.md) can also be checked separately.

## What must survive

Write $Q_d=\{0,1\}^d$. Sums and differences are ordinary integer vectors.
A set is Sidon if distinct unordered pairs, with repetition allowed, have
distinct sums. Equivalently, its nonzero ordered differences are distinct,
by moving terms across an equality. A violation needs four distinct points.
Indeed a shared endpoint cancels and $2x=y+z$ forces $x=y=z$ in each bit.

Split a 25-set in $Q_7$ at the last coordinate. Complement that coordinate
if necessary so the first section $S$ is the larger one. Call the other
one $B$, and put $t=|S|$. The set is Sidon exactly when both sections are
Sidon in $Q_6$ and their nonzero ordered difference sets are disjoint.
The last coordinate of a sum distinguishes the two kinds of internal
sums and the mixed sums. A nontrivial equality $s+b=s'+b'$ of mixed
sums is exactly $s-s'=b'-b\ne0$. Overlap of $S$ and $B$ is allowed.

Let $G$ consist of all permutations of the six coordinates and all
independent coordinate complements, in composition. A complement
$x_i\mapsto1-x_i$ is affine over the integers. Thus $g\in G$ acts on
differences by an invertible signed permutation. Applying **the same**
$g$ to both sections preserves all conditions above. In particular,
if $S$ has a partner of size $25-t$, every image of $S$ does too.
All Hamming distances and the cost $W=3B_1+B_2$ are invariant, where
$B_i$ counts unordered pairs at distance $i$ within a section.

**Claim.** For every Sidon section of a target size within the stated
cost limit, each original first-section search visits at least one
image at its target depth if run exhaustively. For targets 13 through
15 an image also passes the final filter of that program. The images
chosen for the two programs may differ. Uniqueness is unnecessary.

## A pair that can come first

For $t\ge9$ the minimum Hamming distance $r$ is 1 or 2. Otherwise
radius-one balls are disjoint and $7t\le64$. At $t=9$, if $b$ centers
have even weight, these balls use $54-5b$ even and $9+5b$ odd vertices.
Both counts must be at most 32, requiring $b\ge5$ and $b\le4$.

For **any** oriented nearest pair $(p,q)$, complement the coordinates
where $p$ has a one, then permute the support of $p\oplus q$ onto the
lowest $r$ bits. The image pair is $(0,b_r)$ with $b_r=2^r-1$.
Throughout, $\oplus$ is bitwise XOR. Every integer strictly between
0 and $b_r$ has weight less than $r$, so the pair starts the increasing
list. Independent permutations inside the two blocks $[0,r)$ and
$[r,6)$ fix it pointwise.

## First program, including the direction of every comparison

For $v\in S$ and an oriented nearest pair $(p,q)$ define

$$
 n_j(v)=\#\{u\in S:u_j\ne v_j\},\quad
 h(v)=\sum_j n_j(v),\quad
 d(p,q)=\sum_{j:p_j\ne q_j} n_j(p).
$$

A cube symmetry just reindexes the coordinate disagreements. The
ordered pair of numbers $(d(p,q),h(p))$ is therefore unchanged on moving
the set and the indicated pair together. Choose a lexicographic minimum
over **all orientations of all nearest pairs** and put it at $(0,b_r)$.
Write $c_j$ for the column counts in these coordinates.

Sort the columns within each block by the nondecreasing key

$$
 \left(c_j,\ \sum_{u\in S:\,u_j=1}16^{|u|}\right),
$$

where $|u|$ is Hamming weight in the new coordinates. Every permutation
of columns preserves every row weight and moves the keys with the
columns. Consequently a single sorting permutation works simultaneously
for both components. It fixes $(0,b_r)$ and preserves its minimal pair
key. This justifies both sorting loops, including the skipped comparison
at $j=r$, in [`normalized`](../experiments/cubes67.cpp#L55-L83).

Now $d=d(0,b_r)=\sum_{j<r}c_j$. Reversing this pair gives $rt-d$,
so $2d\le rt$. For any other oriented nearest pair $(x,y)$ we have

$$
 n_j(x)=\begin{cases}c_j&x_j=0,\\t-c_j&x_j=1,\end{cases}
 \qquad h(x)-h(0)=\sum_{j:x_j=1}(t-2c_j).
$$

Thus `z` in the inner loop is exactly $d(x,y)$ and `delta` is the
displayed change in $h$. Neither `z<d` nor `z==d && delta<0` can hold.
Equal keys are allowed. This proves that **one and the same image**
passes every comparison. The filter is called only at full depth for
$t=13,14,15$. Each column score is at most $15\cdot16^6<2^{28}$.

## Second program, including pruning before the last row

Use the invariant $H(v)=\sum_{u\in S}16^{\operatorname{dist}(u,v)}$.
First minimize $(H(p),H(q))$ lexicographically over oriented nearest
pairs and place the pair at $(0,b_r)$. For the sizes tested by
[`canonical`](../experiments/cubes67_alt.cpp#L69-L88), each bin has
at most 15 entries and $H(v)<2^{28}$. The loop visits every endpoint
of a nearest pair. A strictly smaller first score rejects, and when
the first score ties, every neighbor at distance $r$ is tested for a
strictly smaller second score. Minimality prevents both rejections.
For other target sizes the endpoint filter is absent.

Among all block permutations of this image take the lexicographically
least **increasing list of vertices**, with bits numbered from the
least significant. This preserves the chosen pair and both scores.
Consider any prefix of this particular list starting with the fixed
pair. Suppose columns $i,i+1$ agree on the entire prefix and the next
vertex $a$ has bits $(0,1)$ there. Swapping the two columns fixes every
prefix row and takes $a$ to $a-2^i$. This swap is within a block since
the two blocks disagree on $b_r$. The images of suffix rows are
disjoint from the fixed prefix by injectivity. After sorting, the new
list is strictly smaller. Indeed its smallest added row is below $a$,
and no row below $a$ has been lost. This reasoning also covers a suffix
row moving ahead of a prefix row. We have a contradiction at **every**
depth for the same selected list.

In [`enumerate`](../experiments/cubes67_alt.cpp#L101-L138), bit $i$
of `ties` records agreement of columns $i,i+1$ so far. The initial
value `31^(1<<(nearest-1))` omits exactly the block boundary. The
update `ties & ~(a^(a>>1))` keeps exactly the agreements that persist.
[`allowed`](../experiments/cubes67_alt.cpp#L28-L29) tests that
`ties & (a>>1) & ~a` vanishes, precisely the necessary next-row test
just proved. Crucially `rest` uses the full `pool`. A later row can become
allowed after a tie breaks. The unsigned mask `~Mask(1)<<a` retains all
indices greater than $a$, including the case $a=63$ when none remain.
Its intersection with a fixed pool only shrinks as $a$ increases,
justifying the early size break.

## Why the two choices are separate

For the [15-point witness](../experiments/cubes67.cpp#L110) there are 12 oriented
pairs of distance one. Evaluating the two keys on these pairs gives

| Criterion | Minimum key | Unique minimizing pair |
|---|---|---|
| $(d(p,q),h(p))$ | $(7,43)$ | $(49,48)$ |
| $(H(p),H(q))$ | $(418065,2315025)$ | $(44,36)$ |

Both minimizers move equivariantly with the set. They cannot both be
sent to $(0,1)$ by a single bijection. Combining the filters on one
image would actually lose this orbit. Each program uses only its own
criterion.

## From the chosen image to a visited leaf

In both programs insert the selected image in increasing order. The
initial distance restrictions admit its remaining rows. At each step
the chosen next row is available, all later rows satisfy the distance
test and none completes a forbidden parallelogram with the prefix.
The pool has at least as many entries as the number of rows still to
choose. Incrementing the cost counts exactly the new pairs at distances
one and two. Every partial cost is at most the final cost. These facts
give induction to the leaf, using the prefix argument above in the
second program. For the first program a seed over budget cannot extend
even once under the cost test. All target sizes exceed two.

For clarity, the completion tables are exact. In the first program,
$x+w=y+z$ is possible precisely when the supports of $x\oplus y$ and
$x\oplus z$ are disjoint, by inspecting each bit. Then
$w=x\oplus y\oplus z$. All three choices of pivot are tried. In the
second, $T(x)=\sum_{i=0}^5 x_i3^i$ encodes sums without carry. The
table looks up $T(y)+T(z)-T(x)$ for each pivot. This is equivalent
to equality of the two encoded sums, with no ambiguity from borrowing.
The lookup range for a nonnegative argument is $0,\ldots,728$.
Only triples containing the newly inserted row can cause new exclusions.

The partner search is unrestricted by symmetry. The first implementation
encodes $x-y$ by the support $x\oplus y$ and the positive part
$x\mathbin{\&}(x\oplus y)$, testing both orientations. The second uses
$T(x)-T(y)$ for $x>y$. The map $T$ is strictly increasing on vertex
indices, and equality of differences reduces to equality of two sums.
Hence both programs delete exactly the conflicting pairs. Induction
on the chosen partner rows, now in increasing or decreasing order
respectively, proves completeness with the same completion tables.
All mask operations assume 64-bit `unsigned long long`.

## Why the cost limits suffice

The [recorded runs](../cubes67.md) exclude size 16 and, for sizes
9 through 12 respectively, costs at most $2,6,9,12$. For these targets
reaching **any** leaf aborts before the final symmetry filter.
By heredity the larger section therefore has size 13, 14 or 15.
Only size 13 has an effective cap among those sizes. Its partner would
have size 12 and cost at least 13. Up to sign there are six differences
of support one and $2\binom62=30$ of support two. Distinctness within
and disjointness between sections give $W(S)+W(B)\le3\cdot6+30=48$.
Thus $W(S)\le35$. The auxiliary cost assertion for larger targets is
checked before the final filter and never used to prune a branch.
No proof of the general weighted inequality is needed to choose these caps.

The two original runs found no admissible partner. The new
[quartet search and direct census](README.md) remove the cost and
nearest-pair conditions altogether.
