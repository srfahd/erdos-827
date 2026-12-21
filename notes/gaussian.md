# Rainbow subsets of generic complex projections

**Working calculation outside the submission.** This draft has not passed independent review.

Let $X$ be a finite subset of $\mathbb C^d$. For a complex linear functional $\ell$ take $\ell(X)$ in the Euclidean plane. A generic assertion below holds outside a proper real algebraic subset of the parameter space. A rainbow subset has all points distinct, no three collinear, no four concyclic and distinct circumradii on all triangles.

Suppose $K$ is a finite field of odd size $q$ and $\phi:X\to K^m$ has $N$ distinct values. Assume that for every two nonzero parallel differences in $X$, their images are linearly dependent over $K$. Then generic $\ell(X)$ has a rainbow subset of size at least

$$
 \frac{Nq}{q^2+N-1}\ge\frac12\min(N/q,q).
$$

In particular, suppose $X$ lies in a discrete Gaussian lattice $\Lambda\subset\mathbb C^d$, so $i\Lambda=\Lambda$. Write $n=|X|$ and $D=\mathrm{diam}(X)/\lambda_1(\Lambda)$ using Euclidean distance and the shortest nonzero lattice vector length. If $D\le Cn^{1/4}$, then the subset has size $\gg_C\sqrt n$. The same holds for a translate. This does not require the entire projection to be in general position.

## Proof of the finite field assertion

Choose one representative of each value of $\phi$. Compose with a uniform random affine $K$-linear map to $K^2$, so images of any two representatives are independent uniform. For each of the $q$ labels on $\mathcal P=\{(x,x^2):x\in K\}$ the occupancy $Z$ has $\mathbb EZ=N/q^2$ and $\mathbb EZ^2=N/q^2+N(N-1)/q^4$. Thus $\Pr(Z>0)\ge (\mathbb EZ)^2/\mathbb EZ^2=N/(q^2+N-1)$. Fix a map attaining at least the displayed expected number of occupied labels. Keep one point per occupied parabola label.

The retained points have no complex-collinear triple since dependence of differences is preserved and a line meets the parabola at most twice. Also no two distinct triples among the retained points are related by $z\mapsto az+b$ with $a\in\mathbb C^\times$, $b\in\mathbb C^d$. Indeed their label triples have pairwise corresponding parallel sides, and each label triangle is nondegenerate. Such triangles differ by a scalar and a translation by expressing the third side in the basis of the other two. Thus $u(x,x^2)+(v,w)$ belongs to $\mathcal P$ for three distinct values of $x$ and some $u\in K^\times$. The identity $u x^2+w=(ux+v)^2$ gives $u=1$, $v=w=0$ since $K$ has odd characteristic. Distinctness of retained labels would force the original triples to coincide.

## Projected radius comparison

This adapts the real projection argument of [Fernando Moreno Ruiz, section 4](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex), to complex linear functionals. Use indeterminates $z_1,\ldots,z_d$ as the coefficients of $\ell$ and independent $w_j$ for their conjugates. This is the complexification of real and imaginary coefficient coordinates by an invertible linear change. For each vector $a$ put $L_a=\sum_j a_j z_j$ and $M_a=\sum_j\overline{a_j}w_j$. For triangle differences $a,b$ from a common vertex the squared circumradius equals

$$
 -\frac{L_aL_bL_{a-b}M_aM_bM_{a-b}}{(L_aM_b-L_bM_a)^2}.
$$

The denominator base is irreducible since complex independence of $a,b$ makes it equivalent to the two-by-two determinant in independent linear coordinates. It shares no factor with the numerator. Thus equality of two such rational functions implies equality of the multisets of complex directions on their three sides by unique factorization of the linear forms in $z$. After reordering vertices, corresponding sides are parallel. As before the triangles differ by one scalar and a translation, which was excluded. Hence all comparisons, all distinctness conditions and all noncollinearity conditions hold generically after projection. A concyclic quadruple would violate a radius comparison.

## Application to Gaussian lattices

For a nonzero lattice choose a prime $p\equiv3\pmod4$ with $p>D$ and $p\asymp_C n^{1/4}$ by the prime number theorem in arithmetic progressions. The finitely generated free $\mathbb Z[i]$-module $\Lambda$ has a basis independent over $\mathbb C$, since its vectors and their multiples by $i$ form a real-linearly independent integer lattice basis. In these coordinates reduction mod $p$ gives $K=\mathbb F_{p^2}$ and preserves all parallel differences by reducing the vanishing two-by-two minors. It is injective on $X$ since any nonzero vector in $p\Lambda$ has length at least $p\lambda_1(\Lambda)$. The theorem follows.

More generally, without a diameter assumption, if one has a parallelism-preserving representation with $N\gg n$ and $q\asymp\sqrt n$ the same conclusion applies. The argument does not provide such a representation of arbitrary point sets. When $d=1$ all differences are parallel over $\mathbb C$, so $N\le q$ and the result gives no useful estimate on the unrestricted planar problem.
