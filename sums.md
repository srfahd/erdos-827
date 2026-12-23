# Sums of circumradii and a test at a common complex zero

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Keep the setting and conventions of [products of circumradii](products.md).
Use either $f(R)=R$ or $f(R)=F(4R^2)$ for a real polynomial $F$
of bounded degree strictly monotone on $(0,\infty)$. For nonempty
finite $A,B\subset\mathbb R$ suppose $u n^3$ records $(x,e)$
satisfy $f(R_x(e))\in A$. Then
$$
          \frac{|A+B|^2}{|B|}\gtrsim n^{23/18}u^{53/18}.        \tag{1}
$$
In particular for the set $\mathcal R$ of actual radii,
$$
 |\mathcal R+\mathcal R|,\ |\mathcal R-\mathcal R|
      \gtrsim n^{23/36}|\mathcal R|^{1/2}.
$$
The same conclusion holds for the set of squared radii.
The implicit constants may depend on the degree bound.

## 1. Differences at two pivots

Fix $x\ne y$ and $a$ outside them, all in $P$. For variable $b$ put
$$
  G_i=4R(iab)^2=
    \frac{|i-a|^2 Q_a(b)Q_i(b)}{\det(b-i,a-i)^2},\qquad i=x,y,
$$
where $Q_c(b)$ is squared distance. Work with the rational
functions over $\mathbb C$ in the two coordinates of $b$.
For a prescribed nonzero difference
$k=f(R(xab))-f(R(yab))$, use the equation
$$
 F(G_x)-F(G_y)-k=0
$$
in the polynomial case and
$$
              (G_x+G_y-4k^2)^2-4G_xG_y=0
$$
for $f(R)=R$. These are necessary tests. Clearing denominators
gives nonzero polynomials of bounded degree with parameters
$a_1,a_2,k$. Indeed at the generic point of the line $xa$ only
$G_x$ has a pole. The two base lines are different by general
position. We use the cleared equations only as upper bounds.

## 2. Bounded repetition of components

Discard line and circle components at a cost of $O(1)$ incidences
per equation by general position. For a real circle equation
include also a point circle and an empty real locus. An irreducible
complex component not invariant under conjugation has $O(1)$ real
points by Bézout with its conjugate, so discard these too.

Fix any remaining absolutely irreducible real component $D$.
In coordinates
$$
           Z=b_1+i b_2,\qquad W=b_1-i b_2
$$
its irreducible equation has equal degrees in $Z,W$ by
conjugation symmetry. This common degree is at least two,
as degrees at most one give exactly the excluded line or
circle type. Except for $O(1)$ values of $Z$ the fiber of $D$
has at least two distinct finite values of $W$. Indeed the
leading coefficient and discriminant in $W$ are nonzero
polynomials of bounded degree by irreducibility, primitivity
and characteristic zero.

Now set $Z=a_1+i a_2$. Unless this is exceptional there is
a point $b$ of the complex curve in the fiber with $b\ne a$.
There $Q_a(b)=0$, while both denominators defining $G_i$ are
nonzero. A real line through $a$ with nonzero real direction
meets that complex fiber only at $a$. Thus $G_x=G_y=0$.
Both test equations in §1 fail at this point for nonzero $k$.
This contradicts containment of $D$ in the cleared equation.

The exceptional $Z$ give only $O(1)$ choices of real $a$.
For any one such $a$, evaluate at a point of $D$ off the two
lines. This allows at most four values of $k$ because the
leading coefficient in $k$ is a nonzero constant.
Hence $D$ occurs in $O(1)$ equations in total.

## 3. Incidences and rank gaps

In each exact degree the resulting components belong to a
family of dimension at most three and bounded complexity. As in
[the five-list proof](five-columns.md), write the specialization
as a product of the selected factor and the complementary
factor using projective coefficients and condition on the exact
degrees. The factorization equations have fixed format and
finite fibers over each parameter triple with nonzero
specialization by unique factorization. The closure of the
projection to the selected factor has dimension at most three
and bounded degree by elimination, or by applying
[Guth and Zahl, Theorem 2.4](https://arxiv.org/pdf/1503.02173#page=3)
and taking closures of the basic constructible pieces.

For $1\le L\le n^2$ prescribed nonzero differences, we have
$O(nL)$ curves, and the discarded components cost $O(nL)$.
Apply [Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
to the distinct retained curves and the $n$ possible points $b$.
The same calculation as [products §1](products.md) bounds the
number of eligible bases by $\lesssim n^{15/11}L^{9/11}$.

Use the partition and pairing in [products §§2–3](products.md).
Sort by $f(R)$, reversing the radius order when appropriate.
Replace each scaling by $b\in B$ by translation by $b$, measuring
rank gaps in $A+B$. Each separator translated back has the same
split bound because a threshold on the finite ordered values of
$f$ is a radius threshold up to order reversal. For any one
nonzero difference in the good pairs, at least $|B|/2$ translates
of its witness have gap $O(|A+B|/\sqrt{un})$. Distinct differences
give disjoint sets of ordered pairs. Thus for the selected pair of
pivots the number $L$ of realized good differences satisfies
$$
   L\ll |A+B|^2/(|B|\sqrt{un}),\qquad
   n^2u^2\lesssim n^{15/11}L^{9/11}.
$$
This gives (1). As before, $h>n$ in that proof follows immediately
from $|A+B|^2/|B|\ge1$. We can also add a separate fixed shift
to $f(R)$ at each base. It cancels in the differences.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
