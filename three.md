# Three conjugate metrics

**Fahd Afwallah · 21 December 2026 · Research note for review**

Use the setting of [the five-pair note](https://github.com/srfahd/erdos-827/blob/7f405053bca694f79a1ee865276cd6209f9ecffa/five.md). In particular,
$P$ has $n$ real planar points, no three collinear, $K$ is generated
over $\mathbb Q$ by all their coordinates, and the positive definite
metric $Q$ is admissible, so no four points lie on one of its circles.

**Theorem.** Suppose the orbit of the metric over $K$ consists of
three distinct unordered pairs. For each
$\epsilon>0$, if $n\ge C_\epsilon k^{95/34+\epsilon}$, then $P$
has a rainbow $k$-subset.

Together with [the degree-four exclusion](https://github.com/srfahd/erdos-827/blob/7f405053bca694f79a1ee865276cd6209f9ecffa/six.md), this shows
that an exceptional metric at this threshold has joint degree at
most two over $K$ for its two normalized coefficients.

The graph of conjugate endpoints with these three edges is
regular by transitivity, since conjugation interchanges the original
two endpoints and $K$ is real. Its vertex count times its valency
is six, so it is a matching or a triangle.

Three equations on four cubic coefficients can leave entire curves
of partner triangles up to translation. In the matching case, two
terms at one point at infinity of a displacement curve recover the
translation and the radius class up to bounded multiplicity. For a
triangle of conjugates the displacement curve has a unique center,
and a double pole determines the class.

## 1. Coordinates and a common edge

Choose rational axes avoiding vertical edges and infinite metric
endpoints, possible by avoiding finitely many directions. Use the
covector $(-s,1)$ at slope $s$. In these axes the normalized metric
polynomials, evaluated on $(1,X)$, are the monic conjugate quadratics
$F_i(X)=(X-a_i)(X-b_i)$, with $i=1,2,3$ and $i=1$ the original
metric. For cyclic edges $u,v,w$ put
$$
 p(X)=\frac{(u_y-Xu_x)(v_y-Xv_x)(w_y-Xw_x)}{\det(u,v)} .
$$
This cubic has coefficients in $K$ and is defined up to sign. By
the area formula, triangles are in the same radius class exactly
when their products $p(a_1)p(b_1)$ agree. For a class $c$ write
$$
 k_i(c)=p(a_i)p(b_i).
$$
These are nonzero and well-defined by conjugation. For each fixed
$i$, $k_i(c)$ determines $c$, since the embedding sending $F_1$
to $F_i$ is injective and independent of the triangle.

For slopes $s,t,v$ the cyclic horizontal displacements are
$\lambda(t-v),\lambda(v-s),\lambda(s-t)$ by closure.
Substitution gives $p(X)=\pm\lambda(X-s)(X-t)(X-v)$.
Thus writing $p=(X-s)h$, the discriminant $\Delta(h)$ of the
quadratic $h$ is the squared horizontal displacement on the side
with slope $s$.

For two tied triangles sharing an edge of slope $s$ write their
cubics as $(X-s)h,(X-s)j$. Then $\Delta(h)=\Delta(j)$ and
$h(a_1)h(b_1)=j(a_1)j(b_1)$, cancelling the nonzero edge factor.
Let $B$ be the polar form of $\Delta$, normalized by
$B(h,h)=\Delta(h)$. Direct expansion gives
$$
 4h(a_i)h(b_i)=B(h,F_i)^2-\Delta(h)\Delta(F_i).
$$
It follows that $B(h-\sigma j,F_1)=0$ for some $\sigma\in\{1,-1\}$.
Since $h,j$ have coefficients in $K$, the **same sign** works for
every $F_i$. If they span the quadratic space, $h=\sigma j$ by
nondegeneracy. The two remaining side directions thus coincide as
a set. Swapping their assignments to the two endpoints reflects
the third vertex in the midpoint, so any distinct tied triangles
on four vertices form a parallelogram.

If the $F_i$ span a plane, the equality of the two residual products
persists on the whole projective line they determine, by the same
polar identity. In homogeneous metric coordinates this is equality
of the residual metric quadratics, by homogenizing the identity.
Thus the original comparison vanishes on the line. The line is real
since conjugation preserves the orbit. This conclusion about a
shared edge applies equally when there are just **two** distinct
conjugate metrics over $K$.

Here are details on removing such four-point ties. Make the original
metric Euclidean and diagonalize a second independent real form, as
in [the affine note](https://github.com/srfahd/erdos-827/blob/7f405053bca694f79a1ee865276cd6209f9ecffa/metrics.md), §3, using these axes only for this
step. Forbid triangles with a horizontal or vertical edge, or with
two opposite slopes. There are $O(n^2)$ of them by no three
collinear, since for the latter condition the first ordered edge
from the common vertex fixes the direction of the second.

For a remaining triangle with slopes $s,t,v$ the metric score
on the line $x^2+T y^2$ is
$\lambda^2(1+Ts^2)(1+Tt^2)(1+Tv^2)$.
A tie throughout the line, with shared edge $AB$ of slope $s$,
forces equal $\lambda^2$ and equal unordered pairs of absolute
residual slopes. It also forces equal $(t-v)^2$ from the common
edge. As $tv\ne0$, either both signs remain or both change.
The former gives identical triangles or a parallelogram. In the
latter case matching sides at $A$ gives a forbidden triple on
$A$ and the two third vertices. Matching across the edge instead
gives equal directed angles at the third vertices modulo $\pi$,
since reflecting directions negates the angle and exchanging their
order negates it again. The four points would be concyclic.

Consequently one can specify $O(n^2)$ forbidden triples so that on
every subset avoiding them all four-point ties are parallelograms.
The forbidden triple can use vertices from both tied triangles.
This statement also holds in degree two. We return to the rational
axes. Sections 2 and 3 treat the matching, §4 the triangle.

## 2. A pole on every component

Work over $\mathbb C$. Temporarily let $k=(k_1,k_2,k_3)$ be any
three nonzero constants. In projective coordinates $[q:w]$ on
the space of four cubic coefficients and one extra coordinate,
consider
$$
 q(a_i)q(b_i)=k_iw^2,\qquad 1\le i\le3. \qquad (1)
$$
At $w=0$ we have just eight projective cubics. After interchanging
endpoints within pairs as necessary each is
$L(X)=\prod_{i=1}^3(X-a_i)$. Thus every component has dimension
one, by projective dimension and the three equations.

For a class with parameters $k$, use the affine incidence set in
five variables $s,x$ and the three coefficients of a quadratic
$H$, defined by
$$
 q(X)=(X-s)H(X),\qquad
 q(a_i)q(b_i)=k_i,\qquad x^2=\Delta(H). \qquad (2)
$$
Here $q$ is a substitution, so there are four equations.
Each component has dimension at least one, and projection to $q$
has finite fibers, since $q$ is nonzero and there are at most
three choices of $s$ and two of $x$. Thus each component is a
curve. The map $(s,x,H)\mapsto(x,y)=(x,sx)$ covers every
oriented displacement of a triangle in the class.

Fix a component. The projective closure of its $q$-image meets
$w=0$ at some $[L:0]$. Take a sequence on the component tending
to this point in $[q:1]$, possible since the image contains an
open subset of its irreducible curve closure by constructibility.
Passing to a subsequence we have $s\to a_i$ for some $i$, since
$L$ has degree three with three finite distinct roots. Normalize
the coefficients along the sequence by a scalar $w$ tending to
zero so that $wq\to L$ and $wH\to L/(X-a_i)$. Then
$$
 (s-a_i)x^2
   =-\frac{k_i\Delta(wH)}{(wH)(a_i)(wq)(b_i)}
   \longrightarrow
   -\frac{k_i(a_j-a_\ell)^2}{L'(a_i)L(b_i)}=:r\ne0, \qquad (3)
$$
where $\{i,j,\ell\}=\{1,2,3\}$. This follows directly by factoring
$q(a_i)$ in (2). In particular
$$
 |x|\to\infty,\qquad y-a_i x\to0,\qquad x(y-a_i x)\to r. \qquad (4)
$$
Therefore the plane image has irreducible curve closure, and this
curve cannot be a line. By Bézout the total degree of these image
curves is bounded by an absolute $D$, uniformly in the parameters.
Indeed one can adjoin the equation $y=sx$ and project linearly. The five equations
have degrees at most $4,4,4,2,2$ so $D=256$ suffices.
Write $\mathcal G_c$ for the resulting collection of distinct
irreducible curves for the parameters of class $c$.

## 3. Multiplicity after translation

Each curve among
$$
 A+G,\qquad A\in P,\quad G\in\mathcal G_c,
$$
occurs only $O(1)$ times, even across all classes. Fix one such
translated curve with reduced irreducible equation $f=0$. Choose the ordered
endpoints and the index $i$ as in (3), a bounded number of choices.
Set $a=a_i$. In the expansion of $f(U,aU+V)$ in $U$, the leading
coefficient is a nonzero polynomial in $V$ of bounded degree.
By (4) it vanishes at $V=A_y-aA_x$, as is seen by dividing by
the highest power of $U$. Hence there are only boundedly many
possible intercepts. For each intercept at most two points $A$
in $P$ qualify by no three collinear, also for complex $a$.

With $A$ fixed, expand
$$
 f(A_x+U,A_y+aU+Z/U)
$$
as a Laurent polynomial in $U$. This substitution is birational,
so its highest coefficient is a nonzero polynomial of bounded
degree in $Z$. By (4) this coefficient vanishes at $Z=r$.
Thus there are only boundedly many possibilities for $r$, and
(3) recovers $k_i(c)$ from $r$. A single such product determines
$c$ by §1. This proves the claimed multiplicity. Neither
irreducibility of (1) nor a choice of one common branch across
classes is required.

For a fixed ordered edge of slope $s$ in a class there are
boundedly many possible triangles. In (1) impose $q(s)=0$.
The resulting intersection misses infinity since $s$ is different
from all six endpoints by nonvanishing of the products. Thus it
is finite, with at most eight points by Bézout. Each cubic fixes
the remaining directions and permits at most two assignments.

## 4. A triangle of conjugates

Here the endpoints are the three roots of one monic irreducible
cubic $L$ over $K$. Two are nonreal, the original pair. Write $b$
for the remaining real root. The three metric quadratics are
independent by evaluation at the three roots of $L$, so §1
already handles four vertices.

Fix a representative $p$ of a class. Its values at the roots of
$L$ are nonzero by conjugation. The ratios $q/p$ at the three
roots for any other class member $q$ have pairwise products one.
Thus after a common choice of sign all ratios equal one and
$q=p+\lambda L$. For a given side slope $s\in K$ the corresponding
$q$ is unique up to sign, since $L(s)\ne0$. Thus an ordered edge
has boundedly many completions. Its horizontal displacement $x$
satisfies
$$
 x^2=\frac{N_p(s)}{L(s)^2},\qquad
 N_p(s)=\Delta_X\left(\frac{L(s)p(X)-p(s)L(X)}{X-s}\right).
$$
The numerator has degree at most four, since the quotient has
degree at most two in each variable. It is positive at each side
slope of $p$. At $s=b$ it equals
$p(b)^2\Delta(L(X)/(X-b))<0$, since the residual roots are
nonreal conjugates. Hence it has a real zero of odd order and
the rational function is not a square over $\mathbb C(s)$.
At every root $a$ of $L$, $N_p(a)\ne0$ by the same evaluation
and separability.

Consequently
$$
 x^6L(y/x)^2-x^4N_p(y/x)=0
$$
defines an irreducible complex plane curve. Indeed localizing at
$x$ and using $s=y/x$ gives the irreducible primitive quadratic
$L(s)^2x^2-N_p(s)$ up to a unit, and the sextic has no factor $x$.
This curve is centrally symmetric and nonlinear, so has a unique
center, since a nontrivial translation symmetry forces a line by
polynomiality. Equality of translated curves therefore gives equal
centers, then equal polynomials since the coefficient of $y^6$
is one. In particular $N_p(b)$ is recovered, hence $p(b)^2$.
As $p$ has coefficients in $K$, equality of these squares gives
equal values up to the same sign at all conjugates of $b$. Thus
the radius class is recovered. The translated curves have
multiplicity one.

The polynomial $N_p$ depends only on the remainder of $p$ modulo
$L$, with three real coefficients. Together with the two translation
parameters this gives a polynomial family of dimension at most five
and bounded degree upon taking projective closure. The incidence
and selection arguments below apply to both cases.

## 5. Five and six vertices

In the triangle case take $\mathcal G_c$ to consist of the single
curve from §4, enlarging $D$ to at least six. Write $m_c$ for the
class size and $m_{c,A}$ for the number of
its triangles through $A$. For each $A$ the latter is bounded
by a constant times the total number of incidences of $P$ with
$A+G$ for $G\in\mathcal G_c$, by the ordered edge bound.
Among all distinct such curves at $A$, let $J$ have more than
$M\sqrt n$ incidences each and $I$ be their total. Bézout and
Cauchy–Schwarz give $I^2\le n(I+D^2J^2)$. Taking $M^2>2D^2$
gives $I\le2n$ and $J\le2\sqrt n/M$. Classes having any such rich curve contribute
$O(n)$ in total to $\sum_c m_{c,A}$, since multiplicity is
bounded and the light curves in each such class add at most
$O(\sqrt n)$ each. Other classes have $m_{c,A}=O(\sqrt n)$.
Since $\sum_c m_{c,A}\le n^2$, we obtain
$\sum_A\sum_c m_{c,A}^2=O(n^{7/2})$, controlling five-point ties.

For six vertices we use the parameter count in
[Sharir–Zahl, Definition 3.1 and Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14).
All the translated image curves belong to an algebraic family of
dimension at most five and bounded degree in projective coefficient
space. To verify this claim in the matching case allow all
$k\in(\mathbb C^*)^3$ and
$A\in\mathbb C^2$. For each $1\le d\le D$ consider triples
$(k,A,[f])$ where $f$ is irreducible of degree exactly $d$ and
vanishes on at least $D^2+1$ distinct points of the translated
image of (2). This is a constructible condition of bounded
complexity. Use that many witnesses satisfying (2) with pairwise
distinct images. Irreducibility is open on the exact-degree locus
by the projective product maps on homogeneous forms.
Bézout and the total degree bound show that $f$ must define an
image component, and each component qualifies since its image
is infinite. Thus the fibers over $(k,A)$ are finite. The closure
in coefficient space after projection has dimension at most five
by the fiber dimension theorem, and bounded degree by Bézout and
projection in fixed dimension. More explicitly, on the finitely
many affine charts the witness sets are closed equations with
open conditions, so one retains components meeting the open set
and takes their projected closures. The parameter family is
stable under conjugation by permitting permutations of the pairs,
so this closure is defined over the reals. One can adjoin a fixed
real linear five-space to the family in the ambient projective
space of degree at most $D$, increasing $D$ if necessary.

Nonreal irreducible components contribute only $O(1)$ incidences
each by intersection with their conjugates. For $J$ classes of
sizes in $[R,2R)$ use the $O(nJ)$ translated curves, discarding
duplicates by §§3–4. Distinct curves have no shared component. Since $3\sum_c m_c=\sum_{c,A} m_{c,A}$, the
ordered edge bound and the cited theorem now give
$$
 RJ\ll_\eta n^{10/21}(nJ)^{19/21+\eta}
       +n^{2/3}(nJ)^{2/3}+nJ+n.
$$
For $R\ge n^{23/19}$ the linear terms can be absorbed for large
$n$. Using $nJ\le n^4$ and rearranging gives
$$
 J\ll_\eta n^{29/2+42\eta}R^{-21/2}+n^4R^{-3}.
$$
Multiply by $4R^2$ and sum on dyadic scales above this cutoff.
The powers of $R$ decrease geometrically. Below it use
$\sum m_c\le n^3$. Renaming the loss yields
$$
 \sum_c m_c^2\ll_\eta n^{80/19+\eta}
$$
for every $\eta>0$.

## 6. Selection

Apply [six-point Sidon selection](https://github.com/srfahd/erdos-827/blob/7f405053bca694f79a1ee865276cd6209f9ecffa/six.md), then sample independently
at rate $n^{\alpha-1/2}$ with $\alpha=34/95-\eta$ and small
$\eta>0$. The expected size is $\gg n^\alpha$. Sidon excludes
parallelograms. Delete one point per surviving forbidden triple
or five- or six-point tie. By §§1 and 5 the expected loss is
$$
 O_\eta\big(n^{2+3(\alpha-1)}+n^{7/2+5(\alpha-1)}
              +n^{80/19+\eta+6(\alpha-1)}\big)=o(n^\alpha).
$$
Choosing $\eta$ so $1/\alpha<95/34+\epsilon$ proves the theorem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
