# Two fixed pivots and unique recovery from radius ties

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points, no three collinear and
no four concyclic. Write $Q(v)=v\cdot v$, also over the complex
numbers, and put
$$
 F_z(a,b)=\frac{Q(a-z)Q(b-z)Q(a-b)}{\det(a-z,b-z)^2}.
$$
For real triangles this is $4R(zab)^2$. Unless we explicitly clear
denominators, all determinants in the denominators must be nonzero.
Let $\mu_D$ be the maximum number of points of $P$ on the zero set
of a nonzero real plane polynomial of degree at most $D$. Complex
polynomials satisfy the same bound, by taking a nonzero real or
imaginary coefficient part.

**Theorem 1 (two fixed pivots).** There is an absolute $D$ such
that for any real $x$ and any $y\in\mathbb C^2$ distinct from $x$,
the multiplicities $k(r,s)$ of the signatures
$(F_x(a,b),F_y(a,b))$ of unordered bases in $P$ satisfy
$$
                \sum_{r,s} k(r,s)^2\ll n^{8/3}+n^2\mu_D .       \tag{1}
$$
Neither pivot needs to belong to $P$. The sum includes $r=s$.

**Theorem 2 (one marked point on each side).** Fix real $X,Y$.
Take $M$ distinct records $(ab,cd)$, ordered pairs of unordered
bases on four distinct points of $P$, all satisfying
$$
                       F_X(a,b)=F_Y(c,d).                     \tag{2}
$$
If $M>C(n^{8/3}+n^2\mu_D)$ for a sufficiently large absolute $C$,
then $(X,Y)$ is the **unique complex solution**, even to the
cleared equations. There are $\gg M/n^2$ certificates using
pairwise disjoint sets of prescribed vertices. Each certificate
consists of five records on 20 distinct prescribed points and
already has that unique solution. In particular the four unknown
coordinates belong to the field generated over $\mathbb Q$ by
those 20 points.

For [the family of ties in all-fibers](all-fibers.md), the hypothesis
$\alpha(P)\le n^{1/4+1/10000}$ implies $\mu_D\le n^{0.746}$ for
sufficiently large $n$. Thus $n^{2.748}$ records suffice for
unique recovery in this direction, with $\gg n^{0.748}$
disjoint certificates. This strengthens the finite recovery of
[one-mark-fiber](one-mark-fiber.md) in the indicated range.

## 1. Exceptional sets and equal entries

All degrees and dimensions used below are bounded absolutely.
We take $D$ large enough for the finitely many bounds, including
those arising from projections, and write $\mu=\mu_D$. A nonzero
polynomial of bounded degree on $j$ plane variables has at most
$O(n^{j-1}\mu)$ zeros on $P^j$. Indeed expand it in the last
variable, apply induction to one nonzero coefficient, and apply
the definition of $\mu$ on each remaining fiber.

Given a real pivot $x$, an anchor $a\in P$ with $a\ne x$ and a positive
value $r$, at most two circles pass through $x,a$ with squared
diameter $r$. Each contains at most two further points of $P$
when $a\in P$. Thus $F_x(a,b)=r$ has at most four choices of
$b\in P$ even for exterior pivots. In particular each first entry
occurs on $O(n)$ bases. A plane line through two distinct complex
points contains at most two points of $P$, since three real points
of $P$ are affinely independent also over $\mathbb C$.

For distinct $x,y$ as in Theorem 1, just $O(n\mu)$ bases satisfy
$F_x(a,b)=F_y(a,b)$. Exclude $O(1)$ choices of $a$ on the
complex line through $x,y$. For each other eligible $a$ the
rational functions of $b$ differ. The first has a pole along
the real line $xa$ and the second has no pole there. The cleared
difference is a nonzero polynomial of bounded degree, giving the
claim. Consequently the part of (1) with equal entries costs
$O(n^2\mu)$.

## 2. The real incidence problem

Suppose first that both pivots are real. By an orientation-preserving
similarity take $x=(0,0)$ and $y=(1,0)$. This affects neither
multiplicities nor $\mu$. Count ordered quadruples of endpoints
by incidences of $p=(a,c)$ and $q=(b,d)$ in $P^2$ with
$$
       F_x(a,b)=F_x(c,d),\qquad F_y(a,b)=F_y(c,d).             \tag{3}
