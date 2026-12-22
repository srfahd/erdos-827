# The two-pivot excess on algebraic curves

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points of the real plane with no three
collinear and no four concyclic. For $A\subseteq P$, distinct
pivots $x,y\in P$ and positive radii $R,S$ put
$$
 \begin{aligned}
 k^A_{xy}(R,S)&=
 \#\{\{a,b\}\subseteq A\setminus\{x,y\}:
                  R(xab)=R,\ R(yab)=S\},\\
 B_A(U)&=\sum_{x\ne y}\sum_{R\ne S}(k^A_{xy}(R,S)-U)_+ .
 \end{aligned}
$$
The bases have two distinct endpoints. The pivots are ordered.
Thus $B_P(U)$ is the excess in
[the two-pivot criterion, Theorem 1](paired-pivots.md).

The purpose of this note is to prove the dependence lemma
and the uniform bound on the number of exceptional fibers used
in [the quadratic excess estimate](exterior-tail.md). In that
paper the final estimate for $A$ covered by $m$ curves of
degree at most $D$ is
$$
                     B_A(C_D m^2)\ll_D n m |A|.
$$
The pivots need not belong to the curves. The restriction
$R\ne S$ matters. On a rectangular hyperbola opposite pivots
give equal entries for every base on the hyperbola. For unequal
entries [the direct calculation in §7](paired-pivots.md#7-a-sharp-test-of-the-two-pivot-condition)
gives zero excess there at cutoff four.

## 1. Components and the two functions

Work over $\mathbb C$ with $Q(v)=v_1^2+v_2^2$. Call a plane curve
eligible if it is absolutely irreducible, has a real arc, and is
neither a line nor a circle. It has a real equation up to scaling,
by intersection with its conjugate. A bounded-degree polynomial
has only boundedly many points of $P$ outside its eligible factors.
Indeed, lines and circles have bounded population. A nonreal
component has real points only on its intersection with its
conjugate. A real irreducible component with no real arc has only
singular real points. Bézout bounds both exceptional sets.

Fix two eligible components $C,E$ of degrees at most $D$, possibly
equal. For ordered bases $(a,b)\in C\times E$ put
$$
 L_x(a,b)=\det(a-x,b-x),\qquad
 G_x(a,b)=\frac{Q(a-x)Q(b-x)Q(a-b)}{L_x(a,b)^2}.
$$
At an actual base and pivot this is $4R(xab)^2$. We use the open
set $L_x L_y\ne0$ when prescribing both entries. Its complement
contains no admissible records. The product $C\times E$ is an
irreducible surface.

We will also use this elementary fact for a complex point $a$.
If $Q(a-y)\ne0$, then $G_y(a,b)$ is nonconstant in $b\in E$.
Indeed $L_y(a,b)$ is not identically zero there. With
$V=(b-a)\cdot(b-y)$ the numerator after division by $Q(a-y)$
is $V^2+L_y(a,b)^2$. A constant level would put $E$ in a union
of two curves $V\pm\chi L_y(a,b)=0$ for some complex $\chi$.
Each has quadratic part $Q(b)$ and is a circle or a pair of lines
over $\mathbb C$. An irreducible such circle containing a real arc
has real coefficients after normalizing its quadratic part and
has positive squared radius. This proves the fact, also with
the two factors exchanged.

## 2. When can the two entries be dependent?

**Lemma.** Outside $O_D(1)$ ordered pairs of distinct real pivots,
the functions $G_x,G_y$ on $C\times E$ are algebraically independent,
with one possible exception. In that exception $C=E$ is a
rectangular hyperbola and $x,y$ are opposite points on it. Then
$G_x=G_y$ on all admissible real bases on this product.

Use isotropic coordinates $(Z,W)=(z_1+{\rm i}z_2,z_1-{\rm i}z_2)$,
so $Q(z)=ZW$. Write $x=(p,q)$ and $y=(r,s)$, with $p\ne r$ and
$q\ne s$. On either component the two coordinate functions have
equal degrees, since conjugation interchanges them. These degrees
are at least two. Otherwise the equation would have degree at most
one in each variable and its real arc would lie on a line or circle.
For the same observation on the smooth projective model see
[the three-pivot refinement, §2.3](three-pivot-refinement.md#23-the-two-isotropic-fibers-of-the-component).

Call a real pivot good if on each component the fiber over its
first isotropic coordinate consists of the full number of distinct
smooth affine points. All but $O_D(1)$ real pivots are good.
The leading coefficient and discriminant in $W$ exclude only
boundedly many values of $Z$, and the first coordinate is injective
on the real plane.

Suppose $G_x,G_y$ are dependent and $x$ is good. There is a
nonzero irreducible relation $P_0(G_x,G_y)=0$. Both functions
are nonconstant by §1, so $P_0(0,T)$ is not identically zero.
For any $a=(p,w)\in C$ other than $x$, the first function vanishes
on $\{a\}\times E$ wherever defined. Both denominator lines omit
generic $b\in E$. Thus $G_y(a,b)$ must be constant, forcing
$w=s$ by §1. As the fiber has size at least two, it consists
exactly of $x$ and $(p,s)$. The same argument applies to $E$.
Both equations now have bidegree $(2,2)$.

If one pivot is bad and the other good, there are still only
$O_D(1)$ dependent pairs. For example, with $x$ bad and $y$ good,
the preceding argument at $y$ requires $(r,q)\in C$. For each of
the boundedly many $q$ there are boundedly many such $r$, since
$C$ has no horizontal line component. Pairs with both pivots bad
are also bounded in number.

For two good pivots dependence forces both components to contain
all four points
$$
                       (p,q),\ (p,s),\ (r,q),\ (r,s).           \tag{2}
$$
If $C\ne E$, Bézout bounds the choices of $x,y$. Assume henceforth
that $C=E$, with equation $F(Z,W)$ of total degree $d=2,3$ or $4$.
For $d=2$, taking the mixed difference of $F$ at (2) forces the
$ZW$ coefficient to vanish. The real quadratic part has trace
zero, so this irreducible conic is a rectangular hyperbola.
The two roots in each coordinate have midpoint the corresponding
coordinate of its center. Thus $x,y$ are opposite. Equality of
the radii follows from
[the formula on a rectangular hyperbola, §1](hyperbola.md#1-prescribing-one-radius),
which depends only on the squares of the parameters in the model
$(t,1/t)$ up to similarity.

### The pencil of lines for degrees three and four

Let $h=r-p$, $k=s-q$, $t_0=k/h$. On a general line
$W=q+t(Z-p)$ through $x$, let $a_1,\ldots,a_{d-1}$ be the
intersections other than $x$. These are distinct affine points.
Indeed $x$ is smooth, only its tangent gives extra multiplicity
there, and projection from $x$ is generically unramified in
characteristic zero. We also avoid directions at infinity of the
curve, $t=0$ and $t=t_0$. Write $A(t)$ for the leading coefficient
in $Z$ of $F(Z,q+t(Z-p))$.

For every pair $i<j$, $G_x$ has a pole at $(a_i,a_j)$ in the
sense that its denominator vanishes and its numerator is nonzero.
The second function is finite there. Clear the first denominator
in the relation $P_0$ to its degree in the first variable and
evaluate at this pair. The leading coefficient of $P_0$ in that
variable must vanish at $G_y(a_i,a_j)$. Thus all those second
entries belong to a fixed finite set as $t$ varies.

We compute their product. In this calculation $\propto$ denotes
equality up to a nonzero constant independent of $t$. Write
$a_i=(Z_i,W_i)$ and $Q_i=Q(a_i-y)$. Evaluating the polynomial
of the line section at $r$ and at $p+k/t$, respectively, gives
$$
 \begin{aligned}
 \prod_i(Z_i-r)&\propto
      \frac{F(r,q+th)}{hA(t)}
      \propto\frac{t(t-t_0)}{A(t)},\\
 \prod_i(W_i-s)&\propto
      \frac{t^d F(p+k/t,s)}{k A(t)}
      \propto\frac{t^{d-2}(t-t_0)}{A(t)}.
 \end{aligned}
$$
Here the omitted root $p$ contributes $h$ and $k/t$ in the two
evaluations. The second proportionalities use (2), since $F(r,W)$
and $F(Z,s)$ are nonzero quadratics with the indicated two roots.
Consequently
$$
 \prod_i Q_i\propto\frac{t^{d-1}(t-t_0)^2}{A(t)^2},
 \qquad
 G_y(a_i,a_j)=\frac{-4tQ_iQ_j}{(k-th)^2}.
$$
The last identity uses $Q(a_i-a_j)=t(Z_i-Z_j)^2$.
For $d=3$ we have $A(t)=t(\lambda+\mu t)$ with
$\lambda\mu\ne0$ since the only possible leading monomials
$Z^2W,ZW^2$ are exchanged by real conjugation. The product over the
single pair is proportional to $t/(\lambda+\mu t)^2$.
For $d=4$ we have $A(t)\propto t^2$, and the product over the
three pairs is proportional to $t/(t-t_0)^2$. Both are nonconstant,
contradicting the finite set of values. This proves the lemma.

## 3. Exceptional fibers

Fix $x,y$ with the two functions independent. On $C\times E$ the
map to $(G_x,G_y)$ has only $O_D(1)$ irreducible curves in its
fibers, **over all values together**, with the domain restricted
to $L_xL_y\ne0$. We count curves by their closures. To see this,
differentiate in a tangent direction on each factor, using for
an equation $f$ the vector field $f_W\partial_Z-f_Z\partial_W$.
The determinant of the two derivatives of the two functions is a
nonzero rational function. Indeed independence makes their
differentials independent over the function field in characteristic
zero, and the two tangent fields form a basis generically.
Clear denominators. Every curve in a fiber lies in the resulting
proper hypersurface section, since at a smooth point the tangent
of the fiber is killed by both differentials. If the surface is
singular along a curve, at least one of the two tangent fields
vanishes there. Bézout now bounds the number and degrees of the
curve components. In each individual fiber the number of isolated
points is also $O_D(1)$ by Bézout applied to the two level equations
and the two component equations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
