# Recovering bases from complex pivot pairs

**Fahd Afwallah · 23 December 2026 · Research proof for review**

This version of [the two-mark argument](two-mark-fiber.md) permits
arbitrary complex pivot data. The two simple zeros of a discriminant
recover one entire base when one pivot coordinate on each side is
algebraically dependent.

Let $H$ be a finite subset of $\mathbb C^2\times\mathbb C^2$.
For unknown ordered bases $(a,b),(c,d)$ in $\mathbb C^2$ put
$$
    Q(x)=x_1^2+x_2^2,\qquad L=Q(a-b),\qquad M=Q(c-d),\qquad
    \Delta_{ab}(X)=\det(X-a,X-b).
$$
Let $\mathcal B$ be the set of ordered quadruples with
$LM(L-M)\ne0$ satisfying, for every $(X,Y)\in H$,
$$
  LQ(X-a)Q(X-b)\Delta_{cd}(Y)^2
     =MQ(Y-c)Q(Y-d)\Delta_{ab}(X)^2 .                         \tag{1}
$$
These are cleared equalities of squared circumdiameters.
We impose no test on the determinants.

**Theorem.** If $|\mathcal B|>10^8$, there are nonzero bivariate
polynomials $G_1,G_2$ over $\mathbb C$ such that
$$
       \deg G_1+\deg G_2\le 6^4=1296,\qquad
       G_1(X)G_2(Y)=0\quad ((X,Y)\in H).                     \tag{2}
$$
For real $H$ the polynomials can be taken real with the same
degree bound. For arbitrary complex $H$ one can take real
coefficients by doubling the degree bound.

At most $210$ pivot pairs suffice to define exactly the same
$\mathcal B$. When (2) fails, the joint coordinate field of any
solution has degree at most $10^8$ over the field generated over
$\mathbb Q$ by the coordinates of these selected pivots.

## 1. Degree bounds and the common pivot locus

The difference in (1) has total degree at most six in the four
pivot coordinates because each determinant is affine linear in
its pivot. The evaluation functionals at $H$ on polynomials of
degree at most six span a space of dimension at most
$\binom{10}{4}=210$. Selecting a basis proves the sublist assertion.

We use the elementary affine Bézout bound that a common zero set
of equations of degree at most $d\ge1$ in $m$ variables has sum
of degrees of its irreducible components at most $d^m$, including
components of lower dimension. Start with affine space. On each
irreducible piece where some equation does not vanish identically,
cut by that equation and continue on the components. Each cut
lowers dimension and increases the degree sum by at most a factor
$d$. Keep pieces satisfying all equations. After at most $m$
rounds the resulting pieces cover the zero set and lie in it,
so each irreducible component occurs among them.

In the eight base coordinates the degree is at most ten, since
the determinant has degree at most two in the endpoints. If
$\mathcal B$ is finite, every solution is an isolated component
of the cleared zero set, as the condition $LM(L-M)\ne0$ is open.
Thus $|\mathcal B|\le10^8$. In this case adjoining one variable
for the inverse of $LM(L-M)$ gives a finite affine solution set
over the selected pivot field. Its coordinate algebra is
finite-dimensional by extension of scalars to $\mathbb C$ and
the Nullstellensatz. Every solution is therefore algebraic and
all its conjugates also solve the system. Separability gives
the stated joint degree bound.

Suppose now that $\mathcal B$ is infinite. Let $V$ in complex
affine four-space be the common zero set in $(X,Y)$ of (1)
for all quadruples in $\mathcal B$. These equations themselves
span a space of dimension at most $210$, so the degree sum for
$V$ is at most $6^4$. We have $H\subseteq V$.

If each irreducible component of $V$ fails to project dominantly
onto at least one of the two pivot planes, assign it to one such
plane. Its projection closure there is a point or an irreducible
curve, so one nonzero polynomial of degree at most the degree
of the component vanishes on that projection, by the degree
bound for linear projection. Take the product in each plane,
using $1$ for an empty product. This proves (2). For real pivot
data one may replace each polynomial by a nonzero real or imaginary
coefficient part, since that part still vanishes at each of its
real zeros. For complex data multiply each polynomial by its
coefficient conjugate to obtain the real version.

It remains to exclude an irreducible component $S$ of $V$
projecting dominantly onto both pivot planes.

## 2. A dependence across the two planes

