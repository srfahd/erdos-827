# Repeated disjoint recoveries alone do not cross four

Research sketch for independent checking. This is a countermodel to a
method, **not** to the circumradius conjecture.

There are $n$ planar points in general position and a proper coloring of
their triples with the following simultaneous properties. A tie means
equal colors, not equal radii. All logarithms below are natural.

* There are $O(n^{5/4})$ colors, the sum of squared multiplicities is
  $\Theta(n^{19/4})$, and the largest rainbow subset has size between
  $c n^{1/4}$ and $n^{1/4}\log^{20}n+1$.
* Every tie on disjoint triples satisfies the same symmetric comparison
  relation, given by a fixed rational formula over $\mathbb Q$. In the
  unknown position of a single vertex this is a polynomial equation of
  degree at most three after clearing denominators.
* Every vertex is the unique complex solution of three such equations
  on 15 distinct other vertices. Each vertex has $\Omega(n^{3/4})$
  certificates on pairwise disjoint sets of 15 inputs. For any fixed
  $C\ge 1$ a common sample of $O(n^{1/4}\log^C n)$ vertices gives
  $\Omega(\log^C n)$ disjoint certificates for **every** vertex.
  Replacing $\log^C n$ by $n^\delta$, $0<\delta<3/4$, also works.
* The points can all be rational. Alternatively they can be algebraic
  with no more than $O_D(1)$ first coordinates described by a common
  tuple of $D$ arbitrary real parameters via equations of degree at most
  $D$ with coefficients of individual degree at most $D$ over $\mathbb Q$.
  Each equation must remain nonzero in its last variable. In either
  version the points on any curve of fixed degree $D$ are
  $O_D(\log n)$, for large enough $n$ depending on $D$.

The assertion on algebraic points concerns the given tuple of points,
not specializations preserving the colors. The algebraic examples below
can actually be specialized to rational ones. Every output lies in
the intersection of its input fields by the unique complex solution
property. It is the implication from many such intersections to small
bounded-complexity descriptions that fails.

## 1. The model

Choose two independent uniform injections $A,B:[n]\to[4n]$. Write
$J=\lceil n^{1/4}\rceil$. For each unordered triple independently
choose a type $T\in\{A,B\}$ by a fair coin and a uniform integer
$j\in[J]$. Its color is
$$
                   (T,j,T_i+T_l+T_h)
$$
on the triple $\{i,l,h\}$. This is proper, since given any side,
type and sum the remaining vertex is determined.

Cauchy gives the energy lower bound from the number of colors.
Each fixed type and sum allows at most $n^2$ triples and each
gets a given color with probability $1/(2J)$ independently,
so a binomial upper tail and union bound give maximum multiplicity
$O(n^2/J)$ with probability tending to one. This proves the
energy upper bound. Pairs of triangles of the same color sharing a
vertex cost $O(n^4)$ since a given vertex and color occur together
in at most $n$ triangles. Sampling with probability $c n^{-3/4}$
and deleting one vertex per tie gives the lower rainbow bound
for small enough $c$.

## 2. Upper bound on rainbow size

Put $k=\lceil n^{1/4}\log^{20}n\rceil$. For a $k$-set $K$ and
one type, consider the proposed sums on **all** its triples,
including those eventually choosing the other type. Let $N_s$
count triples proposing sum $s$. Call a sum high at $N_s>8J$.
Put
$$
    H=\sum_{\rm high}N_s,\qquad
    M=\sum_{\rm not\ high}\binom{N_s}{2}.
$$
With probability tending to one, every rainbow $K$ has for both
types
$$
        H\le C_0 k\log n,\qquad M\le C_0 J k\log n=:M_0.       \tag{1}
$$
Indeed, condition on the injections. A high group can have at most
$J$ triples choosing this type, with probability at most
$\exp(-cN_s)$. For a low group of size $N\ge2$ expose the choices
on its first $\lfloor N/2\rfloor$ triples, and let $Z$ be the number
choosing the type. Unless already invalid, their $Z$ indices are
distinct. The other half avoid them with probability at most
$\exp(-ZN/(4J))$. Averaging over the binomial $Z$ gives an upper
bound $\exp(-cN^2/J)$ since $N\le8J$. The groups of this type
are independent. A union bound over $K$ gives (1) with a large
constant $C_0$.

We show that for one type and a given $K$ the probability over
its injection of (1) is at most $n^{(-1/2+o(1))k}$. Independence
of the injections then beats $\binom nk\le n^{(3/4+o(1))k}$.
In the rest of this section vertices are identified with their
values under this one injection.

### Anchors

