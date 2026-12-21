# Increasing red paths under adaptive changes of horizontal coordinate

**Unreviewed research notes.** Outside the submitted proofs.

Working calculation, separate from the papers. This is a limitation of a proposed combinatorial step in the minimax argument. It does not improve the unrestricted estimate.

Suppose two red motions have consecutive endpoints, the same history and a common increasing horizontal coordinate. The proposed argument concatenates such motions and rescales their clocks, hoping to obtain a blue pair of endpoints with a concentrated history. Even allowing **all** red paths, with no restriction on histories, the order condition alone can rule out every blue pair outside a small set of leaves. We show this simultaneously for many choices of horizontal coordinates made after the point set and the colours are known.

## A uniform ordering lemma

Fix a positive integer $d$, put $M_d=\binom{d+2}{2}-1$, and take a finite collection of packets in a bounded rectangle. In packet $j$ choose a marker $p_j=(h_j(y_j),y_j)$ on a prescribed graph $x=h_j(y)$ of exact polynomial degree $d$ and a direction $v_j=(1,A_j)$. The height $y_j$ and slope $A_j$ may each vary independently in any prescribed nonempty open intervals, possibly different for different packets. The polynomial $h_j$ need not be different in different packets.

One may fix the markers and directions so that every $M_d$ of the functionals
$$
 f\longmapsto D_{v_j}f(p_j)
$$
are independent on the space of polynomials of total degree at most $d$ modulo constants. Indeed the available choices for any single packet span the full dual. Otherwise there is a nonconstant $f$ for which $f_x(h_j(y),y)+A f_y(h_j(y),y)$ vanishes identically on the open rectangle of choices. Both partials would then be divisible by $x-h_j(y)$, impossible by degree. Greedy choice proves that the determinant for each specified $M_d$-set is a nonzero polynomial in the choices. Avoid the zero sets of their finite product.

There exist $r,\epsilon>0$ with the following property. Replace each marker by any finite packet in its open $r$-ball, with distinct first coordinates and every secant slope within $\epsilon$ of $A_j$. For any nonconstant polynomial $f$ of degree at most $d$, the order given by $f$ on every packet except at most $M_d-1$ is strictly increasing or strictly decreasing in the first coordinate, independently per packet. To see this normalize the nonconstant coefficient vector to unit Euclidean norm. By compactness, on each $M_d$-set the maximum absolute directional evaluation has a strictly positive minimum, and we take the minimum over those finitely many sets. The assertion is trivial if there are fewer than $M_d$ packets. Otherwise uniform continuity of the normalized derivatives gives $r,\epsilon$ so the derivative retains its sign along every secant direction throughout the ball when the central evaluation has at least that minimum absolute value. Integrate along the secant. This proves the assertion even for polynomials chosen after seeing all the packets.

For a family of $H$ such polynomials the union of exceptional packets has size at most $H(M_d-1)$. The bound allows entirely adaptive choice and arbitrary assignment of one of these coordinates to each path. The whole path must use the same coordinate, and must be monotone on its vertices in that coordinate. A constant coordinate cannot give a strictly increasing path. This statement concerns polynomial coordinates and does not assume any uniform bounds on their coefficients.

## Simultaneous compatibility with the position grid and a motion experiment

Use the notation and constants of `notes/grid.md`, with $L=\lceil n^{0.75t}\rceil$, $K=\lceil n^{1/2000}\rceil$, $0<t\le10^{-6}$ and $1\le d\le K/L$. Each final leaf is one packet. The following modifications keep the grid capacities, the two colour densities, the abstract links and the balanced assignments in that note.