Use isotropic coordinates $p_\pm=p_1\pm\mathrm i p_2$ and write
$(z,w)=(X_+,X_-)$, $(u,v)=(Y_+,Y_-)$. Dominance means that
$z,w$ are algebraically independent, as are $u,v$, in
$\mathbb C(S)$. Since $\mathcal B$ is infinite, some endpoint
coordinate takes infinitely many values. By relabeling the
planes, endpoints and isotropic axes we can take it to be $a_+$.

We recall the moving-zero argument from
[two-mark recovery, §2](two-mark-fiber.md#2-a-moving-endpoint-forces-separated-coordinates).
If $z$ were independent of each of $u,v$ separately, then the
three maps to $(z,w),(z,u),(z,v)$ would all have rank two on
a common nonempty smooth open set of $S$, by characteristic
zero. Its image under $z$ is cofinite by constructibility.
Choose a quadruple with $a_+$ in that image and a smooth point
of this open set above $a_+$. On the smooth complex germ
$z=a_+$ there, each of $w,u,v$ is nonconstant by the rank
conditions. Yet $Q(X-a)$ vanishes identically on this germ
and $\Delta_{ab}(X)$ does not, since $b_+\ne a_+$ and $w$
varies. Hence (1) gives
$$
              (u-c_+)(v-c_-)(u-d_+)(v-d_-)=0
$$
on the germ. This contradicts its irreducibility.

After exchanging target axes if necessary, $z,u$ are algebraically
dependent. Put $K=\mathbb C(z,u)\subseteq\mathbb C(S)$. This
field has transcendence degree one, and $w$ is transcendental
over $K$. We use no relation between $w$ and $v$ from conjugation.

## 3. Two simple zeros fix the first base

For any quadruple in $\mathcal B$ define
$$
 \begin{aligned}
   A(z)&=\frac{z-a_+}{z-b_+}, & B(w)&=\frac{w-b_-}{w-a_-},\\
   t&=A(z)B(w), &
   t'&=\frac{u-c_+}{u-d_+}\frac{v-d_-}{v-c_-}.
 \end{aligned}
$$
All four factors are nonconstant Möbius functions of their
individual variables by $LM\ne0$. Dominance ensures that the
two determinants are generically nonzero. Expanding them in
isotropic coordinates, (1) in the function field becomes
$$
        g(t)=h g(t'),\qquad
        g(T)=\frac{-4T}{(T-1)^2},\qquad h=M/L\notin\{0,1\}.
$$
Over $K(w)$ the equation for $t'$ is quadratic,
$$
       (t')^2+\left(\frac{4h}{g(t)}-2\right)t'+1=0,
       \qquad
       \operatorname{disc}=\frac{16h}{g(t)^2}\big(h-g(t)\big).
$$
In the variable $t$ the function $h-g(t)$ has two simple zeros
$r_1,r_2\in\mathbb C^\times$, since its numerator
$h(t-1)^2+4t$ has discriminant $16(1-h)$ and does not vanish
at $1$. Its only pole is double at $1$. The change $w\mapsto t$
is Möbius over $K$, so these two simple zeros give exactly the
two places of odd order on the projective $w$-line over $K$,
at
$$
                     w_i(z)=B^{-1}\big(r_i/A(z)\big),
                    \qquad i=1,2 .                            \tag{3}
$$
In particular $h-g(t)$ is not a square in $K(w)$.

As $t'$ is Möbius in $v$ over $K$ and $16h$ is a square in
$\mathbb C^\times$, the fixed extension
$$
       K(w,v)=K(w,t')=K(w)\big(\sqrt{h-g(t)}\big)
$$
is quadratic. Two nonsquares generating the same quadratic
extension by their square roots differ by a square factor.
Indeed write $\sqrt{d'}=p+q\sqrt d$ for two such nonsquares
$d,d'$, with $p,q$ in the ground field and
$q\ne0$. Squaring forces $p=0$. Consequently the two places
of odd order are independent of the chosen quadruple.

Thus (3) gives a fixed unordered pair of elements of $K$.
They belong to the same subfield $\mathbb C(z)$ for every
quadruple and are distinct Möbius functions of $z$. On the
projective $z$-line they agree precisely at the zero and pole
of $A$, since $B^{-1}$ is bijective and $r_1,r_2$ are distinct
and nonzero. These two arguments are $a_+,b_+$, with common
values $a_-,b_-$ respectively. The unordered first base is
therefore fixed. This contradicts the infinitely many values
of $a_+$ and proves the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