$$
We now require the two entries to differ. For each $q$ let
$Z_q$ be the locus of $p$ given by (3), with these open conditions
and the determinant conditions. When testing whether $p$ is
isolated in $Z_q\cap Z_{q'}$, use the complex loci. Only real
incidences are counted. The equations are symmetric in $p,q$.

Write $D_z=Q(a-z)$ and $E_z=Q(c-z)$ for $z=x,y$. Discard the
cases $D_z=E_z$ for either $z$. Each costs $O(n^2)$, since
fixing $a$ leaves at most three choices of $c$ on a circle,
$b$ is free and then $d$ has at most four choices. This also
removes $a=c$. We will show the following statement.

**Lemma.** After discarding $O(n^2\mu)$ further incidences, for
each remaining $(p,q)$ at most $O(1)$ real $q'$ satisfy
$p\in Z_{q'}$ with $p$ nonisolated in $Z_q\cap Z_{q'}$.

Here is the count from the lemma. Use the actual-point partition
of [paired-pivots §3](../paired-pivots.md#3-a-partition-for-two-simultaneous-entries)
on each factor of the $q$ space at degree $K=\lceil n^{1/3}\rceil$.
The $O(K^4)$ products have capacity $O(n^2/K^4)$ each. For fixed
$p$ the eligible $q$ visit $O(K^2)$ products. Indeed on fixing
$b$, the two radii prescribed for $x,c,d$ and $y,c,d$ differ,
so the two circles chosen from the respective pencils cannot
coincide. There are at most eight choices of $d$ in the real
plane. The other projection has the same bound. Inverting the
product of the determinants and the cleared difference of the
two entries by a single auxiliary variable thus gives a
bounded-degree real algebraic set of dimension at most two with
bounded projection fibers. These are precisely the hypotheses
used for the product bound there, including the wall pieces.
In more detail the sign components for the two walls and their
squared gradient norms cost $O(K^2)$ by Barone–Basu. Singular
wall points and cuts along smooth arcs have only $O(K^2)$
preimages in all, and removal of each cut preimage produces
at most 16 components by the one-sided projection argument there.

Let $I$ be the remaining incidence count. Sum over $p$ and
products the squares of the numbers of incident $q$ in the
product. Nonisolated triples $(p,q,q')$ contribute $O(I)$ by
the lemma. For isolated intersections there are $O(1)$ choices
of $p$ per ordered $q,q'$ by affine Bézout in four variables.
Indeed the determinants and the difference condition hold on
an open neighborhood of $p$, so isolation persists for the
cleared equations there. The number of ordered $q,q'$ in
common products is $O(n^4/K^4)$. Cauchy–Schwarz gives
$$
                 I^2\ll n^2K^2(I+n^4/K^4),
$$
hence $I\ll n^{8/3}$. This proves (1) in the real case subject
to the lemma.

## 3. Two independent center parameters

Let $J$ be counterclockwise rotation by a right angle, so
$(Ju)\cdot v=\det(u,v)$. At a fixed $p=(a,c)$, write twice
the circumcenters on the two sides at pivot $z$ as
$$
           a+z+u_z J(a-z),\qquad c+z+v_z J(c-z).
$$
The equality of squared diameters is
$$
                    D_z(1+u_z^2)=E_z(1+v_z^2).               \tag{4}
$$
For $D_z E_z(D_z-E_z)\ne0$ this is a smooth projective conic
after homogenization, since all three diagonal entries of the
homogeneous form are nonzero. With $\mathrm i^2=-1$ take
$\tau=(v_z-\mathrm i)/(u_z-\mathrm i)$, and define
$$
 \begin{aligned}
 T_z(\tau)&=D_z-E_z\tau^2,\\
 U_z(\tau)&=\mathrm i(-D_z+2E_z\tau-E_z\tau^2),\\
 V_z(\tau)&=\mathrm i(D_z-2D_z\tau+E_z\tau^2).
 \end{aligned}                                               \tag{5}
$$
Then $u_z=U_z/T_z$, $v_z=V_z/T_z$. In fact after canceling
$u_z-\mathrm i$ the equation is $T_z u_z=U_z$.
A simultaneous zero of $T_z,U_z$ would force
$D_z=E_z\tau=E_z\tau^2$, which is excluded. Thus every real
pair in (4) has a finite parameter with $T_z\ne0$.

Use independent parameters $h,k$ at $x,y$. Write
$T,U,V$ for (5) at $x,h$. On the first side put
$$
 \begin{gathered}
 P_1=a-x,\quad P_2=a-y,\quad \nu=u_y=U_y(k)/T_y(k),\\
 W=J\big(T(x-y)+U JP_1-T\nu JP_2\big),\qquad
 L=-W\cdot(P_2-\nu JP_2).
 \end{gathered}                                               \tag{6}
$$
On the second side replace $a,U,\nu$ by $c,V,v_y$, denoting
the results by $\widetilde W,R$ in place of $W,L$. For a real
incidence with distinct entries the circles through $a$ have
different radii and share a point, so their centers are distinct.
The vector $W$ is $T$ times the rotation of the difference
of their doubled centers. In particular $Q(W)\ne0$ even though
$T$ may be complex. The common chord is parallel to $W$.
Substituting in the second circle equation and taking the other
intersection gives
$$
        b-a=\frac{LW}{Q(W)},\qquad
        d-c=\frac{R\widetilde W}{Q(\widetilde W)} .           \tag{7}
$$
Indeed $m=b-a$ satisfies $Q(m)+m\cdot(P_2-\nu JP_2)=0$.
In particular $LR\ne0$. All these arguments apply to a second
real $q'$ through $p$ as well.

Use $h_0,k_0$ for the parameters of $q$ and $h,k$ for those
of $q'$. Every real incidence under consideration is obtained
by the rational formulas (5)–(7) from the six scalar parameters
$(a,c,h_0,k_0)$. Thus **any proper polynomial exception** in
these six parameters costs $O(n^2\mu)$ incidences. In detail
its zero set has complex dimension at most five. The closure
of its rational image in $(a,c,b)$ has dimension at most five
and bounded degree. To see the uniform degree bound, use the
graph equations of (5)–(7) with denominators inverted, apply
Bézout and the degree bound for linear projections, and enclose
the projected components in a bounded-degree hypersurface.
For a component of dimension $j$ one may first project generically
to $j+1$ coordinates and pull back the resulting equation.
Now apply §1 on $P^3$ and the four choices of $d$. This argument
only needs the displayed chart to cover all actual incidences.
No assertion about components introduced by clearing denominators
outside the chart is needed.

## 4. Two derivative tests for a common curve

For each of (3) take half the difference of the logarithms
of its two sides, and do the same for $q'$. These four analytic
equations near $p$ have the same zero germ as the original ones,
using local branches with equal values at equal arguments.
Only $a,c$ vary in these derivatives. In particular $b,d$
and the two entries of $q'$ are fixed endpoints. The parameters
in §3 specify the evaluation point and are never differentiated.

For the first side of $q'$ let $(P,\sigma)$ be $(P_1,U/T)$
or $(P_2,\nu)$. The first and second directional derivatives
of $\tfrac12\log F_z(a,b')$ at $a$ in direction $Z$ are
$$
 \begin{aligned}
 g(Z)={}&\frac{P\cdot Z}{Q(P)}-\sigma\frac{\det(Z,W)}{L},\\
 H(Z)={}&\frac{Q(Z)}{Q(P)}-2\left(\frac{P\cdot Z}{Q(P)}\right)^2\\
   &+\frac{(1+\sigma^2)\det(Z,W)^2
                  -2\sigma\det(Z,W)(Z\cdot W)}{L^2}.
 \end{aligned}                                               \tag{8}
$$
Here $b'$ is the first endpoint in $q'$. For example, with
$m=b'-a$ the circle equation gives
$P\cdot m+Q(m)=\sigma\det(P,m)$. Hence
$$
 \frac{\det(Z,P+m)}{\det(P,m)}
   =\frac{\sigma\det(Z,m)-Z\cdot m}{Q(m)}
   =\frac{\sigma\det(Z,W)-Z\cdot W}{L}.
$$
The first derivative is $P\cdot Z/Q(P)-m\cdot Z/Q(m)$ minus
this expression. For the second derivative add its square to
$$
       Q(Z)\left(\frac1{Q(P)}+\frac1{Q(m)}\right)
       -2\left(\frac{P\cdot Z}{Q(P)}\right)^2
       -2\left(\frac{m\cdot Z}{Q(m)}\right)^2.
$$
This gives (8) by the dot and determinant identity. Use the same
formulas on the second side with the replacements from §3 and
subtract, on the two separate pairs of variables. For $q$ use
$h_0,k_0$ throughout, indicating quantities by subscript $0$.

Order the four equations by $(q,x),(q,y),(q',x),(q',y)$ and
the variables by the Cartesian coordinates of $a$ then $c$.
Let $g_j,H_j$ now denote the first and second derivatives of
these **differences**. Put
$$
 (\lambda_1,\lambda_2,\lambda_3,\lambda_4)
      =(T_0 L_0 R_0,L_0 R_0,T L R,L R).
$$
Let $M$ have rows $\lambda_j g_j$ and set
$\mathcal H_j(v)=\lambda_j^2 H_j(v)$. The multipliers are
nonzero constants for the derivatives at an actual incidence.
Define
$$
 \begin{gathered}
 A=\det M,\qquad v_j=\operatorname{cof}_{4j}(M),\qquad
 w_j=\operatorname{cof}_{j1}(M),\\
 B=TLR\left(\frac{w_1\mathcal H_1(v)}{T_0 L_0R_0}
                +\frac{w_2\mathcal H_2(v)}{L_0R_0}\right)
                 +w_3\mathcal H_3(v)+T w_4\mathcal H_4(v).
 \end{gathered}                                               \tag{9}
$$
Here $\operatorname{cof}_{ij}$ includes the sign $(-1)^{i+j}$.

If $p$ is nonisolated in the intersection then $A=B=0$.
Indeed a full rank Jacobian gives isolation. With rank below
three all cofactors vanish. At rank three, $v$ and $w$ are
right and left kernel vectors, respectively, and the conclusion
is automatic if $v=0$. Otherwise the first three equations cut
out a smooth complex analytic curve through $p$ by the implicit
function theorem. The fourth vanishes on its germ by the
one-variable identity theorem. Parametrize the germ with
velocity $v$ at $p$. Twice differentiating the equations
multiplied by the fixed $\lambda_j$ and applying $w$ cancels
the acceleration, leaving
$\sum_j w_j\mathcal H_j(v)/\lambda_j=0$. Multiplication by
$TLR$ gives exactly (9).

## 5. A nonzero resultant

Treat $h$ as a polynomial variable, holding $a,c,h_0,k_0,k$
fixed as indeterminates. In particular $T_y(k)$ is in the
coefficient field. The entries of $W,\widetilde W,L,R$ have
degree at most two in $h$. By (8) the row degrees of $M$
are bounded by $0,0,6,4$, so $\deg A\le10$. Moreover
$$
                             A_*=A/(LR)                        \tag{10}
$$
is a polynomial of degree at most six. For divisibility,
expand the determinant using the last two rows. Each first-side
block in these rows has a factor $R$ and each second-side block
a factor $L$. A minor using one column of each block therefore
has factor $LR$. In a minor entirely in the first block, after
removing $R$ from each row, the two rows modulo $L$ are
$U JW$ and $\nu JW$ by (8), so their determinant is a multiple
of $L$. The second block is symmetric. Both $L$ and $R$ have
degree two over the coefficient field, also seen in the
specialization below. The divisibility just proved holds
before specializing, by expansion without any division by
leading coefficients.

The vector $v$ has degree at most six and the four $w_j$ have
degrees at most $10,10,4,6$. Before inserting $v$, the coefficients
of the quadratic forms $\mathcal H_j$ have degrees at most
$0,0,12,8$ by (8). Thus $B$ has degree at most 28.
The following specialization gives a nonzero resultant of
$A_*,B$ in $h$ at the full degree bounds $6,28$.

Reduce modulo the prime 1009 with $\mathrm i=469$, whose
square is $-1$ in this field, and set
$$
        a=(2,3),\quad c=(5,7),\quad h_0=3,\quad k_0=5,\quad k=8.
$$
All coefficient denominators are nonzero. In particular
$T_0,L_0,R_0$ are $356,443,795$ and $T_y(5),T_y(8)$ are
$403,895$. The monic forms of $A_*,B$, in increasing order
of powers of $h$, are

~~~text
662 333 901 951 591 232 1
625 351 667 163 902 959 450 620 348 424 437 658 587 182 720
608 224 309 967 385 418 175 718 948 952 649 696 74 1
~~~

The Euclidean algorithm starting with $B,A_*$ has successive
divisor degrees $6,5,4,3,2,1,0$. The exact calculation is in
[experiments/two_pivot_jets.py](../experiments/two_pivot_jets.py).
It evaluates (5)–(9) at $h=0,\ldots,35$, interpolates
$A,B,L,R$ at the indicated degree bounds, checks all values,
divides out $LR$, and computes the gcd. At the unprimed
parameters it also checks (8) against direct differentiation.
Run it with `python3 -B -O experiments/two_pivot_jets.py`.
The computation uses only arithmetic in the prime field. As
the resultant is a polynomial in the coefficients and these
specializations have the full degrees, the nonzero reduction
proves nonvanishing in characteristic zero.

More explicitly, clear coefficient denominators in $A_*,B$
using only factors nonzero on actual incidences, as is possible
by (8) and the minor expansion in (10). The resultant is then
a nonzero polynomial in $a,c,h_0,k_0,k$. Exclude the zero
set of one nonzero coefficient in $k$, a proper polynomial
exception in the six parameters of §3. For each remaining
$(p,q)$ only $O(1)$ values of $k$ can give a common root in
$h$, since the resultant must vanish at such a value, even
if the specialized degrees drop. We used $LR\ne0$ on actual
incidences to pass from $A$ to $A_*$.

Apply the same argument with the roles of the pivots interchanged,
using the half-turn $z\mapsto y-z$ to normalize them again.
This takes the six parameters to
$(y-a,y-c,k_0,h_0)$ since it preserves $J$ and the center
offsets. The additional exception is again proper by this
invertible change of variables. It gives $O(1)$ possibilities
for $h$ independently, covering even fibers where the first
pair of polynomials vanishes identically in $h$. Each resulting
$(h,k)$ yields at most one $q'$ by (7). The exception count
of §3 proves the lemma and completes (1) for real pivots.

## 6. A nonreal second pivot

If $y$ is nonreal, equal signatures on real bases give three
simultaneous equalities at the distinct pivots
$z_1=x,z_2=y,z_3=\overline y$. We give the adaptation of
[three-pivot-refinement §1](../three-pivot-refinement.md#1-the-endpoint-polynomial-and-the-second-family)
because the pivots here may be complex and collinear.
Write $D_i=Q(a-z_i)$ and $E_i=Q(c-z_i)$. Discard the pairs
$a,c$ for which
$$
 D_iE_i=0,\quad D_i=E_i,\quad E_i=E_j,\quad\text{or}\quad
 \det(z_i-c,z_j-c)=0
$$
for some applicable indices, with $i\ne j$ in the last two
tests. These are $O(n)$ pairs. The zero norm test fixes one
of the two isotropic coordinates, each injective on real points.
For $D_i=E_i$ with $a$ fixed the real part of the equation
places $c$ on a real circle, a point, or the empty set. The
last two tests are nontrivial complex affine linear equations
in $c$. The discarded pairs cost $O(n^2)$ by the first real
entry.

Fix a remaining $a,c$ and treat $b$ as variable. Put
$$
 G_i=F_{z_i}(a,b),\quad L_i=\det(a-z_i,b-z_i),\quad
 U_i=(b-a)\cdot(b-z_i),\quad \chi_i^2=E_i/D_i-1.
$$
Over the rational function field in the coordinates of $b$,
$$
 \frac{G_i}{E_i}-1
   =\frac{D_i}{E_i L_i^2}(U_i+\chi_i L_i)(U_i-\chi_i L_i).
$$
The two monic circle equations on the right are distinct
since $\chi_i\ne0$. Completing the square gives squared radius
$D_i(1+\chi_i^2)/4=E_i/4\ne0$, so they are irreducible over
$\mathbb C$. The factors for different indices are distinct
by the different squared radii. Thus the three square classes
are independent by their orders at these factors.

If a matching $d$ exists, twice the centers through $z_i,c,d$
take the form $2c+w_i$ with
$$
       w_i=z_i-c+t_iJ(z_i-c),\qquad t_i^2=G_i/E_i-1.
$$
The centers lie on the perpendicular bisector of $cd$, so the
three vectors $w_i$ have collinear tips. Hence
$$
       \det(w_1,w_2)+\det(w_2,w_3)+\det(w_3,w_1)=0.            \tag{11}
$$
In the function field with the three roots adjoined the left
side is nonzero for every sign choice. Indeed the squarefree
monomials in the roots are linearly independent, and the
coefficient of $t_1t_2$ is $\det(z_1-c,z_2-c)\ne0$.
This uses no noncollinearity of the three pivots. Multiplying
over the eight sign choices and clearing the denominators gives
a nonzero polynomial of bounded degree in $b$ that vanishes
for every actual match, including repeated roots. Its only
variable denominators before clearing are powers of the $L_i$,
nonzero for all these matches. This gives at most $\mu$ choices
of $b$ and then at most four of $d$ at the real pivot. Theorem 1
follows.

## 7. Unique recovery and certificates

For an alternative complex ordered pair $(X',Y')\ne(X,Y)$
we bound the number of records of (2) satisfying the cleared
equation at $(X',Y')$. First, for any fixed $X'$ at most
$O(n)$ bases $ab$ have zero determinant there. For each
$a\ne X'$ this places $b$ on one line through $a$, and if
$a=X'$ all $b$ together cost $O(n)$. Each such base occurs
in $O(n)$ records by the fixed real pivot $Y$. The same
holds for $Y'$, so these exceptions cost $O(n^2)$ in all.

If both pivots change, the remaining records match signatures
at $(X,X')$ and $(Y,Y')$ entry by entry. Cauchy–Schwarz on
this common signature space and Theorem 1 give
$O(n^{8/3}+n^2\mu)$ records. If just one changes, its own
base must give equal entries at the two different pivots.
By §1 there are $O(n\mu)$ such bases and each allows $O(n)$
partners. Thus **every** alternative point satisfies at most
$O(n^{8/3}+n^2\mu)$ cleared equations from the records.

To select one certificate, start with the whole complex affine
four-space of unknown pivots and successively impose cleared
equations. At each step the sum of degrees of all irreducible
components is at most $6^4$ by affine Bézout, since each equation
has degree at most six. For each component other than the
singleton true pair choose one alternative point on it. By the
uniform bound just proved, if $C$ in Theorem 2 is sufficiently
large, fewer than $M/4$ records satisfy the equation at any
of the selected points in total. Choose one of the other
records. It cuts all positive-dimensional components properly
and removes every false isolated point. The true pair persists
throughout. After four cuts only isolated points remain, and
the fifth leaves only the true pair. This works also if some
steps are redundant.

Each prescribed vertex can be forbidden at a cost of $O(n^2)$
records, since it has at most $n$ partners in its own base and
then there are $O(n)$ opposite bases. Forbid all vertices used
earlier, including within the current certificate. This costs
at most $M/4$ at every step up to $c M/n^2$ certificates for
a small enough absolute $c$ and large enough $C$. Thus the
selection can be made with the required disjointness.
Each certificate consists of equations over the field of
its prescribed coordinates. Every automorphism of $\mathbb C$
fixing this field fixes the unique solution. A transcendental
coordinate could be moved by extending it to a transcendence
basis, and a nontrivial algebraic conjugate could be realized
by an automorphism in characteristic zero. All four coordinates
therefore lie in that field.

Finally, on $m$ points of a curve of degree at most the fixed
$D$, [curve-threshold](../curve-threshold.md) gives
$\alpha(P)\ge m^{47/140-o(1)}$. Since
$0.746\cdot47/140>1/4+1/10000$, the small-rainbow assumption
in [all-fibers](all-fibers.md) gives $\mu_D\le n^{0.746}$ for
large $n$. Then (1) costs $O(n^{2.746})$ and Theorem 2 applies
to each pivot pair there. This is a local recovery statement.
It does not supply starting coordinates or give uniqueness for
the reverse problem of recovering both bases from pivot pairs.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
