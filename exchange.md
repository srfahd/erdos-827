# Reconstruction by a single exchange

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a point set $P$ in the Euclidean plane, general position means no three
collinear and no four concyclic. A subset is rainbow if distinct unordered
triples have distinct circumradii. Let $\alpha(P)$ denote its maximum size.
Write $n_k$ for the least size forcing $\alpha(P)\ge k$ in general position,
as in [Erdős 827](https://www.erdosproblems.com/827).

**Theorem.** From at most $2\alpha(P)$ points of any finite $P$ in general
position one can generate a list containing $P$ in one round. The list
consists of the starting points and intersections of distinct irreducible
components of explicit curves of degree at most six. All coefficients are
determined from the starting points alone. There are $O(\alpha(P)^{10})$
entries. The starting points can be a maximum rainbow set plus at most one
replacement for each of its members.

This removes the logarithmic factor in the number of anchors in the
[one-round circle construction](https://github.com/srfahd/erdos-827/blob/feat/circumradii/reconstruction.md). It uses more general
intersections. Only the starting points have to be chosen from $P$.

## 1. Obstructions to adding one point

For a rainbow set $S\subset P$ and $x\in P\setminus S$, a collision on
$S\cup\{x\}$ must involve $x$. We describe the curves of its possible
locations. In each case $X$ denotes the variable point. All anchors
used in an equation belong to $S$. Use $Q_a(X)=\|X-a\|^2$ and let
$\ell_{ab}$ be signed distance from the line $ab$. Then
$4R(Xab)^2=Q_a Q_b/\ell_{ab}^2$ for a noncollinear triple.

* If just one triangle uses $x$, take the circle through $a,b,x$ of
  radius $R(cde)$ specified by the collision. Generate both choices of
  centre if there are two. The anchors $c,d,e$ can overlap $a,b$.
* For $R(xab)=R(xcd)$ with four distinct anchors use
  $F=Q_a Q_b\ell_{cd}^2-Q_c Q_d\ell_{ab}^2$.
* For $R(xub)=R(xuc)$ normalize by a similarity to
  $b=(-1,0),c=(1,0),u=(s,t)$, so $t\ne0$. In these coordinates use
  $X=(v,w)$ and

$$
G=(s^2-t^2-1)vw-st(v^2-w^2-1).
$$

For the last formula, the signed cotangents at $b,c$ are the dot products
of the vectors to $u,X$ divided by the corresponding determinants.
Equal radii mean equal absolute cotangents by the sine rule for the
common chord $uX$. Equality of the signed cotangents means concyclicity,
by the directed inscribed angle criterion. Thus they sum to zero.
Clearing denominators gives $2G=0$. Conversely $G=0$ suffices for equality
of the radii whenever the two triangles are defined. For $s\ne0$ this is a
nonsingular rectangular hyperbola centred at zero. Its quadratic part
has negative determinant and zero trace, and the constant is nonzero.
It contains $b,c,u$. For $s=0$ it is the union of the axes. Only the
axis through $u$ can contain $x$, since the other contains $b,c$.

We count components over $\mathbb C$, up to scalar. For each actual collision
include all components of its indicated curve through $x$.

**Components of $F$.** Any component of degree at least two contains at
least one endpoint of each base. Here are the details from the restriction
argument of [the incidence note, §§1–2](https://github.com/srfahd/erdos-827/blob/feat/circumradii/incidences.md). Homogenize to
degree six and let $p$ be the projective intersection of $ab,cd$.
On $ab$ the form restricts to a nonzero multiple of
$s^2t^2(s\ell_{cd}(a)+t\ell_{cd}(b))^2$ in homogeneous parameters
$s(a,1)+t(b,1)$. Thus the roots are $a,b,p$, each of order two. A
component missing $a,b$ would have to be a smooth conic meeting this
line doubly at $p$. But the order of the full form at $p$ is two,
since both terms vanish to order at least two and restriction has order
two. The cofactor must vanish at $p$ too, impossible on restriction.
The proof also works at infinity and for a circular component.

A real line component cannot contain an admissible $x$. If it contains two
anchors this follows from general position. Otherwise neither distance
form vanishes identically on the line. In a unit parameter along the line,
each $Q_a$ is either a square of a real linear polynomial for an anchor
on the line or a monic irreducible quadratic for an anchor off it.
The two products in $F$ must have identical multisets of irreducible
quadratics. One anchor on the line is therefore impossible. With none on it,
the two pairs of anchors must correspond by reflection in the line.
The perpendicular bisectors of the reflected pairs coincide. If their
projections coincide the four points are collinear. Otherwise there is
a point of the line equidistant from the two pairs, violating general
position.

## 2. A swap and a second equation

Fix a rainbow $S$ of size $\alpha(P)$. Every exterior point causes a collision.
If two distinct irreducible components through it occur, the point
is already generated. Call the remaining points weak and write
$\Gamma_x$ for the unique component for a weak point $x$. It is real
because conjugation preserves the components through $x$.

By Section 1 the set $S\cap\Gamma_x$ is nonempty. Every member $a$ of it
can be replaced by $x$ while preserving the rainbow property. Indeed, a
surviving collision would use anchors other than $a$. In the circle case
the two base anchors, $x,a$ would be concyclic. In either other case
the equation holds at $a$ too and gives a collision in $S$. All triangles
used in this evaluation are defined by general position.

Choose one such $a$ for each weak $x$, with the following rule. If
$\Gamma_x$ is a rectangular hyperbola and $S$ on it contains a pair
opposite about its centre, choose one of that pair. There is at most
one such pair. Indeed normalize one pair to $b,c$ as in Section 1 and
write another as $u,-u$. Every rectangular hyperbola with this centre
and passing through $b,c,u$ has equation proportional to $G=0$. Its
quadratic part has trace zero, so the equation has the form
$A(v^2-w^2-1)+Bvw=0$, and $u$ gives one nontrivial linear condition
since $t\ne0$. Now $-u$ on $G=0$ gives $R((-u)ub)=R((-u)uc)$ in $S$,
a contradiction.

Group the weak points by their chosen $a$. For each nonempty group take
one additional anchor $z$ from it, choosing a noncircular component if
possible. Put $S'=(S\setminus\{a\})\cup\{z\}$. This too is a maximum
rainbow set. For any other member $y$ of the group, there is a collision
on $S'\cup\{y\}$, necessarily using $z$ because replacing $a$ by $y$
was possible. We show that its indicated curve cannot have $\Gamma_y$
as a component.

* If $\Gamma_y$ is a circle, any such component contains two anchors from
  $S'$ by Section 1. Together with $a,y$ they contradict general position.
* Otherwise $z$ also had a noncircular component by our choice. An
  exclusive occurrence of $y$ would give only a circle. With $y$ in
  both triangles and $z$ in only one, evaluate the equation at $a$
  in place of $y$. This produces a collision on $S\cup\{z\}$ in which
  $z$ occurs only once, giving a circular component for $z$.
* In the remaining case $y,z$ both occur in both triangles. Their common chord is $zy$.
  The usable line would contain $z$, hence $z,a,y$, which is impossible.
  The hyperbola would contain two opposite anchors from
  $S\setminus\{a\}$, contrary to our removal rule.

Thus a second distinct component through $y$ exists using the enlarged
anchor set. This proves the theorem, including for sets already rainbow.

## 3. Finite tables

For $k\ge4$ use $2(k-1)$ labelled anchor positions, allowing padding.
Generate all three types of equations from them. Require the geometric
distinctness and noncollinearity conditions of Section 1 on each
equation's inputs. Disable undefined or identically zero equations
and every pair that uses one. There are $O(k^5)$ equations. For the circle type the quartic
$Q_aQ_b-4R(cde)^2\ell_{ab}^2$ works as well. In coordinates
$a=(-1,0), b=(1,0)$ and with the radius scaled correspondingly to $r$,
it factors as $(v^2+w^2-1)^2-4(r^2-1)w^2$. The two circle factors
coincide for a diameter.

For each pair of equations, allowing a repeated equation, list the real
points at which two distinct complex irreducible factors of the product
vanish. There are at most $12^2$ such points by Bézout and the sum of
degrees. Use lexicographic order and disable unused slots. This step
does not count the whole of a shared component. The list has $O(k^{10})$
slots including the anchors.

This prescription is effective with a constant number of real variables
per local test. Normalize each factor by its first nonzero coefficient in a
fixed monomial order. Quantify its complex coefficients as real and imaginary
parts, require divisibility, exclude all factorizations of positive degrees
and require different normalized coefficient vectors. All degrees are
bounded. The rank of a point in the finite list can be checked by quantifying
up to $12^2$ preceding distinct points and ruling out any further ones.
The similarity normalization can be done by rational operations.
For any test on at most six slots, eliminate these auxiliary variables by
real quantifier elimination. There are only constantly many templates
up to renaming and identifying anchor indices. This gives fixed degree
and coefficient bounds independent of $k$.

As in [the reconstruction paper, §§3–5](https://github.com/srfahd/erdos-827/blob/feat/circumradii/reconstruction.md), scale the
anchors into the open unit ball and generate the signs of polynomially many
integer polynomials, now in $O(k)$ variables. Positive scalings preserve
the lexicographic orders. The trace calculation there takes
$\exp(O(k\log k))$ bit operations here. This produces the enabled,
coincidence, general-position and equal-radius tables required in that
paper. Every bad set is represented, and every valid selection from a
realized table is a real configuration. The same degree formula for $n_k$
holds for this list with its reduced upper bound.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked
this argument at Fahd Afwallah's request. It awaits external review.

