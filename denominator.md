# Circumradii and prime factors of rational denominators

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ consist of $n\ge3$ points in $\mathbb Q^2$ with no three
collinear and no four concyclic. Write each point in primitive form
$x=(a_x/c_x,b_x/c_x)$ with $c_x>0$ and $\gcd(a_x,b_x,c_x)=1$. Set
$$
 h_x=\log(2\max(|a_x|,|b_x|,c_x)),\qquad
 \lambda_x=\sum_{p\equiv3\pmod4}
 \left(v_p(c_x)-\max_{y\in P\setminus\{x\}}v_p(c_y)\right)_+\log p.
$$
Here $p$ runs over primes, $v_p(p)=1$ and $s_+=\max(s,0)$.
Thus $\lambda_x$ counts the part of the denominator beyond the
largest exponent at any other point, using just the indicated primes.

Write $m_R$ for the number of unordered triangles of circumradius $R$,
$m_{x,R}$ for the number containing $x$, and $h_P$ for the number
of distinct circumradii. Let $\alpha(P)$ be the largest size of a
subset with all triangle radii distinct.

**Theorem.** Suppose $\lambda_x\ge\delta h_x$ for every $x\in P$,
where $0<\delta\le1$. Then
$$
   m_{x,R}\ll\delta^{-1},\qquad
   m_R\ll\delta^{-2},\qquad
   h_P\gg\delta^2 n^3.                                      \tag{1}
$$
The constants are absolute. If $\delta\ge n^{-2/3+\eta}$ for fixed
$0<\eta<2/3$, then
$$
                 \alpha(P)\gg_\eta(n\log n)^{1/3}.
$$
The hypothesis may be checked after any one similarity taking the
set into the rational plane. There is no upper bound on the heights.

The main geometric step is a height estimate even when the radius
is unknown. If 100 triangles through one vertex have the same radius
and their opposite sides are pairwise vertex-disjoint, the other
vertices control the heights of both the common vertex and the squared
radius. This step uses the comparison polynomials of
[the incidence note, §§1–2](incidences.md).

## 1. Denominators of a squared radius

For a realized radius write $U=4R^2=A/B$ in lowest terms with
$A,B>0$, and $H=\log(2\max(A,B))$. Put $Q(v)=v_1^2+v_2^2$.
For any triangle $xab$ at this radius,
$$
    U=\frac{Q(x-a)Q(x-b)Q(a-b)}{\det(x-a,x-b)^2},\qquad
    H\le C_1(h_x+h_a+h_b).                                  \tag{2}
$$
The height bound follows by clearing the three coordinate
denominators in this fixed rational expression.

For $p\equiv3\bmod4$, use $|u|_p=p^{-v_p(u)}$ for nonzero $u$,
$|0|_p=0$, and the maximum norm on vectors. Then
$|Q(v)|_p=\|v\|_p^2$. Indeed after scaling a nonzero vector to
have norm one, its reduction is nonzero and the sum of its squares
cannot vanish since $-1$ is a nonsquare modulo $p$.
Using $|\det(v,w)|_p\le\|v\|_p\|w\|_p$ at each vertex gives
$$
      |U|_p\ge\max(\|x-a\|_p,\|x-b\|_p,\|a-b\|_p)^2.           \tag{3}
$$
If $x$ contributes a positive summand to $\lambda_x$ at $p$,
then $\|x\|_p=p^{v_p(c_x)}$ by primitivity and every other point
has smaller norm. Thus $\|x-a\|_p=p^{v_p(c_x)}$ and
$v_p(B)\ge2v_p(c_x)$. At most one vertex contributes at each
prime. Writing $V_R$ for the vertices in triangles of radius $R$,
we obtain
$$
                   \sum_{x\in V_R}\lambda_x\le\tfrac12\log B
                                             \le H/2.        \tag{4}
$$

## 2. A height bound from disjoint bases

**Lemma.** Let $x$ and the endpoints of 100 pairwise disjoint
bases $e_j$, $0\le j<100$, be distinct points of $P$. Suppose
all 100 triangles $xe_j$ have the same radius $R$. If $L$ is the
maximum $h_v$ of their 200 base endpoints, then
$$
                         h_x+H\le C_2 L                     \tag{5}
$$
for an absolute constant $C_2$.

**No common component through the pivot.**
For $e_0=ab$ and $e_j=cd$, $j\ge1$, let
$$
 \ell_{ab}(X)^2=\det(X-a,X-b)^2/Q(a-b),\qquad Q_a(X)=Q(X-a),
