# Counting bases for a curve of pivot pairs

**Preliminary argument for further scrutiny.** This draft has not passed independent review and is outside the submitted results. In particular check the cases of the two independent classes below, including the moving zeros on a projective model. Here (1) means the comparison in [the definable curve note](../definable.md). A residual tie means that the two triangles have no common side length. We retain equation numbers (4)–(7) for this calculation.

Let $C$ be a curve of pivot pairs $(X,Y)$ as in [the product note](../rigidity.md) §5. Both plane projections are nonlinear and noncircular. For ordered anchor tuples satisfying (1) identically on $C$ and admitting at least one residual tie there, we claim a bound $O_D(B)$, where $B$ is the maximum population of $P$ on a plane curve of some bounded degree depending on $D$. This would improve the $O_D(n)$ remainder of that note. The examples on hyperbolas remain consistent since $B\asymp n$ there.

Use the decomposition into parameter varieties $S$ of [the product note](../rigidity.md) §5, adding the open condition that a residual tie exists on $C$ (the relevant side-length differences cannot vanish identically). We use the notation $z,w,Z,W$ of [the definable curve note](../definable.md) §1 for the coordinates on $C$. By §§5–7 of [the product note](../rigidity.md) a variety of dimension $\ge3$ is excluded, and dimension at most one costs $O_D(B)$ by projection onto a nonconstant anchor. In dimension two with no dominant anchor the same proof in that note either gives the product theorem and a common length, or one anchor on a line or circle. Such an anchor takes at most three input values and the other anchor of its base at most $B$, and the partner bound of §5 applies. Thus suppose $S$ has dimension two with anchor $a$ dominant, after exchanges.

### Classes of anchor coordinates

Say that two nonconstant isotropic coordinates of the anchors have the same class if they are algebraically dependent on $S$. This is an equivalence relation by transitivity for single nonconstant functions. By [the product note](../rigidity.md) §5 each class occurs on both sides, and reality permutes classes by conjugation. The two classes of $z_a,w_a$ are distinct, and after exchanging $c,d$ and possibly reflecting the target, they include $z_c,w_c$, respectively. Both $a,c$ are dominant.

If $b$ is dominant and the classes of $z_b,w_b$ differ from those of $a$, there are four classes on each side. The unique-coordinate argument of [the product note](../rigidity.md) §6 applies without any dimension assumption, giving $Y=g(X)$, $c=g(a),d=g(b)$ up to reflection. Indeed every fiber over $z_a$ on the normalization of $C$ is entirely made of zeros for generic parameters as $a$ is dominant. The argument works in reverse at $z_c$ for the same reason. Equating the generic fibers gives a fractional linear map. A reversed coordinate pairing for the other anchor would make $z,w$ Möbius-equivalent, impossible on a nonlinear noncircular real projection. Thus the same map acts on both bases. For nonaffine $g$, [the product note](../rigidity.md) §6 shows that its pole $r$ lies on $ab$ and $|(a-r)\cdot(b-r)|$ equals the inversion scale. This preserves $|a-b|$ by the inversion distance formula, excluding residuality. The affine case is an isometry.

### A curve-valued second anchor

If $b$ ranges on a curve, its two coordinates form one class fixed by conjugation. This forces $d$ to range on a curve in the same class. Thus $(b,d)$ varies on a curve, and as above uniqueness of the other classes implies $Y=g(X), c=g(a)$, allowing a target reflection. Generic fibers of $S$ over $(b,d)$ have dimension one.

Choose generic real eligible fibers using the submersion theorem on the dense smooth real locus over the smooth base curve. In particular these fibers contain infinitely many real tuples, and after deleting any fixed proper algebraic subset of $S$ one can still take such fibers. At fixed $(b,d)$ the anchor $a$ varies since $c=g(a)$.

Write $q(T)=|g'(T)|$ in the orientation-preserving coordinates, either a constant or $k/Q(T-r)$ for a positive constant $k$ and fixed finite pole $r$. Then $Q(g(X)-g(a))=q(X)q(a)Q(X-a)$. For unit real normals $e$ to $ab$ and $e'$ to $cd$, (1) gives

