# Comparing jets using a common list of abscissae

**Fahd Afwallah · 22 December 2026 · Research proof for review**

A regular graph is a real analytic branch $y=f(x)$ of an
absolutely irreducible real plane algebraic curve, taken between
exceptional abscissae of the leading coefficient and discriminant
in $y$. Use $J_m f=(x,f,\ldots,f^{(m)})$.
A mark is a point on the graph whose first coordinate belongs
to a fixed finite set $X\subset\mathbb R$. We use the same $X$
for all graphs.

**Theorem.** Fix degree bounds $D,b$ and any positive integer
$m$. Give each regular graph of degree at most $D$ a list of at
most $l$ nonzero real polynomials $H$ of degree at most $b$ in
$m+2$ variables. Copies of the same graph with different lists
are allowed. Put $N=3+|X|$. There exists a constant $C=C(D,b,m)$
with the following properties.

* Per graph with its list one may remove at most
  $C(1+l)^C\log^C N$ abscissae and give the remaining open pieces
  colors from a common palette of at most $C\log^C N$ colors.
  For every $H$ on the list the jet of each piece is on $H=0$
  or stays in one connected component of its complement.
* Suppose two pieces on **distinct curves**, of the same color,
  have $m+1$ distinct common marks. For every polynomial $H$ on
  both lists, the two jets are **off** $H=0$ and in the same
  connected component of its complement.

The size of the palette is independent of the number of graphs,
the lengths of the lists and the spacings of the marks. All
polynomials on a path of a partition tree can be treated together.
The cuts and colors depend on the abscissae. There is no assertion
about meetings outside $X$.

**Idea.** In the earlier [individual-scale argument](seven-meetings.md),
denoted by J, two graphs may need to be analyzed about different
centers. This creates a transition problem between positions near
and far from those centers. We encode a common separator in the
ordered set of abscissae. On either side of an interval only
the closest of many potential centers matters. Looking for new
centers after adjoining the separators handles those defined using
earlier separators. Compactness makes a fixed finite number of
passes sufficient. All subsequent analytic comparisons take place
on two additive scales or about a single common center.

## 1. Encoding a separator

Order the singleton elements of $X$ and the open gaps including
the exterior gaps as $2|X|+1$ atoms, and use a balanced binary
tree of intervals on this ordered list. Split into halves differing
in size by at most one. At every split record the real boundary
value between the two child lists. It is an element of $X$ and
may belong to one of the children.

Given a center $c\in\mathbb R$, the marks $x\ne c$ fall into
$O(\log N)$ consecutive groups according to the depth of the
first split separating their atom from that of $c$. Indeed each
such group is the marked part of one sibling along the path to
$c$. For fixed $c$, the separating boundary is fixed on each group.
It lies between $x$ and $c$, endpoints allowed. Most importantly,
**$x$ and the depth alone identify the boundary** by following
the path of $x$ to that depth. There is no need to specify a
rank for $c$ among all possible centers.

Thus on any open interval containing marks but excluding $c$,
we can use $O(\log N)$ cuts so that each surviving piece with
marks has one depth and one boundary value for $c$. Place cuts
between consecutive groups. Also remove the indicated
boundary value itself if present. Give an empty piece a dummy code.
For a missing center use a separate code and constant zero as a
dummy parameter.

## 2. Finite tests, in successive passes

Use real closed fields as in J §1. A graph is encoded by its
polynomial coefficients in a fixed chart and its branch index
between exceptional fibers. Full such branches have uniformly
bounded semialgebraic format, by ordering real roots. All
subsequent tests use this original graph description.

Here is a class of finite procedures. Each has a fixed number
of passes. In a pass, take a fixed finite set of semialgebraic
functions of

1. the individual graph description,
2. the coefficients of **one** member $H$ of its list,
3. the previously recorded boundary values on the current piece.

Real constants are allowed. The functions give real numbers,
called candidates, and can be partial. Evaluate every function
for every $H$ in the list, ignoring undefined values. In
particular, functions ignoring any of their arguments are allowed.
The candidate numbers are independent of $x$ within this piece.
First cut at all the candidates. On each resulting interval take
the nearest candidate on each side, when present, among **all**
candidates evaluated in that pass on the parent piece, including
values outside the parent interval. Apply §1 to
both, refining the pieces and appending the two depths to the
color and the two boundary values to the recorded parameters.
Continue on each new piece.

One may also cut at a fixed finite list of semialgebraic tests
in $x$ with the same parameters for each $H$, to make their truth
values constant. Always include the initial wall and component
tests in the statement. These have uniformly bounded format for
fixed degree and dimension by semialgebraic triviality, or a
finite semialgebraic decomposition of the parameter space
trivializing the complements. Each such test costs boundedly many
cuts by real quantifier elimination. No truth values need to be
encoded in the color. Run the tests on the last pieces, for
the accumulated parameters or any prefixes thereof.

