# Exceptional triples of pivots on one endpoint curve

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points with no three collinear and
no four concyclic. For three distinct pivots $X=(x,y,z)$ from $P$,
the signature of a base $\{a,b\}\subset P\setminus X$ is
$$
       (4R(xab)^2,4R(yab)^2,4R(zab)^2).
$$
Write $k_X(\rho)$ for the number of bases of signature $\rho$.
The entries of $\rho$ may repeat.

**Theorem.** For every $\epsilon>0$ one may retain
$\gg_\epsilon n^{125/149-\epsilon}$ points so that simultaneously
at every triple of retained pivots each such signature occurs on
at most $O_\epsilon(1)$ retained bases.

The main step is a uniform restriction on the pivots when **one**
endpoint ranges on a prescribed curve. It uses a specialization
of the type in [the two-pivot excess bound](../exterior-tail.md).
The other endpoint need not be restricted to a prescribed curve.
The selection conclusion concerns simultaneous agreements at three
pivots. It leaves the general rainbow threshold open.

## 1. One fixed curve

Call a plane curve eligible if it is absolutely irreducible, defined
over the reals, has a real arc and is neither a line nor a circle.
Use isotropic coordinates $(Z,W)=(X_1+\mathrm i X_2,X_1-\mathrm i X_2)$,
so a real point is $(p,\bar p)$. Identify it with $p$ when taking
differences and distances. For a pivot $x=(p,q)$, $q=\bar p$, put
$$
 A=Z_a-p,\quad B=W_a-q,\quad U=Z_b-p,\quad V=W_b-q,\qquad
 G_x=\frac{-4ABUV(A-U)(B-V)}{(AV-BU)^2}.                 \tag{1}
$$
This is $4R(xab)^2$ at a real base. All rational maps are taken
where their displayed denominators are nonzero.

**Lemma.** Fix an eligible curve $C$ of degree at most $D$. There
are only $O_D(1)$ ordered triples of noncollinear real pivots
$(x,y,z)$ for which a complex irreducible algebraic curve $\Xi$
of ordered pairs $(a,b)$ has the following properties.

* The first projection of $\Xi$ is dense in $C$ in the Zariski
  topology.
* On $\Xi$ the three functions $G_i$, $i=x,y,z$, are defined
  generically and have positive constant values $\rho_i$.

Count an ordered triple once if any such constants and curve exist.
We prove the lemma in §§2–4.

The equation of $C$ has equal degrees in $Z$ and $W$ by real
conjugation. This common degree is at least two, since bidegree
at most $(1,1)$ with a real arc gives a line or circle. Call a
real pivot $x$ good if the leading coefficient in $W$ and the
discriminant in $W$ of the equation of $C$ are nonzero at $Z=p$.
There are only $O_D(1)$ bad pivots by separability and the
injectivity of the first coordinate on the real plane.

## 2. A specialization at a good pivot

Let $x=(p,q)$ be good. For **each** $(p,w)\in C$ with $w\ne q$
choose a point above it on the smooth projective model of $\Xi$.
This is possible because the induced map to the smooth projective
model of $C$ is nonconstant and hence surjective, and $(p,w)$ is
smooth. Use orders $\nu$ of meromorphic functions at this point.
Then $A\to0$, $B=w-q+O(A)$ and $w-q\ne0$. All factors in the
numerator of (1) are nonzero in the function field.

### A finite limit of the second endpoint

If $U,V$ stay finite, $U\to0$ is necessary, since otherwise the
denominator in (1) has a nonzero limit and the numerator tends to
zero. If $b$ tends to a point different from $(p,w)$, then $G_y$
tends to zero. Indeed $Z_a-Z_b\to0$, and the limiting line through
the two different endpoints is $Z=p$, which misses $y$.