* In each final column of a depth-$J$ parent, with central abscissa $b$, use a graph $h(y)=b+\xi y^d$ with $\xi\ne0$ sufficiently small that the graph stays in the middle half of the column throughout the bounding rectangle. Let the marker heights vary in the interior of their own rows. For each leaf allow the slope $A$ to vary in a sufficiently small open neighbourhood of the interior scale originally prescribed for its column. All strict margins for slope and clock feasibility can be retained. Fix an upper bound $A_*$ for these finitely many intervals, all of which may be taken in $(1,\infty)$. Require in addition $|h'| A_* < 10^{-5}/(M+1)$ throughout the rectangle, where $M$ is the per-leaf population in the grid note. These demands hold for all sufficiently small nonzero $\xi$. Choose the markers and slopes as in the lemma. The very small determinant margins this can produce will not matter.
* Take the original local abscissa offsets of the grid note in an interval about zero of length $1/(100A^2)$, with the original spacing and lexicographic microcolumn order. Use equally spaced offsets, distributed in $L$ nearly equal consecutive batches according to that order. The batch sizes can be floor or ceiling of $M/L$. Divide within a batch among its $L$ microcells as equally as possible. By choosing the slope neighbourhoods still smaller in advance one can arrange that in all rows of any column the same cut offsets separate consecutive batches, with positive margins $\gg 1/((M+1)A^2)$ for every row. Equivalently take a single list of equispaced offsets based on the original central slope, allowing a small strict slack in the length and spacing bounds. In local coordinates use transverse offsets $v=y-Ax$ measured from the marker, respecting the original second order and chosen so small that every secant slope differs from $A$ by less than $\min(\epsilon/2,0.005 A)$. This is possible since the horizontal offsets have positive minimum spacing. Multiply **both** local offsets by one common positive number $\delta$, so small that all points are within the balls in the lemma and well inside their leaves. The new points are the marker plus $(\delta x,\delta(Ax+v))$ in these local-offset coordinates. Arbitrarily small generic perturbations preserve all required strict conditions, including both microcell orders, and give general position.
* Multiply all original clock-band boundaries by $1/\delta$, retaining the clock tests $c-r\alpha^2=0$ at the new values of $r$. In fact, for original horizontal gap $g$ and any $1<r_0<2$, the new mean clock before perturbation is $1/(\delta g)$ and the new ratio is $r_0/\delta$. The required second moment of the slope is still $1/(g r_0)$. The strict margins in the original two-moment construction remain valid after sufficiently small perturbations, uniformly for $1\le r_0\le2$. Thus the same choices of clock bands are possible at all steps, with the same weights. The motions can still be taken monotone in both coordinates, so they stay in the rectangles spanned by their perturbed endpoints.
* For the extra cuts at a history targeting a particular column, replace the $L-1$ microcolumn separators by $x-h(y)=\delta u_i$, where $u_i$ are that column's separating offsets. For an endpoint of horizontal offset $\delta x$ relative to the marker the error in using $x-h(y)$ in place of its horizontal offset is bounded by $\sup |h'|\delta|Ax+v|$. This is less than the cut margins by the derivative requirement above, taking the transverse offsets sufficiently small. Hence every red pair in the targeted column is still separated, since red pairs have different microcolumns. The cuts stay entirely in that column throughout the original rectangle for small $\delta$. No blue edge assigned to that history belongs to that column, so the blue motions still avoid the new cuts. Their other cuts are unchanged, apart from the common clock rescaling. The added degree is at most $d(L-1)\le K$. The original child capacity bounds hold because the same labels have the same assignments and any further subdivision only decreases a chamber's weight.

In this description the grid contains an equal population in every final leaf, using the rounding convention of the grid note. Restricting to those populated points, or distributing bounded remainders with corresponding batch choices, has no effect on the powers.

## The combinatorial obstruction

Red means concordance of the first coordinate and $v=y-Ax$ in a leaf. Therefore a path of red pairs whose vertices have strictly increasing first coordinates has strictly increasing transverse coordinates as well. If the order is reversed both coordinates decrease. In either case its endpoints form a red pair. Every within-leaf red path strictly increasing in one polynomial coordinate from the family above has this property outside the exceptional leaves, for paths of **any** length. Thus no such path can produce a blue pair there. This uses only the ordered edge relation. Additional requirements on chamber histories, regularity or duration cannot increase the supply of these paths.

For example, even with $H\lesssim S^4$ different polynomial axes of degrees $d\le K/L$, the exceptional leaves have relative size at most
$$
 \lesssim \frac{S^4 d^2}{D^2}=\frac{d^2}{S^2}\le n^{-0.21+o(1)},
$$
with $D=n^{66/205-t}$, $S=D^{1/3}$ and the polylogarithmic conventions of the grid note. The same bound up to polylogarithms applies to the fraction of all matched pairs because of equal leaf populations, and to all blue pairs since each leaf has a constant fraction of blue pairs. The obstruction is stronger than one concerning any single rotation.

**Scope.** The construction has one balanced motion experiment. It allows the all-successful reassignment in the grid note and therefore does not meet the universal minimax conclusion. There is no assertion that its abstract links realize actual radii. The argument does not address paths allowed to switch horizontal coordinates between legs, arbitrary nonlinear coordinates, or additional constraints furnished by the equal-radius equations. It rules out a purely combinatorial inference of many monotone red paths with blue endpoints from the two hereditary densities, the one-experiment data and the ability to choose a modest family of axes.

