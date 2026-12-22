# A rigid configuration with 1,517 triangles of one radius

**Fahd Afwallah · 22 December 2026 · Computer-assisted proof for review**

Call a pair of triangles *eligible* if they are vertex-disjoint, have
equal circumradii and have no side length in common. A comparison is
the equation $R_T^2-R_{T'}^2=0$ on the real coordinates of the points.
The common radius is free to vary.

**Theorem.** There is a labelled set of 400 real planar points, no
three collinear and no four concyclic, with a radius class consisting
of exactly 1,517 triangles. Within this class there are 1,092,217
unordered eligible pairs. The Jacobian of these comparisons has rank
796, with a nonzero gradient at each of the six vertices in every row.
Its kernel consists precisely of the four infinitesimal similarities.
Locally these comparisons determine the configuration up to similarity.

The comparison graph on the 1,517 triangles is connected. Even after
factoring out all row dependencies obtained by summing comparisons
around graph cycles, the space of dependencies has dimension **720**.
This gives a finite example for the [study of motions](motion-rank.md)
in which removing ties with a common side length still leaves many
dependencies. It gives no asymptotic obstruction to a stronger energy
bound for [Erdős 827](https://www.erdosproblems.com/827).

## 1. A rigid set of twenty points

Identify the plane with $\mathbb C$. The integer pairs `SEED`
and the list $\mathcal T$ of 37 distinct triples `TRIPLES` appear
at the start of the [certificate](experiments/rigid_product.py).
Divide the pairs by $s=10^{42}$ to obtain the rational starting
positions $y_0,\ldots,y_{19}$. Keep $y_0=0$ and $y_1=1$ fixed.
The other 36 real coordinates are free.

For $t=(i,j,k)$ put $a=p_i-p_j$, $b=p_i-p_k$,
$D_t=\det(a,b)$ and
$$
       g_t=4R_t^2=\frac{|a|^2|b|^2|a-b|^2}{D_t^2}.
$$
Use the first listed triple $t_0=(3,6,15)$ as the reference. The
36 functions to be set equal to zero are
$$
       F_t=\tfrac12\log(g_t/g_{t_0}),\qquad
       t\in\mathcal T\setminus\{t_0\}.
$$
The logarithms simplify derivative bounds. All numerical tests below
use integers and rational numbers.

The script checks the following strict bounds at $y$.

* Each point has norm less than 2. All squared pair distances lie in
  $(0.0018,3.4)$ and are separated by more than $5\cdot10^{-5}$.
* Every $|D_t|$ exceeds $0.00039$, and on $\mathcal T$ it exceeds
  $0.021$. For any vertex of any triangle, the absolute dot product
  of the two incident side vectors exceeds $6\cdot10^{-5}$.
* $2<g_{t_0}<3$ and $|g_t/g_{t_0}-1|<3\cdot10^{-41}$ on
  $\mathcal T$. In the sorted list of all 1,140 values of $g_t$,
  each consecutive ratio exceeds $1+7\cdot10^{-7}$ unless both
  entries are marked.

The derivative of $\log R_t$ at vertex $i$ is
$$
        \frac{a}{|a|^2}+\frac{b}{|b|^2}
           -\frac{(b_2-a_2,a_1-b_1)}{D_t}.
$$
Cyclic permutation gives the other two blocks. Subtract the
reference row and delete the columns of vertices 0 and 1. Round
each entry of this rational matrix $DF(y)$ to the nearest multiple
of $10^{-10}$. By exact elimination the rounded matrix has an
inverse $B$ of maximum absolute row sum less than 29. Thus in
the operator norm for the maximum coordinate norm,
$$
       \|I-BDF(y)\|_\infty\le 29\cdot36\cdot 10^{-10}/2<10^{-7}.
$$

**Contraction.** Take the closed coordinate ball of radius
$\rho=10^{-38}$ around $y$. Throughout it all side lengths lie in
$(0.04,2)$ by the triangle inequality. A unit change in the maximum
coordinate norm changes any side vector at derivative norm at most
$2\sqrt2<3$. Thus the first and second derivative norms of a
determinant are at most 12 and 18, by bilinearity. The first bound
also holds for dot products and squared lengths. Hence the marked
determinants have magnitude above $0.02$ throughout. The distance
separation and absence of right angles persist, with at most
$24\rho$ change in a difference of squared lengths and $12\rho$
in a dot product.

For a marked triangle, $\log R_t$ is the sum of three logarithms
of lengths minus $\log|D_t|$ and a constant. The Euclidean Hessian
of $\log|a|$ has operator norm $1/|a|^2$. Therefore, using two
independent unit directions in the maximum coordinate norm,
$$
     \|D^2F\|_\infty
       \le 2\left(\frac{27}{0.04^2}
                    +\frac{18}{0.02}+\frac{12^2}{0.02^2}\right)
       <10^6 .
$$
Since $|\log(1+t)|\le2|t|$ for $|t|\le1/2$, the map
$p\mapsto p-BF(p)$ moves $y$ by at most $29\cdot3\cdot10^{-41}$
and has derivative norm at most $10^{-7}+29\cdot10^6\rho<1/2$
on the ball. It maps the ball into itself and is a contraction.
At its fixed point $U=(u_0,\ldots,u_{19})$ we have $F=0$ and
$DF$ invertible. Every determinant still exceeds $0.00038$ in
magnitude, so $\|D\log g_t\|_\infty\le
2(9/0.04+12/0.00038)<10^5$ for all triples on the ball. A gap
between consecutive logarithms outside the marked class starts above
$\log(1+7\cdot10^{-7})>3.5\cdot10^{-7}$ and changes by at most
$2\cdot10^5\rho$. Thus every such gap persists.

The disjointness graph on $\mathcal T$ has 397 edges and minimum
degree 19 by enumeration. It is connected, as each connected
component would need at least 20 vertices. Each edge compares
triangles with no common side length since all 190 distances are
distinct. Equality of their log-radius derivatives along the edges
forces equality throughout the class. By invertibility of $DF(U)$
on the 36 free coordinates the motions vanishing at $0,1$ are
zero. Subtracting the unique infinitesimal similarity matching
the velocities at $0,1$ shows that all motions are similarities.
At an equality the differential of the log-radius difference
equals that of the squared-radius difference divided by $2R^2$.

## 2. The product and its comparison graph

Put $\omega=(-1+i\sqrt3)/2$ and set
$$
                     p_{ij}=u_i+\omega u_j,\qquad 0\le i,j<20 .
$$
Section 3 verifies general position. The 20 layers with $j$ fixed,
the 20 with $i$ fixed and the diagonal $i=j$ are all isometric to
$U$ since $|\omega|=|1+\omega|=1$. Distinct layers share at most
one point, so these 41 copies of $\mathcal T$ give $41\cdot37=1517$
distinct triangles of one radius.

Each triangle carries three unordered pairs of seed indices as
side labels. Because the seed distances are distinct, two sides in
any of the layers have equal length exactly when their labels agree.
The certificate forms the graph on the 1,517 triangles by checking
disjointness both of the product vertices and of the sets of side
labels. It counts 1,092,217 edges and checks that every vertex has
degree at least half the number of vertices. This implies connectivity.
Each comparison has six nonzero gradient blocks. Indeed the gradient
in a vertex vanishes only at a right angle there, as seen by putting
the opposite side at $(-1,0),(1,0)$ and differentiating
$R^2=1+((X^2+Y^2-1)/(2Y))^2$. Right angles were excluded in §1.

## 3. Exact checks on the product

For the finite checks replace $U$ by $y$ and $\omega$ by
$(-1+i v/s)/2$ with $v=\lfloor\sqrt{3s^2}\rfloor$. For integer
seed pairs $(x,y'),(u,w)$ the resulting point has numerator
$$
           ((2x-u)s-vw,\ (2y'-w)s+vu)
$$
and denominator $L=2s^2$. The Euclidean error in each point is
at most $2\sqrt2\rho+1/s<4\rho$. Both the exact and approximate
products have diameter less than 4 by the seed bounds.

Flatten the indices by $(i,j)\mapsto20i+j$ and denote approximate
points by $q_i$ in this ordering. For every $i<j<k$ form
$$
     A_k=\det(q_i-q_k,q_j-q_k),\qquad
     C_k=(q_i-q_k)\cdot(q_j-q_k).
$$
Here $C_k/A_k$ is the cotangent of the directed angle subtended
by the chord from $q_i$ to $q_j$ at $q_k$.
The script checks $|A_k|>5\cdot10^{-8}$ and, separately for
each $i<j$, that the integers $\lfloor10^{14} C_k/A_k\rfloor$
for $k>j$ differ pairwise by at least two. This tests all
10,586,800 triples. For any fourth index $l>k$ it gives
$$
     |C_k A_l-C_l A_k|>10^{-14}(5\cdot10^{-8})^2.
$$
Each determinant or dot product changes by at most $70\rho$,
since a side vector changes by less than $8\rho$ and both side
lengths are below 4. Each product difference changes by less than
$5000\rho$, since the individual factors have magnitude below 16.
Thus no determinant or product difference can vanish at the true
points. This excludes collinear triples and, by the directed
inscribed angle criterion, concyclic quadruples.

**Completeness of the radius class.** Write $M=\lfloor
L^2 g_{t_0}(y)\rfloor$. For each approximate product triangle the
certificate uses the three squared side lengths $a,b,c$ in integer
numerator coordinates and the determinant $D$ in those coordinates.
Exactly the listed 1,517 triangles satisfy
$$
             |abc-MD^2|\le\lfloor M/10^{18}\rfloor D^2 .
$$
To see that no true member can fall outside this window, interpolate
from the approximate to the true product. On the segment each
determinant has magnitude above $4\cdot10^{-8}$, so each side
length exceeds $10^{-8}$ by the diameter bound. The change in
$\log(4R^2)$ is at most
$$
       2\left(3\cdot8\rho/10^{-8}+70\rho/(4\cdot10^{-8})\right)
          <10^{-27}.
$$
The reference at the seed changes in logarithm by at most $10^5\rho$.
Thus for any true member $abc/D^2$ differs from
$L^2 g_{t_0}(y)$ by relative error below $10^{-26}$, using
$|\exp(t)-1|\le2|t|$ for $|t|\le1/2$. This gives
$$
    |abc/D^2-M|<1+10^{-26} L^2 g_{t_0}(y)
            <\lfloor M/10^{18}\rfloor
$$
since $M>10^{160}$.
All listed triangles are genuine members by the isometries of §2.

## 4. Determining the kernel

Represent planar velocities by complex numbers $V_{ij}$. By §1,
within every fixed-$j$ layer the velocities have the form
$A_j+B_j u_i$. Similarly they are affine complex functions of
$u_j$ when $i$ is fixed. Evaluating at $u_0=0,u_1=1$ gives
$$
              V_{ij}=a+b u_i+c u_j+d u_i u_j
$$
for some complex constants. Connectivity in §2 forces one common
log-radius derivative on all layers. On the fixed-$j$ layers it
is $\operatorname{Re}(b+d u_j)$. Noncollinearity forces $d=0$.
On the other layers and the diagonal we now obtain
$$
       \operatorname{Re} b=\operatorname{Re}(c/\omega)
          =\operatorname{Re}\big((b+c)/(1+\omega)\big).
$$
Writing $e=c-\omega b$, we have
$\operatorname{Re}(e/\omega)=\operatorname{Re}(e/(1+\omega))=0$.
The two divisors are not real multiples, so $e=0$.
Therefore $V_{ij}=a+b p_{ij}$, and every such field works.
This proves the rank assertion. Pinning two distinct points kills
these four motions. Choose 796 independent rows after pinning and
apply the inverse function theorem to the remaining coordinates.
Any nearby solution can be normalized by a nearby similarity to
agree on the two pinned points, proving local uniqueness modulo
similarities.

Finally orient the comparison graph arbitrarily. Its edge-to-vertex
incidence map sends an edge to the formal difference of its endpoint
triangles. Its kernel is the cycle space and its image has dimension
$1517-1=1516$ by connectivity. Sending each triangle to its squared
radius gradient gives the comparison rows on composition. Their
rank is 796, so the kernel on the space of formal differences has
dimension $1516-796=720$. This counts precisely the additional
dependencies modulo the cycle space.

## Reproduction

Run `python3 -B -O experiments/rigid_product.py` at the repository root.
The script uses only the standard library. The rational seed and
listed triples are the inputs to the proof. A numerical Newton
search supplied the starting positions and is unnecessary for
verification. The script uses explicit checks that remain active
under Python optimization.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed this
argument under Fahd Afwallah's direction. It awaits external review.
