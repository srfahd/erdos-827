# Distinct circumradii on definable curves

**Fahd Afwallah · 21 December 2026 · Research note for review**

[Erdős 827](https://erdosproblemaday.com/problem/827) asks for the least size $n_k$ forcing a $k$-point subset whose unordered triples have distinct circumradii. General position throughout means no three collinear and no four concyclic. Write $\alpha(P)$ for the maximum size of such a subset of a finite set $P$.

**Theorem 1.** Fix an o-minimal expansion of the ordered real field and a definable family of subsets $\Gamma$ of the plane of dimension at most one. For every $n\ge3$ points $P$ in general position on any one member,

$$
 \alpha(P)\gg n^{13/40}(\log(2n))^{1/5},\qquad
 \#\{\text{circumradii on }P\}\gg n^{13/8}.
$$

The constants are uniform in the family. Thus $O(k^{40/13}/(\log(2k))^{8/13})$ points suffice in this setting. This includes compact subarcs of regular analytic curves, for example logarithmic spirals on fixed compact angular intervals, by [o-minimality of the structure with restricted analytic functions](https://people.maths.ox.ac.uk/bays/misc/RanQE/RanQE.pdf#page=5). We claim no uniformity over arbitrary parametrizations of unbounded complexity. The unrestricted threshold is still open.

For a base $ab$ and a third point $X$ put $Q(v)=v_1^2+v_2^2$ and

$$
 f_{ab}(X)=\frac{Q(a-b)Q(X-a)Q(X-b)}{\det(X-a,X-b)^2}=4R(Xab)^2.
$$

Here is a separate constraint on **arbitrary finite planar point sets** $P$ in general position. A complete product of comparisons is a pair of nonempty sets $U\subset P^2,V\subset P^4$ such that both triangles are genuine and

$$
 f_{ab}(X)=f_{cd}(Y)
 \quad\text{for all }(X,Y)\in U,\quad (a,b,c,d)\in V. \qquad (1)
$$

**Theorem 2.** There are absolute constants $b_*,D_*$ with the following property. For any complete product (1) with $|V|>b_*$, one can cover $U$ by the union of

* pairs whose two entries both lie on the zero set of one nonzero real polynomial of degree at most $D_*$,
* at most two graphs $Y=g(X)$ of Euclidean isometries, each satisfying $\{g(a),g(b)\}=\{c,d\}$ for **every** tuple in $V$.

If there are two distinct such isometries, their relative motion is a half-turn, and all the first bases have the same midpoint. If even one tuple has $|a-b|\ne|c-d|$, both projections of $U$ lie entirely on the bounded-degree zero set.

For Theorem 1 we first prove the estimate on arcs without algebraic subarcs of low degree. The other pieces use the stronger bounds already obtained for [algebraic curves](https://github.com/srfahd/erdos-827/blob/86912a8474c7fa9860b17231ce6e0065d2c530f6/close.md). Theorem 2 lets us apply an incidence estimate directly to finite sets on the nonalgebraic pieces after removing comparisons with identical unordered bases. We use the three-coordinate proximity method of [O. E. Raz](https://arxiv.org/abs/2510.12191) together with the definable incidence theorem of [Chernikov, Galvin and Starchenko](https://arxiv.org/pdf/1612.00908#page=27).

## 1. Dominant comparison families

Work over $\mathbb C$ with the complexification of real coordinates. Let $S$ be an irreducible variety of pairs $(X,Y)$ invariant under complex conjugation, with both projections dominant onto the plane. Suppose (1) holds as an identity on $S$ for infinitely many real ordered quadruples with $a\ne b,c\ne d$. We show that $S$ is the closure of a graph of a Möbius or anti-Möbius transformation $g$. Moreover **every** eligible real tuple satisfying the identity on it has

$$
 \{c,d\}=\{g(a),g(b)\},\qquad |c-d|=|a-b|. \qquad (2)
$$

Use the isotropic coordinates $z,w$ and $Z,W$ of $X,Y$, respectively, obtained from the two linear forms $u_1\pm i u_2$. For a real anchor $a$ use $z_a,w_a$.
The first unordered base $\{a,b\}$ varies infinitely. A fixed first base determines the rational function $f_{cd}(Y)$ by dominance, hence its unordered base from the two distinct factors $Z-z_c,Z-z_d$ in the reduced numerator. Indeed, the denominator line through the base is nonisotropic. After possible exchanges there are infinitely many distinct values of $z_a$.

We claim that $z$ is algebraically dependent on either $Z$ or $W$. Otherwise consider the three dominant projections of $S$ to $(z,w),(z,Z),(z,W)$. Put $s=\dim S\ge2$. For all but finitely many $\lambda$, the fiber of $z=\lambda$ has dimension $s-1$ and has a component of this dimension on which each of $w,Z,W$ is nonconstant. To see the last assertion, for each projection discard from $S$ the inverse image of the exceptional locus where fibers do not have generic dimension $s-2$. One can take a proper closed exceptional locus by the fiber dimension theorem. The discarded part has dimension at most $s-1$, so for generic $\lambda$ it meets that fiber in dimension at most $s-2$. Any remaining component of dimension $s-1$ cannot lie over a point of any of the three target planes.

Choose a nonexceptional $\lambda=z_a$. On the component just found the left numerator in (1) vanishes while its denominator does not vanish identically, since the base line meets $z=z_a$ only at $a$ and $w$ varies. Clearing denominators now forces $Z$ or $W$ to be a constant coordinate of $c$ or $d$, a contradiction.

Reflect the target if necessary so that $z,Z$ are dependent. Reality pairs $w,W$ in the same way. Hence $S$ lies in the product of the irreducible plane curve of $(z,Z)$ and its conjugate, and equals it by dimension. Fix any quadruple in the infinite family. At a generic $z$ any two values $Z_1,Z_2$ above it give the same rational function $f_{cd}(Z_i,W)$ of $W$, by independence of the second factor and (1). The unique finite double pole in $W$ is the value of the nonconstant affine function defining the line $cd$ at $Z_i$, with no cancellation generically. Thus $Z_1=Z_2$. The converse holds by symmetry. The correspondence is birational, so $Z=g(z)$ with $g$ fractional linear, and $W$ given by its conjugate. Undoing the reflection gives the asserted possibilities for $g$.

As the first projection is dominant, $f_{ab}(X)=f_{cd}(g(X))$ is an identity of rational functions on the plane. For generic fixed $w$ the zeros of the left side in the projective $z$-line are exactly $z_a,z_b$. On the right they are the inverse images of $z_c,z_d$ under the same fractional linear map, using the reflected target coordinates as above. This proves the base correspondence, including finiteness of both images. An affine $g$ is a similarity and (1) forces scale one. Otherwise, as $X$ tends to a generic point of the real line $ab$ the left hand side diverges, so $g$ takes that line to the line $cd$. This requires its pole to belong to $ab$.

To finish, in the nonaffine case write the map after any reflection as $g(z)=q+A/(z-r)$. The real point corresponding to $r$ lies on $ab$, so the factor $(z_b-r)/(z_a-r)$ is real in

$$
 \frac{g(z)-g(z_a)}{g(z)-g(z_b)}
 =\frac{z-z_a}{z-z_b}\frac{z_b-r}{z_a-r}.
$$

Thus the squared sines of the angles at $X$ and $g(X)$ agree. The sine rule gives (2). Conversely the base correspondence, equal lengths and the pole on the base line suffice for a nonaffine transformation to give the identity. Equal lengths are equivalent here to $|a-r||b-r|=|A|$, identifying real points with complex numbers. In particular at most two values of $b$ are possible given $g,a$. For an isometry only the base correspondence is needed.

## 2. Passing from finite products to identities

There are two finite-dimensional observations behind Theorem 2.

* Intersect all cleared equations (1) in $(X,Y)$. Their degrees are at most six and a basis of their linear span suffices. By Bézout there are boundedly many irreducible components of bounded degree. If a component is not invariant under conjugation, its real points belong to its intersection with its conjugate. Decompose that intersection and repeat. Each such replacement lowers dimension. We obtain boundedly many invariant irreducible varieties of bounded degree covering $U$. Only keep varieties containing some pair from $U$, so no denominator for a tuple from $V$ vanishes identically.
* For each such variety $S$, the set of real tuples satisfying the **cleared** identities on $S$ is again cut out by boundedly many polynomials of absolutely bounded degree. Indeed evaluating at the points of $S$ gives polynomials of bounded degree in the eight anchor coordinates. Take a basis of the span of their real and imaginary parts. Impose $a\ne b,c\ne d$ as well. If the set is finite it has absolutely bounded size by semialgebraic cell decomposition. Choose $b_*$ above this bound.

In the doubly dominant case the resulting infinite family consists of genuine rational identities. Section 1 applies to the whole variety, including the original tuples. At a finite pair on this graph the input cannot be a pole, by the graph equations.

Suppose the first projection is dominant and the second is not. A constant second projection contradicts nonconstancy on the first plane for any original tuple. If the second projection has closure a line or circle, at most three real second points of $P$ occur. For each of them just one tuple in $V$ gives at most two choices of the first point since there are at most two circles of the given radius through the first base, each allowing at most one further point of $P$. We call this the two-circle rule. These boundedly many pairs can be covered separately by lines.

It remains to consider a second projection whose closure $C$ is an irreducible curve other than a line or circle and has infinitely many real points. A curve with only finitely many real points contributes boundedly many pairs by the same reasoning, since those real points are singular or the real implicit function theorem would give an arc. On $C$ no denominator vanishes identically for any distinct real anchors. For a fixed first base, only finitely many second bases occur in the infinite family. Indeed the restriction of $f_{cd}$ to $C$ is fixed by dominance onto $C$. It is nonconstant since a real level set is contained in at most two circles away from the base line. For completeness, in $(Z,W)$ the equation of $C$ has degree at least two in each variable. The two degrees agree by conjugation and bidegree at most $(1,1)$ would give a line or circle. Thus except for finitely many values of $Z$ the fiber has at least two affine points. Above $Z=z_c$ at least one of these avoids the base line, which is not isotropic. It gives a zero of the fixed rational function. There are finitely many such zeros on the curve, so $z_c$ has finitely many possibilities, including the exceptional fibers. The same holds for $z_d$.

But two distinct unordered first bases give algebraically independent functions on the free plane. Take an anchor $a$ of one base missing from the other. On $z=z_a$ the first function vanishes generically, whereas the other is nonconstant in $w$. Its numerator has two distinct simple roots and its denominator is a squared linear function. Thus the image closure of the two functions contains a line. If it were a curve, irreducibility would make it that line, impossible since the first function is nonconstant. Independence is incompatible with both functions coming from $C$. The symmetric case follows by exchanging the two projections.

For every remaining variety both projections have dimension at most one. A linear projection onto a curve has image closure of degree at most the degree of the variety. For example, take a general line in the target and intersect its pullback with the variety. Each generic image point supplies a distinct component of this hyperplane section, so Bézout suffices. Points can be covered by lines. Taking real equations and multiplying over the bounded list takes care of these pairs. Fix $D_*\ge2$ large enough also to bound all individual nondominant projection degrees in this argument.

**Eliminating the nonaffine graphs.** Suppose a nonaffine $g$ from §1 works for the whole family. Through its pole $r$ the two signed distances of $a,b$ on their common line have product either $|A|$ or $-|A|$. Two different unordered bases with the same signed product would have to be on different lines by general position. The circle through the endpoints of the first and one endpoint of the second then contains the remaining endpoint by the signed power of $r$, a contradiction. Thus there are at most two unordered first bases. Each gives at most four ordered tuples under the fixed map. Increase $b_*$ to at least eight.

If there are two different isometries, their relative motion preserves each unordered first base. Its square fixes the endpoints individually. There are at least three noncollinear endpoints since there are at least three different unordered bases. Thus the relative motion is an involution, either a reflection or a half-turn. A reflection fixes at most one base pointwise since its axis contains at most two points of $P$. It cannot swap two other distinct bases. Those would have the same perpendicular bisector, and would be concyclic if their midpoints differed, or collinear otherwise. Thus only a half-turn remains. Its center is the midpoint of each base, so it is unique. This proves Theorem 2.

**Both isometries can be necessary.** For any prescribed degree $D$ take real vectors $a_1,\ldots,a_m,X_1,\ldots,X_l$ in the plane with jointly algebraically independent coordinates over $\mathbb Q$. On one side use $\pm a_i$ and $X_j$, and on the other use $\pm a_i$ and $\pm X_j$, translating this entire second set by a generic $q$. Put

$$
 V=\{(a_i,-a_i,q+a_i,q-a_i):1\le i\le m\},
 \qquad U=\{(X_j,q\pm X_j):1\le j\le l\}.
$$

Every comparison is between disjoint triangles. Each side is in general position. A singleton from an independent choice avoids the line or circle already fixed by the others. Two antipodal pairs cannot be concyclic since the powers at the origin differ. The translation avoids every mixed degeneracy as in [the product note, §8](https://github.com/srfahd/erdos-827/blob/86912a8474c7fa9860b17231ce6e0065d2c530f6/rigidity.md). For instance, for two points on each side, parallel bisectors generically miss one another. Otherwise translating along the moving bisector keeps the potential center fixed but changes the moving radius.

For $m>b_*$ and $l\ge\binom{D+2}{2}$ neither graph can be omitted. An isometry mapping all bases to their indicated partners must be one of the two just exhibited. The graphs disagree at every $X_j$. No nonzero polynomial of degree at most $D$ vanishes at all $X_j$ since evaluation at a generic list has full rank. Indeed one can increase rank one point at a time by choosing a point where a nonzero polynomial in the current kernel does not vanish. This proves sharpness of the number of graphs even allowing any fixed degree for the exception.

## 3. Reduction to arcs

We use [Coste, Theorems 2.9, 2.10 and 6.6](https://arxiv.org/pdf/2611.32426) on uniform finiteness and cell decomposition in o-minimal structures. A fixed definable family has uniformly bounded numbers of connected components in its fibers, by applying cylindrical cell decomposition with the parameters first. Constants below can depend on that family.

Cut the support into boundedly many points and regular injective $C^2$ arcs $p:I\longrightarrow\mathbb R^2$ on open intervals, with the arc parametrizations taken from fixed definable families. This follows by smooth cylindrical decomposition, using either coordinate as parameter. Split off from each interval the open set where some irreducible real polynomial of degree at most $D_*$ vanishes locally on the arc. This is definable by quantifying its coefficients and the neighborhood. Irreducibility can be tested by excluding factorizations in bounded degrees. The polynomial is unique up to scale where it exists by Bézout and is locally constant up to scale. Thus each of the boundedly many connected components lies on a single curve. The boundaries cost only boundedly many points. On any remaining open interval, every nonzero polynomial of degree at most $D_*$ vanishes at only boundedly many parameters, by o-minimality, factorization and uniform finiteness.

It suffices to treat a largest piece, of size comparable to $n$ for $n$ sufficiently large. On an algebraic piece use [the algebraic curve estimate, (1)](https://github.com/srfahd/erdos-827/blob/86912a8474c7fa9860b17231ce6e0065d2c530f6/close.md), giving exponents $1/3-\epsilon$ and $5/3-\epsilon$ for selection and radius count respectively. Taking $\epsilon=1/240$ suffices for Theorem 1. On the remaining open arcs the absolute curvature $|\kappa|$ is definable and is constant on no interval, since such an interval would give a line or circle arc. By the o-minimal monotonicity theorem we can cut again into arcs on which $|\kappa|$ is strictly monotone and boundedly many points. The cut is uniform since local strict increase and local strict decrease are definable conditions and the complement is finite. In what follows write $n$ for the number of input points on a largest such open arc.

On this arc we will prove the energy estimates

$$
 \sum_R m_R^2\ll n^{35/8},\qquad \sum_{x,R}m_{x,R}^2\ll n^{7/2}, \qquad (3)
$$

where $m_R$ counts unordered triangles of radius $R$ and $m_{x,R}$ counts those through $x$.

## 4. Excluding complete products

Use [Chernikov, Galvin and Starchenko, Theorem 5.14(1)](https://arxiv.org/pdf/1612.00908#page=27). For a fixed definable family of relations in $\mathbb R^2\times\mathbb R^d$, the incidence count on finite sets of sizes $m,l$ which span no $K_{s,s}$ in the given relation is

$$
 O_s(m^{d/(2d-1)}l^{(2d-2)/(2d-1)}+m+l). \qquad (4)
$$

The implied constant also depends on the family. Apply this to (1) with the points represented by their respective parameters on the arc. Require genuine triangles and remove comparisons with $\{a,b\}=\{c,d\}$. This costs $O(n^3)$ comparisons since for given $a,b,X$ there are only two possible circles of the specified radius on $ab$, each containing at most one further point of $P$.

Every nonidentity isometry $g$ has only boundedly many pairs $(X,g(X))$ on our arc. Otherwise, by uniform finiteness and definability, for some such isometry there would be an entire open subarc mapped into the arc. Absolute curvature is preserved, so strict monotonicity forces every point of the subarc to be fixed, impossible since the subarc contains three noncollinear points.

The retained relation is definable. For $s$ sufficiently large there is no $K_{s,s}$ on input lists satisfying general position. Indeed for $s>b_*$ Theorem 2 gives only boundedly many possible pairs on the polynomial exception by §3. Every graph supplied there comes from a nonidentity isometry by the unequal unordered bases condition. The preceding paragraph therefore bounds the remaining pairs as well. This only uses a forbidden product **on the finite sets**.

## 5. Close triples

For an integer $1\le t\le n$, cut $I$ into $O(t)$ consecutive cells each containing $O(n/t)$ of the input parameters. Call two points matched if their parameters are in the same cell. There are $O(M)$ ordered matched pairs, $M=n^2/t$. With one radius fixed, its triples occupy $O_\Gamma(t^2)$ ordered products of cells. To verify this count, take a fixed open rectangular box containing all input parameters in its interior, with cell boundaries avoiding the inputs. The level set of genuine triples in this box has uniformly boundedly many connected components by cell decomposition, and the same is true of its intersections with each individual coordinate cutting plane. Within that plane a second coordinate cut meets the level set in boundedly many points by the two-circle rule and the uniform intersection bound on $\Gamma$. Thus on each cutting plane only $O_\Gamma(t)$ closed grid rectangles can be met. Indeed a connected component meeting distinct rectangles must meet the relative boundary of each such rectangle, and one boundary point accounts for at most four rectangles. The same argument for the three-dimensional grid bounds the occupied boxes by $O_\Gamma(t^2)$, adding the bounded number of components lying wholly inside individual boxes. Components and intersections are taken inside the open ambient box, so no additional cuts on its external boundary are needed.

Cauchy–Schwarz within each radius now bounds the full energy by $O_\Gamma(t^2)$ times the number of ordered comparisons in (1) in which $X,Y$ are matched, $a,c$ are matched and $b,d$ are matched. The first list has $O(M)$ elements, the second $O(M^2)$. Apply (4) with $d=4$ to the retained incidences and add the removed comparisons, obtaining

$$
 \sum_R m_R^2 \ll_\Gamma t^2(M^{16/7}+n^3).
$$

Take $t=\lceil n^{11/16}\rceil$, so $M\asymp n^{21/16}$ and the displayed bound is $O_\Gamma(n^{35/8})$.

## 6. Shared vertices

Fix a pivot $x$ and count $f_{xb}(A)=f_{xd}(C)$ with $(A,C)$ matched and $(b,d)$ matched. Use the same removal rule as in §4 with $X=A,Y=C$ and bases $\{x,b\},\{x,d\}$. This is a fixed definable family with parameter $x$. Again the retained relation on the finite lists excludes $K_{s,s}$ by Theorem 2. The removed comparisons with $b=d$ cost $O(n^2)$ for this pivot by the same two-circle rule.

With $x$ fixed, a single radius occupies $O_\Gamma(t)$ ordered cell pairs by the cutting-plane argument of §5. Applying Cauchy–Schwarz, (4) for $d=2$ and the removal bound, we obtain

$$
 \sum_R m_{x,R}^2 \ll_\Gamma t(M^{4/3}+n^2)\ll_\Gamma n^{5/2}
$$

with $t=\lceil\sqrt n\rceil$. Sum over the pivots to obtain (3).

## 7. Selection

We give details of the logarithmic gain at this exponent. Use the transfer in [the pivot note](https://github.com/srfahd/erdos-827/blob/86912a8474c7fa9860b17231ce6e0065d2c530f6/pivots.md) §1 with new slack values. Put $a=13/40$, $b=1-a=27/40$, $\delta=1/1000$. Write $E,E'$ for the two energies in (3). Conflicts are unions of different triangles of equal radius. There are $O(n^3)$ four-point conflicts by the two-circle rule, $O(E')$ five-point conflicts and $O(E)$ six-point conflicts. Keep at least half the vertices by dropping those with $\sum_R m_{x,R}^2>2E'/n$.

Let $\Delta_j$ be the maximum number of remaining six-point conflicts containing $j$ specified vertices. For two vertices in the same triangle, their radius count vector has squared norm $O(n)$ by the two-circle rule. For one vertex in each triangle use the retained vertex bounds. Cauchy–Schwarz gives
$\Delta_2\ll\sqrt{nE}+E'/n\ll n^{43/16}$.
For $3\le j\le5$ choose all but the last vertex freely and complete in at most two ways per pattern. Hence $\Delta_j\ll n^{5-j}$. Together these give

$$
 \Delta_j\ll n^{(6-j)b-1/80}\qquad (2\le j\le5).
$$

Sample at probability $p=n^{-b+\delta}$. The expected number of smaller conflicts and pairs of distinct six-point conflicts overlapping in at least two vertices is bounded by

$$
 O(n^3p^4+E'p^5+E\sum_{j=2}^5 \Delta_jp^{12-j})=o(np).
$$

After division by $np$ the respective exponents are at most $-1/40+3\delta$, $-1/5+4\delta$ and $-1/80+(11-j)\delta$. By concentration and Markov's inequality we can retain $\asymp np$ points with $O(Ep^6)$ six-point conflicts after deleting one vertex per unwanted event. The remaining six-uniform hypergraph is linear, of average degree $z\ll n^{5\delta}$. If $z<n^\delta$, independent sampling with a small constant times $(1+z)^{-1/5}$ followed by deletion suffices. Otherwise the [Duke–Lefmann–Rödl theorem](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208) gives $\gg np(\log z/z)^{1/5}$ independent vertices. Both estimates give the required rainbow size. Cauchy–Schwarz applied to $\sum_R m_R=\binom n3$ gives the radius count. This proves Theorem 1.

**Finite checks.** Running `python3 -B experiments/definable.py` gives a 46-point integer example with 20 pivot pairs, 16 base tuples and full evaluation rank in degree three. A separate 20-point rational example realizes all eight ordered tuples for $g(z)=q+1/z$ with two base pairs through the pole. The script checks general position, disjointness and the compared radii exactly. These examples illustrate the geometry. The proof of sharpness for arbitrary cutoffs uses §2.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