## A geometric exclusion for thin packets

The preceding ordering example has a separate geometric limitation. The following independent argument allows **any** fixed markers in general position, including markers with repeated circumradii. It uses no genericity of the points inside the packets.

**Proposition.** Let $p_1,\ldots,p_J$ be distinct planar markers in general position. For a dense open set of choices of slopes $s_j$ there are tolerances $r,\epsilon>0$ with this property. Replace $p_j$ by any finite packet in its open $r$-ball whose secant slopes are all within $\epsilon$ of $s_j$. Take two different packets $A,B$ and distinct $a,c\in A$, $b,d\in B$. Then there is at most one point $x$ of all the other packets combined such that
$$
 R(xab)=R(xcd).
$$
The slopes may be chosen in arbitrarily prescribed open intervals. The tolerances are allowed to depend on the entire finite marker and slope data.

### First variations

For two fixed markers $a_0,b_0$ and a variable pivot $x$ off their line write $C=C(x)$ for the circumcenter and $R$ for the circumradius. Let $\lambda_a,\lambda_b,\lambda_x$ be the affine barycentric coordinates of $C$ in that triangle. Then
$$
 \nabla_a R=\lambda_a(a_0-C)/R,\qquad
 \nabla_b R=\lambda_b(b_0-C)/R.
$$
Indeed, differentiate each identity $|p-C|^2=R^2$ for the three vertices $p$ and sum the differentials with their current barycentric weights. The terms in the center velocity cancel. Solving the two linear equidistance equations gives
$$
 \lambda_a=\frac{|b_0-x|^2 (b_0-a_0)\cdot(x-a_0)}
 {2\det(b_0-a_0,x-a_0)^2},
$$
and likewise for $b$. Thus at most one of $\lambda_a,\lambda_b$ can vanish, and that happens exactly at the corresponding right angle.

Put $v_i=(1,s_i)$ and
$$
 U(x)=\nabla_a R\cdot v_a,\qquad V(x)=\nabla_b R\cdot v_b.
$$
For generic slopes the map $x\mapsto[U(x):V(x)]$ is defined at every other marker, takes distinct values there, and has nonzero derivative along the prescribed $v_j$ at $x=p_j$. We check all three facts.

* A nonzero radial vector has nonzero scalar product with a generic direction. This gives definedness and rules out any zero entry except the corresponding right angle.
* Two other markers cannot both give a right angle at $a_0$, since they would lie on the perpendicular to $a_0 b_0$ through $a_0$, violating general position. The same holds at $b_0$. Thus comparisons involving a zero entry are settled. Otherwise the two centers for different markers are distinct by no four concyclic. They lie on the perpendicular bisector of $a_0 b_0$ which does not contain $a_0$. The two gradients in the first entry are therefore nonparallel. Fixing a generic $v_b$, equality of the projective values is a nontrivial linear condition on $v_a$.
* For a pivot velocity $v_j$ the center velocity $C'$ satisfies
$$
 (b_0-a_0)\cdot C'=0,\qquad
 (x-a_0)\cdot C'=(x-C)\cdot v_j.
$$
It is nonzero for generic $v_j$. If both entries are nonzero, the derivative of the first gradient is not parallel to that gradient, since its radial factor has derivative $-C'$ and $a_0-C$ is not parallel to the perpendicular bisector. Fixing generic $v_b,v_j$, the condition $U'V-UV'=0$ is again nontrivial linear in $v_a$. If $\lambda_a=0$ then $\lambda_a'\ne0$ whenever $(b_0-a_0)\cdot v_j\ne0$, by the displayed barycentric formula. Thus $U'V\ne0$ for generic slopes. The case $\lambda_b=0$ is symmetric.

Only finitely many proper polynomial conditions on the slopes were excluded, over all marker pairs and remaining pivots. This proves the claimed genericity.

### Stability under the actual displacements

Write $a_t=a+t(c-a)$, $b_t=b+t(d-b)$ and let $w_a,w_b$ be the two secant directions normalized to first coordinate one. Define
$$
 \widetilde U(x)=\int_0^1 \nabla_a R(x,a_t,b_t)\cdot w_a\,dt,
 \qquad
 \widetilde V(x)=\int_0^1 \nabla_b R(x,a_t,b_t)\cdot w_b\,dt.