Each pass multiplies the number of pieces by at most
$O((1+l)\log^2 N)$ before the final tests, and multiplies
the palette size by $O(\log^2 N)$. This proves the budgets for
any fixed procedure, with constants allowed for its finite
templates. For two pieces sharing even one mark and having
the same color, **all** the recorded boundary values agree in
order, by the decoding in §1.

## 3. Why some finite procedure works

Suppose every finite procedure of this kind fails. Use the
directed set of positive lengths and finite lists of candidate
and test templates over the real constants. Each template has
a specified prefix length $t$ in passes, that is, it uses the
first $2t$ recorded real parameters. Include every listed
candidate template with prefix $t$ at pass $t+1$ when available.
Use each listed test with its prefix after the last pass if
available. Increase the length and the lists by inclusion.
For each index take a failure, consisting of two same-color
pieces on distinct curves, $m+1$ shared marks and a common
polynomial $H$ witnessing failure. Take an ultraproduct over
an ultrafilter containing every tail. The input, lists,
polynomial and pieces can all vary with the index. We do not
require that the actual cuts be nested as the templates vary.

In this field let $A$ be the real closure of the field generated
by all standard real numbers, the coefficients of the witnessing
$H$, and the recorded parameters for every **standard** pass.
The last parameters are common by §2. Let $A_f$ and $A_g$
adjoin the respective graph data and take real closures.
All abscissae in the closed interval $I$ from the first to the
last chosen mark have one type over $A_f$, and likewise over
$A_g$. Indeed every semialgebraic test over either field is
covered by a fixed template using only finitely many recorded
parameters, since algebraic elements of real closures can be
specified by ordered roots. The cuts made for that template
force constancy throughout $I$. Likewise every element of
$A_f$ or $A_g$ is a candidate at some standard pass on its own
graph. These assertions need only the templates using the
witnessing polynomial, even though we evaluated them for all
members of each list.

Write $L>0$ for the length of $I$, and use $O(1)$ for a
finite quantity and $o(1)$ for an infinitesimal. There are now
only two possibilities.

* Every element of both individual fields is at distance
  infinitely large compared with $L$ from $I$.
* A **common** parameter $c\in A$ outside $I$ is at distance
  $O(L)$ from $I$.

Indeed if an individual field has an element $a$ within $O(L)$,
it is outside $I$ by the type assertion. At its candidate pass
there is an even closer candidate on that side, or $a$ itself
is the nearest. The separator recorded on that side lies between
this nearest candidate and the closest extreme mark. It belongs
to $A$, is still within $O(L)$, and cannot lie on $I$ by the
type assertion. This argument makes no field membership demand
on the nearest candidate, which could have come from a different
member of the list.

This is the reason for selecting extremal candidates and
recording the boundary rather than the center. One common
parameter works even when the two individual near centers were
defined by unrelated functions.

## 4. Comparison at arbitrary order

We give details of the analytic step, specifying precisely the
inputs from J. Only J §§1, 3, 4 and the method of §5 are needed.
In particular no separated-scale comparison, perturbation of a
wall graph or higher-order cutting theorem is used.

Say $u\sim v$ when $u/v=1+o(1)$. On the first option of §3,
called additive, all nonzero algebraic expressions in the
individual graph and $x$ over its field are constant up to
$\sim$ throughout $I$ and any fixed enlargement by $O(L)$,
as in J §1. Indeed all real roots and real parts of complex
roots of univariate polynomials over this field are infinitely
far on this scale. For a continuous algebraic expression the
same conclusion follows by normalizing its polynomial equation
and using continuity to stay near the chosen root. We only use
expressions on the specified semialgebraic branch.

In the second option take $z=|x-c|$, $[a,b_0]$ its range on
$I$. On each side individually, $z$ is in a multiplicative gap
over the corresponding individual field. In other words its
ratio to any fixed positive element of that field is either
infinitesimal or infinitely large. Indeed $b_0=O(L)$ and
$b_0-a=L$. Comparability to such an element anywhere in the
interval would give a standard rational multiple strictly
between $a$ and $b_0$, violating constancy of type. This
applies also on enlarging the distance interval by arbitrary
fixed factors. Each nonzero algebraic expression therefore has
a profile $d z^p$ up to $\sim$, with $d$ in its individual
field and $p$ standard rational. In a polynomial equation in
$z$ and the expression match the two largest terms, necessarily
of distinct powers in the expression. The finite nonzero
standard ratio to the resulting monomial is absorbed into $d$.
The same standard ratio holds throughout by type.

