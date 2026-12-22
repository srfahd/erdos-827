# Distinct circumradii from squared distances to two points

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ consist of $n\ge3$ points in the real Euclidean plane, with
no three collinear and no four concyclic. For a point $a$ put
$$
                   D_a=\{|p-a|^2:p\in P\}.
$$
The points $a,b$ used below are called pins. They must be distinct.
Either, both or neither may belong to $P$. There is no general
position requirement on the enlarged set $P\cup\{a,b\}$.

Let $m_R$ count unordered triangles of circumradius $R$ in $P$ and
$m_{p,R}$ those containing $p$. Write $h_P$ for the number of radii
and $\alpha(P)$ for the maximum size of a subset with all triangle
radii different.

**Theorem.** Fix an integer $r\ge1$ and a real $C\ge1$. Suppose
there are two pins $a,b$ such that each of $D_a,D_b$ is contained
in a set of the form
$$
       \left\{t_0+\sum_{j=1}^r k_j t_j:
                      k_j\in\mathbb Z,\ |k_j|\le n^C\right\}.       \tag{1}
$$
The real parameters may be different for the two sets and may
depend on $n$. There is no restriction on their arithmetic nature
or size. Then, uniformly for fixed $r,C$,
$$
 E=\sum_R m_R^2\le n^{4+o(1)},\qquad
 E'=\sum_{p,R}m_{p,R}^2\le n^{3+o(1)},                            \tag{2}
$$
$$
          \max_R m_R\le n^{3/2+o(1)},\qquad
          h_P\ge n^{2-o(1)},\qquad
          \alpha(P)\gg_{r,C}(n\log n)^{1/3}.