Write $r=\lfloor k/\log^3 n\rfloor$. Among the $k$ entries choose
$r$ preliminary anchors. In expectation at most $O(k/\log^5 n)$
high-sum triples contain two or more of them by (1). Fix such a
choice and remove from the anchors all vertices of those triples.
Now any triple with two remaining anchors has low sum.

Distinct pairs of anchors with equal sum must be disjoint.
Adjoining the same third vertex in $K$ in $k-4$ ways produces
that many different low conflicts, and the two pairs are recovered
by removing the common vertex. Thus at most $M_0/(k-4)$ pair
collisions remain. Remove their endpoints from the anchors too.
Since $M_0/k=o(r)$, there remains a set $U$ of between $r/2$
and $r$ anchors. Its sums of distinct unordered pairs are
distinct. Let $S$ be the set of those sums.

### Truncating differences

Put $D_t=|\{(s,s')\in S^2:s-s'=t\}|$ for $t\ne0$.
We claim that the weights $w_t=\min(D_t,20r)$ satisfy
$$
                      \sum_{t\ne0}(D_t-w_t)=O(M_0).            \tag{2}
$$
First observe that a given nonzero difference between elements
of $U$ occurs at most twice. Two disjoint representations would
contradict pair sum uniqueness, and a family of edges of one
fixed positive difference on a line is a union of paths. Hence
at most $2r$ of the representations counted by $D_t$ have
the two pairs sharing a vertex.

Let $h_v$ count representations $v=b-c-d$ with $b,c,d$ distinct
anchors and $\{c,d\}$ unordered. For fixed $v$ all $b$'s are
different. Comparing two representations gives
$b+c'+d'=b'+c+d$. At most $2h_v$ unordered comparisons are
invalid because one of the resulting triples repeats a vertex,
since each forbidden $b'$ is $c$ or $d$, or vice versa.
All other comparisons give distinct-triple conflicts of low sum.
Over all $v$ each conflict has bounded multiplicity by choosing
the two distinguished entries. Thus
$$
                 \sum_{v:h_v\ge 10} h_v^2=O(M_0).
$$
For each disjoint representation of $t$ write $t=a+b-c-d$.
Consequently
$$
             D_t\le 11r+\sum_{a\in U:\ h_{t-a}\ge10} h_{t-a}.
$$
For $T=\{t:D_t>20r\}$ and $g_v=|\{t\in T:t-v\in U\}|$,
$\sum g_v^2\le r|T|+2|T|^2$ by the difference bound on $U$.
Cauchy now gives
$$
       (9r|T|)^2
          \le\left(\sum_{t\in T}(D_t-11r)\right)^2
          \ll M_0(r|T|+2|T|^2).
$$
As $M_0=o(r^2)$ this gives $|T|=O(M_0/r)$, then
$\sum_{t\in T}D_t=O(M_0)$, proving (2).

### Encoding the remaining entries

On $[4n]$ give distinct entries $x,y$ edge weight $w_{x-y}$.
For any $W$ of size $u>C_1 n/r^2$ the induced graph has total
weight $\gg u^2 r^4/n$. Indeed compare all sums $x+s$ for
$x\in W,s\in S$, with at most $12n$ values. Cauchy gives this
bound before subtracting $O(ur^2)$ diagonal terms and $O(uM_0)$
from truncation. Choose $C_1$ sufficiently large.

The remaining entries of $K$ outside $U$ induce total weight
at most $M_0$. An edge counts equal sums with two anchors on each
side, so every representation gives a low conflict with its two
outside entries recognizable. Discard entries of internal weighted
degree exceeding $L=J\log^3 n$ at cost $O(M_0/L)=o(k)$ entries.
Write $V$ for the remaining set, which has internal weighted degree
at most $L$.

Given $U$, start with $W=[4n]$ and process until its size is at most
$C_1 n/r^2$. Choose a vertex of largest weighted degree in $W$,
breaking ties deterministically. If outside $V$, remove it.
If in $V$, record it and choose a dyadic class $[h,2h)$ of incident
weights of largest total weight, again deterministically.
Remove this vertex and those neighbors, recording which removed
neighbors are in $V$. At most $L/h$ additional entries are recorded,
while the size decreases by at least
$$
                     c |W| r^4/(nh\log n).
$$
Hence for each $h$ there are $O(nh\log^2 n/r^4)$ such recorded
steps by geometric decrease. Summing the cost of the selected
vertices and their occupied neighbors over the dyadic classes gives
$$
            O\left(\frac{n(r+L\log n)\log^2 n}{r^4}\right)=o(k).
$$
The final $W$ can be recovered just from $U$ and the set of recorded
selected vertices. At each step those membership bits determine which
branch to take. The choices of positions in $K$, values and roles of
all anchors, initially discarded entries and records cost
$n^{o(k)}$ possibilities. All other $k-o(k)$ entries lie in a
specified set of size $O(n/r^2)$. Dividing by the number $(4n)_k$
of injective ordered samples proves the required probability
$n^{o(k)}(O(1/r^2))^{k-o(k)}$. This completes the rainbow estimate.

## 3. Positions and a single comparison equation

Take a sufficiently small $\theta>0$ and write $t_a=\tan(a\theta)$
for integer $a$. Set
$$
       X_i=1/t_{A_i},\qquad Y_i=X_i^2+t_{B_i}.
$$
As $\theta\to0$, $\theta X_i\to 1/A_i$ and
$\theta^2Y_i\to 1/A_i^2$. The collinearity determinant after scaling
has a nonzero Vandermonde limit for any three indices. In the
concyclicity determinant use scaled columns
$1,\theta X,\theta^2Y,\theta^4(X^2+Y^2)$. The limit on any four
points is the Vandermonde times the sum of the four positive limiting
abscissas, so is nonzero. We may choose $\theta$ simultaneously
for every possible injection. The choice $\tan\theta$ rational
makes all points rational.

For both versions one can also ensure few points on each low-degree
curve. Given any fixed $D$, take the vectors of all monomials of
degree at most $D$ in $X,Y$. For a curve containing many points,
a bounded subset of the points spans their monomial vectors.
From this subset choose a nonzero polynomial of degree at most $D$
in the annihilator by a deterministic rule. Conditional on the
anchor positions, any further specified set of $l=\lceil\log n\rceil$
vertices all lie on its zero set with probability at most $(C_D/n)^l$.
Indeed substitution is birational, so gives a nonzero polynomial of
bounded degree in $t_A,t_B$ after clearing denominators. At each
draw there are $O_D(n)$ zeros among $\gg n^2$ possible pairs by the
univariate root bound applied successively. Sum over the polynomially
many possible anchor subsets and the $\binom nl$ choices of further
points. This tends to zero for each fixed $D$, hence we can impose
the property up to a degree tending sufficiently slowly to infinity.

For the comparison on $iab,cde$ define, for $T=A,B$,
$$
      v_T=t_{T_c+T_d+T_e-T_a-T_b}.
$$
These are fixed rational functions of the five known positions
by the tangent addition formula applied to $1/X$ and $Y-X^2$.
All required denominators are nonzero for sufficiently small $\theta$.
Use the equation
$$
                  (1-v_A X)(Y-X^2-v_B)=0.                     \tag{3}
$$
This is the union of the two proposed sum equalities. On the input
points the relation is symmetric in each triple and under exchanging
the triples. It is necessary for every tie, with no tag or scalar
color value required in the test. It is not sufficient for a tie.

Two actual type-$A$ ties through $i$ with different $v_B$ force
$X=X_i$ over $\mathbb C$. One type-$B$ tie with $v_A\ne t_{A_i}$
then forces $Y=Y_i$. We give the packing details next.

## 4. Disjoint certificates

Partition a small fixed fraction of the index set into blocks of
$s=\lceil n^{1/4}\rceil$ vertices each. Assign consecutive pairs of
blocks to the two types, one block per type. Use an initial segment
of $m$ pairs to make the sample, with $m$ a sufficiently large
constant times $\log^C n$ or $n^\delta$. The full sequence has
$\Theta(n^{3/4})$ pairs. Larger initial segments can be handled
simultaneously by the same tail estimate.

Fix a target $i$, first exposing its two entries and skipping its
own block pair if necessary. In each remaining block expose only the
entries for its assigned type $T$. Write $z=T_i$. Consider tuples
of five distinct indices satisfying
$$
                      z+T_a+T_b=T_c+T_d+T_e.                  \tag{4}
$$
Under every earlier exposure, a prescribed tuple has probability
$\Theta(1/n)$ of satisfying (4). The upper bound follows by exposing
the last entry. For the lower bound choose $T_a,T_b$ within $n/20$
of $2n$ and $T_c,T_d$ within $n/20$ of $(z+2n)/2$. The remaining
value is then within $n/5$ of $2n$. Of the $\gg n^4$ initial choices,
coincidences exclude $O(n^3)$, and previously used values exclude
$O(\eta n^4)$ when at most $\eta n$ entries have been exposed.
Choose the initial fraction $\eta$ small enough.

The expected number of tuples is $\Theta(s^5/n)=\Theta(s)$.
Two tuples on different supports impose two independent linear
conditions and contribute probability $O(n^{-2})$. Thus the second
moment is $O(s^2)$ and the expected number of overlapping tuple
pairs is $O(s^9/n^2+s^5/n)=O(s)$, allowing identical supports.
By the second moment and Markov, with probability bounded below
there are $\gg s$ tuples and $O(s)$ overlapping pairs. A greedy
independent set or the random ordering bound gives $\gg s$ disjoint
supports. On such supports the actual types and indices of the two
triples realize a tie of the assigned type with probability $1/(4J)$
independently for each tuple, even though all first triples contain
$i$. Hence with probability bounded below we can select one actual
tie in this block. Only coins for the chosen tuples need be exposed.

Since the conditional success probabilities are bounded below,
except with probability $\exp(-\Omega(m))$ there are $\gg m$
successful blocks of each type in the chosen segment. This follows
by lower-tail domination by independent Bernoulli trials.
Pack them into groups of two $A$ successes and one $B$ success.
For each group reveal the still unused opposite entries on its
supports. Failure of either distinctness condition following (3)
has conditional probability $O(1/n)$ by exposing one last entry.
In particular half the groups survive except with probability
$\exp(-\Omega(m))$. The argument was for one target and its own
exposure order. A union bound over $n$ targets and all the indicated
initial segments proves the simultaneous assertion.

## 5. Large intersections in the algebraic version

Take $\theta=\pi/q$ for a sufficiently large prime $q>n^3$, with
$\zeta=\exp(2\pi i/q)$. All first coordinates belong to
$\mathbb Q(i,\zeta)$ and
$$
                  X_a=i(\zeta^a+1)/(\zeta^a-1)
$$
where $a$ stands for the index $A_i$. In particular each such
coordinate together with $i$ generates the entire cyclotomic field
over $\mathbb Q(i)$, since $1\le a\le4n<q$. The intersection issue
is not just that the rational numbers are always available.

For any fixed $r,d$ and distinct indices $a_1,\ldots,a_r$, suppose
a nonzero polynomial of degree at most $d$ with coefficients of
individual degree at most $d$ over $\mathbb Q$ vanishes at the
$r$ first coordinates. Substitute these fractions using formal
indeterminates $Z_l$ in place of $\zeta^{a_l}$ and clear denominators.
The resulting polynomial is nonzero by invertibility of each
fractional linear substitution. Its degree in each $Z_l$ is at
most $d$. Substituting $Z_l=Z^{a_l}$ yields a polynomial of degree
$O_{r,d}(n)$ with root $\zeta$ over a field of bounded degree,
since only boundedly many coefficients occur. As $[\mathbb Q(\zeta):
\mathbb Q]=q-1$, this last polynomial must vanish identically.
Consequently a nontrivial integer relation
$$
                 \sum_l h_l a_l=0,\qquad |h_l|\le d
$$
holds by collision of monomials.

To apply this with arbitrary common parameters, take $r=D+1$.
If each of these $r$ outputs satisfies its own degree-$D$ equation
over the same $D$ parameters with bounded-degree coefficients,
and the equations remain nonzero in their output variables, there
is a polynomial dependence among these outputs with uniformly
bounded degree and bounded individual coefficient degrees.
Here is one elementary verification. Truncate each polynomial above
its actual specialized degree in the output, which is positive.
Use the remaining leading coefficients as common denominators.
For monomials in the outputs of total degree at most $b$, reduce
powers by the equations to bounded powers below each output degree.
After multiplication by the product of the leading coefficients
each to power $b$, these expressions have coefficients polynomial
in the parameters of degree $O_D(b)$ over the common coefficient
field, a field of bounded degree. The vector space thus used has
dimension $O_D(b^D)$, while there are $\gg_D b^{D+1}$ initial
monomials. Fixing a large enough $b$ gives the dependence.

So every such $r$-tuple of indices has a nonzero relation with
coefficients bounded by a fixed $d(D)$. Take a maximal subtuple
without any such relation. It has at most $D$ entries, and any
further index is forced by one of the boundedly many relations
involving that index with nonzero coefficient. This proves the
$O_D(1)$ assertion.

## 6. What remains geometric

The obstruction allows a fixed low-degree test, unique complex
recovery without orientation advice, rational or algebraic GP inputs,
many disjoint supports, the right energy scale and a small common
sample. It cannot be used to replace the radius test itself. For
example the two possible scalar functions in (3) are additively
separated after a change of coordinates, and a common pivot cancels
from comparisons of the same type. The independent index $j$
thins the ties without changing the equations. Genuine radii have
neither this thinning freedom nor this cancellation. A positive
approach must use more than the recovery data verified here.
