# Two possible pairs of bases

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $H$ be a finite set of pairs of pivots $(X,Y)$ in two
complex planes. Use $Q(x)=x_1^2+x_2^2$ and let $e=\{a,b\}$
be a base of nonzero squared length $L=Q(a-b)$. Write
$$
     F_e(X)=\frac{L Q(X-a)Q(X-b)}{\det(X-a,X-b)^2}.
$$
For real triangles this is the squared circumdiameter.
A solution is a pair $(e,f)$ with **nonzero unequal squared
lengths** satisfying
$$
                 F_e(X)=F_f(Y)\quad((X,Y)\in H)               \tag{1}
$$
after clearing denominators. Each base is unordered, with
the two planes distinguished. The solution may be complex
even if all pivot data are real.

**Theorem.** If there are three distinct solutions, there
are nonzero plane polynomials $G_1,G_2$ with
$$
       \deg G_1+\deg G_2\le216,\qquad
       G_1(X)G_2(Y)=0\quad ((X,Y)\in H).                     \tag{2}
$$
For real data the polynomials can be taken real.

Thus in the absence of (2) there are at most two solutions
and at most eight ordered endpoint tuples. The two solutions
can actually occur, as in [the real example](two-options.md).
This strengthens the $10^8$ ordered bound in the
[earlier finite recovery theorem](complex-pivots.md).
We do not require a smoothness hypothesis on the solution
set, or nonisotropic distances between endpoints on
different bases.

## 1. The common surface of three labels