$$
The counts include equalities between triangles with no side
length in common. This gives a restricted threshold
$O_{r,C}(k^3/\log(2k))$ in [Erdős 827](https://www.erdosproblems.com/827)
for sets satisfying (1) at their own size.

[The fixed-radius supplement](pin-multiplicity.md) improves the
individual multiplicity bound to $n^{1+o(1)}$ under exactly these
hypotheses. The proof below also gives the two energy estimates
independently of that supplement.

**Corollary.** For fixed $M$, it suffices that
$|D_a+D_a|\le M|D_a|$ and $|D_b+D_b|\le M|D_b|$.
Indeed [Green and Ruzsa, Theorem 1.1](https://arxiv.org/pdf/math/0505198#page=2)
puts each set in a coset progression of dimension $O_M(1)$ and
size $O_M(n)$. The finite subgroup in $\mathbb R$ is trivial
and properness bounds each progression length by $O_M(n)$.
This gives (1) after adjusting the fixed constants.

We first replace the inputs by algebraic points preserving all
ties. The horizontal coordinates and squares of the vertical
coordinates then lie in a number field of bounded degree. The
vertical coordinates themselves can generate many independent
quadratic extensions. We control them by reflecting vertices across
the line of the pins. In §4 the equation for a reflection puts the
unknown ordinate in a field determined by two fixed vertices, except
in cases that can be counted directly.

## 1. An algebraic sample preserving signs

We record a fixed-dimensional form of cylindrical algebraic
decomposition. The argument below includes the arithmetic bounds
needed here. For background see [Arnon, Collins and McCallum,
Cylindrical Algebraic Decomposition I](https://www.lacl.fr/pvanier/cours/2015-2016/lm/articles/Cylindrical%20Algebraic%20Decomposition%20I-%20The%20Basic%20Algorithm.pdf).

**Lemma.** Let $m,d,c$ be fixed, $n\ge3$, and take any finite list
of integer polynomials in $m$ variables of total degree at most $d$
and coefficients of absolute value at most $n^c$. At any real tuple
the signs of all members of the list, including zeros, can be
realized simultaneously at a tuple $t$ in a real number field $K$
of degree $O(1)$. There is a positive integer $q\le n^{O(1)}$ for
which all $q t_i$ are algebraic integers and
$$
               |\sigma(qt_i)|\le n^{O(1)}
                  \quad(\sigma:K\hookrightarrow\mathbb C).
$$
The constants depend only on $m,d,c$, independently of the size of
the list.

**Projection.** Induct on $m$, proving that the given tuple belongs
to a connected set of constant signs containing such a sample.
For $m=0$ this is immediate. Write the last variable as $T$. Project
to the first $m-1$ variables using the following finite list.

* Include all coefficients of the polynomials in $T$.
* For every pair of polynomials, and for each polynomial paired
  with its $T$-derivative, include all minors of their Sylvester
  matrix. Include these tests for every truncation to possible
  positive degrees, so that a drop in degree is allowed. For the
  derivative use the derivative of the truncated polynomial.

Constant and identically zero polynomials in $T$ need only their
coefficient tests. Every minor has bounded order, so these new
degrees and coefficient bounds still have the required form with
constants depending only on the previous ones. Induction supplies
a connected set $B$ of constant projected signs through the given
base tuple, together with a sample on $B$.

Over $B$ each polynomial is identically zero in $T$ throughout,
or has fixed degree and nonvanishing leading coefficient. For two
positive-degree inputs $f,g$ the Sylvester nullity is
$\deg\gcd(f,g)$ and is constant by the minor tests. Indeed the
kernel represents $uf+vg=0$ for $\deg u<\deg g,\deg v<\deg f$.
After dividing by the gcd the two factors are coprime, so the
solutions come from multiplying the two reduced factors, with
opposite signs and in reverse order, by any polynomial of degree
less than the gcd degree. In particular, applying this to $f,f'$
shows that the number of distinct complex roots of each nonconstant
$f$ is fixed. For a linear $f$ this holds directly.

Here is why these tests suffice even on a base set of lower
dimension. Omit the polynomials that vanish identically in $T$
throughout $B$, as their signs are already fixed. At any point of
$B$ take disjoint small disks around the distinct roots of the
remaining list, with conjugate disks
paired and disks around real roots symmetric. For any one
polynomial the number of roots with multiplicity in each disk is
locally unchanged. To see this, along a convergent sequence of
base tuples divide by the leading coefficient. The roots stay
bounded by one plus the largest absolute nonleading coefficient
of the monic polynomial, by the geometric series bound. Passing
to a subsequence of all the roots and multiplying their linear
factors recovers precisely the limiting polynomial. This proves
the local claim. Constancy of the distinct-root count prevents
splitting within any disk for that polynomial. Each root therefore
keeps its multiplicity and moves continuously. A common root of
two polynomials cannot separate, since this would decrease the
gcd degree and roots in distinct disks cannot meet locally.
Conjugation shows that the real roots stay real.

Thus the ordered distinct real roots of the combined nonzero
polynomials are continuous functions on $B$, and the list of
polynomials vanishing at each root is locally constant, hence
constant. Their graphs and the open regions between successive
graphs, including unbounded regions, are connected. In fact each
region is a continuous image of $B$ times an interval, using linear
interpolation or translation. If there are no roots use the whole
cylinder. Every input has constant sign on each such set. Take
the one containing the given tuple.

**Lifting the sample.** Above the sample of $B$ take the indicated
root for a graph, the midpoint of the two bounding roots for a
bounded gap, or the finite boundary root displaced one unit into
an unbounded gap. Use zero if the whole line is available.
We adjoin at most two roots
of bounded degree to the current field. To check the sizes, clear
the common denominator from induction in each polynomial evaluated
at the sampled base, using a bounded power. All coefficients are
now algebraic integers with all conjugates bounded by $n^{O(1)}$.
For a nonzero leading coefficient $a$, every conjugate has absolute
value at least $n^{-O(1)}$, since their product is a nonzero
integer and the field degree is bounded. The monic root bound used
above now gives the required upper bound on every conjugate of
each adjoined root $\theta$.

If the cleared polynomial is $aT^D+\sum_{j<D} a_jT^j$, then
$a\theta$ satisfies the monic polynomial
$T^D+\sum_{j<D}a_j a^{D-1-j}T^j$ with algebraic integer coefficients.
Consequently $|N(a)|\theta$ is an algebraic integer, where the
norm is taken from the current coefficient field to $\mathbb Q$.
Indeed $N(a)/a$ is a product of the other conjugates.
These integer norms are at most $n^{O(1)}$. Multiplying the
previous denominator by the relevant absolute norms and by two
suffices for the lift. The number of stages is fixed, proving
the lemma.

## 2. Specializing the two distance lists

Use a similarity to put $a=(0,0)$ and $b=(1,0)$, rescaling the
parameters of (1) accordingly. For each point choose one integer
representation in (1) for each pin. Write the squared
distances as $d_{a,i},d_{b,i}$, now linear forms in at most
$2(r+1)$ real parameters. The point has coordinates
$$
      X_i=(1+d_{a,i}-d_{b,i})/2,\qquad
      y_i=\epsilon_i\sqrt{Y_i},\qquad Y_i=d_{a,i}-X_i^2,
                                                                    \tag{3}
$$
where $\epsilon_i$ is a fixed choice of sign, either sign allowed
if $Y_i=0$. No division by a pinned distance is used. In particular
(3) works when a point is a pin.

Preserve the signs of both distance lists and all $Y_i$. Also test
pairwise squared distances for zero, triple area determinants,
the circle determinants with rows $(1,X_i,y_i,X_i^2+y_i^2)$,
differences of squared side lengths, and the cleared differences
of squared radii for every pair of triangles. Explicitly, with
$B_T$ the product of the three squared side lengths of $T$ and
$A_T$ its signed doubled area, use
$$
                        B_T A_{T'}^2-B_{T'}A_T^2.
$$
Indeed $4R_T^2=B_T/A_T^2$. Every test uses at most six square
roots. Reduce powers using $(\sqrt{Y_i})^2=Y_i$. The sign of
$u+v\sqrt{Y_i}$ for $Y_i\ge0$ is determined by the signs of
$Y_i,u,v,u^2-v^2Y_i$. If $Y_i=0$ or $v=0$ use $u$. Otherwise
opposite nonzero signs of the summands require comparing their
squares, and in all other cases their signs suffice. Recursing
removes the roots without any assumption of algebraic independence.
After clearing positive constant denominators the resulting
polynomials have bounded degree and coefficients at most $n^{O(1)}$,
as there are only boundedly many operations per original test.

Apply §1 to their combined list at the given tuple. Use the same
signs in (3) at its sample. All the square roots are real, and the
resulting points are distinct and in general position. The
equivalence relations of equal circumradii and of equal lengths
on the labels are unchanged. Points originally at pins stay there.

Let $K$ and $q$ be the field and denominator of the sample. Dilate
the plane by $2q$. Then $2qX_i$ and $(2q)^2Y_i$ are algebraic
integers of $K$ with conjugates bounded by $n^{O(1)}$ by (3).
The new ordinates are algebraic integers as well, and each
conjugate is bounded by the square root of the corresponding bound
on their squares. The dilatation preserves all ties and the
horizontal axis. Henceforth write $(X_p,y_p)$ for the resulting
coordinates of $p$. We have
$$
 [K:\mathbb Q]=O_{r,C}(1),\qquad X_p,y_p^2\in\mathcal O_K,
 \qquad h(X_p),h(y_p)=O_{r,C}(\log n),                            \tag{4}
$$
where $h$ is the absolute logarithmic height of an algebraic
integer, the average of $\log\max(1,|\sigma u|)$ over the embeddings
of any number field containing it.

## 3. The quadratic extensions seen by a radius

A given side and radius allow at most two triangles. There are at
most two centers and each corresponding circle contains at most one
further input point. In particular $m_{p,R}\le n$ by summing over
the other endpoint and dividing by two. Set aside as a first
class the triangles touching the horizontal axis at a vertex.
There are at most two such vertices by general position. This
class has $O(n^2)$ triangles in total and $O(n)$ at any radius.

For the other points put $s_p=[y_p^2]$ in the vector space of
square classes $K^\times/K^{\times2}$ over $\mathbb F_2$, written
additively. A label means one value of $s_p$. All ordinates of
one label lie in the same extension of $K$ of degree at most two,
since their ratios are in $K$.

We use the following direct consequence of [the chord count,
§§2–3](number-field-angles.md). Fix a vertex and a radius. If all
three vertex labels are specified, the number of triangles left
is $n^{o(1)}$, uniformly in those labels. Indeed all the coordinates
are algebraic integers in one field of degree at most $8[K:\mathbb Q]$.
For a nonempty class take a witness with $4R^2=A/B$ as in §2,
where $A,B$ are its product of squared side lengths and squared
doubled area. For squared chord length $d$ from the fixed vertex
to a second vertex and cotangent $t$ at the third vertex,
$A/B=d(1+t^2)$ and $t$ is in the field by the dot and determinant
formula. With $u=Bd$,
$$
        (ut)^2=u(A-u),\qquad
        (2u-A+2iut)(2u-A-2iut)=A^2 .
$$
Thus $ut$ is integral and has height $O(\log n)$, as do the
factors. The divisor lemma in that note, with $i$ adjoined,
gives $\exp(O_{r,C}(\log n/\log\log n))$ choices for the first
factor. Its real part determines $d$ since the field before
adjoining $i$ lies in $\mathbb R$. At most three points can
realize $d$ from the fixed vertex, and the side and radius then
allow at most two third points.

Let $S$ be the span of all the labels. Choose a basis and for
each basis vector choose a representative in $K$ with a real
square root, possible since the labels are represented by positive
elements in the chosen embedding. For $s\in S$ write $b_s$ for
the product of the corresponding square roots given by its
binary coordinates, with $b_0=1$. The $b_s$ form a basis over
$K$ of the field generated by these roots. For each linear
functional $\ell:S\to\mathbb F_2$ there is an automorphism
$b_s\mapsto(-1)^{\ell(s)}b_s$ fixing $K$.

For completeness, adjoin the basis roots successively. At any
stage a nonzero element whose square belongs to $K$ must be a
simultaneous eigenvector for all previous sign changes. The
products already obtained have distinct sign characters, so by
induction the element is a scalar times one product. The next
independent square class therefore has no square root in the
current field. Adjoining its root doubles the degree, and both
extensions of every previous sign choice are available. This
proves the two assertions starting with $K$. In particular
$y_p\in K^\times b_{s_p}$.

For $T=pqr$ put
$$
       W_T=\langle s_p+s_q,\ s_p+s_r\rangle\subset S.
$$
For each subspace $W\subseteq S$, the $K$-span of the $b_s$ for
$s\in W$ is closed under products, since $b_s b_t$ is a scalar
multiple of $b_{s+t}$. It is a field because multiplication by
a nonzero element is injective, hence surjective, on this finite
dimensional space. Each squared distance in $T$ is in the field of $W_T$
by (4) and the cross term $y_py_q$. The squared doubled area
also belongs there by the Gram determinant of two sides, whose
dot product is half a signed sum of squared lengths. Hence so
does $U=4R_T^2$. Let $W_U$ be the span of the indices with
nonzero coefficient in the unique expansion of $U$ in the
basis $b_s$. For every triangle of that radius under consideration,
$$
                       W_U\subseteq W_T,\qquad \dim W_T\le2.        \tag{5}
$$

Call such a triangle ordinary if $W_U=W_T$, exceptional otherwise.
For an ordinary triangle with fixed $U$ and fixed $p$, both
other labels lie in $s_p+W_U$, a set of at most four elements.
The chord count gives at most $n^{o(1)}$ ordinary triangles at
each vertex and radius and at most $n^{1+o(1)}$ per radius.

For any exceptional triangle take a functional on $S$ vanishing
on $W_U$ and nonzero on $W_T$. Its automorphism fixes $U$ and
changes the signs of some but not all of the three ordinates.
All abscissae are fixed. The resulting triangle remains genuine
since nonzero determinants are preserved. If two signs change,
reflect the entire image in the horizontal axis. We have proved
that reflecting a single vertex of the original triangle across
this axis gives a genuine triangle of the same radius. The
reflected vertex need not be an input point.

## 4. Counting single-vertex reflections

Use only points off the axis in this section. Write $\bar z$ for
the reflection of $z$, identifying the real plane with $\mathbb C$.
We count triangles $zpq$ for which $\bar z p q$ is genuine and
has the same radius. In particular $p,q$ are different from
$z,\bar z$. The two triangles either have the same circumcircle
or have different ones.

If the circle is the same, its center is on the axis because it
contains $z,\bar z$. There are $O(n^2)$ input triangles with
center on the axis in total. Indeed some pair in each triangle
has distinct abscissae, so its perpendicular bisector meets
the axis at one point. The circle thus determined admits at
most one further input point. For any one radius there are
$O(n)$ such triangles, since a fixed vertex allows at most two
centers on the axis and each allows at most one triangle.
These upper bounds also hold if a prospective center belongs to
$P$, as a positive-radius circle does not contain its center.

Otherwise the directed angles at $z$ and $\bar z$ subtending
$pq$ have equal absolute sines and cannot be equal modulo $\pi$
by the inscribed angle criterion. Hence their sum is zero
modulo $\pi$. As in [the quadratic note, §1](quadratic.md),
this gives
$$
      L_z(p)=L_z(q),\qquad
      L_z(w)=\frac{(w-z)(w-\bar z)}
                   {\overline{(w-z)(w-\bar z)}} .                \tag{6}
$$
In fact the ratio of the two products in the numerators at $p,q$
is real. No direction is needed at either excluded point $z,\bar z$.

Put $z=u+iv$ and $w=u+s+it$, where $v\ne0$. At a level
$L_z(w)=\mu$, $|\mu|=1$, the product $(s+it)^2+v^2$
lies on the real line through the origin of direction any square
root of $\mu$. Thus its equation, including the two excluded
zeros, has the form
$$
                      A(s^2-t^2+v^2)+2Bst=0                    \tag{7}
$$
for real $A,B$ not both zero. We count the possible triples using
the same equation for $w=p$ and $w=q$.

**A zero coefficient.** If $A=0$, both $p,q$ have abscissa $u$
because their ordinates are nonzero. This contradicts general
position. If $B=0$, then
$$
       (X_p-u)^2-y_p^2=(X_q-u)^2-y_q^2=-v^2.
$$
Here $X_p\ne X_q$. Otherwise $p,q$ would be reflections of one
another, forcing the original circle to have center on the axis
and to contain $\bar z$ as well. Subtracting the two expressions
therefore determines $u$ from $p,q$. At most two input points $z$
have that abscissa, giving $O(n^2)$ triples.

**Both coefficients nonzero.** Fix $z,p$ and put $x=X_p-u$.
Since $(p-z)(p-\bar z)\ne0$, the coefficients in (7) are unique
up to scale. Take
$$
                 A=2x y_p,\qquad B=-(x^2-y_p^2+v^2).
$$
For $w=q$ write $s=X_q-u$ and $t=y_q$. We have $s\ne0$, since
otherwise (7) would give $t^2=v^2$ and $q$ would be $z$ or
$\bar z$. By (4), $A\in K(y_p)$ and $B,s,t^2,v^2\in K$. Thus (7) gives
$$
              t=-\frac{A(s^2-t^2+v^2)}{2Bs}\in K(y_p).
$$
This inclusion holds for every candidate $q$ with the same $z,p$.
Put $D=\sqrt{A^2+B^2}$. Completing the square in (7) gives
$$
         (As+Bt+Dt)(As+Bt-Dt)=-A^2v^2\ne0 .
$$
Both factors and their fixed product are algebraic integers in
the field $K(y_p,D)$ of degree at most $4[K:\mathbb Q]$ over $\mathbb Q$.
Their heights are $O_{r,C}(\log n)$ by (4), since $D$ is integral
and $2h(D)=h(A^2+B^2)$. The [divisor lemma, §2](number-field-angles.md)
gives $n^{o(1)}$ choices for the first factor, uniformly in $z,p$.
It determines the second. Their difference determines $t$, and
their sum then determines $s$, since $AD\ne0$. Thus there are
at most $n^{o(1)}$ possibilities for $q$.

Summing over $z,p$ and including the zero coefficients and the
equal-circle case bounds all the single-vertex reflections. By
the last paragraph of §3 this proves
$$
                \#\{\text{exceptional triangles}\}\le n^{2+o(1)}. \tag{8}
$$

## 5. Multiplicity at a fixed radius

For the separate bound on $\max_R m_R$, the count in (8) can be
sharpened when $R$ is fixed. The energy estimates in §6 use only
the total count in (8).

We first treat the case $\dim W_T=2$ and $W_U=0$. In this case
**every** sign choice of the three ordinates gives a genuine
triangle of radius $R$. In fact the two generators of $W_T$
are independent, so a functional on $S$ can prescribe their two
values arbitrarily. This prescribes both relative signs. Global
reflection supplies either choice of the remaining sign, and
$U\in K$ stays fixed.

We claim the circumcenter of such a triangle is on the axis.
Choose its vertex $z=u+iv$ with $|v|$ largest, and write $p,q$
for the others. If the center were off the axis, reflecting
$p$ alone would also give a triangle with center off the axis.
Indeed a circle centered on the axis and containing $\bar p$
also contains $p$, and the original triangle has a unique circle.
For both $zpq$ and $z\bar p q$ we can also reflect $z$ without
changing the radius. The equal-circle case of §4 is excluded
for both, and (6) gives
$$
                  L_z(p)=L_z(q)=L_z(\bar p)=1/L_z(p).
$$
The common value is $1$ or $-1$. For either $w=p,q$ the real
part of $(w-z)(w-\bar z)$ is
$(X_w-u)^2+v^2-y_w^2$, which is strictly positive by maximality
of $|v|$ and the exclusion of $z,\bar z$. Thus $-1$ is impossible.
The value $1$ forces $2(X_w-u)y_w=0$. Since neither ordinate
vanishes this would put $z,p,q$ on a vertical line, impossible.
This proves the claim. Such triangles cost $O(n)$ for fixed $R$
by §4.

In all other exceptional cases, a label sum $\chi$ depending
only on $U$ is realized by some pair of vertices of each triangle.
If $\dim W_U=1$, take its nonzero element. Then $\dim W_T=2$
and the three pair sums are precisely the three nonzero elements
of $W_T$. If $W_U=0$ the remaining exceptional case has
$\dim W_T=1$, so two of the three labels agree and we take
$\chi=0$. If $\dim W_U=2$ there are no exceptional cases.

For a pair $p,q$ with $s_p+s_q=\chi$, one label determines the
other. If at least one of the two label classes contains at most
$\sqrt n$ points, take it as the class of $q$. Fixing $p$ allows
at most $\sqrt n$ choices for $q$, then at most two choices
for the third point by the side and radius rule. This costs
$O(n^{3/2})$.

Otherwise both classes exceed $\sqrt n$ in size. There are at most
$\sqrt n$ such labels. Choose the third vertex and the label of
$p$. This also fixes the label of $q$, so the chord count of §3
gives $n^{o(1)}$ triangles per choice. Including the center case,
we have proved, uniformly in $R$,
$$
        \#\{\text{exceptional triangles of radius }R\}
                                         \le n^{3/2+o(1)}.       \tag{9}
$$
Adding the $O(n)$ triangles touching the axis and the $n^{1+o(1)}$
ordinary triangles from §3 proves the claimed multiplicity bound.

## 6. Energy, selection and an example

For a class $\mathcal C$ of triangles write $c_{p,R}$ for its
multiplicity at a vertex and radius. Counting each triangle at
its three vertices gives
$$
       \sum_{p,R}c_{p,R}^2\le 3|\mathcal C|\max_{p,R} c_{p,R}.
$$
For ordinary triangles §3 gives a maximum of $n^{o(1)}$ and
there are at most $\binom n3$ triangles. For triangles touching
the axis and exceptional triangles together we use $c_{p,R}\le n$
and the total count $n^{2+o(1)}$ from §§3–4. Squaring the sum
of these two multiplicities costs at most twice the sum of their
squares. Hence $E'\le n^{3+o(1)}$. Finally
$$
       9E=\sum_R\left(\sum_p m_{p,R}\right)^2
          \le nE'\le n^{4+o(1)}
$$
by Cauchy–Schwarz, proving (2).

Now $h_P E\ge\binom n3^2$ by Cauchy–Schwarz. Also (2) meets
the hypotheses of [Theorem 2 on four-point conflicts](four-conflicts.md)
with $\varepsilon=1/12$ for all sufficiently large $n$. This
proves the asserted rainbow bound, adjusting the constant for
smaller sets.

**Example with small doubling.** Take the pins $(0,0),(1,0)$.
Let $p$ be any odd prime, $n=(p-1)/2\ge3$, and let $\pi_j$ be the
least nonnegative residue of $j^2$ modulo $p$ for $1\le j\le n$.
Take algebraically independent real $s,t$ with $0<s<1$ and
$t>10p^2$. Use (3) with positive ordinates and
$$
               d_{a,j}=t+j,\qquad d_{b,j}=t-s+\pi_j .
$$
Each squared-distance list has $n$ distinct entries in a translate of
$\{0,\ldots,p-1\}$, so both doubling constants are bounded.
All radicands are positive. The abscissae
$X_j=(1+s+j-\pi_j)/2$ are distinct, since equality at $j\ne k$
would give $j+k\equiv1\bmod p$, impossible in the indicated
range. Over $\mathbb Q(s)$ the polynomials $t+j-X_j^2$ in $t$
are monic linear with distinct roots, as the coefficients of $s$
in $j-X_j^2$ are distinct. Their square classes over
$\mathbb Q(s,t)$ are independent by unique factorization. The
ordinates are therefore linearly independent over this field by
the sign-change argument of §3.

Each triple area determinant is a nontrivial linear combination
of the ordinates since the abscissae are distinct. In the circle
determinant the last column is $t+j$. Every three-row minor of
the other columns left after deleting the ordinate column,
namely $(1,X_j,t+j)$, is nonzero. Up to a nonzero constant it is
the determinant with rows $(1,j,\pi_j)$, nonzero modulo $p$ by
the Vandermonde formula. This proves general position. The example
also illustrates why assuming a single bounded-degree extension
for all ordinates would lose information.

Condition (1) has not been deduced from large radius energy.
The unrestricted threshold remains open.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
