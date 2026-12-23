# One fixed pivot and two algebraic components

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $\Gamma,\Lambda$ be irreducible real plane curves of degree
at most $D$, each with a real arc, neither a line nor a circle.
They may coincide. Let $A\subset\Gamma(\mathbb R)$ and
$B\subset\Lambda(\mathbb R)$ be finite sets of sizes $m,n$.
For any real point $x$ put
$$
  F_x(a,b)=\frac{Q(a-x)Q(b-x)Q(a-b)}{\det(a-x,b-x)^2},
  \qquad Q(u)=u_1^2+u_2^2 .
$$
Count only noncollinear triples. Write $k(r)$ for the number of
ordered pairs $(a,b)\in A\times B$ with $F_x(a,b)=r$.

**Theorem.** Uniformly in the pivot,
$$
                       \sum_r k(r)^2\ll_D (mn)^{4/3}.           \tag{1}
$$
There is no exceptional set of real pivots and no general
position assumption in this statement. In particular for two
components of a set of $N$ input points the single-radius energy
is $O_D(N^{8/3})$, also for unordered bases and with the ordinary
circumradius as label, since $F_x=4R^2$.

The proof uses the same four-variable theorem as
[the earlier curve estimate](../curves.md#2-two-applications-of-the-four-variable-theorem).
After inversion the derivative ratio has a zero with both
endpoints moving. This handles the case of two different curves
and also pivots on the curves.

## 1. Inverting the endpoints

Work over $\mathbb C$ with the bilinear metric. The curves are
absolutely irreducible, since distinct conjugate factors could
share only finitely many points. Translate $x$ to the origin and
invert the two endpoints,
$$
             u=\frac{a}{Q(a)},\qquad v=\frac{b}{Q(b)} .
$$
This is an involution where the squared norms are nonzero.
Only the origin must be omitted on the real plane, and it
cannot occur in an eligible pair. Write $C,E$ for the complex
closures of the inverted curves. They are irreducible of degree
at most $2D$, by substituting the inverse formulas in the
original equations and clearing denominators. Neither is a
line or a circle. Indeed an equation
$$
                    \alpha Q(u)+\beta\cdot u+\gamma=0
$$
would yield $\alpha+\beta\cdot a+\gamma Q(a)=0$ on the original
curve. A nonzero equation of this form gives a line, a circle,
or a degenerate locus supported on lines over $\mathbb C$.
A complex circle containing a real arc is a real circle by
uniqueness through three noncollinear real points.

Put $d=u-v$. From $Q(u-v)=Q(a-b)/(Q(a)Q(b))$ one obtains
$$
         H(u,v)=\frac{1}{F_x(a,b)}
                       =\frac{\det(u,v)^2}{Q(d)}.              \tag{2}
$$
Use the open set where $Q(u),Q(v),Q(d)$ and $\det(u,v)$
are nonzero. It contains every eligible real pair. Each fiber
of $H$ with one endpoint fixed is finite of size $O_D(1)$.
For instance with $v$ fixed the equation for $d$ is
$\det(d,v)^2-r Q(d)=0$. This homogeneous quadratic is nonzero
since $v\ne0$ and $Q$ has rank two. Its zero set is a union
of at most two lines, and $C$ is nonlinear. The same holds
on the other side.

## 2. A moving zero of the derivative ratio

Choose nonzero rational tangent vector fields $U$ on $C$ and
$V$ on $E$, for example the rotated gradients of their
irreducible equations. Let $\partial_u,\partial_v$ denote the
corresponding derivatives on the product. Each derivative of
$H$ is generically nonzero by the finite fibers and characteristic
zero. We claim that their ratio
$$
       q(u,v)=\frac{\partial_u H}{\partial_v H}
          =-\frac{(d\cdot v)\det(d,U(u))}
                    {(d\cdot u)\det(d,V(v))}                  \tag{3}
$$
cannot be a product of one function of $u$ and one of $v$,
even locally on an open product of complex analytic arcs.
For (3), differentiate $\det(u,v)/\sqrt{Q(d)}$ on a local
branch. After multiplication by $Q(d)^{3/2}$ the two derivatives
are $-(d\cdot v)\det(d,U)$ and $(d\cdot u)\det(d,V)$.
Squaring the function preserves their ratio where it is nonzero.

For generic $v\in E$ consider the line
$$
                    \ell_v=\{u:u\cdot v=Q(v)\}.
$$
Its direction varies, since a fixed direction would put $E$
on a line through the origin. Hence generically it avoids all
the finitely many points of $C$ at infinity. It also avoids
any prescribed finite set of affine points of $C$. Indeed a
fixed point $u_0$ on $\ell_v$ for infinitely many $v$ would
give $Q(v)-u_0\cdot v=0$ identically on $E$, excluded in §1.

This line meets $C$ in an affine point $u\ne v$ for generic $v$.
If $C\ne E$, then generically $v\notin C$ and Bézout gives
the claim. If $C=E$, then $v$ is a smooth point and
$v\cdot V(v)\ne0$ generically. Otherwise $Q(v)$ would be
constant on $E$. Thus $\ell_v$ meets $C$ simply at $v$ and
there is another intersection since $\deg C\ge2$.

At such a residual point, $d$ is a nonzero vector perpendicular
to $v$ and $Q(v)\ne0$. Thus $Q(d)\ne0$, $\det(u,v)\ne0$ and
$d\cdot u=Q(d)$. Also $\det(d,V(v))\ne0$ since
$v\cdot V(v)\ne0$. We can avoid all exceptional points of the
tangent fields and all zeros of $Q(u)$ by the preceding finite
avoidance argument. The denominator of (3) is therefore nonzero,
while the numerator vanishes.

To see why this rules out even a local product, such a product
would give
$$
            q(u,v)q(u',v')=q(u,v')q(u',v)
$$
as a rational identity by analytic continuation on the irreducible
product. Fixing a generic $(u',v')$ expresses $q$ globally as
a product of nonzero rational functions of the individual
variables. Each has only finitely many zeros and poles. Choose
$v$ generic and $\ell_v$ avoiding the finite exceptional set
for $u$. The zero just exhibited is impossible for this product.

## 3. Counting the comparisons

We use [Raz, Sharir and de Zeeuw, Theorem 1.1](https://arxiv.org/pdf/1607.03600#page=2).
For an irreducible hypersurface of bounded degree in $\mathbb C^4$
whose equation depends on each variable, the number of points
on a product of four finite sets of sizes $s_i$ is at most
$$
         O_D\left((s_1s_2s_3s_4)^{2/3}
                           +\sum_{i<j}s_i s_j\right)
$$
unless at generic points its equation has a local additive form
with invertible analytic changes in the individual coordinates.

On the product $C\times E\times C\times E$ impose
$$
                        H(u,v)=H(u',v')                       \tag{4}
$$
on the open set of §1 for both pairs. This is one nontrivial
equation, so each nonempty irreducible component has dimension
three. Projection to any three curve factors has finite fibers
by §1, hence is dominant. The closures of these components have
bounded number and degree by Bézout, using the four curve
equations and the cleared comparison of degree at most six.

Project each plane factor to a generic linear coordinate,
injective on the corresponding finite input set and nonconstant
on its curve. The image closure of each component is an
irreducible hypersurface in four-space of bounded degree by
linear projection. Dominance onto each three factors persists,
so no coordinate is absent from the hypersurface equation.

Suppose one image has the local additive form. Pull back at
a generic preimage, where the curve coordinates are unramified
and all four partial derivatives in (4) are nonzero. These
generic conditions follow from dominance and §1. We can also
avoid the other components there. In local curve coordinates,
hold $u'$ fixed and solve (4) for $v'$ as $u,v$ vary. The
additive equation then has the form
$$
       \phi_1(u)+\phi_2(v)+\phi_3(u')+\phi_4(v')=0
$$
with nonvanishing one-variable derivatives. Differentiating
both equations gives
$$
       q(u,v)=\frac{\partial_u v'}{\partial_v v'}
                     =\frac{\partial_u\phi_1}{\partial_v\phi_2},
$$
where a local coordinate is used on the output curve for $v'$.
This contradicts §2. The grid estimate therefore applies to
every component. It bounds the energy by
$$
                   O_D\big((mn)^{4/3}+m^2+n^2\big).
$$
When $m\le n^2$ and $n\le m^2$ this proves (1). When $m>n^2$
every label occurs $O_D(n)$ times by §1, giving energy
$O_D(mn^2)=O_D((mn)^{4/3})$. The opposite imbalance is symmetric,
and an empty set is immediate.

## 4. Extensions

If $A\cup B$ has no three collinear and no four concyclic, (1)
also holds when each set lies on the zero set of any nonzero
plane polynomial of degree at most $D$. Split
into the boundedly many absolutely irreducible components,
assigning each point to just one. Lines and circles have bounded
population. Components not defined over the reals have bounded
real population by intersection with their conjugates, and
real components without a real arc have only singular real
points. For any pair of parts with a bounded side, a fixed
label and endpoint on that side allow at most four partners
in the input by the two-circle rule, even for an exterior pivot.
This gives energy $O_D(mn)$ for that pair. For the other pairs
use (1) and combine the boundedly many counts by Cauchy–Schwarz.

One can also take a complex pivot with the same real input sets
on the two original nonlinear noncircular curves. For the
nonzero labels the proof of (1) applies verbatim, omitting
endpoints with $Q(a-x)Q(b-x)=0$. The inverse curves need not
be defined over the reals, but any line or circle containing
one would pull back to a forbidden equation on the original
real curve as in §1. At most two real points per side can
have zero squared distance to $x$, since this fixes one of
their two isotropic coordinates. Thus the zero label, still
excluding zero determinants, contributes $O((m+n)^2)$.
In particular the bound $O_D(N^{8/3})$ for sets of sizes at
most $N$ remains valid for complex pivots.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