$$
$$
 F_j(X)= Q_a(X)Q_b(X)\ell_{cd}(X)^2
                  -Q_c(X)Q_d(X)\ell_{ab}(X)^2 .
$$
Each polynomial vanishes at $x$. We show that no irreducible
curve over $\mathbb C$ through $x$ is a component of all $F_j$.

Homogenize each $F_j$ to degree six, even if its affine degree
drops. On the projective line $ab$ the zero divisor is
$2a+2b+2q$, where $q=ab\cap cd$ may be at infinity. Indeed
$Q_a,Q_b$ each have a double zero at the respective endpoint and
$\ell_{cd}^2$ a double zero at $q$. These are distinct by general
position, so $F_j$ is nonzero. The same holds on $cd$.

A common line through $x$ would be real, since it meets $ab$ at
one of the three real projective points just listed, different
from $x$. At most one of the 200 endpoints lies on the line.
Parametrize it by real arclength $t$. For each endpoint $v$ off
the line, $Q_v$ restricts to a monic irreducible quadratic in $t$
and determines $v$ up to reflection in the line. Every base line
is distinct from this line through $x$, so its squared distance
form restricts to a nonzero constant or a square of a linear
polynomial. By $F_j=0$ on the line, every irreducible quadratic
from $c,d$ must divide $Q_a Q_b$ there. This allows at most four
distinct off-line endpoints among all the other bases, impossible.

Suppose a common component $\Gamma$ has degree at least two.
It contains an endpoint of each base. Indeed on $ab$, missing
both $a,b$ would force all intersections at $q$, hence a conic
with double contact at $q$. The homogeneous $F_j$ vanishes there
to order at least two by its formula and exactly two by restriction.
An irreducible conic is smooth, so its cofactor would also vanish
at $q$, contradicting the order two on $ab$. Interchanging the
bases proves the assertion for $cd$.

Thus $\Gamma$ has at least 100 real points in $P$. It is defined
over $\mathbb R$ up to scale, since otherwise it meets its distinct
conjugate in at most 36 points by Bézout. It cannot be a circle by
general position. We give the constants in the fixed-base argument
of [the incidence note, §2](incidences.md). Write $z=X_1+iX_2$,
$w=X_1-iX_2$ and let $G(z,w)$ define $\Gamma$. Its degrees in
$z,w$ are equal by reality, say $m\le6$. We have $m\ge2$ since
a real equation of bidegree at most $(1,1)$ describes a line or
has quadratic part proportional to $X_1^2+X_2^2$.

Outside at most 72 exceptional values of $z$, the polynomial
$G(z,w)$ has $m$ distinct finite roots in $w$. The leading
coefficient has degree at most six and the resultant with
$\partial_w G$ has degree at most $6(2m-1)\le66$ in $z$ by the
Sylvester determinant. Neither polynomial vanishes identically by
irreducibility and separability. Denote the complex coordinates of
the real endpoints by $a,b,c,d$ as well. At $z=c$,
$$
              F_j(c,w)=C(w-\bar a)(w-\bar b)(w-\bar c)^2
                    \quad\text{with }C\ne0,
$$
since $Q_c(c,w)=0$ and the line form for $cd$ there is a nonzero
multiple of $w-\bar c$. If $c$ is not exceptional, divisibility
by $G$ gives $G(c,\bar a)=0$ or $G(c,\bar b)=0$. These two
univariate polynomials in $c$ have at most 12 roots together,
since $G$ has no line factor. The resulting 84 possibilities
cannot accommodate one distinct $c$ from each of 99 disjoint bases.

**Elimination with bounded coefficients.**
Clear denominators in the $F_j$ separately. The resulting integral
polynomials have degree at most six and coefficients of absolute
value at most $\exp(O(L))$ by the displayed formulas. Divide them
all by a primitive integral representative of their greatest
common divisor over $\mathbb Q$,
which does not vanish at $x$ by the preceding argument. Gauss's
lemma gives integral quotients. Their coefficients are still
bounded by $\exp(O(L))$. To see this, substitute
$(X_1,X_2)=(t,t^7)$, which keeps all monomials of total degree at
most six separate. The specialized integral factors have bounded
degree. Their leading coefficients divide the original leading
coefficient, and each root is bounded by one plus the maximum
absolute coefficient of the original integral polynomial. Expanding
the factors proves the claim.

