# Recovering two bases from many paired pivots

**Fahd Afwallah · 23 December 2026 · Research proof for review**

For a real base $e=\{a,b\}$ and pivot $X$, put
$$
      F_e(X)=\frac{Q(a-b)Q(X-a)Q(X-b)}
                         {\det(X-a,X-b)^2},
       \qquad Q(v)=v_1^2+v_2^2.
$$
This is the squared circumdiameter. We consider equations
$$
                 F_e(X)=F_f(Y)\qquad ((X,Y)\in H) .           \tag{1}
$$
The given data are a finite set $H$ of ordered pairs of real
planar points. The two bases $e,f$ are unknown. All triangles
are required to be noncollinear. The pivots on the two sides
can be completely different.

**Theorem.** There are absolute constants $C,D$ with the
following property. If (1) has more than $C$ ordered complex solutions
in bases of **nonzero unequal squared lengths**, then two
nonzero real bivariate
polynomials $G_1,G_2$ of degrees at most $D$ satisfy
$$
              G_1(X)G_2(Y)=0\qquad((X,Y)\in H).               \tag{2}
$$
One can use $C=10^8$. A solution specifies both ordered
bases with the bilinear convention for $Q$. They need not be taken
from any prescribed set. Equations from at most 210 pairs
suffice for a finite list containing all solutions when (2)
fails, even after dropping all noncollinearity tests and retaining
only the cleared equations and the restrictions on squared
lengths.

