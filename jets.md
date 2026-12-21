# Recovering late digits from a circumradius

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a planar set $P$ of $n$ points, no three collinear and no
four concyclic, let $\alpha(P)$ be the largest size of a subset
with all triangle circumradii distinct. Determining the inverse
threshold is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general question remains open.

Consider the [growing digit grid](https://github.com/srfahd/erdos-827/blob/b649ef8c57c3c33c4b947004c5c69f1cd542688f/notes/diskcodes.md)

$$
 t=2^{-d^8},\qquad
 A=\left\{\sum_{i=1}^d a_i t^i:a_i\in\mathbb Z,\ |a_i|<2^{i^2}\right\},
 \qquad n=|A|^2 .
$$

**Theorem.** For all sufficiently large $d$, move each point
of $A\times A$ by at most $t^{1.41d}$ in any way giving general
position. For some absolute $\xi>0$ the resulting set satisfies
$\alpha(P)\ge n^{212/1025+\xi}$.

The integer specialization in the grid note gives the stronger
$\gg n^{1/3}$ under perturbations at most $t^{10d}$. The present
precision only controls a truncation of the comparison polynomial.
We recover four full tails of digits from that truncation after
fixing three prefixes, a short additional block and a vertex.
Throughout, radius means the actual radius **after** perturbation.
The last section explains why the sign-based criterion of
[the circumdisk bound](https://github.com/srfahd/erdos-827/blob/b649ef8c57c3c33c4b947004c5c69f1cd542688f/disks.md) alone cannot give this conclusion
on dense triangle samples.

## 1. A differential test

Represent each label by its unperturbed digit polynomials in a
variable $u$. For three ordered labels $a,b,c$ put
$X=(p,q)=(b-a,c-a)$, with four coordinates. Write

$$
 D=\det(p,q),\quad N=|p|^2|q|^2|p-q|^2,\quad f=N/D^2,
 \quad G=D\nabla N-2N\nabla D .
$$

Here $f$ is four times the squared circumradius when defined.
The four entries of $G=D^3\nabla f$ have degree seven as
polynomials in $X$. Put $J=\det(\partial G/\partial X)$, of
degree 24. At $X=(1,0,2,2)$ we have
$D=2$, $G_1=-32$ and $J=-172032000$.
For instance $\nabla^2 f$ there equals

$$
 \begin{pmatrix}
 4&-28&-6&2\\
 -28&52&24&-4\\
 -6&24&21/2&-3\\
 2&-4&-3&7/2
 \end{pmatrix}
$$

of determinant $-6000$. Since $(\nabla^2 f)X=\nabla f$ and
$\nabla D\cdot X=2D$, factoring the Hessian on the left in
the derivative of $D^3\nabla f$ gives
$J=7D^{12}\det(\nabla^2 f)$ by the rank-one determinant formula.

Let $v$ be the order at $u=0$, with $v(0)=\infty$.
For independent uniform labels, the first $j$ digits of each
coordinate are uniform on

$$
 M_j=\prod_{i=1}^j(2^{i^2+1}-1)
    =2^{j^3/3+O(j^2+j)}
$$

prefixes, and $n=M_d^2$. Use integer parameters

$$
 h=\lfloor10^{-6}d\rfloor,\quad k=\lfloor0.8634d\rfloor,\quad
 \ell=d-k,\quad m=\lfloor0.5465d\rfloor .
$$

Except with probability $O(n^{-c_0})$ for some absolute
$c_0>0$ we have

$$
 v(D),\ v(G_1),\ v(J)\le h .                                    \qquad (1)
$$

Indeed condition on $a$. Each polynomial in the four remaining
coordinates has a coefficient nonzero modulo $u$, by the
displayed evaluation and $a(0)=0$. Use the interpolation
argument in the grid note §1 with degree 24, four variables
and $L=\lfloor h/96\rfloor$. For clarity, in $j$ variables
the probability of order above $24jL$ is at most $24j/M_L$.
Induct by selecting a coefficient in the last variable having
a unit coefficient in the others. Except on the previous
exceptional set its order is at most $24(j-1)L$. If 25 values
of the last variable with distinct length-$L$ prefixes gave
order above $24jL$, interpolation would put every coefficient
above $24(j-1)L$, since denominator orders are at most $24L$.
This proves the claim starting with a constant unit.

## 2. Rank of truncated multiplication

Outside an event of probability $O(n^{-c_1})$, $c_1>0$, the map

$$
 (P_i)_{i=1}^4\longmapsto
 \sum_{i=1}^4 P_iG_i(X)\pmod {u^m},
 \qquad P_i\in\mathbb R[u],\quad \deg P_i<\ell                \qquad (2)
$$

is injective. Again condition on $a$, and exclude the failures of
(1), without conditioning on (1).

Suppose there is a nonzero relation. Divide by $u^j$, where
$j=\min_i v(P_i)<\ell$, and scale to obtain $Q_i$ with some
$Q_i(0)=1$. Thus $\deg Q_i<\ell-j$ and

$$
 E=\sum Q_iG_i(X)\equiv0\pmod{u^{m-j}} .
$$

Treat the $m-j$ coefficients here as equations linear in the
remaining $4(\ell-j)-1$ coefficients of the $Q_i$. At this
particular $X$ take $r$ independent columns spanning the column
space. Keep just these variables and the prescribed one, setting
all other coefficients to zero. A solution still exists. Use
this new $Q$ below.

The row $W=Q^{\mathsf T}(\partial G/\partial X)$ has some entry
of order $s\le h$, since multiplication by the adjugate on
the right gives $JQ^{\mathsf T}$. Holding $Q$ fixed, the
derivative of $E$ with respect to the corresponding coordinate
digit of $b$ or $c$ at position $i$ is $u^i$ times this entry.
For $h+1\le i\le m-j-s-1$ these columns in the Jacobian of
the coefficient equations are independent, by distinct leading
orders. The $r$ columns chosen for the coefficients of $Q$ can
therefore be extended by

$$
 z=m-j-2h-1-r\ \ge\ m-4\ell-2h+3j\ \ge\ 0.00009d
$$

of these digit columns for sufficiently large $d$. Take $r+z$
equations giving a nonsingular square minor. The choices of
$j$, the normalized coefficient, column sets and rows total
$\exp(O(d))$.

Fix a choice and fix every digit except these $z$ digits.
We have $r+z$ polynomial equations of degree at most eight
in $r+z$ real unknowns, with at most $9^{r+z}$ nonsingular
solutions. Indeed any finite list of nonsingular solutions
persists in disjoint neighborhoods after adding a sufficiently
small nonzero multiple of the ninth power of the corresponding
variable to each equation, by the implicit function theorem.
In the perturbed quotient each ninth power reduces to terms
of lower total degree. Thus monomials with each exponent below
nine span the quotient. Evaluation on any finite subset of
distinct real solutions is surjective by polynomial interpolation,
giving the bound.

Every selected digit has at least $2^{(h+1)^2}$ equally likely
values. Hence the conditional probability of realizing a
nonsingular solution for these choices is at most
$9^{r+z}2^{-z(h+1)^2}$. Summing gives $\exp(-\Omega(d^3))$,
a power saving in $n$. This proves (2).

## 3. Counting at one exact radius

Call an ordered triangle regular if it satisfies (1) and (2).
For two regular triangles with equal actual radius the polynomial

$$
 F(X,X')=N(X)D(X')^2-N(X')D(X)^2
$$

satisfies $v(F)\ge H=\lfloor1.41d\rfloor$. Indeed it has
integer coefficients of size $2^{O(d^2)}$ and degree at most
$10d$ in $u$. If its order is below $H$, its absolute value at
$t$ is at least $t^{H-1}/2$ by the leading coefficient. The
perturbation changes it by $O(t^{1.41d})$ on the bounded
domain and makes it zero, impossible.

Fix the actual radius, the label $a$, the prefixes through $k$
of the last three coordinates of $(b,c)$ and the prefix through
$2h$ of the first. Then the first coordinate is fixed through
$k-2h$. Otherwise compare two choices first differing there
at position $i$, $2h<i\le k-2h$. In the Taylor expansion of
$F(X,X')$ about $X'=X$ the first-coordinate term has order
$i+v(DG_1)\le i+2h$ since the derivative is $-DG_1$.
All other linear terms have order at least $k+1$ and the
higher terms have order at least $2i>i+2h$. This contradicts
$v(F)\ge H$.

Now fix all four prefixes through $k$. Writing
$X'-X=u^{k+1}P$, we have $\deg P_i<\ell$. The higher terms
have order at least $2(k+1)>H$, so

$$
 v\Big(\sum_i P_iG_i(X)\Big)\ge H-(k+1)-h\ge m
$$

for large $d$. Thus $P=0$ by (2). The number of regular
ordered triangles with that radius is at most

$$
 n M_k^4 M_{2h}/M_{k-2h}
 =n^{1+2(0.8634)^3+((0.000002)^3-(0.863398)^3)/2+o(1)}
 < n^{1.9656}
$$

for large $d$. In particular $3+1.9656<1018/205$.

Choose one order per unordered triangle. The sum of squared
multiplicities over the regular ones is at most $n^{4.9656}$.
The others number $O(n^{3-c})$ for some absolute $c>0$.
By [shared groups](https://github.com/srfahd/erdos-827/blob/b649ef8c57c3c33c4b947004c5c69f1cd542688f/shared.md) (1) their squared multiplicities
sum to at most $n^{1018/205-43c/205+o(1)}$. Combining by
$(x+y)^2\le2x^2+2y^2$ gives a power gain in total energy.
[Random deletion](https://github.com/srfahd/erdos-827/blob/b649ef8c57c3c33c4b947004c5c69f1cd542688f/nested.md) §7 gives the claimed selection
exponent, with the gain reduced if necessary to stay below
$1/4$.

## 4. Disk tests on the same family

The heavy-vertex bound of the grid note (1) still holds with
the perturbation in this theorem, for its entire range of
parameters. Only the comparison of distinct codes in §2 there
needs checking. Use $h',m'$ for that note's $h,m$. At two
regular labels in one row its denominator orders are at most
$h'$. Different codes mean
$v(u^{h'}(\lambda_r(y)-\lambda_r(z)))<m'$, hence the numerator
of the cross-multiplied difference has order below
$m'+h'\le d+d/320$. Its leading sign and the two denominator
signs persist under the current perturbation. Indeed
$h'\le d/320$ follows from $\tau\le1/2$ and $\varepsilon\le1$
there. Nothing else in the proof of that bound uses the
stronger accuracy.

Thus even choosing an arbitrary dense subcollection cannot
force a large fraction of triangles to have a heavy vertex at
any one fixed admissible pair of parameters. The exact ties
supply information absent from that test.

The script `experiments/radiusjets.py` checks the Jacobian,
the exponent margins and small instances of the truncated
multiplication map. The estimates for growing $d$ are analytic.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
wrote these arguments at Fahd Afwallah's request. They await
external review.