$$
In small closed balls at all other markers these functions converge uniformly in $C^1$ to $U,V$ as the radii and slope errors tend to zero. This follows by smoothness away from the zero determinant and uniform continuity on compact neighbourhoods. Choose one affine chart of the projective line separately near each of the finitely many marker images, with pairwise disjoint image neighbourhoods. For sufficiently small radii and errors the perturbed map stays in the corresponding neighbourhood for each packet. In its chart the derivative has constant strict sign throughout that ball along every secant direction of the packet, by the nonzero directional derivative just proved. Integrating along each secant gives injectivity within the packet. Hence the projective values are distinct over all allowed pivots.

The equality of radii implies
$$
 (c_1-a_1)\widetilde U(x)+(d_1-b_1)\widetilde V(x)=0
$$
by the fundamental theorem of calculus. This is one projective value, proving the proposition.

### Rainbow transversals, with no position partition

**Theorem.** Suppose $3\le J\le\sqrt n$ and the $J$ packets in the proposition have sizes at most $C n/J$, with union $P$ of $n$ points in general position. Generic slopes and sufficiently small positive tolerances can be fixed using only the markers and slopes, before choosing the numbers and positions of points. Then there is a rainbow set taking at most one point per packet and having size
$$
 \gg_C \min(J,n^{3/10}).
$$
For $n^{0.303}\le J\le \sqrt n$ this size is at least $c_C n^{3/10}\log^{1/5}(2n)$. If, in addition, all sizes are at least $n/(CJ)$, and $J\le c_C n^{3/10}$ for a sufficiently small positive constant, then there is a rainbow set taking **exactly one** point from every packet.

The tolerances depend on the marker and slope data and have no asserted uniform lower bound. Repeated radii among the markers are explicitly permitted.

### Counting groups on three distinct packets

Call a triangle transversal if its vertices come from three different packets. Shrink the packet tolerances so that transversal triangles have their radii in pairwise disjoint neighbourhoods of the **distinct** marker radii, by continuity and finiteness. Thus any one actual radius used by transversal triangles determines one marker radius.

Fix a pivot $x$ and an ordered pair of base packets $A,B$, all in different packets. For an endpoint with non-right marker angle the radius is strictly monotone in that endpoint's horizontal order, with common direction of monotonicity throughout these three packets. Indeed the directional derivative at the markers is nonzero for the generic slopes already chosen, and this persists near the markers and along all the secant directions by continuity.

For an endpoint with a right marker angle, say the one in $A$, use
$$
 4R(xab)^2=|x-b|^2(1+z_a^2),\qquad
 z_a=\frac{(x-a)\cdot(b-a)}{\det(x-a,b-a)}.
$$
The gradient in $a$ of the numerator at the markers is nonzero, since the two perpendicular vectors cannot sum to zero. The denominator is nonzero. We may and do impose also the finitely many generic conditions that the derivative of this cotangent along $v_a$ be nonzero there. Thus for fixed $x,b$ the values $z_a$ are strictly monotone, so the set of indices $a$ with radius at most any chosen threshold is an interval. At most one base angle can be right at the markers.

Divide each packet in horizontal order into at most $t=\lceil\sqrt n/J\rceil$ consecutive blocks of size $O_C(n/(Jt))$, possibly using fewer blocks when the packet is small. For fixed $x,A,B$ and actual radius $R$, the realizing pairs occupy $O(t)$ ordered block products. To prove this, exchange roles if necessary and reverse the second order so the radius increases strictly in $b$. For each index $a$ supporting a realization there is exactly one such index $b(a)$. For any $b_0$, the indices of realizations with $b(a)\ge b_0$ are the intersection of the realization list with the interval where $R(xab_0)\le R$. Consequently the sequence $b(a)$ on the realization list is nondecreasing up to a maximum and nonincreasing thereafter. On each monotone segment the two block indices change at most $2(t-1)$ times in all. This proves the claim without requiring smooth interpolation through the packet points.

For this fixed pivot and radius there are at most $2J$ ordered marker pairs by the marker two-circle rule. If the first packet is prescribed, there are at most two pairs. Thus grouping transversal triangles by pivot, actual radius and ordered block pair gives $O(Jt)$ groups per pivot and radius, and $O(t)$ if the first packet is prescribed.

### Global and local energies

In the rest of the proof all energies count **only transversal triangles**. Write $m_R$ and $m_{x,R}$ for unordered counts globally and through one point. Write $m_R(A)$ for the number of these triangles meeting packet $A$.