Suppose instead $b\to(p,w)$. Write $\Delta=A-U$, $\Delta'=B-V$.
If $\nu(\Delta)\le\nu(\Delta')$, then
$$
       AV-BU=B\Delta-A\Delta'
$$
has order exactly $\nu(\Delta)$. Thus $G_x$ has order
$\nu(A)+\nu(U)+\nu(\Delta')-\nu(\Delta)>0$, impossible.
If $\nu(\Delta)>\nu(\Delta')$, use the same determinant for
$y=(r,s)$ with $A_y=Z_a-r$ and $B_y=W_a-s$. Here $A_y$ tends
to $p-r\ne0$, so $B_y\Delta-A_y\Delta'$ has order exactly
$\nu(\Delta')$. The four individual endpoint factors for $y$
are finite. Consequently $G_y$ has order at least
$\nu(\Delta)-\nu(\Delta')>0$, also impossible. This argument
does not require any information on the branch followed by $b$.

### A pole of the first coordinate

If $U$ has a pole and $V$ stays finite, divide both numerator and
denominator of (1) by $U^2$. The denominator has a nonzero limit
and the numerator tends to zero. If both $U,V$ have poles, let
$(r,s)$ denote either of the other pivots and add its subscript
to the four factors in (1). For example at $y$ we have
$$
 G_y=-4A_y B_y\frac{(A_y/U_y-1)(B_y/V_y-1)}
                         {(A_y/U_y-B_y/V_y)^2}.
$$
The denominator tends to zero, forcing $w=s$ for the numerator
to tend to zero. This cannot hold for both other pivots.

### A pole of the second coordinate only

We are left with $v=1/W_b\to0$, $Z_b=t+\xi$ with $\xi\to0$.
For another pivot $y=(r,s)$, set $U_y=t-r+\xi$. We have
$$
 G_y=\frac{4 A_y B_y U_y(A_y-U_y)(1-sv)(1-(s+B_y)v)}
                    {(A_y(1-sv)-B_yU_yv)^2}.
$$
Its denominator has nonzero limit. Hence
$$
                \rho_y=\frac{4(w-s)(t-r)(p-t)}{p-r}.        \tag{2}
$$
In particular $t\ne p,r$ and $w\ne s$. This applies to each of
the other pivots.

### The square classes on the first curve

We use the [center identity](../pivot-signatures.md#2-a-curve-of-endpoints-for-three-prescribed-entries)
over $L=\mathbb C(C)$, viewed as a subfield of $\mathbb C(\Xi)$
by the first projection. Put
$$
 D_i=(Z_a-i)(W_a-\bar i),\qquad \chi_i=(\rho_i-D_i)/D_i
                      \qquad (i=x,y,z).
$$
Every $D_i$ is nonconstant since $C$ is eligible. In ordinary
Cartesian coordinates extended over $\mathbb C$, let $J$ be the
quarter turn and $u_i=i-a$. Twice the displacement from $a$ to
the center through $a,b,i$ is
$v_i=u_i+\omega_i Ju_i$ with $\omega_i^2=\chi_i$. Indeed the
center lies on the perpendicular bisector of $a,i$, and its
squared distance to $a$ is $\rho_i/4$. The centers are collinear
on the perpendicular bisector of $a,b$, giving
$$
             \sum_{\rm cyc}\det(v_i,v_j)=0 .                \tag{3}
$$
The expansion has nonzero constant term $\det(y-x,z-x)$,
linear terms in the $\omega_i$ and terms in $\omega_i\omega_j$
for distinct indices.

No class $[\chi_i]$ in $L^*/L^{*2}$ can be outside the subgroup
generated by the other two. Otherwise a field automorphism of
the multiquadratic extension generated by the three roots over
$L$ reverses just the sign of $\omega_i$. The two unchanged
centers cannot coincide. A common center at prescribed distances
from two distinct real pivots would be one of at most two constant
points, putting $a$ on a fixed circle. The two choices of center
at $i$ are distinct and span the perpendicular bisector of $a,i$.
By (3) both unchanged centers would lie on this line. Either of
them would be at a fixed distance from both its own pivot and
$i$, again making it constant and putting $a$ on a fixed circle.
These circle arguments apply over the complex numbers since two
distinct real pivots have nonisotropic difference.

Now take orders on $C$ itself at $a_0=(p,w)$. The function
$Z_a-p$ is a local parameter by goodness, so $\chi_x$ has a
simple pole. At least one of $\chi_y,\chi_z$ has odd order
there by the subgroup condition. By (2) both $D_y,D_z$ are
finite and nonzero there. Thus for one of the other pivots,
say $y=(r,s)$, we have $D_y(a_0)=\rho_y$. By (2) this gives
$(p-r)^2=4(t-r)(p-t)$, equivalently $(p+r-2t)^2=0$.
Precisely one of the other pivots equals $2t-p$. Draw an arrow
from $x$ to this pivot.

For $x\to y$ the class $[\chi_z]$ is trivial. Indeed
$\chi_x,\chi_y$ have odd order at $a_0$ and $\chi_z$ is a unit.
If $[\chi_z]$ were nontrivial it would differ from both other
classes. If those two agreed, the subgroup condition at $z$
would fail. If they differed, all three classes would be
nontrivial and distinct, so the constant term of (3) could
not cancel. Here terms in distinct square classes are linearly
independent over $L$, by the squarefree monomial basis obtained
from a basis of the subgroup of square classes.

## 3. Restrictions on the arrows

Suppose $x$ points to $y$. Thus $t=(x+y)/2$ in complex notation.
Write $d=x-y$, $e=z-y$. By (2) applied twice,
$$
    w=\bar y+\frac{\rho_y}{d}
     =\bar z+\frac{\rho_z(e-d)}{d(2e-d)} .                   \tag{4}
$$
In particular $\rho_y=d\bar e+\rho_z(e-d)/(2e-d)$. As
$\operatorname{Im}(d\bar e)\ne0$ and
$$
 \operatorname{Im}\frac{e-d}{2e-d}
       =-\frac{\operatorname{Im}(d\bar e)}{|2e-d|^2},
$$
reality of the levels forces
$$
   \rho_z=|2e-d|^2,\qquad
   \rho_y=|e|^2+|e-d|^2,\qquad
   \rho_z=2\rho_y-|x-y|^2.                                  \tag{5}
$$

For $x\to y$, the classes of $\chi_x,\chi_y$ are nontrivial and
the class of $\chi_z$ is trivial by §2. Hence $x$ cannot point
to $z$ for any other choice of $(p,w)$ or its lift. By (4) all
$w\ne q$ in the fiber over $p$ must therefore be the same.
Since the fiber has at least two distinct points, $C$ has
bidegree $(2,2)$ and $x\in C$.

Moreover $z$ must be bad, since every good pivot has a simple
pole of its radicand on $C$. If $y$ is good, its only possible
target is $x$, again by the square classes. Thus either a
single good pivot points to a bad one, or two good pivots point
to each other. Triples of three bad pivots already have bounded
count.

## 4. Counting the possible pivots

Assume an arrow $x\to y$. Fix the bad pivot $z$ and translate
it to the origin. Translation preserves bidegree and the fiber
condition. By §2 the function
$(K-ZW)/(ZW)$ is a square on $C$, where $K=\rho_z>0$.
There are only $O_D(1)$ possible $K$. Indeed on the smooth
projective model of $C$ the nonconstant function $ZW$ has
bounded degree by Bézout. For any regular value $K>0$ each
point above $K$ would give a simple zero of the alleged square.
The number of branch values is bounded in terms of $D$ by
Riemann–Hurwitz and the plane curve genus bound.

If $y$ is bad, fix it as well. Then (5) puts $x$ on the circle
$|x+y|^2=K$. We already know $x\in C$, so Bézout gives only
$O_D(1)$ choices for $x$.

If $y$ is good we have a two-cycle. In particular $\rho_x=\rho_y$
by the middle identity of (5). For each fixed $K$, write
$w_x,w_y$ for the other roots above $x,y$. The translated curve has bidegree $(2,2)$, and (4)–(5)
give
$$
   |x+y|^2=K,\qquad
   (x-y)(w_x-\bar y)=(y-x)(w_y-\bar x)=|x|^2+|y|^2.
$$
The [two-cycle lemma](two-cycle.md) gives only boundedly many
pairs $x,y$ of good real points of $C$ satisfying these conditions.
Together with the bounded number of all-bad triples this proves
the lemma.

## 5. A joint tail over all pivot triples

Fix $\delta>0$ and take $T\ge n^\delta$. Let $N(T)$ count
**all** choices of an ordered pivot triple $X$ and a signature
$\rho$ such that $k_X(\rho)\ge T$. Write $H_j=\sum_{i=1}^j 1/i$
and let $\lesssim$ allow a factor $n^\eta$ for each fixed $\eta>0$.
We claim that
$$
          N(T)\lesssim\sum_{j=1}^9 n^j T^{-jH_j}.              \tag{6}
$$

For each such choice use the
[endpoint polynomial](../three-pivot-refinement.md#1-the-endpoint-polynomial-and-the-second-family)
of degree at most 32. It is nonzero and both endpoints of every
base lie on its zero set. Apart from $O(1)$ input points all
these points lie on eligible factors. Indeed lines and circles
have bounded population. A factor not defined over the reals
meets its conjugate in only boundedly many points. A real factor
without a real arc has only singular real points. Here the
factorization is over the complex numbers.

Each endpoint has at most two partners, since that endpoint
and $x$ admit at most two circles of the first radius, each
with room for at most one more input point. Consequently some
eligible factor $C$ contains $\gg T$ distinct first endpoints
after ordering the bases. Some eligible factor $E$ contains the
corresponding second endpoints on $\gg T$ such bases.

On $C\times E$ impose the three level equations with the
denominators inverted. This algebraic set has bounded degree
in fixed dimension. No level is identically satisfied on the
product. Indeed at a generic real first endpoint on $C$, a
fixed positive level at $x$ would put the real arc of $E$ on
a union of at most two circles. Hence there are only curve and
point components. There are $O(1)$ of them by Bézout, counting
the isolated points as well. A curve component constant in the
first endpoint accounts for at most two actual bases by the
same circle argument. For sufficiently large $n$ there must
therefore be a curve projecting densely onto $C$. Its closure
after forgetting the inverse variable gives $\Xi$ of §1.
For each such $C$ the lemma gives $O(1)$ pivot triples.
For a fixed triple the [multiplicity lemma](../pivot-signatures.md#3-multiplicity-of-the-endpoint-curves)
allows only $O(1)$ positive level triples whose endpoint
polynomial contains $C$. Thus every selected $C$ accounts for
only $O(1)$ of the choices counted by $N(T)$.

For each exact degree their coefficient vectors lie on a
complex variety of bounded degree and dimension at most nine.
Indeed the endpoint polynomial depends polynomially on the six
pivot coordinates and the three levels. Stratify by nonzero
specialization degree and impose the projective product identity
between the specialization and a selected factor times its
complement, with exact degrees summing to the specialization
degree. There are finitely many projective factorizations per
parameter by unique factorization. Projection and closure give
the dimension bound, and the degree bound follows by elimination
in fixed format.

Let $W$ count distinct selected curves of one degree. We have
$W\le n^5$ by choosing a triple and a witnessing base. The
[harmonic incidence theorem](../harmonic-incidence.md) with
$s=9$ and $n$ points gives
$$
        TW\lesssim W+\sum_{j=1}^9 n^{1/H_j}W^{1-1/(jH_j)}.
$$
Absorb the first term using a loss smaller than $\delta$ and
solve for $W$. Summing over the boundedly many degrees proves
(6).

## 6. Selection

Set $T=n^{48/149}$. Then (6) gives $N(T)\lesssim n^{197/149}$.
Indeed $j-(48/149)jH_j$ is largest at $j=5$, since its
successive differences from index $j$ to $j+1$ are
$1-(48/149)(H_j+1)$.

Take $0<\epsilon<1/10$ and retain points independently with
probability $p=n^{-24/149-\epsilon}$. The expected number
of surviving pivot triples with any such frequent signature is at most
$$
              p^3 n^{197/149+o(1)}=o(np).
$$
For any signature on fewer than $T$ bases, the graph of its
bases has maximum degree at most two. If at least $3h$ bases
survive, they contain a matching of size $h$ by greedy selection.
The probability of this is at most $(Tp^2)^h=n^{-2h\epsilon}$
by a union bound over the matchings. There are at most $n^5$
realized choices of triple and signature, by choosing the triple
and one base. Choose a fixed integer $h>3/\epsilon$. The
probability of any such surviving matching tends to zero.

With probability tending to one the sample has at least $np/2$
points and at most $np/4$ surviving triples from §5, by the
binomial variance bound and Markov's inequality. Remove one point
from each of those surviving triples. No new base can be created
by a deletion. All remaining signatures have multiplicity below
$3h$, proving the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