The quotients still vanish at $x$ and have no common nonconstant
factor. Fix one quotient $D$. There is a linear combination $E$
of the quotients with coefficients from $0$ to $6$ such that
$\gcd(D,E)=1$ over $\mathbb Q$.
Indeed each distinct irreducible factor of $D$ over $\mathbb Q$
excludes a proper linear subspace of choices. Each such subspace
contains at most a seventh of this grid, and there are at most
six factors. Eliminating either variable from $D,E$ by the
resultant gives a nonzero integral polynomial in the other variable
vanishing at the corresponding coordinate of $x$. If one input is
independent of the eliminated variable, use that input directly.
The degrees are bounded and the coefficients are $\exp(O(L))$ by
the determinant formula. The rational root theorem, removing
powers of the variable for nonzero roots, now gives $h_x=O(L)$.
Here the joint denominator is at most the product of the two
individual denominators. Applying (2) proves (5).

## 3. Multiplicities and selection

Fix a realized $R$. Call $x\in V_R$ large if $h_x\ge\epsilon H$,
where $\epsilon>0$ is an absolute constant smaller than
$\min(1/(3C_1),1/C_2)$. Every triangle of this radius has a
large vertex by (2). There are at most $1/(2\epsilon\delta)$
large vertices by (4).

Fix any $x$. In the graph of bases $ab$ with $xab$ of radius $R$
every vertex has degree at most two. Indeed there are at most two
circles of radius $R$ through a fixed side and each contains at
most one further input point. Hence at most $O(\delta^{-1})$
edges meet a large endpoint. Among the remaining edges a matching
of size 100 would contradict (5). A maximal matching of size at
most 99 covers all remaining edges by its endpoints, so there
are only $O(1)$ such edges. This proves the pinned bound in (1).
Summing over the large vertices suffices for the global bound,
and summing $m_R$ over radii gives $\binom n3$.

Finally
$$
  \sum_R m_R^2\ll n^3\delta^{-2},\qquad
  \sum_{x,R}m_{x,R}^2\ll n^3\delta^{-1}.
$$
For $\delta\ge n^{-2/3+\eta}$ the exponents are at most
$13/3-2\eta$ and $11/3-\eta$. Apply
[the four-point conflict theorem, Theorem 2](four-conflicts.md)
with $\varepsilon=\min(\eta,1/6)$.

## 4. Shared primes, examples and limits

A more flexible weight also satisfies (4). For $p\equiv3\bmod4$
put
$$
  l_p(x)=\max\left(0,\min_{y\ne x}\log_p\|x-y\|_p\right),\qquad
  N_{p,j}=|\{x\in P:l_p(x)\ge j\}|.
$$
These levels are integers and only finitely many primes have
positive levels. Replace $\lambda_x$ throughout by
$$
     \lambda'_x=\sum_{p\equiv3\pmod4}\log p
                       \sum_{j=1}^{l_p(x)}\frac1{N_{p,j}}.
$$
For each $x\in V_R$ we have $2l_p(x)\le v_p(B)$ by (3). At a
given level the weights of these points sum to at most one before
multiplication by $\log p$, proving (4) for the new weights.
Also $\lambda'_x\ge\lambda_x$. At a prime where $x$ has the unique
largest denominator exponent, $l_p(x)$ equals that exponent.
Above the second largest exponent no other point can contribute,
since it can be compared to another point distinct from $x$ and
itself using $n\ge3$.

One may also include any other primes $p$ for which
$|Q(x-y)|_p=\|x-y\|_p^2$ for every distinct $x,y\in P$. To
check this condition, scale each difference to have norm one and
test that its squared length is nonzero modulo $p$. This suffices
for (3), the only step using the congruence class of the prime.

For example, take $x_j=(1/p_j,1/p_j^2)$ for distinct primes
$p_j\equiv3\bmod4$. There are no three collinear on this parabola
and no four concyclic. Substitution of $(t,t^2)$ into any circle
gives a monic quartic with zero cubic coefficient, so four positive
roots are impossible. Here $\lambda_{x_j}=2\log p_j$ and
$\delta=1/2$ suffices however large the primes are.

For integral coordinates both weights vanish in that normalization.
At primes congruent to one modulo four the norm identity in §1
can fail, as $Q(1,2)=5$ shows at five. The argument gives no
uniform result for all rational sets of arbitrary height.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed this
argument under Fahd Afwallah's direction. It awaits external review.
