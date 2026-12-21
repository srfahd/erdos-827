# The binary seven-cube and finite bounds for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Computer-assisted proof for review**

Let $Q_d=\{0,1\}^d$, with sums taken in $\mathbb Z^d$.
Write $f(d)$ for the maximum size of a Sidon subset, meaning that all
unordered pair sums including doubles are distinct. Equivalently all
nonzero ordered differences are distinct, by rearrangement.

**Theorem 1.** One has $f(7)=24$.

**Theorem 2.** Let $n_k$ be the least size forcing a subset of $k$
points with distinct triangle circumradii in every planar point set
with no three collinear and no four concyclic. Then

$$
 n_{16}\ge65,\qquad n_{25}\ge129,\qquad
 n_{1+\lfloor(81m+144)/10\rfloor}\ge64m+1\quad(m\ge1).
$$

For example $n_{47}\ge257$, $n_{55}\ge321$ and $n_{64}\ge385$.
The two cubes give explicit integer planar sets with **exact** maximum
rainbow sizes 15 and 24. These finite bounds do not determine the
thresholds or improve the asymptotic order for
[Erdős 827](https://erdosproblemaday.com/problem/827).

[OEIS A309370](https://oeis.org/A309370) records $f(6)=15$ and
credits Christian Sievers with $f(7)\ge24$ in September 2025.
[Jared Wilder](https://github.com/jaredwilder/binary-sidon-f7/blob/3cc86365f2864cf8509032a31c529684c2c5c21c/README.md)
also gives a 24-set and the bound $f(7)\le30$ from splitting into
two slices. That search reports 2,442 unresolved cases at 25.
Here we require **disjoint differences** between the slices and
give an exhaustive exclusion of 25. We found no prior proof of this
upper bound in our searches. Absolute priority is uncertain.

## 1. Reduction to slices

Let $B_i(S)$ count unordered pairs at Hamming distance $i$ in
$S\subset Q_6$, and put $W(S)=3B_1(S)+B_2(S)$. The finite
calculations below establish three statements.

1. Every Sidon set in $Q_6$ has at most 15 elements.
2. Every Sidon set of size $t$ in $Q_6$ satisfies $3W\ge10t-81$.
3. No two Sidon sets in $Q_6$ with disjoint nonzero ordered difference
   sets have sizes adding to 25.

Take $Q_6\times\{e_1,\ldots,e_m\}$, using standard basis vectors in the
second factor. A Sidon subset has Sidon slices $S_i$ with disjoint
nonzero difference sets, by comparing within-slice differences.
Up to sign, support one gives only six possible differences and
support two gives only $2\binom62=30$. Hence
$\sum W(S_i)\le48$, and summing statement 2 proves
$10\sum |S_i|\le81m+144$. For two slices we have an affine copy
of $Q_7$. Statement 3 excludes size 25 and hence all larger sizes
by heredity. The matching 24-set is given in §4.

## 2. Finite reductions and first search

Run the following from the project root using a C++17 compiler
supporting the GCC bit-count intrinsics. No external solver or data
files are used. A failed assertion aborts the program.

```sh
c++ -std=c++17 -O3 experiments/cubes67.cpp -o check67
./check67
```

For $t\le8$ the weighted inequality is
automatic. For $9\le t\le12$ enumerate sets with
$W\le\lfloor(10t-82)/3\rfloor$, stopping on any witness. Also exclude
a 16-set directly. This excludes every larger size by heredity. Hence in a hypothetical 25-set in two slices the
larger size $t$ belongs to $\{13,14,15\}$. If $t=13$, the size-12
other slice has $W\ge13$, so only $W\le35$ needs testing.
For $t=14,15$ take all costs, using $1000>3\binom{16}{2}$. The weighted inequality is checked for
all emitted sets. For the omitted $t=13$ sets of cost above 35 it is
automatic.

Represent points of $Q_6$ by integers $0,\ldots,63$. A selected set
is represented separately by a 64-bit mask. Among at least ten vertices
there are two at distance at most two, by the disjoint Hamming balls
bound $7t\le64$ for minimum distance at least three. For nine vertices
the possible exception is ruled out by parity. If $b$ centers are even,
their nine disjoint balls would use $54-5b$ even and $9+5b$ odd vertices,
both at most 32, which is impossible. By independently complementing
coordinates and permuting them we may put a nearest pair at
$0,2^r-1$ where $r=1,2$ is the minimum distance.

The first recursion orders the remaining vertices increasingly. It excludes
vertices at distance below $r$ from any member. The fixed pair comes first since for $r=2$ both integers 1 and 2 have distance one to zero. The unique possible
fourth parallelogram vertex given $x,y,z$ is $x\mathbin{\mathrm{xor}}y
\mathbin{\mathrm{xor}}z$. It completes a parallelogram exactly when
at some one of the three vertices the changes in the other two have
disjoint supports. For example $x+w=y+z$ is possible exactly when
$(x\mathbin{\mathrm{xor}}y)\mathbin{\mathrm{and}}(x\mathbin{\mathrm{xor}}z)=0$.
This is checked coordinate by coordinate. Each newly chosen vertex
deletes these completions involving two earlier vertices. No other
parallelogram is created. The cost is monotone and computed by counting
distances one and two to earlier members.

Before testing the second slice, discard redundant first slices as follows.
Among all ordered nearest pairs choose one minimizing lexicographically
the number of ones on its differing coordinates and then the total number
of ones, both counted on the entire set after complementing coordinates
so its first endpoint becomes zero. The first count is $d$ in the code.
The reverse orientation would give $rt-d$, so the early check $2d\le rt$
is necessary. For an alternative first endpoint $x$, `delta` is the change
in total ones and $z$ is the new first count. Finally, within the two
blocks of coordinates sort columns by the number of ones, breaking ties
by the sum of $16^{|x|}$ over vertices with a one in that column, where
$|x|$ is Hamming weight. This score is invariant under relabeling columns
and fits into 64 bits. These choices leave some representative of every
orbit. Apply the same cube symmetry to the other slice, which preserves
difference disjointness.

An ordered difference $x-y$ is encoded by its support mask $h=x\mathbin{\mathrm{xor}}y$ and its positive support $x\mathbin{\mathrm{and}}h$.
The table `compatible` forbids second-slice edges whose difference has
appeared in the first. The recursion `complete` searches increasing
cliques in that compatibility graph, deleting parallelogram completions
as before. It needs no symmetry pruning. Pair sums for the two positive controls are checked directly by bitwise AND and OR, encoding the per-coordinate sums 0, 1, 2 by bit pairs $(0,0),(0,1),(1,1)$.

The expected nonzero counts of emitted and normalized first slices are

| $t$ | emitted | tested in the second search |
|---:|---:|---:|
| 15 | 579900 | 1019 |
| 14 | 24938160 | 38405 |
| 13 | 195927276 | 281220 |

There may be several representatives per orbit. No first slice
is emitted for any other tested size under its stated cost cap.

## 3. Second implementation

A second enumeration was written independently from the mathematical
description, without using the first source. It checks the same three
statements and cost bounds.

```sh
c++ -std=c++17 -O3 experiments/cubes67_alt.cpp -o check67_alt
./check67_alt
```

For a binary vertex $x$, let $T(x)$ read the bits as base-three
digits, preserving order. Equality of scalar pair sums is equivalent
to equality of the ordinary vector sums, since there are no carries.
For three vertices try all choices for which one to subtract from
the other two. A result in $T(Q_6)$ gives a forbidden completion.
This uses a lookup table indexed by integers from 0 to 728.
Equal scalar differences are likewise equivalent to equal vector
differences by moving the negative terms across. For each positive
difference used in the first slice, delete every edge with that
difference in the second. Search the second slice in decreasing
order, also forbidding within-slice completions.

The new symmetry rule uses the score

$$
 H(a)=\sum_{j=0}^6 16^j |\{b\in S:\operatorname{dist}(a,b)=j\}|
$$

with Hamming distances. Among ordered pairs at minimum distance
choose one minimizing the ordered pair of scores lexicographically.
There are at most 15 vertices at this stage, and these scores are
invariant under coordinate permutations and complementation. Put
that pair first in the same canonical positions as in §2. Among all
permutations preserving the two coordinate blocks, take a lexicographically
least increasing list of vertex numbers. If adjacent columns in a block
have agreed throughout the prefix, the next vertex cannot have
bits 0 and 1 there from less to more significant. Swapping the
columns would preserve the entire prefix and decrease the next
vertex, contradicting minimality after sorting. The mask `ties`
tracks exactly these still equal columns. A vertex ruled out at
one step can become eligible later after the tie breaks. In
particular, the recursive pool is computed from all larger numbers
in the old pool, including those not currently allowed by this test.

The first program suffices for the stated upper bound. The two
enumerations share the slice, minimum-distance and weight arguments,
but use different symmetry filters. Only the existence or absence of
a second slice has to agree for each size. In particular neither
the first-slice counts nor the numbers of second searches are orbit
counts.

## 4. Explicit planar configurations

The following lists use the binary integer convention, least significant
bit first. They were found locally by greedy search in dimension six and
a compatible-slice search in dimension seven. Only direct verification
is needed for the lower bounds on $f$.

```text
Q6  54 10 44 26 63 22 36 29 25 7 48 5 41 35 49
Q7  0 1 6 10 21 23 24 36 43 45 51 58 61 62
    71 79 80 91 92 102 105 108 112 115
```

Project using the first six or all seven columns of the matrix

$$
 \begin{pmatrix}
 3869 & -23087 & 78139 & 1931 & 87067 & 17419 & -12647\\
 6503 & 98479 & 21983 & -54973 & -27611 & 51071 & -86257
 \end{pmatrix}.
$$

Run `python3 -B experiments/cubes67.py` with standard Python.
It checks all 729 difference vectors and all 41,664 triples of $Q_6$
against the bit formulas in §2. Exactly 19,264 triples have a fourth
vertex completing a parallelogram. For the two displayed witnesses the
numbers of different sums including doubles are 120 and 300 respectively.

For every triple of projected points, translate one vertex to the origin
and write $u,v$ for the other two. The center relative to that origin is
the unique solution of

$$
 2u\cdot c=|u|^2,\qquad 2v\cdot c=|v|^2 .
$$

The script checks invertibility and computes $c$ and $|c|^2$
as reduced integer data. No two triples have both the same absolute
center and the same squared radius. This verifies general position.
The check also verifies the following counts.

| Dimension | Triples | Distinct radii | Radii on the witness |
|---:|---:|---:|---:|
| 6 | 41,664 | 9,622 | 455 |
| 7 | 341,376 | 68,082 | 2,024 |

The final column equals $\binom{15}3$ and $\binom{24}3$, respectively.
As a further check all triangles at any one radius have the same unordered
pair of consecutive gaps after sorting their three $T$-values.
This extra test is unnecessary for the bounds.

Every non-Sidon subset gives a nondegenerate parallelogram, since a
line in the binary cube has at most two vertices by considering a
nonconstant coordinate. The two triangles along one diagonal have
equal radii by a half-turn, which also holds in the planar image.
Together with the witnesses this proves the exact maximum rainbow
sizes for these two projections.

For general $m$ use a generic linear map to the plane as in
[the projection note](https://github.com/srfahd/erdos-827/blob/1dc5230c7fa1c01501fc7ce1023baf57f8d1c5a8/projection.md) §3, following
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).
There are no collinear triples before projection since the product
is itself a subset of a binary cube. Avoid finitely many nonzero
polynomial equations for collisions, collinearities and concyclicities.
For the last exclusion, four affinely independent points permit
arbitrary images of three independent differences. For coplanar
points write them as $0,u,v,\alpha u+\beta v$ after translation.
Here $\alpha\beta\ne0$. Taking $u,v$ to independent vectors, the
circle condition is

$$
 (\alpha^2-\alpha)|u'|^2+(\beta^2-\beta)|v'|^2+
 2\alpha\beta u'\cdot v'=0
$$

on the images. Varying their angle shows this is a proper condition.
Thus the slice bound forces the last inequality of Theorem 2.
