# A condition on the largest multiplicities in each row

**Fahd Afwallah · 22 December 2026 · Research proof for review**

For [Erdős 827](https://erdosproblemaday.com/problem/827)
let $P$ have $n$ points, no three collinear and no four
concyclic. Write $R_x(e)=R(xab)$ for an unordered base
$e=\{a,b\}$ disjoint from $x$, and write $\alpha(P)$ for
the largest number of points one can keep without repeating
a triangle circumradius. Let
$$
      k_{xy}(R,S)=\#\{e:R_x(e)=R,\ R_y(e)=S\}
$$
for distinct pivots, counting bases disjoint from both. The
entries $R,S$ can coincide.

## 1. The condition

For a list $\mathcal L$ of $L$ realized radii let $t=un^3$ count
its records $(x,e)$ with $R_x(e)\in\mathcal L$. Suppose
$u\ge n^{-3/10}$. For an integer $1\le B\le L$ do the following.

1. For each $(x,y,R)\in P\times P\times\mathcal L$ with $x\ne y$
   keep the $B$ largest entries of the row $k_{xy}(R,\cdot)$.
   Allow all realized values at $y$, including values outside
   the list. Pad with zeros if needed.
2. Sum the kept multiplicities over $R$ for each ordered pair.
   At each $x$ take the $\lfloor64/u\rfloor$ largest of these
   sums over $y\ne x$ or all of them if fewer.
3. Denote the total over $x$ by $S(B)$. Define
$$
          \Psi=\max_{1\le B\le L}\frac{(S(B)-3t)_+}{Bt}.
$$

**Theorem.** For each nonempty dyadic class
$M\le m_R<2M$ of unordered triangle multiplicities, with $M$ a
power of two and $u\ge n^{-3/10}$, suppose
$$
                    \Psi\ge un/(VL)                           \tag{1}
$$
for some common $V\ge1$. Then
$$
  \sum_R m_R^2\lesssim n^{71/15} V^{11/15},\qquad
  \alpha(P)\ge n^{19/75-o(1)} V^{-11/75}.                    \tag{2}
$$
Here $\lesssim$ permits an arbitrarily small fixed power of $n$.
For subpower $V$ this gives the conditional threshold
$k^{75/19+o(1)}$. Any $V\le n^{1/44-\eta}$ for fixed $\eta>0$
gives a power improvement on $k^4$. We have no general proof
of (1). The [rank condition](rank-width.md) implies (1) with
a logarithmic loss as shown in §4. When it applies, that earlier
theorem gives the better exponent $59/15$. The new test allows
the lists at $y$ to depend on each exact radius at $x$,
with independent choices for each ordered pair of pivots.

## 2. Five lists with one distinguished pivot

Fix five pivots and integers $1\le B\le L$. Allow $L$ values at a distinguished one.
For each value there allow a separate list of at most $B$ radii
at every other pivot. The number of eligible bases satisfying
these rules is
$$
                        \lesssim L B^{8/3}.                    \tag{3}
$$

To see this use [five columns, §4](five-columns.md#4-counting-the-bases),
keeping ends of a longest side at positions 1 and 2, and
placing the distinguished pivot in the first three. This is
always possible since the differential test allows arbitrary
orders of the last three. Use $G_i=4R_i^2$ there.

Two exceptional tests in that proof involve nonzero polynomials
of bounded degree. One in the first four values contains the
images of bases where the Jacobian test fails. The other in the
first three values is a nonzero coefficient of the relation in
the last two outputs. Fixing the distinguished value leaves both
tests nonzero as polynomials, with at most $O(1)$ exceptions by
taking a nonzero coefficient in the remaining variables. Each
exception costs $O(B^3)$ bases by the first four entries,
absorbed since $B\le L$. Otherwise the first test costs $O(B^2)$
bases by a grid count and four-entry finiteness. The second costs
$O(B)$ choices for the remaining two input values, each costing
$O(B)$ bases by ranging over the fourth value.

For each nonexceptional distinguished value we have $O(B^2)$
possible remaining input pairs, hence $O(B^2)$ output curves
and $O(B^2)$ grid points in the last two columns. The repetition
argument in that proof still applies. The dimension of the
coefficient family drops to at most two by the same finite
factorization argument with only two free input values.
The [harmonic incidence bound](harmonic-incidence.md) at $s=2$
gives $O(B^{8/3+o(1)}+B^2)$ incidences. This proves (3).

## 3. Counting successful choices

Choose $B$ attaining the maximum in §1 and assume $\Psi>0$.
Resolve all ties in the choices of neighbors and values once.
For each record $(x,e)$ let $d$ count chosen neighbors $y$ for
which the base is eligible and its radius is kept in the row
at $R_x(e)$. The sum of $d$ over records equals $S(B)$.

For $j=3,4$ the number of choices of a record and $j$ distinct
successful neighbors is at least
$$
      \sum_{(x,e)}\binom{d}{j}\gg
                     t\max\{B\Psi,(B\Psi)^j\}.
$$
Indeed, the sum of $(d-3)_+$ is at least $tB\Psi$ and
$\binom d j$ bounds a constant multiple of both $(d-3)_+$
and its $j$-th power. Apply convexity for the latter.

There are at most $n(64/u)^j$ choices of pivots. For fixed
pivots the choices of base are bounded by $O(L B^3)$ when $j=3$
by [four-entry finiteness](pivot-signatures.md#1-recovering-a-base-from-four-entries).
When $j=4$ use (3). Since $\max\{z,z^4\}\ge z^{8/3}$,
$$
      n^2u^4\lesssim L\Psi^{-3},\qquad
      n^2u^5\lesssim L\Psi^{-8/3}.                             \tag{4}
$$
Applying (1) gives respectively
$$
          L\gtrsim n^{5/4}u^{7/4}V^{-3/4},\qquad
          L\gtrsim n^{14/11}u^{23/11}V^{-8/11}.
$$
Combine to powers $4/15$ and $11/15$ to get
$L\gtrsim n^{19/15}u^2 V^{-11/15}$. Each dyadic class contributes
$O(u^2n^6/L)$ to the energy. Classes with $u<n^{-3/10}$
contribute $O(n^{47/10})$ each by $m_R=O(n^2)$. This proves
the energy estimate. Use the same
[sampling and overlapping conflict counts](rank-width.md#4-energy-and-selection)
as for rank widths with
$p=n^{19/75-1-\epsilon}V^{-11/75}$ for small fixed $\epsilon>0$.
The number of conflicts on four or five vertices is bounded
respectively by $O(n^3)$ and $n^{34350/8747+o(1)}$, with
$34350/8747<5-4(19/75)$. The sampled conflicts on four, five
and six vertices thus have total expectation $o(np)$.
Deleting one vertex per conflict gives (2).

## 4. Comparison with rank widths

Assume a [partition and orders](rank-width.md#1-the-test)
with at most $un/16$ cells of size at most $64/u$ and total
width at most $Vn^2 L$. Put $H=VL/(un)$, which is at least
$1/2$ by the two-circle rule. Let $p$ count recorded pivots in
a cell for a given base. Discard $p<16$, losing at most
$15(un/16)n^2/2=15t/32$ records. Also discard widths greater
than $16pH$, losing at most $t/16$ records.

Let $t_q$ count the remaining records with $q\le p<2q$
for $q=16,32,\ldots$. For any pivot $x$ use all other pivots
in its cell as candidate neighbors. At a row of rank $a$ at $x$
use at $y$ all values of rank within $32qH$ of $a$ in the order
at $y$. This requires at most $B_q=\min(L,\lceil64qH+1\rceil)$
values. These choices see at least $q-1$ neighbors of every
record counted in $t_q$. Optimizing the rows and the neighbors
can only increase the total. Thus
$$
       (q-1)t_q\le S(B_q)\le 3t+B_q t\Psi .
$$
Now $\sum_q t_q\ge15t/32$ and
$\sum_q 3/(q-1)\le(16/15)\sum_q 3/q=2/5$.
Dividing by $q-1$ and summing yields
$\Psi\gg 1/(H\log n)$, as claimed.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