$$
 (e'\cdot(g(X)-d))^2=q(a) q(X)\frac{Q(g(X)-d)}{Q(X-b)}
 (e\cdot(X-b))^2. \tag{4}
$$

First suppose one of the directions of $ab,cd$ is fixed on such a fiber. Then both are fixed and $q(a)$ is fixed as well. Indeed dividing one instance of (4) by another shows the other linear forms agree up to a scalar on the corresponding nonlinear projection, forcing proportional normals. For nonaffine $g$, this places $a$ on a circle as well as a line, impossible. For affine $g$ of scale $\lambda$, the fixed line of $ab$ and that of $a g^{-1}(d)$ coincide since they share infinitely many values of $a$. Equation (4) reduces to $Q(X-b)=\lambda^2 Q(X-g^{-1}(d))$. The source is neither a line nor a circle, so $\lambda=1$ and $b=g^{-1}(d)$, contradicting residuality.

If neither direction is fixed, two tuples have both directions different. Indeed if any two agree in at least one coordinate of their direction pair, one coordinate is fixed on the whole set.

Choose a single rational square root $H(X)$ on $C$ of $q(X)Q(g(X)-d)/Q(X-b)$, available from any one such identity. The signs in (4) can be absorbed into the normals since the equality holds in a field. Two bases with distinct directions on both sides give an invertible real matrix $M$ with

$$
 g(X)-d=H(X)M(X-b),\qquad
 Q(X-b)=q(X) Q(M(X-b)). \tag{5}
$$

For nonaffine $g$ the source projection lies on the quartic

$$
 Q(X-b)Q(X-r)-k Q(M(X-b))=0.
$$

An absolutely irreducible real plane divisor of this quartic other than a line or circle must have degree four. Its highest part divides $Q(X)^2$ over the reals, and in degree two this forces a circle. Thus the projection fixes the normalized quartic. Its cubic term fixes $b+r$, so at most one $b$ is possible. This contradicts variation of $b$ over the dense real collection of fibers.

For affine $g$ of scale $\lambda$, (5) forces $M$ to be a similarity since a homogeneous quadratic in $X-b$ cannot contain the nonlinear source projection unless zero. The first equation in (5), translated back by $g^{-1}$ and writing $e_0=g^{-1}(d)$, says

$$
 \det(X-e_0,U(X-b))=0
$$

for a fixed orthogonal $U$ depending on the fiber. Moreover $a-e_0$ is parallel to $U(a-b)$ for every eligible tuple in the fiber. This follows by substituting (5) in (4), taking signs in the function field and comparing real linear forms in $X-b$ on the nonlinear source. If the determinant polynomial is nonzero, its zero conic must equal the fixed source projection, forcing $a$ onto it. This cannot happen for parameters outside the proper closed subset where $a$ lies on that fixed curve, which can be excluded before choosing real fibers. If the determinant polynomial is zero, $U$ is scalar and $e_0=b$. Then all three points are transformed by $g$, so $\lambda=1$ and residuality is excluded.

### Two independent classes

It remains when every nonconstant coordinate belongs to one of the classes of $z_a,w_a$. Include the case that $b$ or $d$ is constant. The coordinate map of $S$ has closure the product of two curves for these classes, since their joint dimension is two. Work on their independent smooth projective models with variables $t,u$, exchanged by complex conjugation. Use lower-case functions $A(t),B(t)$ for coordinates belonging to $t$, and their conjugates $A^*(u),B^*(u)$. The source is in one of two forms,

* parallel, with $a=(A,A^*)$, $b=(B,B^*)$ in isotropic coordinates,
* crossed, with $a=(A,A^*)$, $b=(B^*,B)$.

Take the parallel convention for constant $b$. There are the same two choices on the target. For a generic point of $C$ put

$$
 h(t)=\frac{z-A(t)}{z-B(t)},\quad
 j(u)=\frac{w-A^*(u)}{w-B^*(u)}
$$

in the parallel case and

$$
 h(t)=(z-A(t))(w-B(t)),\quad
 j(u)=(z-B^*(u))(w-A^*(u))
$$

in the crossed case. Use $H,J$ on the target. Direct substitution expresses (1) as

$$
 L(t,u)\frac{h j}{(h-j)^2}=L'(t,u)\frac{H J}{(H-J)^2},\qquad
 L=Q(a-b),\quad L'=Q(c-d). \tag{6}
$$

The suppressed common factor is $-4$. In both forms $h,j$ are nonconstant in their respective variables for generic points of $C$. For parallel pairs this follows by varying $z$ and using $a\ne b$ generically. For crossed pairs it follows by linear independence of $1,z,w$.

We record two elementary facts about (6).

* In the parallel case write $p(t)=(z-A(t))(z-B(t))$, and in the crossed case $p=h$. Use $P$ for the target version. For generic points of $C$ the moving zeros on the $t$-curve of $p$ and $P$ agree, including multiplicity. Indeed a generic zero in either factor avoids every fixed exceptional $t$, including zeros and poles of the anchor functions, fixed base collisions and points where a constant factor could degenerate. For a generic $u$, $L,L'$ are units at that zero, and $j,J$ are finite and nonzero. A zero or pole of $h$ yields the same positive order for the left side of (6), and vice versa for $H$. There is no cancellation between $z-A$ and $z-B$ at their moving zeros, since $A\ne B$ in the parallel case. In the crossed case two coincident moving zeros are counted twice. Thus the divisors of $P/p$ in $t$ are supported at fixed poles of anchor functions, with constant multiplicities for generic points of $C$. Comparing to one fixed generic point of $C$, a rational function on a projective curve with zero divisor is constant. Therefore

$$
 P(t)=D(X,Y)E(t)p(t). \tag{7}
$$

The same holds for $u$.
* A moving prime divisor in $(t,u)$ dominating both factors must have matching parity in $L$ and $L'$, since in (6) the one-variable factors have no such divisors and the denominators are squares.

If both forms are parallel, $L,L'$ are separated products of one-variable functions. Thus for generic fixed $(X,Y)$ the quotient $(H-J)/(h-j)$ factors as a product of functions of $t$ and $u$. Its square does, and the same follows for the quotient by evaluating on the four corners of a rectangle, with sign fixed to $+$ on the diagonal. Comparing the identity $H-J=r(t)s(u)(h-j)$ at two generic values of $u$ shows $H$ is fractional linear in $h$, and likewise $J$ in $j$, by solving for $r$. The maps agree by setting $h=j$ in the identity. If $b,d$ both vary then $h$ has a moving zero over $A=z$ and a moving pole over $B=z$. By the moving-zero observation $H$ is a zero or pole at each of these. Thus the common map preserves $\{0,\infty\}$, even if there are additional fixed zeros or poles. This makes the kernels in (6) identical and $L=L'$. If only one of $b,d$ is constant, on that side poles are fixed and there is only one moving zero fiber, while on the other side there are both a moving zero and a moving pole. A fractional linear map cannot send one value to two different ones. If both are constant, the unique-coordinate argument gives $Y=g(X), c=g(a)$ with $a$ free in the plane. The real pole-line argument of [the product note](../rigidity.md) §6 applied to $f(b,a,X)=f(d,g(a),g(X))$ forces the pole of nonaffine $g$ onto every line $bX$, hence to $b$. Two different extended lines through the pole intersect at the pole and infinity, so their two image lines share just one finite point, forcing $d=g(\infty)$. In that case the right side is a similarity multiple of the radius of the triangle $\{0,a/|a|^2,X/|X|^2\}$ in coordinates with $b=0$, so relative to the left side the radius factor is $k/(|a||X|)$, impossible for free $a$. In the affine case one gets $d=g(b)$ and an isometry.

If both forms are crossed, (7) gives $H=D E h$, $J=D_1 E_1 j$. We claim $D/D_1$ is constant on $C$. Otherwise take a zero or pole of this ratio on the smooth projective model. For generic $t,u$, $h/j$ is finite and nonzero there, since $h,j$ have the same pole orders in the coordinates of $X$ and their factors avoid any fixed finite value. Also $h/j$ is nonconstant on $C$, since a constant would put $X$ on a curve $(z-A)(w-B)=c(z-B^*)(w-A^*)$, a line or circle on the real projection. Equation (6) is now impossible there since $H/J$ has a zero or pole, so its kernel vanishes while the other kernel is finite nonzero or has a pole. Thus $H/J$ is a fixed multiple of $h/j$ for given generic $t,u$. Comparing the unique double pole of $v/(v-1)^2$ in the free nonconstant variable $v=h/j$ gives multiple one and $L=L'$.

Finally let the source be crossed and the target parallel, exchanging the two if needed. By the parity observation, the divisors of $A(t)=B^*(u)$ and $B(t)=A^*(u)$ coincide on the generic locus, since each is reduced generically and every component dominates both factors. Hence

$$
 B=m(A),\qquad A^*=m(B^*)
$$

for one fractional linear $m$. In fact these identities first give a rational map from the common value in the first equation to the common value in the second, by constancy on generic fibers, and the reverse gives its inverse. Conjugation yields $m^*=m^{-1}$. Now

$$
 p(t)=(z-A)(w-m(A))
$$

is, up to factors separated in $(X,Y)$ and $t$, the quadratic polynomial in $A$ with roots $z$ and $m^{-1}(w)$. The three coefficients $1,z+m^{-1}(w),z\,m^{-1}(w)$ are linearly independent on $C$, since a dependence would make $z,w$ Möbius-equivalent. Thus the family of functions $p(t)$ of $(X,Y)$ as $t$ varies spans a three-dimensional space, and the field generated by their ratios is exactly

$$
 \mathbb C(z+m^{-1}(w),z\,m^{-1}(w)).
$$

The latter field is stable under conjugation, which transforms the unordered pair of roots into the pair obtained by applying $m$ to each and exchanging them. But by (7) this is also the field generated by ratios of $P(t)$ as functions on $C$, and the span of $P(t)$ still has dimension three. Since $P(t)$ is quadratic in $Z$, its span is $\langle 1,Z,Z^2\rangle$ and that field is $\mathbb C(Z)$. Conjugation stability now forces $\mathbb C(Z)=\mathbb C(W)$, contradicting the nonlinearity and noncircularity of the target projection. This concludes the cases.

## Conditional corollary of the refinement

Assuming the refinement above, every complete bipartite graph $U\times V$ of residual ties with both sides larger than an absolute constant has both sides covered by boundedly many algebraic curves of absolutely bounded degree, respectively in four and eight dimensions. In particular both populations are $O(B)$ for the corresponding absolute degree in the definition of $B$.

Indeed use Theorem 2 of the definable curve note and discard the boundedly many pivot pairs on pieces with a constant, linear or circular projection. Each fiber in the pivot pairs has size at most two at any one tuple. On every remaining irreducible component the two projection closures are nonlinear noncircular curves. The component cannot be two-dimensional, since then it is their product and (1) makes each side constant in its own variable. Every nonzero level lies on a union of circles. Hence $U$ is covered as claimed, and one real irreducible curve $C$ so obtained carries an eligible pair and all identically cleared equations from $V$. On a pair from $U$ all side-length inequalities hold at once, so every tuple qualifies for the proposed refinement. Positive-dimensional tuple components there have dimension at most one unless an anchor ranges on a line or circle. In the latter case there are at most three possible input values of that anchor, and each cut by such a value has dimension at most one, since the anchor varies on the original irreducible surface. The resulting finite exceptional sets may always be covered by lines. This proves the claimed covering. It does not settle the numerical barrier for unrestricted incidences in [the partition calculation](partitions.md).