The squared sizes of the ordered groups sum to $O_C(n^3)$ over all pivots. Indeed shared endpoints cost $O(n^3)$ by completion. With four distinct base anchors the proposition allows at most one pivot for each matched quadruple. The number of ordered pairs in common blocks is $O_C(n^2/(Jt))$, giving $O_C(n^4/(Jt)^2)=O_C(n^3)$ quadruples. If the first packet is prescribed, shared endpoints cost $O_C(n^3/J)$ by choosing the first triangle and completing. The number of ordered pairs in common blocks from that packet is $O_C(n^2/(J^2t))$, so the distinct-anchor contribution is likewise $O_C(n^3/J)$.

Apply Cauchy–Schwarz inside each radius, or each pivot and radius. With a prescribed packet $A$, every transversal triangle meeting it can be ordered with that packet first in the base and another vertex as pivot. The respective bounds on group counts give
$$
 E=\sum_R m_R^2\ll_C n^{9/2},\qquad
 E'=\sum_{x,R}m_{x,R}^2\ll_C n^{7/2},\qquad
 \sum_R m_R(A)^2\ll_C n^{9/2}/J^2.
$$
In the last bound we used $O(nt)$ groups per radius and $O_C(n^3/J)$ for the squared group sizes. In particular
$$
 \sum_R m_R(A)m_R\ll_C n^{9/2}/J. \tag{1}
$$

### Selection

Use as forbidden sets the unions of two distinct transversal triangles with equal radius, writing $s=4,5,6$ for the union size. Ignore any union with two different vertices from the same packet. The numbers of the remaining forbidden sets are $O(n^3),O_C(n^{7/2}),O_C(n^{9/2})$, respectively, by completion and the two energies. For a fixed packet $A$ the numbers meeting it are at most $O_C(n^3/J),O_C(n^{7/2}),O_C(n^{9/2}/J)$. Indeed a four-set meeting it is counted by first taking a triangle that uses that packet and completing across a common side, and the six-set bound is (1).

For the first conclusion retain points independently at probability $p=c\min(J,n^{3/10})/n$. Delete one point from each sampled pair in a common packet and each sampled forbidden set. The expected number of deletions is at most
$$
 O_C(n^2p^2/J+n^3p^4+n^{7/2}p^5+n^{9/2}p^6).
$$
For $c>0$ small enough this is less than $np/2$, proving the first assertion.

For the full transversal under the lower packet size condition, choose one point independently and uniformly in each packet. A forbidden $s$-set occurs with probability at most $(CJ/n)^s$. The sum of event probabilities over all forbidden sets meeting a particular packet is at most
$$
 O_C\big(J^3/n+J^5/n^{3/2}\big).
$$
This is at most $1/48$ for $J\le c_C n^{3/10}$ with a suitable constant. Each event depends on at most six packets, so the sum over its neighbours, meaning other events sharing at least one of its packets, is at most $1/8$. The probability of avoiding all events is positive. For completeness, condition on avoidance of any sublist of other events. The conditional probability of a given event is at most twice its original probability, by induction on the conditioning list size. First condition on the non-neighbours alone, which leaves this event independent. If there are also neighbours, their conditional union probability after avoiding the non-neighbours is at most $2/8$ by the induction hypothesis, so further conditioning increases the event probability by a factor at most $4/3$. All required conditioning probabilities are positive by multiplying successive avoidance probabilities, since each individual event has probability at most $1/48$.

For the logarithmic gain the proof of the selection step in §1 of `pivots.md` extends to $a=3/10$ here. After deleting at most half the vertices to bound the individual pinned energies as there, the six-edge codegrees satisfy $\Delta_2\ll_C\sqrt{nE}+E'/n\ll_C n^{11/4}$, and $\Delta_j\ll n^{5-j}$ for $3\le j\le5$. Hence $\Delta_j\ll_C n^{(6-j)(1-a)-0.03}$ for $2\le j\le5$. At sampling probability $p=n^{a-1+0.002}$, the expected numbers of sampled smaller conflicts divided by $np$ have exponents at most $-0.094,-0.292$. Those for overlapping six-edges have exponents at most $-0.03+0.002(11-j)<0$. Pairs in a common packet have expected count $O_C(n^2p^2/J)=o(np)$ when $J\ge n^{0.303}$. Delete a point per such pair too. The linearization and Duke–Lefmann–Rödl step of that note therefore apply unchanged.

This result does not assume generic marker radii or generic internal perturbations. For generic marker radii alone, taking one point per sufficiently small packet would already be stronger. The proposition addresses every matched comparison even when there are many marker coincidences. It does not show that arbitrary point sets admit the required marker separation and directional tolerances.
