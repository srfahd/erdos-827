# Recovering two marked vertices from comparisons

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ be $n$ real plane points with no three collinear and no
four concyclic. A record $(ab,cd)$ is an ordered pair of unordered
bases in $P$, with four distinct endpoints. Consider the equations
$$
                    R(Xab)=R(Ycd)                              \tag{1}
$$
for $M$ distinct records, where the same two marked points $X,Y$
are unknown throughout. They need not belong to $P$. Require
each triangle in (1) to be noncollinear.

**Theorem.** There is an absolute constant $C$ such that if
$M>Cn^2$, at most $6^4=1296$ ordered pairs $(X,Y)$ satisfy (1).
The bound holds even over $\mathbb C$ for the squared equations
with nonvanishing denominators. Each solution has joint coordinate
field degree at most $1296$ over the field of the base coordinates.
A sublist of at most $210+1296$ records has exactly the same
admissible solutions.

The proof uses the zero fibers of [product rigidity, §5](../rigidity.md#5-parameter-families-and-zero-fibers).
For this count we only need one zero per ordinary endpoint.
This also permits complex curves with no real arc.

## 1. A curve of solutions

Write $Q(u)=u_1^2+u_2^2$ and $\Delta_{ab}(X)=\det(b-a,X-a)$.
The rational function
$$
        F_{ab}(X)=\frac{Q(b-a)Q(X-a)Q(X-b)}{\Delta_{ab}(X)^2}
$$
is four times the squared circumradius on a real triangle. Call a
pair admissible if all the required determinants are nonzero.
Clearing $F_{ab}(X)=F_{cd}(Y)$ gives one polynomial of total
degree at most six in four variables per record. Write $V$ for
their common complex zero set.

The sum of degrees of all irreducible components of $V$ is at
most $6^4$. Indeed start with affine four-space. On any current
irreducible piece where some equation does not vanish identically,
intersect with that equation and continue on the components.
Dimension drops at each step and Bézout increases the sum of
degrees by a factor at most six per step. Pieces already satisfying
all equations are kept. This gives a cover by closed irreducible
pieces in $V$, so it covers each component by including it as
one of the pieces.

If a positive-dimensional component meets the admissible open set,
it contains an irreducible affine curve $C_0$ of degree $D\le6^4$
meeting that set. One can cut by hyperplanes through an admissible
point, at each step choosing a hyperplane not containing the
current piece and keeping a component through the point.
On this curve each record gives an identity of rational functions.
We show that at most $O_D(n^2)$ records can do so.

## 2. Zero identities and constant projections

Use isotropic coordinates $z=u_1+i u_2$, $w=u_1-i u_2$,
so $Q(u-a)=(z-z_a)(w-w_a)$. Either coordinate determines a
real input point uniquely. If $F_{ab}(X)$ is identically zero,
one coordinate of $X$ is constant and equals the corresponding
coordinate of $a$ or $b$. Thus at most two input points can
supply such an endpoint and there are $O(n)$ possible bases.
The same holds on the other side of a zero identity. Set aside
these $O(n^2)$ records.

If one projection, say $X$, is constant, then $Y$ moves and
$F_{cd}(Y)$ is a nonzero constant $k$ for each remaining record.
In real orthonormal coordinates with $c=(-r,0)$ and $d=(r,0)$,
the equation on $Y=(p,q)$ becomes
$$
              (p^2+q^2-r^2)^2=(k-4r^2)q^2 .
$$
It factors into two possibly coincident circle equations
$p^2+q^2-r^2\pm\sqrt{k-4r^2}\,q=0$. Each is irreducible over
$\mathbb C$ since its squared radius is $k/4\ne0$. Thus the
fixed irreducible plane projection closure of $Y$ equals one
such circle and contains $c,d$. Even a complex circle of this
form has at most three points of $P$, since three noncollinear
real points determine the coefficients uniquely after normalizing
the quadratic part. This gives $O(1)$ target bases and $O(n^2)$
records. The other constant projection is symmetric.

## 3. Two moving projections

Write $(z,w)$ for the coordinates of $X$ and $(Z,W)$ for
those of $Y$. Choose the order of the source coordinates so
that $z$ is nonconstant, exchanging the coordinates of the
source anchors too if needed. Work on the smooth projective
model of $C_0$. Each nonconstant coordinate has degree at most
$D$ by a generic hyperplane section. There are $O(D)$ points
where any of the four coordinates has a pole.

**Claim.** Except for $O_D(1)$ anchors $a\in P$, there is a
point of the model with all four coordinates finite and
$$
                        z=z_a,\qquad w\ne w_a .                \tag{2}
$$

Let $G(z,w)$ be the irreducible equation of the source plane
projection closure, of degree at most $D$ by linear projection.
Exclude the finite $z$-values of all the poles just described.
Every affine point of $G=0$ over any remaining value lifts with
all four coordinates finite. Indeed the projective model maps
onto the projective plane curve by the extension of the rational
projection, and $z$ at a lift of an affine point is its affine
coordinate.

If $\deg_w G\ge2$, exclude also the roots of the leading
coefficient and discriminant in $w$, a bounded set by
irreducibility and separability. At least two distinct $w$-values
remain over $z_a$, so one gives (2).

Otherwise $\deg_w G=1$ since $z$ moves. In this case only
$O_D(1)$ input anchors lie on $G=0$. Indeed if $G$ is not
proportional to its coefficient conjugate with $z,w$ exchanged,
all real points are on their finite intersection by Bézout.
If it is proportional, then also $\deg_z G=1$, and after
rescaling it has the form
$$
            A zw+Bz+\overline B w+E,\qquad A,E\in\mathbb R .
$$
Its real locus is a line, a circle, a point or empty. General
position bounds the number of input anchors in all cases.
Excluding these anchors, any point over $z_a$ gives (2) by
surjectivity of the nonconstant function $z$ on the model.
This proves the claim, including projected lines and circles.

For each nonexceptional $a$ choose one point $t_a$ as in (2),
independently of its partner $b$. Join $a$ to an input point
$c$ if $Z(t_a)=Z_c$ with $Z$ nonconstant or $W(t_a)=W_c$
with $W$ nonconstant. This bipartite graph has degrees at most
two on the source side and at most $2D$ on the target side.
Indeed the $t_a$ are distinct since the $z_a$ are distinct,
and each nonconstant target coordinate has fibers of size at
most $D$.

For every remaining record containing $a$ in its source base,
at least one of $c,d$ is joined to $a$. To see this, at $t_a$
we have $Q(X-a)=0$ and $\Delta_{ab}(X)\ne0$, since the only
point of the complex line $ab$ with $z=z_a$ is $a$.
The cleared identity therefore forces
$$
                         Q(Y-c)Q(Y-d)=0
$$
there, even if the target determinant vanishes there. A constant
target coordinate giving this equality would make the target
function identically zero, a case already removed.

If both source endpoints are nonexceptional and can use
different target endpoints, choose $a,b$ freely and then the
two neighbors in boundedly many ways. If they use the same
target endpoint, choose $c,d$ freely and use the bounded
reverse degrees. With one exceptional source endpoint there
are $O_D(n)$ source bases, a bounded choice for one target
endpoint and at most $n$ choices for the other. With two
exceptions there are only $O_D(1)$ source bases. The total
is $O_D(n^2)$, proving the curve bound.

## 4. Finite recovery

Since $D\le6^4$, choosing $C$ sufficiently large rules out
every positive-dimensional component of $V$ meeting the admissible
set. The remaining admissible points are isolated components,
so there are at most $1296$ by §1. Over the field of the base
coordinates one may adjoin a variable for the inverse of the
product of all required determinants. The resulting affine
system has finitely many complex points, so its coordinate
algebra is finite-dimensional, by extension of scalars to
$\mathbb C$ and the zero-dimensional case of the Nullstellensatz.
Thus each solution is algebraic. Its distinct conjugates are
also admissible solutions, giving the joint degree bound in
characteristic zero.

Choose at most $\binom{10}{4}=210$ records whose cleared
polynomials span all of them. They define the same $V$. For
each component of $V$ disjoint from the admissible set, including
any excluded isolated point, include one more record whose
determinant product vanishes identically on it. Such a record
exists by irreducibility, since the finite union of excluded
loci covers that component. Every component left is a single
admissible point. This proves the sublist assertion.

In the case $h=1$ of [marked rank, §4](marked-rank.md#4-cancelling-the-marked-vertices),
a fixed group has fixed marked vertices and witness. Its
comparisons give distinct records on the two opposite bases.
The lower exponent for its size in the retained dyadic class
is at least
$$
     t+\mu+K-1-2w\ \ge\ t+2\mu-1-3w
       =23/8-q+2u-3\gamma\ \ge\ 23/8-2\lambda-3\gamma>2 .
$$
Here $K\ge\mu-s$, $s\le w$, $q\le u+\lambda$ and $u\ge-\lambda$.
Thus the theorem applies to each such group for large $n$.
It gives a bounded list of candidates, with no assertion of
uniqueness or rationality.

## 5. The quadratic scale

Take a generic centrally symmetric set of even size, consisting
of pairs $\pm a_i$. This can have the stated general position.
For triples and quadruples with a freely chosen last point, the
collinearity and circle equations are proper polynomial conditions.
For two antipodal pairs it suffices to take independent directions
and distinct lengths, since any common circle would be centered
at the origin. Avoid the finitely many proper conditions.
Every nonantipodal base $ab$ then gives a record $(ab,(-a)(-b))$
holding throughout $Y=-X$ away from the finitely many forbidden
lines. This gives $\binom n2-n/2$ records with infinitely many
solutions.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
