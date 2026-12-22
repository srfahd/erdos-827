# Circumradii over several number fields of growing degree

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ consist of $n\ge 3$ points in general position in the real
plane, with no three collinear and no four concyclic. Write $m_{X,R}$
for the number of unordered triangles in $P$ through $X$ with
circumradius $R$, and $m_R$ for the corresponding count without a
fixed vertex. Let $h_P$ be the number of distinct circumradii and
$\alpha(P)$ the maximum size of a subset on which all the triangles
have different circumradii.

We extend the integer-box argument of [the arithmetic note, §6](arithmetic.md)
using a uniform count of algebraic integer divisors. We allow fields
with complex embeddings. The estimates below use no uniform bound
for rational points on curves of positive genus.

## 1. Statement

Suppose that, after one similarity, there are number fields
$K_1,\ldots,K_L\subset\mathbb R$ such that both coordinates of each
point are algebraic integers in one of these fields. The absolute
**logarithmic** height of each coordinate is at most $H$, where
$H\ge 2$. For $s=2,3,4$ let $D_s$ be the maximum degree over $\mathbb Q$
of the compositum of at most $s$ fields from this list. Put

$$
 M_s=\exp\!\left(C\frac{D_s H}{\log(2H)}\right)
$$

for a sufficiently large absolute constant $C$.

**Theorem.** For every $X\in P$ and $R>0$,

$$
 m_{X,R}\le L^2 M_3,\qquad
 m_R\le n L^2 M_3,\qquad
 h_P\gg \frac{n^2}{L^2 M_3}.
$$

Let a *four-support* be a four-element subset of $P$ containing two
different triangles of equal radius. Each three-element subset of
$P$ belongs to at most $L M_4$ four-supports. In particular, if for
some fixed $0<\varepsilon<1/3$,

$$
 \max\{L^2 M_3,L M_4\}\le n^{1/3-\varepsilon},                 \tag{1}
$$

then

$$
 \alpha(P)\gg_{\varepsilon}(n\log n)^{1/3}.
$$