Thus if $H\subseteq P\times P$, each point occurs at most $b$
times on each side and at most $m$ points of $P$ lie on any
nonzero plane polynomial of degree at most $D$, the list is
bounded as soon as $|H|>2bm$. For [Erdős 827](https://erdosproblemaday.com/problem/827),
$\alpha(P)\le n^{0.251}$ in general position implies
$m\ll n^{251/300}$ by [the curve bound](../curves.md), since
$(251/1000)/(3/10)=251/300$.

## 1. A variety of pairs

Clear denominators in (1), obtaining a polynomial
$P_{ef}(X,Y)$ of total degree at most six in the four pivot
coordinates. Its coefficients are polynomials of bounded
degree in the eight real coordinates of the bases. Evaluation
of all polynomials of degree at most six at the pairs in $H$
has rank at most $\binom{10}{4}=210$. Choose a basis of these
evaluation functionals. Every pair of bases satisfying the
cleared equations on this selection satisfies the cleared
equations on all of $H$.

Let $\mathcal B$ be the set of complex ordered base pairs with
nonzero and unequal squared lengths satisfying the selected cleared
equations. We may even omit all noncollinearity tests on
$\mathcal B$. If $\mathcal B$ is finite, it has at most $10^8$ elements
by the affine Bézout inequality for isolated zeros. Indeed
the tests on squared lengths are open, the cleared equations
have degree at most ten in eight variables, and generically
taking eight linear combinations preserves all isolated zeros.
Equivalently, cut positive-dimensional components successively
by a combination not vanishing identically on any component
that still needs cutting. Discard components contained in the
common zero set when they have positive dimension. Each step
increases the degree sum by at most a factor ten.
Suppose it is infinite. Our task is to prove (2).

Inside complex affine four-space form the common zero set
of $P_{ef}$ for all $(e,f)\in\mathcal B$. It contains $H$.
It has bounded complexity since these equations themselves
span a space of dimension at most 210. Its real points can
be covered by boundedly many conjugation-invariant irreducible
complex subvarieties of bounded degree contained in it.
Indeed decompose into components. For any component not
invariant under conjugation in the original coordinates,
intersect it with its conjugate and repeat on the resulting
lower-dimensional components. All degree and count bounds
follow by Bézout in fixed dimension.

Unless (2) holds for a sufficiently large absolute $D$, one
of these irreducible varieties $Z$ projects dominantly onto
**both** pivot planes. Otherwise, in a plane where a projection
is not dominant its closure is killed by one nonzero polynomial
of bounded degree, by the degree bound for linear projections.
Multiply by its conjugate if necessary and take the product of
the corresponding polynomials in each plane, with empty
product one. This gives (2). We now rule out such a $Z$.

## 2. A moving endpoint forces separated coordinates

Use isotropic coordinates
$$
          (z,w)=(X_1+\mathrm iX_2,X_1-\mathrm iX_2),\qquad
          (u,v)=(Y_1+\mathrm iY_2,Y_1-\mathrm iY_2).
$$
Write $a_+,a_-$ for the two coordinates of an endpoint $a$.
Since $\mathcal B$ is infinite, some endpoint coordinate
takes infinitely many values. Interchange the two planes,
order the bases and exchange isotropic axes if necessary so
that this coordinate is $a_+$ of $e=\{a,b\}$. This use of
zeros is related to [the product rigidity argument](../rigidity.md).

We claim that $z$ is algebraically dependent on $u$ or on
$v$ on $Z$. Suppose both pairs are algebraically independent.
Since $(z,w)$ is also independent, there is a nonempty smooth
open locus where each of the three maps to $(z,w),(z,u),(z,v)$
has rank two, by the Jacobian criterion in characteristic
zero. Its image under $z$ contains all but finitely many
complex numbers by constructibility. Choose $(e,f)$ with
$a_+$ in that image and a smooth point there above $a_+$.
On the local complex manifold $z=a_+$ near that point,
$w,u,v$ are all nonconstant by the three ranks.

But on that manifold $Q(X-a)=(z-a_+)(w-a_-)=0$.
The determinant in the first denominator is not identically
zero there, since $b_+\ne a_+$ by $Q(a-b)\ne0$ and $w$
varies. The cleared equation therefore gives
$$
          Q(Y-c)Q(Y-d)=0,\qquad f=\{c,d\}.
$$
This is impossible, as each factor splits into two linear
factors in the nonconstant $u,v$ and the smooth germ is
irreducible. This proves the claim.

After a possible interchange assume $z,u$ dependent.
Conjugation invariance of $Z$ gives dependence of $w,v$ too,
since complex conjugation in the original coordinates exchanges
the two isotropic coordinates with conjugation of coefficients.
This step uses reality of the pivot data, even when the
candidate bases are complex. Write $C_1,C_2$ for the closures
of the projections to $(z,u)$ and $(w,v)$ respectively.
Both are irreducible curves with each coordinate nonconstant.
The irreducible variety $Z$ lies in $C_1\times C_2$ and has
dimension at least two by dominance. Hence
$Z=C_1\times C_2$.

## 3. The second critical value

Fix any one pair of bases in $\mathcal B$ and write
$L=Q(a-b)$, $M=Q(c-d)$. On the product we have the
rational-function identity
$$
      L g(t)= M g(t'),\qquad g(T)=\frac{-4T}{(T-1)^2},
$$
where
$$
      t=\frac{z-a_+}{z-b_+}\frac{w-b_-}{w-a_-},
      \qquad
      t'=\frac{u-c_+}{u-d_+}\frac{v-d_-}{v-c_-}.
$$
Indeed expand the two determinants in isotropic coordinates.
Both are generically nonzero by dominance. All four displayed
linear fractional factors are nonconstant.

Choose smooth points of the two curves with $t=-1$ where
the four factors are finite and nonzero and the coordinate
maps to $z,u$ on the first curve are unramified. To see
existence, discard the finitely many forbidden points on
each curve. The images of the two factors making up $t$
still contain cofinite sets, so we can take their values
to be $r,-1/r$ for generic $r$. The identity shows $t'\ne1$
there by clearing the two denominators. Differentiate along
the first curve only. The left derivative vanishes since
$g'(-1)=0$, while the derivative of $t'$ is nonzero.
Thus $g'(t')=0$. Since $g'(T)=4(T+1)/(T-1)^3$ we obtain
$t'=-1$. Now $g(-1)=1$ gives $L=M$, a contradiction.
This proves the theorem.

**Scope.** The translation example in [the obstruction
note](ellipse-obstruction.md) explains why the restriction on
squared lengths matters. The ellipse example there also
shows why (2) is needed even for unequal lengths. This result
controls lists after the pivots are supplied. It does not
supply the pivots or prove the unrestricted rainbow estimate.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
