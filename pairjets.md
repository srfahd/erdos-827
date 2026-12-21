# Counting pairs of truncated radius comparisons

**Fahd Afwallah · 21 December 2026 · Research note for review**

This supplements [recovering late digits](https://github.com/srfahd/erdos-827/blob/e403f2abe172e27bbd5994ea4cd7d36b29e55043/jets.md), denoted by
L. Use its integer digit grid $A\times A$ of $n$ labels with
$t=2^{-d^8}$ and digits of absolute value below $2^{i^2}$ at
position $i$, $1\le i\le d$. Write $\alpha(P)$ for the maximum
size of a subset with all triangle circumradii distinct.

**Theorem.** For all sufficiently large $d$, move the points
arbitrarily by at most $t^{1.398d}$ into general position
(no three collinear and no four concyclic). Then the resulting
set $P$ satisfies $\alpha(P)\ge n^{212/1025+\xi}$ for some
absolute $\xi>0$. The general question [Erdős 827](https://erdosproblemaday.com/problem/827)
remains open.

The precision exponent is below the limit $1.40943\ldots$
of the particular recovery argument in L. We count pairs of
triangles directly. A large rank for the late digits over the
two triangles gives extra independent equations at high digit
positions. If the rank is small, a relation between the two
lists of derivatives gives additional equations at lower positions.

## 1. Regular triangles

Use $X,Y$ for the four displacement coordinates of the two
triples as in L, with formal variable $u$ and order $v$ at zero.
Choose two ordered triples independently, with replacement.
Fix their first vertices. The eight coordinates then have
independent digits in translates of the original intervals.
This counts pairs with shared labels too, since we impose no
distinctness between the two lists. Write

$$
 f=N/D^2,\quad G=D^3\nabla f,\quad
 F=N(X)D(Y)^2-N(Y)D(X)^2,\quad K=D(X)^2D(Y)^2,
$$

using $N,D$ of L §1. A tie implies $v(F)\ge H=\lfloor1.398d\rfloor$
by L §3 since any lower order gives an absolute value at least
$t^{H-1}/2$, exceeding the perturbation error. Set

$$
 h=\lfloor10^{-6}d\rfloor,\quad \delta=0.0001,\quad
 l_0=\lfloor0.1325d\rfloor,\quad q=0.8675 .
$$

Require L (1) on each triangle, and order at most $h$ on each
of its four coordinate entries. The latter follows outside a
power-small fraction by the same prefix count. Then
$v(\det\nabla^2 f)\le h$ by the identity for $J$ in L.
Also require injectivity in L (2) for every integer $l$ with
$0.02d\le l\le l_0$, replacing $\ell,m$ there by
$l,\lceil4l+\delta d\rceil$. The proof there applies uniformly
since $m-4l-2h\ge0.000098d$ and $m<d$. All failures together
cost $O(n^{3-c})$ ordered triangles for some fixed $c>0$.
Call the others regular.

At a pair of regular triangles with $v(F)\ge H$ put
$A_1=\nabla_X F$, $B_1=\nabla_Y F$. Then

$$
 A_1=K\nabla f(X)+F\,\nabla_X K/K,\qquad
 B_1=-K\nabla f(Y)+F\,\nabla_Y K/K .
$$

The last terms have order at least $H-h$.
The factor $K/D(X)^3$ multiplying $G(X)$ has order at
most $2h$, and likewise at $Y$. Thus for every such $l$
the $4l$ columns $u^i(A_1)_j$, $0\le i<l$, $1\le j\le4$,
are independent modulo $u^{m_0}$, where
$m_0=\lceil4l+2\delta d\rceil$. The same holds for $B_1$.
Also $\min_i v((B_1)_i)\le3h$.

## 2. Weighted counting

Use as equations the coefficients of $F$ below $H$. A digit at
index $j$ contributes the column $u^j$ times the corresponding
entry of $A_1$ or $B_1$ modulo $u^H$. At each solution any
independent set of such columns saves at least the sum of
their weights $j^2$ in base-two logarithmic counting, up to
$O(d)$ losses. Indeed enumerate the $\exp(O(d))$ choices of
minors, fix the other digits, and use the nonsingular solution
bound of L §2. There are $O(d)$ variables and the degrees are
at most ten, giving at most $11^r$ nonsingular solutions in
$r$ variables. Each free digit has at least $2^{j^2}$
choices before imposing the equations. We can include auxiliary
unknowns as well if their columns are included in the independent
set, assigning them weight zero. Divide the total weight by
$\log_2 n=(2/3)d^3+o(d^3)$ to obtain the saving in the exponent.

A baseline choice takes the four $Y$ digits at each of the top
$l_0$ positions $d-l_0+1,\ldots,d$, plus one $Y$ coordinate
$i$ minimizing $v((B_1)_i)$ at every earlier position. The
top columns are independent by §1 since
$H-d+l_0-1>\lceil4l_0+2\delta d\rceil$. The other leading
orders are distinct and below all top columns. The baseline
saving tends to

$$
 S=1/2+(3/2)(1-q^3)=1.0207361796875 .
$$

Write $r(l)$ for the rank from all eight variables at the top
$l$ positions. Equivalently take $u^j$ times their eight
gradient entries for $0\le j<l$ modulo $u^M$, where
$M=H-d+l-1$. Greedily take columns in descending order of
position whenever independent. This realizes every $r(l)$
and dominates the baseline cumulative counts.

For $x=l/d$ use these intervals and thresholds $b$, assigning
a common endpoint to the earlier interval.

| Interval | $b$ |
|---|---|
| $[0.02,0.03]$ | $0.058$ |
| $[0.03,0.08]$ | $0.079$ |
| $[0.08,0.09]$ | $0.058$ |

If $r(l)\ge4l+bd$ in all three ranges, the extra saving by
summation by parts is at least

$$
 \sum_{[a',b']}3(1-b')(b'-a')b+o(1)=0.0141732+o(1).
$$

Indeed each cumulative excess at $l$ pays the weight increment
$2j-1$ with $j=d-l+1$. Adding to $S$ gives a saving above
$1.0348$ for large $d$.

## 3. A relation in the low-rank case

Suppose instead $r(l)<4l+bd$ in one range. Fix $X$ and keep
all baseline $Y$ columns. There exist polynomial four-vectors
$P,Q$ with $Q\ne0$ such that

$$
 \deg P_i<l,\qquad Q_4=0,\qquad
 \deg Q_i<k=\lceil bd/3\rceil+1\quad (i\le3),
$$


$$
 E=P\cdot A_1+Q\cdot B_1\equiv0\pmod{u^M}.
$$

Indeed $k\le l$ for large $d$. After quotienting by the $4l$
independent $P$ columns there are fewer than $bd$ ranks for
the $3k$ columns. Set $a=\min_i v(Q_i)$, normalize an entry
at degree $a$ to one and freeze all lower coefficients of $Q$
to zero. Keep all $P$ columns and extend them by a maximal
independent set of remaining unfrozen $Q$ columns. Set the
redundant variables to zero and choose a solution on this
support, possible by linearity. The normalized entry and $a$
persist. The unknown auxiliary columns are now independent
and include at most $3(k-a)-1$ columns for $Q$.

### Independence of the derivatives

Write $g=\nabla f(Y)$, $L_2=\nabla^2 f(Y)$ and
$W=\nabla_Y E$ with the auxiliaries fixed. Use the minimum of
entry orders for vectors, including exterior products.
We claim

$$
 v(B_1\wedge W)\le a+35h.                                     \qquad (1)
$$

In formal Laurent series put
$C'=P\cdot\nabla f(X)-Q\cdot g$ and
$U=(P,Q)\cdot\nabla K/K$. Then $E=KC'+FU$.
Since $v(U)\ge-h$ and $H-h>M$ we get $v(C')\ge M-4h$.
Differentiating gives

$$
 W=-K L_2 Q+B_1 U+C'\nabla_Y K+F\nabla_Y U.
$$

Here $v(\nabla_Y U)\ge-2h$. Wedge with $B_1$ and use
$B_1=-Kg+O(u^{H-h})$ and $v(L_2)\ge-4h$. Thus the result is
$K^2 g\wedge(L_2Q)$ up to terms of order at least $M-4h$,
where $K^2$ multiplies the exterior product.

By homogeneity $g=L_2Y$. Since $Q_4=0$ and $v(Y_4)\le h$,
$v(Y\wedge Q)\le a+h$. By the adjugate formula and regularity
the entries of $L_2^{-1}$ have orders at least $-13h$.
Applying its exterior square gives
$v(g\wedge L_2Q)\le a+27h$. Multiplication by $K^2$ adds
at most $8h$. As $M-4h>a+35h$ for large $d$, (1) follows.

For the baseline index $i$ there is some $j\ne i$ such that

$$
 0\le z=v\left(W_j-\frac{(B_1)_j}{(B_1)_i}W_i\right)\le a+35h .
$$

Indeed subtracting $W_i B_1/(B_1)_i$ from $W$ preserves the
exterior product. The ratio in the display has nonnegative
order by minimality, and $W$ and $B_1$ are polynomial.

### Extra digit columns

Use the combined coefficient system for $F$ below $H$ and $E$
below $M$. Add the $Y_j$ digit columns at indices

$$
 m_0\le s<M-a-40h .
$$

These are below the top $l_0$ positions. From each column
subtract a combination of baseline $Y_i$ digit columns with
coefficients given by the series $u^s (B_1)_j/(B_1)_i$ through
degree $M+3h$. All these columns are available since
$M+3h<d-l_0$. The new $F$ columns vanish through degree $M+3h$,
and the new $E$ columns are

$$
 u^s\left(W_j-\frac{(B_1)_j}{(B_1)_i}W_i\right)\pmod{u^M}.
$$

They have distinct leading orders $s+z<M$ and vanish below
$m_0$. Hence in the $E$ rows they are independent modulo
the $P$ columns, since the latter are independent below
$m_0$. After adjoining the selected $Q$ columns one can keep
all but at most $3(k-a)-1$ extra columns while maintaining
independence there with all auxiliary columns.

For independence in the combined system, in any dependence
the baseline columns at indices below $M$ must have zero
coefficients. Their leading orders in $F$ are distinct and
below $M+3h$, and precede those of the later baseline columns.
The auxiliary columns are zero on $F$. Baseline columns
at indices at least $M$ vanish in $E$. Independence in $E$
then forces all auxiliary and retained extra coefficients
to vanish, leaving just the independent baseline columns.
These column operations preserve independence for the actual
digits with which we started.

The number of retained extra indices is at least
$M-a-40h-m_0-3(k-a)+1$. Their smallest possible total weight
comes from taking the earliest such indices. Thus, by summing
squares as in §2, the extra saving is at least

$$
 \frac{(0.398+x-b-0.0005)^3-(4x+0.0005)^3}{2}+o(1).
$$

Indeed the starting index is at most $(4x+0.0005)d$, and
the exclusive end for the shortest initial run is at least
$(0.398+x-b-0.0005)d$ after dropping the favorable $2a$.
The derivative of the displayed polynomial changes sign at
most once on each range, from positive to negative if it
changes. Its minimum over the six endpoints with their
respective thresholds is $0.01518042825$. Together with $S$
this gives more than $1.0348$ for large $d$.

## 4. Energy

All choices of supports, indices and minors above cost
$\exp(O(d))$, as in L. Each equation has degree at most ten
including in the auxiliary variables. We obtain total energy
at most $n^{6-1.0348+o(1)}$ on regular triangles. Since
$1.0348>212/205$, combining with [shared groups](https://github.com/srfahd/erdos-827/blob/e403f2abe172e27bbd5994ea4cd7d36b29e55043/shared.md)
(1) on the omitted triangles and applying [random deletion](https://github.com/srfahd/erdos-827/blob/e403f2abe172e27bbd5994ea4cd7d36b29e55043/nested.md)
§7 as in L proves the theorem.

The disk test obstruction in L §4 still applies, since
$1+1/320<1.398$. The script `experiments/pairjets.py`
checks the numerical margins and the compensation of digit
columns in finite examples. These do not prove the asymptotic
statement.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
wrote these arguments at Fahd Afwallah's request. They await
external review.