This gives the restricted threshold $O_{\varepsilon}(k^3/\log(2k))$
in [Erdős 827](https://www.erdosproblems.com/827) for sets satisfying
(1) at their own size. The assumptions concern the coordinates in the
chosen similarity, which preserves all equalities of radii. We work
in those coordinates throughout, rescaling $R$ as necessary.

For one field of degree $d$ the condition
$dH/\log(2H)=o(\log n)$ gives $m_R\le n^{1+o(1)}$ and
$h_P\ge n^{2-o(1)}$, as well as (1) for large $n$. Examples include
$H=O(\log n)$ with $d=o(\log\log n)$ and $H=O(\log\log n)$ with
$d=O(\log n/\log\log n)$. Alternatively, if each field has degree
at most a fixed $b$, then $D_s\le b^s$. For $H=O(\log n)$ and
$L\le n^{1/6-\eta}$ with fixed $0<\eta<1/6$, (1) holds for all
sufficiently large $n$ with $\varepsilon=\eta$. The degree of the
compositum of the entire list need not be bounded.

**Improvement for many fields.** Section 6 uses conjugate points to
replace $L^2$ by $L$ in the global bound for $m_R$, at the cost of
a larger field degree in the exponential. Section 7 allows the
squared radius to change under conjugation. This gives our strongest
bounds, involving only composita of two fields,

$$
 m_{X,R}\le L^2M_2,\qquad m_R\le nL M_2,\qquad
 h_P\gg\frac{n^2}{L M_2}.
$$

Together with [the four-point conflict theorem](four-conflicts.md),
these bounds give $\alpha(P)\gg_\varepsilon(n\log n)^{1/3}$ whenever
$L M_2\le n^{1/3-\varepsilon}$. For example, with $H=O(\log n)$
and $L\le n^{1/3-\eta}$ for fixed $0<\eta<1/3$, this holds even
for individual field degrees $b=o(\sqrt{\log\log n})$, since
$D_2\le b^2$ and we may take $\varepsilon=\eta/2$ for large $n$.

## 2. A uniform divisor estimate

Let $F$ be any number field of degree $D$. For $z\in\mathcal O_F$
its absolute logarithmic height is

$$
 h(z)=D^{-1}\sum_{\sigma:F\hookrightarrow\mathbb C}
             \log\max(1,|\sigma z|).
$$

Each embedding is counted once, including both members of a complex
conjugate pair. The formula is unchanged on passing to a larger
field. It gives $h(z w)\le h(z)+h(w)$,
$h(z+w)\le h(z)+h(w)+\log 2$ and $h(z^2)=2h(z)$ for algebraic
integers. For the ideal facts below see
[MIT 18.785, lectures 3, 4 and 6](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/pages/lecture-notes/).

**Lemma.** Let $T\ge2$ and $a\in\mathcal O_F\setminus\{0\}$ have
$h(a)\le T$. There are at most
$\exp(O(DT/\log(2T)))$ elements $z\in\mathcal O_F$ with
$z\mid a$ in $\mathcal O_F$ and $h(z)\le T$. The implied constant
is absolute.

**Proof.** Write $(a)=\prod\mathfrak p^{e_{\mathfrak p}}$. Then

$$
 \sum_{\mathfrak p}e_{\mathfrak p}\log N\mathfrak p
 =\log|N_{F/\mathbb Q}(a)|\le DT.
$$

For $N\mathfrak p>\sqrt T$, the sum of the exponents is at most
$2DT/\log T$, so the product of $1+e_{\mathfrak p}$ is at most
$\exp(O(DT/\log(2T)))$. There are at most $D\sqrt T$ prime ideals
of norm at most $\sqrt T$, since each lies over a rational prime at
most $\sqrt T$ and there are at most $D$ primes above each one.
Pad their exponent list by zeros to length $J=\lceil D\sqrt T\rceil$.
The arithmetic-geometric mean inequality bounds the logarithm of
the remaining product by

$$
 J\log\left(1+\frac{DT}{J\log 2}\right)
 \ll D\sqrt T\log(2T)\ll DT/\log(2T).
$$

This counts all possible ideals $(z)$.

For each such ideal having an admissible generator choose one, $z_0$.
Every other admissible generator is $z_0u$ for a unit $u$. Put
$\ell(u)=(\log|\sigma u|)_\sigma$. Its entries sum to zero. The
positive entries are bounded in sum by
$D h(z_0u)+D h(z_0)$, since the negative parts of
$\log|\sigma z_0|$ sum in absolute value to at most $D h(z_0)$ by
$|N_{F/\mathbb Q}(z_0)|\ge1$. Thus
$\|\ell(u)\|_1=2D h(u)\le4DT$.

Partition the units by their residue modulo $3\mathcal O_F$, with at
most $3^D$ classes. Distinct units $u,v$ in the same class satisfy
$0\ne u/v-1\in3\mathcal O_F$, so

$$
 3^D\le |N_{F/\mathbb Q}(u/v-1)|
 \le 2^D\exp(D h(u/v)).
$$

Consequently $\|\ell(u)-\ell(v)\|_1\ge2D\log(3/2)$.
Disjoint open balls of radius $D\log(3/2)$ about these vectors
fit in the ball of radius $4DT+D\log(3/2)$ in $\mathbb R^D$ for
the same norm. Comparing volumes bounds the number per class by
$(1+4T/\log(3/2))^D$. The logarithm of the cost for units is
$O(D\log(2T))$, absorbed by $O(DT/\log(2T))$. This proves the lemma.

**Corollary for multipliers in a larger field.** Let $E/F$ be a
finite extension, $D=[F:\mathbb Q]$ and $T\ge2$. Fix nonzero
$r,s\in\mathcal O_E$ of height at most $T$. There are at most
$\exp(O(DT/\log(2T)))$ values $\lambda\in F^\times$ such that
$r\lambda,s/\lambda\in\mathcal O_E$ and
$\lambda=\alpha/\beta$ for some $\alpha,\beta\in\mathcal O_E$
of height at most $T$. The constant is independent of $E$.

**Proof.** Write $e=[E:F]$, $U=N_{E/F}(r)$ and $V=N_{E/F}(s)$.
Taking norms gives $U\lambda^e,V/\lambda^e\in\mathcal O_F$.
For every prime ideal $\mathfrak p$ of $F$, the exponent of
$\mathfrak p$ in the fractional ideal $(\lambda)$ therefore satisfies

$$
 -\left\lfloor v_{\mathfrak p}(U)/e\right\rfloor
 \le v_{\mathfrak p}(\lambda)
 \le\left\lfloor v_{\mathfrak p}(V)/e\right\rfloor.
$$

If $w_{\mathfrak p}$ is the difference of these endpoints, then

$$
 \sum_{\mathfrak p} w_{\mathfrak p}\log N\mathfrak p
 \le e^{-1}\log|N_{E/\mathbb Q}(rs)|\le 2DT.
$$

The ideal count in the lemma, applied with $2T$, bounds
$\prod_{\mathfrak p}(1+w_{\mathfrak p})$ by the asserted estimate.
For two values giving the same ideal, their ratio
$\lambda/\lambda_0=\alpha\beta_0/(\beta\alpha_0)$ is a unit of $F$.
Its height, computed in $E$, is at most $4T$ by the negative-part
bound in the proof of the lemma. The unit count in $F$ completes
the proof.

## 3. Chord lengths

Assign each point one of its possible fields. Fix $X$ and the two
field indices of $Y,Z$ in a triangle $XYZ$ of radius $R$. Let $K$
be the compositum of the three assigned fields. If there are any
such triangles, choose one as a witness. From its three squared
side lengths and the determinant of its two side vectors we obtain

$$
 4R^2=A/B,
$$

where $A$ is the product of the three squared side lengths and $B$
is the square of the determinant. Both are nonzero algebraic
integers in $K$ of height $O(H)$ by §2. Keep $A,B$ fixed for this
choice of indices and $R$.

For any triangle counted here write $d=|X-Y|^2$ and
$x=((X-Z)\cdot(Y-Z))/\det(X-Z,Y-Z)\in K$.
The sine rule gives $A/B=d(1+x^2)$. Put $q=Bd$. Then

$$
 (qx)^2=q(A-q),\qquad
 (2q-A+2i qx)(2q-A-2i qx)=A^2.
$$

In particular $qx$ is an algebraic integer of height $O(H)$,
by the first identity. The first factor in the second identity
is an algebraic integer divisor of $A^2$ in $K(i)$ of height $O(H)$.
Apply the lemma with $T$ an absolute constant times $H$ and degree
at most $2D_3$. The divisor determines $d$ because its real part in
the given embedding is $2Bd-A$. This bounds the number of lengths
by $\exp(O(D_3 H/\log(2H)))$.

At any such squared distance from $X$ there are at most three points
$Y$ by general position. For each pair $X,Y$ there are at most two
circles of radius $R$ through it, each with at most one further
point of $P$. Summing over the $L^2$ choices of field indices and
enlarging $C$ proves the bound for $m_{X,R}$. Summing over $X$ gives
the bound for $m_R$, and summing $m_R$ over radii gives $\binom n3$.

## 4. Four-point conflicts

Write the equal radii as $R(UVC)=R(UVE)$ with shared vertices
$U,V$. Fix three vertices and their roles. If the missing point is
$C$ or $E$, there are at most two choices by the circle argument.
Otherwise, by symmetry, let $V$ be the missing point and fix its
field index. The compositum $K$ of the four fields has degree at
most $D_4$.

Identify the plane with $\mathbb C$. The directed angles at $C$
and $E$ subtended by $UV$ have equal absolute sines. Equality of
the angles modulo $\pi$ would imply concyclicity. Their sum is
therefore zero modulo $\pi$, giving

$$
 \operatorname{Im}\big((V-C)(V-E)
       \overline{(U-C)(U-E)}\big)=0.
$$

This is the rectangular hyperbola equation also used in
[the exchange note, §1](exchange.md). Write $s+it=2V-C-E$.
Using $4(V-C)(V-E)=(s+it)^2-(C-E)^2$ gives

$$
 a(s^2-t^2)+2bst=c
$$

for $a,b$ the imaginary and real parts, respectively, of
$\overline{(U-C)(U-E)}$, and $c$ the imaginary part of
$(C-E)^2\overline{(U-C)(U-E)}$. The coefficients and $s,t$ are
in $\mathcal O_K$ and have height $O(H)$. Also $a,b$ are not both
zero. If $c=0$ the equation describes two lines, with at most
four points of $P$. If $c\ne0$ and $a=0$, then $s\mid c$ and $s$
determines $t$, so the lemma applies.

Otherwise put $w=\sqrt{a^2+b^2}\ne0$. In $K(w)$ we have

$$
 (as+bt+wt)(as+bt-wt)=ac\ne0.
$$

Each factor has height $O(H)$ and is an algebraic integer.
The first determines the second, and together they determine
$s,t$ since $a w\ne0$. The lemma in degree at most $2D_4$ thus
bounds the choices of $V$ by $\exp(O(D_4 H/\log(2H)))$.
There are $L$ choices for its field and a bounded number of
assignments of roles. This proves the claimed three-degree bound
after enlarging the absolute constant $C$.

## 5. Selecting a rainbow subset

A support of size $j$ is the union of two distinct triangles of
equal radius, counted once as a set. Put $M=\max\{L^2M_3,L M_4\}$.
There are $O(n^3)$ four-supports, by choosing one triangle and a
shared pair and using the two-circle rule. There are $O(n^3 M)$
five-supports, by choosing the first triangle and the shared vertex
and applying the bound for $m_{X,R}$. There are $O(n^4 M)$
six-supports by the bound for $m_R$.

A given pair of points belongs to $O(nM)$ four-supports by §4,
by first choosing a third point. Thus pairs of distinct four-supports
intersecting in two or three vertices number $O(n^4 M)$ or
$O(n^3 M)$, respectively. Sample independently with probability
$p=n^{-2/3+\varepsilon/10}$. By (1), the expected number of surviving
five- and six-supports and such pairs of four-supports together is

$$
 O(n^3 M p^5+n^4 M p^6)=o(np).
$$

Indeed after division by $np$ the exponents are at most
$-3\varepsilon/5$ and $-\varepsilon/2$. With positive probability
there are $\asymp np$ vertices, $O(n^3p^4)$ four-supports and
$o(np)$ of the indicated obstructions, by concentration of the
sample size and Markov's inequality. Delete one point from each
surviving obstruction. The remaining four-supports form a linear
four-uniform hypergraph on $N\asymp np$ points, with average
degree $d_0=O(n^2p^3)=O(n^{3\varepsilon/10})$.

If $d_0\ge n^{\varepsilon/10}$, the
[Duke–Lefmann–Rödl theorem](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208)
gives an independent set of size
$\gg N(\log d_0/d_0)^{1/3}\gg_{\varepsilon}(n\log n)^{1/3}$.
For smaller $d_0$, sample with probability $(1+d_0)^{-1/3}$ and
delete one point per surviving edge. The expected remainder is
at least $3N/(4(1+d_0)^{1/3})$, sufficient as well. Every such
independent set is rainbow because all larger supports were removed.

## 6. Directions at a vertex with a conjugate

Let $\Delta$ be the maximum degree over $\mathbb Q$ of a compositum
of at most five fields from the list together with one image of a
field from the list under an embedding into $\mathbb C$. Repeated
indices are allowed. Thus $\Delta\ge D_4$, and $\Delta\le b^6$ if
each listed field has degree at most $b$. Put

$$
 M_*=\exp\!\left(C_*\frac{\Delta H}{\log(2H)}\right)
$$

with $C_*$ a sufficiently large absolute constant, at least $C$.

**Theorem.** Under the coordinate assumptions in §1,

$$
 m_R\le nL M_*,\qquad h_P\gg\frac{n^2}{L M_*}.
$$

If $L M_*\le n^{1/3-\varepsilon}$ for fixed $0<\varepsilon<1/3$,
then $\alpha(P)\gg_{\varepsilon}(n\log n)^{1/3}$.

**Proof.** Fix any realized radius $R$ and one witness triangle,
using the same $A,B$ as in §3 for every triangle at this radius.
Write $u=4R^2=A/B$ and $Q=AB$. For a triangle $XYZ$ call $X$
movable if one of its coordinates is outside
$F=\mathbb Q(Y,Z,u)$, adjoining both coordinates of each indicated
point. Use the same definition for the other vertices.

First count triangles without a movable vertex. Fix $X$ and the
field index of $Y$. Both coordinates of $Z$ belong to
$\mathbb Q(X,Y,u)$, hence to the compositum of the two assigned
fields and the three witness fields. The angle argument in §3
in this compositum bounds the choices by
$\exp(O(\Delta H/\log(2H)))$. There are at most $nL$ initial choices.

For the other triangles choose a movable $X$. For any algebraic
point $V=(v_1,v_2)$ use the linear coordinates
$V_\pm=v_1\pm i v_2$. Their product is $v_1^2+v_2^2$, even for
points whose Cartesian coordinates are complex. Neither $X_+$
nor $X_-$ belongs to $F(i)$, since $F\subset\mathbb R$ and the
real and imaginary parts would recover both coordinates in $F$.
Choose an automorphism of $\overline{\mathbb Q}$ fixing $F(i)$
and moving both $X_+$ and $X_-$. Each stabilizer is a proper
subgroup by separability, and two proper subgroups cannot cover a
group. Indeed, if neither contains the other, multiply an element
exclusive to the first by one exclusive to the second.

Write $X'$ for the image of $X$, $O$ for the circumcenter and $O'$
for its image. The center is algebraic by the linear equations of
the perpendicular bisectors. Since the automorphism fixes $Y,Z,u$,
the point $O'$ satisfies the same two quadratic equations as $O$
for a center at squared distance $u/4$ from $Y,Z$. The only
possibilities are $O$ and $Y+Z-O$. Indeed their common bisector
is a real line with a nonisotropic direction, and the two solutions
are symmetric about the midpoint of $YZ$, allowing a double root.
Take $\delta=1$ in the first case and $\delta=-1$ in the second.

Consider the four vectors

$$
 2B(O-X),\quad 2B(O-Y),\quad
 2B\delta(O'-Y),\quad 2B\delta(O'-X').
$$

Write their plus and minus coordinates as $(a_j,b_j)$ in this order.
Each product $a_j b_j$ is $Q$ by the radius equations. Every
difference of two vectors has algebraic integer coordinates,
since $O-\delta O'$ is either zero or $Y+Z$. Consequently all
cross products $a_j b_k$ are algebraic integers. Indeed $a_j b_k$
and $a_k b_j$ are the roots of

$$
 T^2-\big[2Q-(a_j-a_k)(b_j-b_k)\big]T+Q^2.
$$

Put $D_\pm=2B(X_\pm-X'_\pm)\ne0$. Then
$D_- = b_2-b_1+\delta(b_4-b_3)$, and likewise for $D_+$ with
the $a_j$. Hence $a_j D_-$ and $b_j D_+$ are algebraic integers.
The direction of $XY$ is encoded by

$$
 \lambda=\frac{Y_+-X_+}{Y_--X_-}
        =\frac{a_1-a_2}{b_1-b_2}=-\frac{a_1a_2}{Q}.
$$

Both $Q D_-^2\lambda$ and $Q D_+^2/\lambda$ are therefore
algebraic integers. Their product is $Q^2D_-^2D_+^2$.

Fix $X$, the embedding of its assigned field giving $X'$, and
the field index of $Y$. The product just obtained is now fixed.
Both factors belong to the field generated by $i$, the three
witness fields, the fields assigned to $X,Y$, and the chosen
image of the field assigned to $X$. Its degree is at most
$2\Delta$. In particular, we have eliminated $Z$ from the field
in which we count divisors. Both factors have height $O(H)$.
For clarity, if nonzero algebraic integers $r,s$ have integral
quotient, then $h(r/s)\le h(r)+h(s)$ by the negative-part estimate
in §2. Apply this to the displayed expressions in $X,Y,X',Q,B$,
using invariance of height under embeddings.

The lemma bounds the possible $\lambda$ by
$\exp(O(\Delta H/\log(2H)))$. For real $X,Y$, the quotient
$\lambda$ is the exponential of twice the direction angle times
$i$. It determines the unoriented line through $X$, on which
there is at most one further point of $P$. The two-circle rule
then gives at most two choices of $Z$. There are at most $nL\Delta$
choices of $X$, field index and embedding. The extra factor
$\Delta$ is absorbed in $M_*$, proving the global bound. Summing
over radii gives the assertion for $h_P$.

Finally the count of six-supports is now $O(n^4 L M_*)$.
The count of five-supports remains $O(n^3 L^2 M_3)$ by §3.
For the two types of overlapping four-supports the bounds in §5
use only $L M_4$. With $J=L M_*$ the expected obstruction count
in that section is thus $O(n^3 J^2 p^5+n^4 J p^6)$, since
$L^2 M_3\le J^2$. For $J\le n^{1/3-\varepsilon}$ and
$p=n^{-2/3+\varepsilon/10}$, division by $np$ gives
$O(n^{-8\varepsilon/5}+n^{-\varepsilon/2})$. The rest of the
selection proof in §5 applies unchanged.

For fields of bounded individual degree and $H=O(\log n)$,
$M_*=n^{o(1)}$. Thus $L\le n^{1/3-\eta}$ with fixed
$0<\eta<1/3$ suffices for the rainbow conclusion, taking
$\varepsilon=\eta/2$ for large $n$.

## 7. Conjugation that can change the squared radius

**Theorem.** Under the coordinate assumptions in §1, with a
sufficiently large absolute constant $C$ in $M_2$, we have

$$
 m_{X,R}\le L^2M_2,\qquad m_R\le nL M_2,\qquad
 h_P\gg\frac{n^2}{L M_2}.
$$

If $L M_2\le n^{1/3-\varepsilon}$ for some fixed
$0<\varepsilon<1/3$, then $\alpha(P)\gg_\varepsilon(n\log n)^{1/3}$.

**Proof.** Write $K_V$ for the assigned field of a point $V$.
Call a vertex $X$ of $XYZ$ free if at least one of its coordinates
lies outside $\mathbb Q(Y,Z)$. The field here need not contain
$u=4R^2$. We first bound the number of triangles of a fixed
realized radius $R$ with a specified free vertex $X$.

Choose a single witness triangle for $R$ and write $u=A/B$ as in
§3. For each triangle under consideration choose an automorphism
$\sigma$ of $\overline{\mathbb Q}$ fixing $\mathbb Q(Y,Z,i)$ and
moving both $X_+$ and $X_-$, as in §6 with $F=\mathbb Q(Y,Z)$.
Primes denote images under $\sigma$. The circumcenter $O$ maps to
$O'$, and the squared radius of $X'YZ$ in the algebraic formula is
$A'/(4B')$. The centers can now have different squared distances
from $Y$. We will use the common chord $YZ$ to compare the triangles.

Use the same scale $\ell=2BB'$ in both triangles. For $V=X,Y,Z$ put

$$
 a_V=\ell(O_+-V_+),\quad b_V=\ell(O_--V_-),\qquad
 \widetilde a_V=\ell(O'_+-V'_+),\quad
 \widetilde b_V=\ell(O'_--V'_-).
$$

In particular $Y'=Y$ and $Z'=Z$. The products are

$$
 a_V b_V=q=AB(B')^2,\qquad
 \widetilde a_V\widetilde b_V=\widetilde q=A'B'B^2.
$$

Both $q$ and $\widetilde q$ are nonzero algebraic integers.
Within each triangle, all products $a_V b_W$ or
$\widetilde a_V\widetilde b_W$ are algebraic integers by the
quadratic in §6, since all differences of the $a$ coordinates
and of the $b$ coordinates within that triangle are integral.

The common chord gives

$$
 \frac{Y_+-Z_+}{Y_--Z_-}
 =-\frac{a_Ya_Z}{q}
 =-\frac{\widetilde a_Y\widetilde a_Z}{\widetilde q}.
$$

Set $C_Y=a_Y\widetilde b_Y$, $C_Z=a_Z\widetilde b_Z$. Their product
is $q\widetilde q$ by this identity. Their difference is

$$
 C_Y-C_Z
 =(\widetilde a_Y-\widetilde a_Z)\widetilde b_Y
   +a_Z(b_Y-b_Z),
$$

because the differences on $YZ$ agree in the two triangles.
The right side is integral by the product calculation in each triangle.
Thus $C_Y,-C_Z$ are roots of a monic quadratic with algebraic
integer coefficients, so both are integral. For all $V,W$ we obtain

$$
 q\widetilde q\, a_V\widetilde b_W
 =(a_V b_Y)C_Y(\widetilde a_Y\widetilde b_W).
$$

This is integral, and interchanging the triangles gives integrality
of $q\widetilde q\,\widetilde a_V b_W$ as well.

Now put $D_\pm=\ell(X_\pm-X'_\pm)\ne0$. We have

$$
 D_-=(b_Y-b_X)-(\widetilde b_Y-\widetilde b_X),
$$

and the same formula for $D_+$ with $a$ in place of $b$. It follows
that $q\widetilde q\,a_V D_-$ and $q\widetilde q\,b_V D_+$ are
integral. For the direction

$$
 \lambda=\frac{Y_+-X_+}{Y_--X_-}
 =-\frac{a_Xa_Y}{q},\qquad
 \frac1\lambda=-\frac{b_Xb_Y}{q},
$$

we conclude that $r\lambda$ and $s/\lambda$ are integral, where

$$
 r=q(q\widetilde q)^2 D_-^2,\qquad
 s=q(q\widetilde q)^2 D_+^2.
$$

Fix the field index of $Y$ and the images $X',A',B'$. With $X,A,B$
already fixed, the multipliers $r,s$ are fixed nonzero algebraic
integers of height $O(H)$ by §2 and invariance under embeddings.
The direction $\lambda$ belongs to $K_X K_Y(i)$, of degree at most
$2D_2$, and the numerator and denominator in its definition are
algebraic integers of height $O(H)$. Apply the corollary in §2
with this field as the base and with $r,s$ adjoined in the extension.
There are at most $\exp(O(D_2 H/\log(2H)))$ directions.
Each gives at most one $Y$ and then at most two $Z$ as in §6.

The number of possible $X'$ is at most $D_2$. The pair $A',B'$
has at most $D_3$ possible images by the witness construction,
and $D_3\le D_2^2$. These factors are absorbed in the exponential.
Summing over the field index of $Y$ gives at most
$L\exp(O(D_2H/\log(2H)))$ triangles with specified free $X$.

For the pinned bound, if $X$ is not free, both coordinates of $X$
lie in $K_Y K_Z$. Fixing the two indices of $Y,Z$ puts the entire
triangle in one field of degree at most $D_2$. Apply §3 with a
witness from this class, and sum over at most $L^2$ index pairs.
This proves the asserted bound for $m_{X,R}$.

For the global bound, first sum the estimate for a free vertex over
the $n$ choices of that vertex. In every remaining triangle $Z$
has both coordinates in $K_X K_Y$. Fix $X$ and just the field index
of $Y$, and again apply §3 in this single field with a witness
from the class. Summing over the $nL$ choices proves the bound for
$m_R$ after enlarging $C$. The estimate for $h_P$ follows by summing
over radii.

Finally put $J=L M_2$. Since $\sum_R m_R=\binom n3$ and
$\sum_{X,R}m_{X,R}=3\binom n3$, the two bounds give

$$
 \sum_R m_R^2\ll n^4 J,\qquad
 \sum_{X,R}m_{X,R}^2\ll n^3 L^2 M_2\le n^3 J^2.
$$

When $J\le n^{1/3-\varepsilon}$ the respective exponents are at
most $13/3-\varepsilon$ and $11/3-2\varepsilon$.
[Theorem 2 on four-point conflicts](four-conflicts.md) gives the
rainbow conclusion. This last step avoids any condition on $D_4$.
The result still requires algebraic integer coordinates of controlled
height and leaves the general threshold open.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