Suppose $(e_i,f_i)$, $1\le i\le3$, are distinct solutions.
Let $V$ be the common zero set of the three cleared equations
in the four pivot coordinates. Each has degree at most six.
The sum of degrees of the irreducible components of $V$ is
at most $6^3$, by cutting successively and keeping any component
on which a cut is identically zero. If each component has
a nondominant projection to at least one of the two planes,
the [linear projection argument](complex-pivots.md#1-degree-bounds-and-the-common-pivot-locus)
gives (2). For real data replace each factor by a nonzero
real or imaginary coefficient part.

Suppose then that an irreducible component projects dominantly
to both planes. The three equalities hold in its function field
and each triple of functions
$$
      (F_{e_1},F_{e_2},F_{e_3}),\qquad (F_{f_1},F_{f_2},F_{f_3})
$$
has **the same image closure** $\Sigma$ in affine three-space.
Indeed polynomial identities on that component pull back
injectively from either plane. We will recover the three
squared lengths from $\Sigma$, giving a contradiction.

We use the [sign argument](angle-cycles.md). On each plane
separately it gives three distinct bases, algebraic independence
of each pair of labels, and invariance under all independent
sign changes of the joint image closure of the signed offsets
$\lambda_i$ defined below. The sign argument applies because all
three pairs in (1) have unequal squared lengths. It does not
assume that these lengths are known. The rest of the proof
works on one plane at a time.

Use $e_i$ on this plane and write $L_i$ for their squared
lengths. Put $m_i$ equal to the midpoint and let $\ell_i(X)$
be signed distance to the base line, using a unit normal
for the bilinear metric. Such a choice exists since $L_i\ne0$.
Put
$$
     \lambda_i=\frac{Q(X-m_i)-L_i/4}{\ell_i(X)},\qquad
                       F_{e_i}=L_i+\lambda_i^2 .              \tag{3}
$$
This follows by placing the base at $(\pm\sqrt{L_i}/2,0)$ in
orthonormal coordinates. Up to nonzero constants, the
$\lambda_i$ are the differences between a squared distance and
a constant, divided by a linear equation of the base line.

For any two indices, the generic fiber of the corresponding
two signed offsets has at most two points. Indeed prescribing
one offset gives a circle equation with leading part $Q(X)$.
Two such equations at independent generic parameters have
nonzero affine linear difference and no common component,
since each circle is irreducible at a generic parameter and
the circles are different. Thus each offset has degree at most
two over the other two in the function field of the joint
image. Equivalently, the irreducible equation of the surface
of the three offsets has degree at most two in each variable.

By sign invariance this equation is even in each variable.
Indeed each sign change takes it to a scalar multiple of
itself and an odd dependence would imply divisibility by that
variable, impossible by irreducibility and pairwise independence.
Thus replacing $\lambda_i^2$ by $F_i-L_i$ gives a polynomial
of degree at most one in each $F_i$. It is irreducible since
a factorization would pull back to one in the offsets. It is
therefore the equation of $\Sigma$, unique up to scaling,
and depends on all three coordinates.

## 2. Restricting the directions of the base lines

Put $X=rV$ for a generic vector $V$ and let $r$ tend to infinity.
Writing $l_i$ for the homogeneous linear part of $\ell_i$, we have
$$
      F_i(rV)=r^2\frac{Q(V)^2}{l_i(V)^2}+O(r) .
$$
Thus the cubic coefficient in the equation of $\Sigma$ must
vanish. Write the remaining equation as
$$
         \sum_{\{i,j,k\}=\{1,2,3\},\,j<k} A_i F_j F_k
                   +\sum_i B_i F_i+C=0.                      \tag{4}
$$
From the coefficient of $r^4$ we obtain
$\sum_i A_i l_i^2=0$. Three squares of pairwise nonproportional
binary linear forms are linearly independent, as one sees by
using two of the forms as coordinates.

If all $A_i=0$, then every $B_i\ne0$. All three base lines
must coincide, since a line occurring just once would give
an uncancelled pole in (4). In fact the numerator of $F_i$
does not vanish identically on its base line, by the nonzero
squared length. Conversely, if some $A_i$ is nonzero, at least
two lines are parallel, including possible coincidence.

Suppose first that exactly two directions occur. Name the
parallel bases 1 and 2. Unit normals imply $l_1^2=l_2^2$,
so $A_3=0$ and $A_1=-A_2\ne0$. The parallel lines coincide.
Otherwise along the first base line its pole in (4) requires
$A_2 F_3+B_1$ to vanish identically there. The first base
line cannot be a constant level of $F_3$ since its direction
is nonisotropic and the numerator restricted to it has
degree four while the denominator has degree at most two.

If all directions are the same, use coordinates with horizontal
base lines $y=h_i$. With $y$ generic and fixed, the leading term
of $F_i(x,y)$ as $x$ tends to infinity is $x^4/(y-h_i)^2$.
Comparing terms of degree eight gives
$\sum_i A_i(y-h_i)^2=0$. If all $h_i$ differ this forces
all $A_i=0$, which we have already seen is impossible in
that case. When exactly two lines coincide, label them
1 and 2. Again $A_3=0$, $A_1=-A_2\ne0$.

Thus either all lines coincide or two coincide with
$$
          (F_2-F_1)F_3+B_1 F_1+B_2 F_2+B_3 F_3+C=0          \tag{5}
$$
after rescaling the equation and permuting the indices.
The third line in (5) differs from the common line.

## 3. A common line

Take that line to be $y=0$. With midpoint $(s_i,0)$ and
$p_i=s_i^2-L_i/4$ we can choose signs so
$$
   \lambda_i=R-2s_i U+p_i V,\qquad
   (R,U,V)=((x^2+y^2)/y,x/y,1/y),\qquad RV-U^2=1.
$$
The three linear forms must be independent. A linear relation
would remain valid after flipping any one sign, making a
nonzero coordinate identically zero. Since $V\ne0$ permits
recovery of $x,y$, the equation of the offset image is
exactly this quadric in the three new coordinates.

It is diagonal by sign invariance. The dual form of $RV-U^2$
has value $4ac-b^2$ on the linear form $aR+bU+cV$ by inversion
of the symmetric matrix. At $\lambda_i$ this is
$4p_i-4s_i^2=-L_i$. Thus the diagonal entries of the original
form in the new coordinates are $-1/L_i$. We get
$$
     -\sum_i \lambda_i^2/L_i=1,\qquad
                  \sum_i F_i/L_i=2 .                         \tag{6}
$$
This linear equation determines all three squared lengths.

## 4. Two coincident lines

In (5) place the common line at $y=0$. The two midpoints
must coincide. Indeed if their first coordinates differ, then
by (3) $F_2(rV)-F_1(rV)$ has a nonzero term of order $r$
for generic $V$, with coefficient
$-4(s_2-s_1)V_1 Q(V)/V_2^2$. Multiplication by $F_3$ leaves
an uncancelled term of order $r^3$.

Place the common midpoint at the origin. Both $F_1,F_2$ are
invariant under the two coordinate reflections separately.
Since (5) expresses $F_3$ as a rational function of these
two independent variables, it has both symmetries too.
A rational label determines its base. Its pole line is the
base line and the two zeros of its numerator on that line
are the endpoints. Hence the third base is invariant as an
unordered pair under both reflections. Any point off both
axes has orbit of size four and the origin is the only fixed
point of both. It follows that the third base has midpoint
zero and is on the other axis.

Set $A=L_1/4,B=L_2/4,C_0=L_3/4$ with $A\ne B$ since the
first two bases differ. With $r=x^2+y^2$ put
$$
     p=\lambda_1=(r-A)/y,\quad q=\lambda_2=(r-B)/y,\quad
     \lambda_3=(r-C_0)/x .
$$
Substituting $y=(A-B)/(q-p)$ and $r=(Aq-Bp)/(q-p)$ yields
$$
       \lambda_3^2=
        \frac{((A-C_0)q-(B-C_0)p)^2}
             {(Aq-Bp)(q-p)-(A-B)^2}.                        \tag{7}
$$
This rational function of the independent $p,q$ is invariant
under $p\mapsto-p$. Cross multiply with its reflection.
The degree-two part of the resulting identity forces
$(A-C_0)(B-C_0)=0$ since $(A-B)^2\ne0$. Now the numerator is
even and nonzero, so the denominator is even too, forcing
$B=-A$.

Exchanging 1 and 2 as necessary, suppose $C_0=A$. Write
$L=4A$. Then $(L_1,L_2,L_3)=(L,-L,L)$ and (7) gives
$$
       (F_3-L)(F_2-F_1+L)=L(F_1-L),\qquad
       F_3(F_2-F_1)+L(F_3-F_2)=0.                            \tag{8}
$$
The second equation is the normalized relation (5) since
$F_1,F_2$ are independent. In (8) the third index is the one
appearing in both quadratic terms. Among the remaining two,
index 1 is the one missing from the linear part. The
normalization therefore recovers $L$ and all three lengths
squared without an ordering ambiguity.

## 5. Conclusion and field degrees

Equations (6) and (8) are of different degrees and in each
case $\Sigma$ determines all three squared lengths with their
indices. Applying the same argument to the target plane gives
$Q(e_i)=Q(f_i)$ for all $i$, where $Q(e)$ denotes the squared
length of $e$. This contradicts the restrictions in (1)
and proves (2).

The equations of at most 72 pivot pairs suffice to impose all
the cleared equations. Indeed, as functions of $X$, the
denominators are in the six-dimensional space $W$ of polynomials
of degree at most two. The numerators belong to the space
$U=W+\langle X_1Q,X_2Q,Q^2\rangle$ of dimension nine by
expansion. The cleared equations as functions of the two pivots
lie in $U\otimes W+W\otimes U$, of dimension $2\cdot9\cdot6-6^2$.
Choose a basis of the evaluation functionals of $H$ on this space
from the given pairs. To impose vanishing on $H$, it suffices to
impose vanishing on that basis.

Suppose (2) fails.
Take $K$ generated over $\mathbb Q$ by these pivot coordinates.
The finite set of ordered solutions is defined over $K$, using
the open test in (1). Thus all solution coordinates are algebraic
over $K$. Its Galois action on the at most two unordered solutions
is trivial after an extension of degree at most two. Over this
extension, each of the two bases in a prescribed solution has
Galois-invariant endpoint sum and unordered endpoints. Each
base can be ordered at the cost of at most one more quadratic
extension. In particular any one ordered solution has joint
degree at most eight, and is obtainable by at most three
successive quadratic extensions.

For each retained tie and each of the nine pivot choices of
[the global recovery theorem](all-fibers.md), (2) fails for the
full paired pivot data by §2 there, taking the fixed degree
bound at least 216. Hence this conclusion applies to every such
choice. The original certificate using 16 points only imposed
eight equations. It does not automatically give this sharper
degree bound.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
