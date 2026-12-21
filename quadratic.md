# A quadratic number of field generators and a few exceptional hyperbolas

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

Write $\alpha(P)$ for the largest size of a rainbow subset of a finite general-position planar point set. Let $K(A)$ denote the subfield of the reals generated over $\mathbb Q$ by both coordinates of all points in $A$. Degrees of points refer to the field generated jointly by both coordinates.

**Theorem.** Suppose $\alpha(P)<k$. There is $A\subset P$ of size $O(k^2)$ such that every point has degree at most two over $F=K(A)$. The points of degree exactly two lie on $O(k^{9/10})$ nondegenerate rectangular hyperbolas defined over $F$. Each such point has its conjugate opposite to it on one of those hyperbolas. One may replace $9/10$ by any fixed exponent greater than $4/5$, with a corresponding change to the constants.

The first assertion has a short proof that uses neither a planar incidence bound nor a hypergraph independence theorem. The bound on exceptional hyperbolas additionally uses the estimates already employed in the curve and filter notes. The theorem does not imply $|P|=O(k^2)$, since an arbitrarily large set of points can have rational coordinates.

## 1. Moving one point

For complex affine points put $z=X+iY$, $w=X-iY$ and $U_x(a)=(z_a-z_x)/(w_a-w_x)$. All required denominators, squared distances and triangle determinants are nonzero on any image of an original real triple under a field embedding. If $x'$ is the image of $x$ under an embedding fixing $a,b$ and
$$
R^2(xab)=R^2(x'ab),
$$
then one of the two functions
$$
a\mapsto U_x(a)/U_{x'}(a),\qquad
a\mapsto U_x(a)U_{x'}(a)
$$
takes equal values on $a,b$. Indeed with $v=U_x(a)/U_x(b)$ the identity
$$
v+v^{-1}=2-\frac{\|a-b\|^2}{R^2(xab)}
$$
follows by the sine rule for real points and continues as a rational identity over $\mathbb C$. The two possible values of $v$ are reciprocal.

The first kind of level set has equation
$$
(z-z_x)(w-w_{x'})=\lambda(z-z_{x'})(w-w_x)
$$
and is a circle or line, allowing degeneration or nonreal coefficients. Here and below $x'\ne x$, so this is not the zero equation. It contains at most a constant number of input points. In fact a real irreducible circle or line uses general position, a nonreal irreducible conic uses intersection with its conjugate and reducible conics use the line bound. The second kind has equation
$$
(z-z_x)(z-z_{x'})=\mu(w-w_x)(w-w_{x'}),
$$
with $\mu\ne0$. Its quadratic part is nonsingular and of trace zero. If it contains more than four input points it is an irreducible real rectangular hyperbola, with center $(x+x')/2$ and containing $x$. To see reality use conjugation and Bézout, then normalize by a nonzero coefficient. Reducible cases are unions of lines.

In particular, given $x,a$ and two distinct alternatives $x',x''$ different from $x$, there are only $O(1)$ choices for an input $b$ satisfying both equalities of squared radii. Indeed only two irreducible real hyperbolas could give more than boundedly many points separately, and those have different centers. They meet at at most four points. We use only conjugates for which the other points in the indicated triple are fixed. No ordering or reality assumption on the first alternative is needed.

## 2. First extension

Begin with the anchors $A_0$ of [the exchange theorem](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/exchange.md), $K=K(A_0)$. Thus $|A_0|\le2(k-1)$ and each point of $P$ has degree at most $D=144$ over $K$. For this degree assertion the equations use coefficients in $K$ after clearing denominators. Every conjugate of an intersection of two distinct irreducible components of a product of degree at most twelve is another such intersection, and the total size of this finite set over $\mathbb C$ is at most $12^2$ by Bézout. This also covers nonreal components and repeated factors. Alternatively the original circle reconstruction gives $D=8$ with $O(k\log k)$ anchors, adequate here.

Greedily adjoin to $K$ the coordinates of any point of degree at least three over the current field until no such point remains. If $m$ points were adjoined, their joint degree over $K$ is at least $3^m$. For counting only, repeatedly remove from this list any point of degree at most two over the field of all the others and $K$. On the remaining set $S$, with $N=|S|$, the joint degree over $K$ is at least $(3/2)^m$ and at most $D^N$. In particular $m=O(N)$.

For each $x\in S$ there are two distinct alternative images of $x$ under embeddings fixing $K$ and $S\setminus\{x\}$. Every triangle of $S$ having the same radius as a different triangle of $S$ has a vertex exclusive to it. Moving that vertex preserves its squared radius since the other triangle is fixed. Section 1 shows that, for each ordered pair $x,a$, at most $O(1)$ choices of $b$ can occur with $x$ exclusive. Thus at most $O(N^2)$ triangles belong to repeated classes. Sample points independently with probability $c/\sqrt N$ and delete one point per sampled triangle of this kind. With $c$ small enough the expected remainder is $\gg\sqrt N$, and the remainder is rainbow. Hence $N=O(k^2)$ and $m=O(k^2)$.

Keep all $m$ adjoined points, including the ones removed for counting. They and $A_0$ generate a field $E$ over which every point has degree at most two. This proves the first assertion.

## 3. Second extension and assigned centers

For every point $x$ of degree two over $E$, its unique other image $x'$ is real and the midpoint $c_x=(x+x')/2$ is in $E^2$. Call this its assigned center. Greedily adjoin to $E$ points still of degree two over the current field, subject to the following restriction on the selected set $T$. For every nondegenerate real rectangular hyperbola $H$ with center $c$, the number of selected points on $H$ assigned to $c$ is at most
$$
B=\lceil k^{11/10}\rceil .
$$
Stop when no such choice is available. The selected quadratic extensions are independent. Indeed the joint field over $E$ has degree $2^{|T|}$ and is a compositum of quadratic extensions, so every point admits its conjugate while fixing all other selected points. In particular $x'\notin T$ for each $x\in T$, and distinct points of $T$ assigned to $c$ cannot be opposite about $c$.

We prove $N=|T|=O(k^2)$. We can assume $N\ge k^2$ and $N$ sufficiently large. Thus $B\ll N^{0.55}$. For a rectangular hyperbola $H$ let $r_H=|T\cap H|$ and $t_H$ be the assigned count of the preceding paragraph. Call $H$ heavy if $r_H\ge N^{0.49}$.

**Number of heavy curves.** The family of rectangular hyperbolas has dimension four, being defined by the five coefficients of
$$
u(X^2-Y^2)+2vXY+lX+mY+h=0
$$
up to a common factor. The [Sharir–Zahl](https://arxiv.org/pdf/1604.07877#page=5) rich-curve inequality used in [the extension note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/filter.md), §1, estimates the number of curves with richness in $[r,2r)$ by
$$
O_\epsilon(N^{4+\epsilon}r^{-8}+N^2r^{-3}+N/r).
$$
It applies here since the heavy curves are irreducible and any five distinct points on one determine the conic uniquely by Bézout, giving a polynomial-sized family. Summing from $N^{0.49}$ upwards yields $M=O(N^{0.54})$ heavy curves, with slack since the three exponents are $0.08+\epsilon,0.53,0.51$. For any $M$ distinct such conics the total incidence $I$ satisfies $I^2\le N(I+4M^2)$ by Cauchy and Bézout. In particular
$$
\sum_{H\text{ heavy}}r_H=O(N^{1.04}). \qquad (1)
$$

## 4. Triangles with two or three exclusive vertices

Call a support of size $j$ the union of two distinct triangles of equal radius on $j$ vertices. For a five- or six-point support consider one triangle $xab$ of the pair and two of its exclusive vertices $x,a$. Moving either gives the identity of §1, independently. For each of these vertices use a level-set equation from §1 containing the other two vertices. If both choices are possible one may use either. A small or degenerate level set contains at most four points. A level set with more than four points is a real rectangular hyperbola centered at the assigned center of the moving point.

If at least one of the two level sets is heavy, the whole triangle lies on such a curve $H$. If the other is different then, for fixed $x,a$ with $x$ supplying the heavy curve, there are $O(1)$ possibilities for $b$ by §1 and Bézout. In fact $H$ is determined by $x,a$ and $x'$, and the two possible level sets supplied by $a$ are determined by $a,x,a'$. These triangles number at most
$$
O\left(\sum_{H\text{ heavy}}t_H r_H\right)=O(N^{1.59}).
$$
We will forbid them. In a six-point support all three vertices are exclusive, so if there is any heavy level set we may compare it to each of the other two choices. We conclude that every triangle having a heavy level set either is forbidden above or lies on a heavy $H$ with all its exclusive vertices assigned to the center of $H$.

**Light triangles.** Forbid every triangle with a choice of two exclusive vertices whose chosen level sets are both light, meaning neither is a heavy hyperbola. This collection forms a 3-uniform hypergraph with maximum pair degree $O(N^{0.49})$. Indeed at least one of the two fixed vertices is among the two designated exclusive vertices, and it has at most two possible level sets through the other, each with $O(N^{0.49})$ points. For a six-point support the argument also works if all three are light.

There are $O(N^2\log(2N))$ light triangles. With distinct level sets, or a level set of bounded size, there are $O(1)$ choices of $b$ per ordered $x,a$. Otherwise both exclusive vertices are assigned to the center of the same $H$. It suffices to show
$$
\sum_{H:\ 2\le t_H\le N^{0.49},\,r_H<N^{0.49}}r_H t_H^2=O(N^2\log(2N)). \qquad (2)
$$
This uses only the ordinary Szemerédi–Trotter line incidence bound. For a fixed center $c$ write $n_c$ for the number of points assigned there. Translate by $-c$ and apply $(u,v)\mapsto (u^2-v^2,2uv)$. Distinct rectangular hyperbolas centered there become distinct straight lines in this plane. The map has multiplicity at most two on all points, and is injective on the assigned points, since none of those are opposite.

For dyadic $s\le t_H<2s$ the count of such lines at $c$ is $O(n_c^2/s^3+n_c/s)$ by Szemerédi–Trotter. First take centers with $s\le\sqrt{n_c}$. The incidence bound with all $N$ points at that center, multiplied by $O(s^2)$, gives
$$
O(N^{2/3}n_c^{4/3}+Ns^2+n_c^2/s).
$$
Summing over these centers costs $O(N^2)$ per dyadic interval because $s^2\le n_c$ and $\sum n_c=N$. For the remaining centers there are $O(N/s)$ curves in total. The Cauchy and Bézout argument of §3 bounds the weighted sum by $O(Ns^2+N^{3/2}s)=O(N^2)$ since $s\le\sqrt N$. This proves (2).

**Surviving five- and six-point supports.** Both triangles now use heavy curves and each has all of its exclusive vertices assigned to the corresponding center. For five-point supports on the same curve there are at most $O(r_H t_H^3)$ choices, by specifying the shared pivot and three other vertices, then completing the prescribed radius through a fixed pair. For distinct heavy curves the shared pivot is one of at most four intersections and there are $O(t_H t_{H'}\min(t_H,t_{H'}))$ choices for the other four. In either estimate the last completion uses the two-circle rule in general position. The total is
$$
O\left(B^3\sum_H r_H+B(\sum_H r_H)^2\right)=O(N^{2.69}). \qquad (3)
$$
For six-point supports the two triangles use only assigned vertices. The square sum of the radius multiplicities on the $t_H$ assigned points is $O(t_H^{9/2})$ by [the curve note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/curves.md), §3. Summing the cross terms by Cauchy gives
$$
O\left((\sum_H t_H^{9/4})^2\right)
=O\left(B^{5/2}(\sum_H r_H)^2\right)=O(N^{3.455}). \qquad (4)
$$
Both sums in (3) and (4) are for heavy curves only.

## 5. Four-point supports

For a conflict $R(xab)=R(yab)$, the points $x,y$ are exclusive. If either of their level sets through $a,b$ is light, there are $O(N^{2.49})$ possibilities in total, by choosing the exclusive point and one shared point, then the second shared point from the level set, and finally completing the prescribed radius.

If both are heavy, the two hyperbolas must be different. To verify this, suppose they agree and normalize by similarity to $uv=1$. The points have distinct nonzero parameters $s_j$ in $(s_j,1/s_j)$. Opposites correspond to changing the sign. Put $q_j=s_j^2$. The radius formula of [the hyperbola note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/hyperbola.md), §1, gives
$$
4R^2(xab)=\frac{(1+q_x q_a)(1+q_x q_b)(1+q_a q_b)}{q_x q_a q_b}.
$$
Equality with the value at $y$ forces either $q_x=q_y$ or $q_xq_yq_aq_b=1$. The first is impossible since $x'=2c_x-x$ cannot equal $y$. In the second case the signed product $s_x s_y s_a s_b$ is $1$ or $-1$. Four distinct points on this normalized hyperbola are concyclic precisely if their parameters have product $1$. Indeed the substituted circle equation is a monic quartic of constant term one, and conversely every such monic quartic is a circle equation after substitution if it has four such real roots. If the sign is positive, general position fails. If the sign is negative, replacing $x$ by $x'$ gives the same contradiction, since an embedding fixing $a,b,y$ preserves the nonvanishing circle determinant. This argument uses the similarity only as a geometric normalization, without needing its coefficients fixed by the embedding.

Thus the two heavy curves are distinct. Their common points $a,b$ admit boundedly many choices by Bézout. By (1) their total contribution is $O((\sum_H r_H)^2)=O(N^{2.08})$. Hence all four-point supports together have count $O(N^{2.49})$.

## 6. Sampling and conclusion

Take independent samples with probability $p=N^{-0.499}$. The sample size is $\asymp Np=N^{0.501}$ with high probability. The unwanted triangles involving a heavy and a different level set, all four-point supports and the surviving five- and six-point supports of §4 have total expected sampled count
$$
O(N^{1.59}p^3+N^{2.49}p^4+N^{2.69}p^5+N^{3.455}p^6)=o(Np).
$$
Different light triples intersecting in a pair have expected sampled count $O(N^{2.49}\log(2N)p^4)=o(Np)$ by the pair degree bound. Finally the expected number of sampled light triples is $O(N^2\log(2N)p^3)$. By concentration and Markov there is one sample satisfying the above size and upper estimates. Delete one point from each unwanted object and from each overlapping pair of light triples. The remaining set has $\asymp Np$ vertices, and every conflict on it contains an edge of a linear 3-uniform hypergraph with average degree
$$
d\ll Np^2\log(2N)=N^{0.002}\log(2N).
$$
The [Duke–Lefmann–Rödl bound](https://www.tu-chemnitz.de/informatik/ThIS/downloads/publications/lefmann_no_three_submitted.pdf#page=5) for linear uniform hypergraphs, as used in [the extension note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/filter.md), §2, now gives an independent set of size $\gg\sqrt N$. Indeed for $d\ge N^{0.001}$ it gives $\gg Np\sqrt{\log d/d}$, and for smaller $d$ elementary deletion gives $\gg Np/\sqrt{1+d}$. This set is rainbow. Thus $N=O(k^2)$.

Adjoin all selected $T$ to the first field $E$ to obtain $F=K(A)$ with $|A|=O(k^2)$. Every point still quadratic over $F$ would have passed the degree test at the end of §3, so belongs to a saturated hyperbola with $B$ selected points assigned to its center. Such curves are defined over $F$ by their center and two selected nonopposite points. Equivalently, the image line in §4 is determined over $F$. For large $k$, $B^2\gg k^{2.2}\gg N$, so the same Cauchy and Bézout argument bounds the number of saturated curves by $O(N/B)=O(k^{9/10})$. The other conjugate is precisely the opposite point on that curve. The finitely many small values of $k$ can be covered by adjoining all points using the elementary finite bound for $n_k$.

To replace $9/10$ by any exponent in $(4/5,9/10)$, write $B=\lceil k^{2b}\rceil$ with $0.55<b<0.6$. Use richness threshold $N^{0.5-\eta}$ and sample $p=N^{-0.5+\eta/10}$, for sufficiently small fixed $\eta>0$. The [Sharir–Zahl](https://arxiv.org/pdf/1604.07877#page=5) rich-curve inequality gives $M=O(N^{0.5+3\eta})$ and $\sum r_H=O(N^{1+3\eta})$. The exponents in the bounds on unwanted heavy triangles, surviving five-point supports and surviving six-point supports become at most
$$
1+3\eta+b,\quad
\max(1+3\eta+3b,2+6\eta+b),\quad
2+6\eta+5b/2.
$$
At $\eta=0$ these are strictly below $2,3,7/2$ respectively, so their sampled counts are $o(Np)$ for sufficiently small positive $\eta$. The four-point bound and the bound on pairs of light triples use exponent $2.5-\eta$ up to a logarithm, which still suffices since $3\eta/10<\eta$. The line incidence argument applies unchanged. Use $d\ge N^{\eta/10}$ for the linear hypergraph bound in this version. Below that cutoff elementary deletion gives $\gg N^{1/2+\eta/20}$ points. This gives exceptional exponent $2-2b$.

## 7. Arithmetic consequences and limitations

If $K$ is the field of the exchange anchors then $[F:K]\le144^{O(k^2)}$. The extension $K(P)/F$ is multiquadratic. It can be generated by $O(k^{10/3})$ independent square roots. Here is a short argument for that last claim. Choose any inclusion-minimal subset $S\subset P$ generating $K(P)$ over $F$, and put $N=|S|$. Every $x\in S$ admits a nonidentity conjugate fixing all other members. In each repeated triangle a chosen exclusive vertex yields one level set from §1. With richness cutoff $10\sqrt N$, light triangles number $O(N^{5/2})$. The heavy curves have total richness $O(N)$ directly by the Cauchy and Bézout argument, as $10\sqrt N$ exceeds the coefficient of $M\sqrt N$ in that estimate. Four-point conflicts cost $O(N^3)$ unconditionally. Those on five or six vertices involving a light triangle cost $O(N^{7/2})$ and $O(N^{9/2})$, respectively, by the two-circle rule. For heavy-heavy pairs, disjoint conflicts cost $O((\sum r_H^{9/4})^2)=O(N^{9/2})$ by [the curve note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/curves.md). With one shared vertex the same-curve case costs $O(\sum r_H^{11/3})=O(N^{11/3})$ by [the curve note](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/curves.md), and distinct curves cost $O(N^3)$ as in §4. Sampling at rate $cN^{-7/10}$ and deleting one point per conflict gives $\alpha(S)\gg N^{3/10}$. Hence $|S|=O(k^{10/3})$ as claimed.

Every realizable equality pattern of a bad set admits an algebraic model with the same assertions and the joint degree bounds below. The reconstruction tables admit algebraic anchor realizations by transfer for real closed fields, so their slots are algebraic. The direct argument in §8 gives a joint anchor field of degree $\exp(O(k))$ over $\mathbb Q$. In that model $[F:\mathbb Q]\le\exp(O(k^2))$ and the entire coordinate field has degree at most $\exp(O(k^{10/3}))$. This is a joint degree bound. It neither lowers the known worst-case evaluation time nor bounds the size of the subset already defined over $F$.

## 8. Algebraic realization of the anchors

To justify the last field bound, use the fixed-degree sign tests of
[the exchange paper, §3](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/exchange.md). The signs realized at the
$O(k)$ real anchor coordinates determine all the relevant equalities
and inequalities between the selected slots. A realization of the
same signs can be chosen with joint degree $\exp(O(k))$ over
$\mathbb Q$. Here are details independent of the number of tests.

In $m$ variables with a finite list of rational polynomials of degree at most $d$,
fix any realizable vector of signs and any witness $x$. Put
$G$ equal to the sum of squares of tests required to vanish and
$D=d+1$, increasing $d$ to at least one. Choose a rational center
$w$ sufficiently close to $x$ that the closed ball about $w$
through $x$ in the $\ell_{2D}$ norm satisfies every strict test.
For $t>0$ minimize

$$
 G(u)+t\sum_{j=1}^m(u_j-w_j)^{2D}.
$$

Minimizers exist by coercivity. By comparison with $x$, they lie
in the ball and $G(u)=O(t)$. A limit along a subsequence as $t$
tends to zero therefore realizes all required signs.

Over $\mathbb Q(t)$ the gradient equations have relatively prime
leading monomials $u_j^{2D-1}$ in graded order, so the quotient
algebra has dimension at most $(2D-1)^m$. For any rational linear
form its multiplication matrix gives an annihilating characteristic
polynomial of this degree at all critical points, by Cayley–Hamilton.
After clearing denominators the polynomial identity specializes
for all $t>0$ outside a finite set. Divide out the maximal common
power of $t$ in the coefficients and take the limit along the chosen
subsequence. This gives a nonzero polynomial of degree at most
$(2D-1)^m$ over $\mathbb Q$ vanishing on the limiting value of
the linear form. The argument works separately for each form at
the same limit. Applying it first to coordinates and then to a
primitive rational linear combination proves the joint bound.

All chosen slots of the exchange construction are algebraic over
this anchor field with individual degree at most 144. Applying
§§2–7 to the resulting bad set with these anchors gives the
claimed model. This establishes existence without giving a
height bound for the rational center $w$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
and checked these arguments at Fahd Afwallah's request. They
await external review.