We use the linearization lemma [J §3](seven-meetings.md#3-a-linearization-lemma-in-up-to-three-coordinates).
Its induction applies to any fixed number of coordinates.
Specifically, let $u,v$ be tuples of the same algebraically
independent type over a real closed field containing all real
constants. If every nonzero algebraic expression on the type
has equivalent values at $u,v$, and $R$ is a smooth algebraic
function there, then
$$
 R(u)-R(v)=\sum_j R_j(u)(u_j-v_j)+
                    o\left(\sum_j |R_j(u)(u_j-v_j)|\right).      \tag{1}
$$
The error is zero for vanishing sum of magnitudes. In that proof
the path statement is proved with arbitrary positive coordinate
weights. At each step all but one of the coordinates are handled
by the same statement in one fewer variable, keeping the listed
values for a cluster mean and its derivatives. Only finiteness of
the number of coordinates and partial derivatives is used. We
apply (1) with base $A(x)^{\rm rc}$.

We also use the normal-limit fact of J §4. On expanding complex
domains exhausting the plane or the punctured plane, holomorphic
functions satisfying algebraic equations of bounded degree,
normalized to supremum one on a fixed compact real interval
of positive length in the domain, have subsequential limits with
all derivatives. Those limits are nonzero polynomials or Laurent
polynomials, respectively, in a degree range depending only on
the relation degrees. As in J all contour arguments and analytic
limits are taken on real representatives. Equivalently take
ultrafilter limits on compact sets by the same normal-family
argument. Statements about arbitrary points of an internal interval
give uniform estimates there by selecting a violating point
if necessary.

### The induction

At order zero the two positions $(x,f(x)),(x,g(x))$ have the
same type over $A$, since they agree at a mark and their
individual types are constant. They are algebraically independent
tuples over $A$. Indeed $x$ is transcendental over $A$ by
constancy on an interval, and an algebraic value over $A(x)$
would be the same ordered algebraic function on the two graphs,
impossible for distinct irreducible curves. Every nonzero
expression has equivalent values on the two graphs at the same
abscissa, uniformly over the interval. This follows at
once in the additive case. In the centered case the profiles
agree at both extreme marks, and $b_0/a$ is bounded away from
one, so their powers agree and their coefficients are equivalent.

For $1\le k\le m$ suppose we have the shared algebraically
independent type and equivalence of all nonzero expressions
for the jet below order $k$. Fix any algebraic threshold $R$
over this lower jet and $A$, and set
$$
      h=f-g,\qquad U=f^{(k)}-R_f,\qquad V=g^{(k)}-R_g.
$$
Here a subscript on $R$ specifies the lower jet used. We rule
out each of the following alternatives.

1. Both residuals vanish.
2. They have opposite weak signs with at least one strictly
   nonzero.
3. When $k<m$, both are nonzero of the same sign but are not
   equivalent throughout $I$.

The signs are constant by individual types. Excluding the
first two alternatives for all $R$ gives the same type at order
$k$ and algebraic independence, since the cuts relative to all
ordered algebraic roots over the lower jet agree and none is
attained. At $k<m$ the third exclusion gives equivalence of
nonzero expressions also at the new order. For polynomials,
factor in the last variable over the algebraic closure of the
lower field. Linear terms with real root have equivalent
residuals. A conjugate pair gives a sum of the square of a
residual and the square of a nonzero imaginary part, whose
two values are equivalent by the lower induction. For algebraic
functions on the new common type, match comparable terms of a
polynomial equation for the nonzero function. A positive scale
formed from a rational power of the absolute ratio of two
coefficients makes the function finite and appreciable. The
scale is equivalent at both tuples by the polynomial case.
Its normalized value has the same standard part by the common
type. This proves the claimed extension.

To exclude the alternatives write $a_j=(\partial_{y_j}R)_f$
with $y_j$ the derivative of order $j$. By (1),
$$
 h^{(k)}-\sum_{j<k} a_j h^{(j)}
       = U-V+o\left(\sum_{j<k}|a_j h^{(j)}|\right).             \tag{2}
$$
This holds on the fixed enlargements described above as well.
Indeed the individual types persist, and equivalence on $I$
extends to these enlargements by the profiles, using both
endpoints to identify powers in the centered case.

### Additive scales

In the variable $t=(x-\min I)/L$ both branches are holomorphic
on disks exhausting the plane. The zeros of the leading
coefficient and discriminant have real parts in the individual
field, so lie outside each fixed disk for the scaled variable.
Normalize $h$ by its supremum on $I$, which is nonzero.
Its algebraic degree is bounded by elimination. Apply the normal
limit above to get a nonzero polynomial. Divide (2) also by
the maximum of $L^{-k}$ and $|a_j(\min I)|L^{-j}$.
The differential operator in the limit has constant coefficients
and is nonzero. The forcing has constant limit as the nonzero
residuals have constant profiles and cannot cancel to leading
order in any of the alternatives. In particular after these
normalizations they are bounded by (2). The error tends to zero.
A polynomial solving such an equation has degree at most $k$,
by looking at the lowest nonzero derivative in the operator.
But at least $m+1$ zeros persist with multiplicities by Rolle's
theorem. This is impossible.

### A common center

Put $E=z\,d/dz$. We have
$$
     (d/dx)^j=(\pm1)^j z^{-j}E(E-1)\cdots(E-j+1).
$$
Choose a largest coefficient profile in absolute value after
this conversion, comparing $z^{-k}$ with the profiles of
$a_j z^{-j}$. These comparisons are on the $f$ side. Relative
sizes persist throughout the enlarged range by the gap, and
comparable profiles must have the same power. Dividing by the
chosen positive monomial gives
$$
      P(E)h+o(1)\sum_{j=0}^k O(|E^j h|)=U_0-V_0,               \tag{3}
$$
where $P$ is a nonzero real polynomial of degree at most $k$
by independence of the falling factorials. The error notation
bounds the magnitude by an infinitesimal times the indicated
sum. The normalized forcing has at most two monomial profiles.
If the powers agree, combine the coefficients, which cannot
cancel to relative $o(1)$ in the alternatives at issue. When
there are two different powers, their signs on the right
side agree except possibly in alternative 3.

After substitution $z=w^q$, $q=D!$, both branches are holomorphic
on common annuli with inner radius arbitrarily small compared
with $a^{1/q}$ and outer radius arbitrarily large compared with
$b_0^{1/q}$. Indeed each exceptional complex value has distance
to $c$ in the individual field, hence outside this range by
the gap. The power substitution kills the monodromy of each
branch since the permutation acts on at most $D$ sheets.
Take the branches agreeing with the original graphs along the
positive axis.

To recall the sign count of J §5, normalize $h(z_0 t)$ at any
scale $z_0\in[a,b_0]$ by its supremum $M(z_0)$ in absolute
value on $1\le t\le2$. On this scale the normal-limit fact in
the covered variable gives a nonzero finite sum of $t^r$ for
$r$ in a fixed bounded subset of $\frac1q\mathbb Z$.
The coefficient of $t^r$ is the standard part of
$$
                         A_r z_0^r/M(z_0),
$$
where $A_r$ is the Laurent coefficient at degree $qr$ of
the same covered function $h$ before normalization. It is
independent of the choice of scale by contour deformation,
and real by conjugation. The displayed quantities are bounded
on every such scale by the contour formula. Call an exponent
active if its coefficient is nonzero at some scale.

For active $r$ with $P(r)\ne0$, the sign of $P(r)A_r$ must
be that of a forcing term of exponent $r$ on the right of
(3). Indeed, at an activating scale divide (3) by $M(z_0)$.
The left side has bounded magnitude on $[1,2]$ and converges
to $P(E)$ applied to the limit. The normalized forcing
coefficients are bounded, since otherwise division by their
largest magnitude contradicts linear independence of the
distinct powers on $[1,2]$. Taking limits and comparing powers
proves the sign assertion.

In increasing order of active exponents the signs of $A_r$
have at most $k$ changes, with at most one extra in alternative
3. To see this, between two successive non-root exponents with
$t$ active root exponents between, charge the changes to the
roots of $P$ counted with multiplicity there and to any change
of forcing sign. If there are precisely $t$ roots and no forcing
change, endpoint parity allows at most $t$ changes in $t+1$
steps. Otherwise the charges allow $t+1$. The initial and
terminal runs of roots cost at most one per root. If all active
exponents are roots the conclusion is immediate.

Finally group the $m+1$ zeros by comparability of their positive
$z$ values. At a scale in each group, Rolle's theorem gives at
least the size of the group in positive zeros with multiplicity
in that limit. Descartes' rule after the power substitution and
clearing negative powers bounds this number by the variations
of signs among exponents present in that limit. For two increasing
noncomparable scales every exponent present at the first is at
most every exponent present at the second. Otherwise the ratio
of the larger power term to the smaller would grow by an
infinite factor, contradicting boundedness and their presence
on the respective scales. Thus the group counts sum to at most
the total variations, at most $k$ in alternatives 1–2 and at
most $k+1$ for alternative 3 with $k<m$. This is a contradiction.

## 5. Conclusion

At order $m$ the jets have a single algebraically independent
type over $A$. In particular the nonzero polynomial $H$ does
not vanish, and the component tests over its coefficients
agree, contradicting the failure. Thus a fixed finite procedure
suffices. Its bounds in §2 prove the theorem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
