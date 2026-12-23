# Two different base pairs for the same pivot data

**Fahd Afwallah · 23 December 2026 · Research proof for review**

In the [paired pivot problem](two-mark-fiber.md), the same unknown
base pair must give equal radii at each prescribed pair of pivots.
The numerical radii are free.
We construct data with two solutions even after identifying reversals
of each base.

For a real base $e=\{a,b\}$ and a pivot $X$ off its line, write
$$
     F_e(X)=\frac{|a-b|^2|X-a|^2|X-b|^2}{\det(X-a,X-b)^2}
$$
for the squared circumdiameter.

**Proposition.** There are four bases $e_1,e_2,f_1,f_2$ and a
sequence of real pivot pairs $(X_j,Y_j)$, $j\ge1$, such that the
eight endpoints and all pivots are distinct, no three collinear
and no four concyclic. The ordered pairs of unordered bases
$(e_1,f_1)$ and $(e_2,f_2)$ both work for the whole sequence,
$$
            F_{e_i}(X_j)=F_{f_i}(Y_j)\qquad (i=1,2,\ j\ge1).       \tag{1}
$$
In each equality the two triangles have no common side length.
The common values in (1) are distinct for distinct $(i,j)$.

For every integer $d\ge0$, the zero set of each nonzero bivariate
polynomial over $\mathbb C$ of degree at most $d$ contains at most
$$
                          N_d-1=\binom{d+2}{2}-1
$$
of the $X_j$, and likewise for the $Y_j$. In particular, if
$n>N_{d_1}+N_{d_2}-2$, the first $n$ pairs admit no cover
$G_1(X_j)G_2(Y_j)=0$ by nonzero polynomials of degrees at most
$d_1,d_2$. Thus excluding such covers cannot force uniqueness.
Since $N_a+N_b-2=N_{a+b}-1-ab$, the first $N_{216}=23653$
pairs exclude every cover of total degree at most 216.
By the [upper bound](two-bases.md), those pairs have exactly
two admissible solutions and exactly eight ordered endpoint tuples.

## 1. Two locally invertible measurements

Use two separate copies of the plane with origin $0$ in each.
In each copy take the circles $C_1,C_2$ through $0$ with respective
centers $(1,0),(0,2)$. In the first copy choose the endpoints of
$e_i$ on $C_i$, and in the second those of $f_i$ on $C_i$.
Exclude the finite set $C_1\cap C_2$ from all endpoint choices.

Choose the endpoints successively so that in each copy they and
$0$ are in general position, none of the four chords is a diameter,
and all twelve side lengths of the four triangles at the two origins
are distinct. Indeed, while choosing a point on a circle there are
at most two previous points on it in that copy, including $0$.
Hence no previous triple defines the entire circle, and avoiding
previous points, secants and triple circles removes finitely many
choices. One can exclude the antipode of a first endpoint when
choosing its partner. Prescribing a new length to $0$ or to the
first endpoint also excludes only finitely many choices because
neither point is the circle center. Equality of the two new lengths
excludes just the intersections with a perpendicular bisector.
This permits avoiding every length already chosen in either copy.

For any base $e=\{a,b\}$ write $m=(a+b)/2$, choose a unit normal
$\nu$ to the base and write the circumcenter at $X$ as $O=m+t\nu$.
Equating the squared distances to $X$ and $a$ gives
$$
     |X-m|^2-2t\,\nu\cdot(X-m)=|a-b|^2/4,\qquad
     F_e(X)=|a-b|^2+4t^2.
$$
Since $X$ is off the base line, differentiation gives
$$
                    \nabla F_e(X)=\frac{8t(X-O)}{\nu\cdot(X-m)}.
$$
At $0$ the two gradients in each copy are nonzero since the
chords are not diameters. Their directions are independent by
the choice of centers.

It follows from the inverse function theorem that the two maps
$$
      E(X)=(F_{e_1}(X),F_{e_2}(X)),\qquad
      J(Y)=(F_{f_1}(Y),F_{f_2}(Y))
$$
are diffeomorphisms from neighborhoods $U,V$ of their origins
onto the same open neighborhood of $(4,16)$, after restriction.
Thus $\Psi=J^{-1}\circ E$ is a diffeomorphism $U\to V$ giving
both equalities (1) throughout its graph. Shrink the common image
so that the two coordinates have disjoint ranges and the twelve
side lengths remain distinct at every $(X,\Psi(X))$.

## 2. Choosing the pivot pairs

Select $X_j\in U$ and $Y_j=\Psi(X_j)\in V$ successively. On
each side separately avoid the earlier points, their secants
and their triple circles, including that side's base endpoints
in the earlier points. Require each coordinate of $E(X_j)$ to
avoid all previously used values from (1). These conditions
discard only finitely many relatively closed sets with empty
interior in $U$, since both $\Psi$ and $E$ are diffeomorphisms
onto open sets.

Let $v_d(p)$ be the vector of all $N_d$ monomials of degree at
most $d$ evaluated at $p$. On each side require every subset
of at most $N_d$ pivot vectors to be linearly independent. At step $j$ this
holds automatically for $d\ge j-1$ once the pivots are distinct.
For any one of $j$ distinct points, a product of $j-1$ affine linear
forms vanishes at all the others and is nonzero at that one,
by choosing each line to avoid it.

For each of the finitely many remaining degrees, avoid the spans
of every subset of fewer than $N_d$ previous vectors on the same
side. Each is a proper subspace, so membership of the new vector
forces a nonzero polynomial in its point to vanish, by applying a
nonzero linear functional annihilating the span. These restrictions
again remove only finitely many relatively closed sets with empty
interior, pulling back by $\Psi$ for the second side. This proves
the inductive choice. The vectors are real, so independence also
holds over $\mathbb C$. A nonzero polynomial of degree at most $d$
cannot vanish at $N_d$ selected pivots on the same side.

## 3. Putting the two copies together

Translate the entire second copy by a single vector $s$. This
preserves the equalities, lengths and polynomial bounds. We show
that a common translation can avoid every mixed degeneracy.

A collision of points from different copies forbids one translation.
Collinearity of a mixed triple forbids a line of translations, and
concyclicity for a split of three points and one forbids a circle,
since the three in one copy are noncollinear.

For a split of two and two, identify the plane with $\mathbb C$.
Write the four points as $p_1,p_2,s+q_1,s+q_2$. Away from collisions,
concyclicity requires the cross ratio
$$
          \frac{(s+q_1-p_1)(s+q_2-p_2)}
               {(s+q_1-p_2)(s+q_2-p_1)}
$$
to be real. Indeed after translating and scaling their circle to
the unit circle, conjugation replaces each point by its reciprocal
and leaves the ratio unchanged. This rational function of $s$ is
nonconstant because the monic quadratics differ by the nonzero
constant $(p_1-p_2)(q_1-q_2)$. It cannot be real on an open set,
by the Cauchy–Riemann equations. Clearing the denominator in the
imaginary part thus gives a nonzero real polynomial in the two
coordinates of $s$.

All forbidden translations lie in a countable union of closed
sets with empty interior. By the Baire category theorem choose
$s$ outside their union. For any finite initial segment alone
one need only avoid a finite union. Renaming the translated bases
and pivots proves the proposition.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
