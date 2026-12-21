# Fourth moments for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

A rainbow subset of a planar point set has pairwise different
circumradii on its unordered triples. We determine what a degree-four
moment test can certify on the projected random shells used for
[Erdős 827](https://erdosproblemaday.com/problem/827). The transition
coincides with the earlier pair bound, even though the new test
includes a positive semidefinite matrix indexed by pairs and all
the forbidden parallelograms. The true threshold $n_k$ remains open.

## 1. Statement

Use the model of [the projection note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/projection.md) §5, denoted
by P. Here are all the parameters. Fix $a,r>0$, put $N=ak^2$, and
let $d$ be the largest integer with $(d/r^2)^d\le N$. With $v_d$
the Euclidean unit ball volume, put

$$
 B=v_d^{-1/d},\quad D=B k^{1/d},\quad R=B N^{1/d},\quad
 \lambda_0=(1-d^{-1/2})B,\quad
 H=\{x:R^2-\lambda_0^2<|x|^2\le R^2\}.
$$

Take a prime $\ell$ with $q=\ell^{1/d}\asymp d^3$, independent
uniform $c\in\mathbb F_\ell^d$, $b\in\mathbb F_\ell$ and

$$
 \mathcal L_j=\{z/q:z\in\mathbb Z^d,\ c\cdot z=j\bmod\ell\}.
$$

Let $X=\{x_1,\ldots,x_n\}$ be $H\cap\mathcal L_b$ after arbitrary
deletions up to a prescribed $o(\mathrm{vol}(H))$ budget. With
probability tending to one there are no three collinear points and

$$
 n\sim\frac{Nr^4}{2d},\quad d\sim\frac{2\log k}{\log\log k},
 \quad \sqrt d\,D/R\to r,\quad B/D\to0.
$$

These facts follow from [the translation note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/barrier.md) and P.
A generic linear projection to the plane puts the points in general
position, meaning no three collinear or four concyclic. A subset of
the image is rainbow exactly when the preimage is Sidon, meaning
that its ordered differences between distinct points are distinct.

For clarity, the equivalence is the converse observation of
[Moreno Ruiz, §4](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex).
A parallelogram gives a tie. Conversely, for a triangle with
edges $u,v,u-v$ up to sign, its squared diameter in projection
with rows $s,t$ is

$$
 \frac{\prod_{w\in\{u,v,u-v\}}((s\cdot w)^2+(t\cdot w)^2)}
 {((s\cdot u)(t\cdot v)-(s\cdot v)(t\cdot u))^2}.
$$

The determinant is irreducible over the complex numbers by
independence of $u,v$ and the generic two-by-two determinant.
The numerator splits into linear factors. Thus identical rational
functions force matching edge directions. Relabeling the second
triangle with first two edges $\alpha u,\beta v$, parallelism of
the third gives $\alpha=\beta$ and equality gives $|\alpha|=1$.
Distinct translates give repeated differences. A central reflection
pairs the vertices to a common sum, also giving a parallelogram
since a midpoint on a segment is excluded. Genericity avoids
all nonidentical equalities at once. For general position see P §3.

Let $I_i$ be Boolean selection variables, so products reduce by
$I_i^2=I_i$. Write $I_S=\prod_{i\in S} I_i$. The degree-four
test for a rainbow $k$-subset asks for a real linear functional
$\mathcal E$ on these monomials through degree four such that

$$
 \begin{aligned}
 &\mathcal E1=1,\quad
 \mathcal E[(\sum_i I_i-k)I_S]=0 && (|S|\le3),\\
 &\mathcal E I_S=0 && (S\text{ a four-point parallelogram}),\\
 &\mathcal E[g^2]\ge0 && (\deg g\le2).
 \end{aligned} \qquad (1)
$$

In the second line the parallelograms are those in $X$. Positivity
is equivalent to positive semidefiniteness of the matrix
$(\mathcal E I_{S\cup T})_{|S|,|T|\le2}$. An actual selection
satisfies this test by point evaluation.

**Theorem.** Put $m_0=\sqrt{2e/\pi}$ and
$\Phi(s)=e^{-s^2/8}/(\sqrt{2\pi}\,s)$. With probability tending to
one, uniformly over the permitted deletions,

* if $a<\Phi(m_0r)$ the test is infeasible,
* if $a>\Phi(m_0r)$ it is feasible with $\mathcal E I_i=k/n$,
  even requiring all assignments on up to four variables to have
  nonnegative probabilities.

The second part does not produce a Sidon set. The earlier
[local distributions](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/local.md) handle many more indices but
fail full conditional covariance positivity. Here the last line
of (1) implies positive semidefinite covariance on all the
variables after conditioning on one indicator. Indeed multiply
any affine linear polynomial by that indicator or its complement
and test its square, then divide by the conditioning probability.

**Infeasibility.** For nonzero $w$ put
$Z_w=\sum_{x_i-x_j=w} I_i I_j$. Different ordered pairs in this
sum are disjoint by noncollinearity and give a parallelogram.
Hence $\mathcal E Z_w^2=\mathcal E Z_w$. Variance positivity
gives $\mathcal E Z_w\le1$. All pair expectations are nonnegative
by testing the squares of the pair monomials. The first and
second moments therefore satisfy P (6), including its covariance
and row conditions. The infeasibility in P §5 applies.

The rest proves feasibility. The Fourier input is P (5), which
uses [Ten Advances, Chapter 1, Proposition 3.1](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=9).
We give the matrix and combinatorial arguments here.

## 2. Simultaneous control of sum and difference classes

Take $\eta,\tau>0$ small enough that $m_0-2\eta>1/2$ and
$\Phi(r(m_0-2\eta))<(1-3\tau)a$. Write $p=k/n$.
For each nonzero difference vector $w$ count ordered pairs with
$x_i-x_j=w$. For each sum vector $w$ count ordered pairs with
$x_i+x_j=w$, $i\ne j$. We claim that simultaneously, for either
count $r_X(w)$,

$$
 \begin{aligned}
 p^2 r_X(w)&\le1-2\tau &&(|w|\ge(m_0-2\eta)D),\\
 p^2 r_X(w)&=o(1) &&(|w|\ge R/2).
 \end{aligned} \qquad (2)
$$

Use the set $Q$ from P §5, of volume $1-o(1)$ in the ball of
radius $3B$ with disjoint $\mathcal L_0$ translates up to null
sets. For the second estimate, each contributing $x_i$ satisfies
$|x_i-w/2|\le\sqrt{R^2-|w|^2/4}$, by averaging the squared
lengths of $x_i$ and $x_i-w$. The disjoint translates by the
$x_i$ bound the count times $|Q|$ by
$N(\sqrt{15/16}+3B/R)^d=o(N/d^2)$, as required.

For shorter nonzero $w$ we recall why there are no exceptions
in the relevant range. First work before deletions. The grid
count of $H\cap(H+w)$ divided by $\ell$ differs from its volume
by $O(Nd\sqrt d/(qR))=O(N/d^3)$ from four boundary layers.
For a difference, condition on $w\in\mathcal L_0$. As in
[the translation note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/barrier.md) (4), the conditional expectation
of the pair count is the grid count divided by $\ell$. Two
membership indicators are independent unless the difference
of their numerators is proportional modulo $\ell$ to the numerator
of $w$. For sums, condition on $w\in\mathcal L_{2b}$. Then $c$
is uniform, $b$ is determined, and each summand tests orthogonality
to the numerator of $2x_i-w$. A possible midpoint is omitted.
This changes the expectation from the grid prediction by at
most one. Two nonzero tests are independent except for proportional
rows. In both cases each grid point has $O(qR+1)$ dependent
partners, by using a single nonzero coordinate and $8qR<\ell$.
Thus the conditional variance is $O((qR+1)N)$.

A deviation exceeding $N/d^3$ costs $O(d^{O(1)}/N)$ conditionally.
The expected number of candidate vectors $0<|w|\le R/2$ in either
coset is $O(2^{-d}N)$ by the grid volume bound. So with probability
tending to one none has such a deviation. After deletions counts
can only decrease, and $n$ changes by a factor $1+o(1)$.
For $|w|\ge(m_0-2\eta)D$ the decreasing shell overlap majorant
of [the translation note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/barrier.md) (3) bounds the intersection
volume times $N/\mathrm{vol}(H)^2$ by
$\Phi(r(m_0-2\eta))+o(1)$. Since $p^2=k^2/n^2$ and
$k^2/N=1/a$, this proves (2).

Throughout, each ball of radius $C D$ for any fixed $C$ contains
at most $k^{1+o(1)}$ of our points, uniformly over centers. This
follows by the disjoint translates of $Q$ and
$v_d(CD+3B)^d=k\exp(O_C(d))$ for $C>0$. We write $L=k^{1+o(1)}$
for a common bound in estimates of this kind. Powers of $d$ and
fixed powers of $L/k$ are $k^{o(1)}$.

## 3. Pair weights with small operator norm

Write $J$ for the matrix of ones, $\|\cdot\|$ for the Euclidean
operator norm and $\|\cdot\|_*$ for the sum of singular values.
We write $\epsilon=\exp(-\Omega(d))$ for errors that can change
between uses. A fixed power of $d$ times such an error is still
of this form. We construct symmetric weights $y=J+A$ satisfying

$$
 \begin{aligned}
 &y_{ii}=0,\quad c_*/d\le y_{ij}\le 1+\epsilon\quad(i\ne j),\\
 &A\mathbf1=-\mathbf1,\qquad
 \max_i\sum_j|A_{ij}|\le L,\qquad p\|A\|\le\epsilon .
 \end{aligned} \qquad (3)
$$

Here $c_*>0$ is fixed. For an unordered pair $e$ write $y_e$
for its weight and $\mathcal P_e$ for all disjoint unordered
pairs $f$ for which $e\cup f$ is a parallelogram. We require

$$
 p^2\sum_{f\in\mathcal P_e} y_f\le 1-\tau . \qquad (4)
$$

The need for both signs in (2) comes from this inequality.

**Approximating a short-distance matrix.** Let
$\psi=1_Q*1_{-Q}/|Q|^2$, a probability density supported on the
ball of radius $6B$, and put

$$
 \lambda(w)=\int_{|z|<(m_0-\eta)D}\psi(z-w)\,dz .
$$

For either choice of sign there is a fixed $C>4$ such that

$$
 [\lambda(x_i\pm x_j)]_{ij}=E_\pm+U_\pm,\qquad
 |(E_\pm)_{ij}|\le\epsilon\,1_{\{|x_i\pm x_j|\le CD\}},
 \qquad \|U_\pm\|\le k\epsilon . \qquad (5)
$$

All matrices can be taken symmetric. To prove this take an
arbitrary real symmetric matrix $M$ and form
$T=\sum_{ij}M_{ij}\psi(\cdot-(x_i\pm x_j))$. Under the measure
$\widehat\psi(\xi)\,d\xi$ the characters
$e_i(\xi)=e^{-2\pi i x_i\cdot\xi}$ are orthogonal with squared
norm $1/|Q|$. Indeed $\widehat\psi=|\widehat{1_Q}|^2/|Q|^2$ is
integrable and $\psi(x_i-x_j)$ vanishes off the diagonal by
disjoint translates. Thus $\|\widehat T\|_1\le\|M\|_*/|Q|$.
For each real unit eigenvector $v$ the absolute value of the
corresponding rank-one Fourier sum is $|\sum_i v_i e_i|^2$
for either sign.

Let $H_0$ be the overlap volume of two balls of radius $CD/3$
as a function of their displacement, divided by the ball volume.
It is radial, supported up to $2CD/3$, between zero and one,
and has nonnegative Fourier transform with integral one.
Consequently

$$
 \|H_0T\|_1\le\sum_{|x_i\pm x_j|\le CD}|M_{ij}|,\qquad
 \|\widehat{H_0T}\|_1\le\|M\|_*/|Q|.
$$

The first estimate uses $6B<CD/3$ eventually. Normalize by the
first right hand side plus $k\|M\|_*$ for nonzero $M$, then
average over rotations. The $L^1$ norms on both sides of the
Fourier transform contract. P (5) bounds the absolute integral of
this radialized function on the ball of radius $(m_0-\eta)D$
by $e^{-c_\eta d}$ for some fixed $c_\eta>0$. By inscribing a
ball about the midpoint, $H_0\ge(1-3m_0/(2C))^d$ there.
Choose $C$ large enough that $1-3m_0/(2C)>e^{-c_\eta/2}$.
Radialization commutes with multiplying by $H_0$ and preserves
the signed integral on the ball. We obtain

$$
 \left|\sum_{ij}\lambda(x_i\pm x_j)M_{ij}\right|
 \le\epsilon\left(\sum_{|x_i\pm x_j|\le CD}|M_{ij}|+k\|M\|_*\right).
$$

The right side is the supremum of the trace pairing with the
compact convex sum of the two matrix sets in (5), using duality
of the operator and trace norms. Separation proves (5).

**Centering.** Call a pair near when
$\min(|x_i-x_j|,|x_i+x_j|)\le CD$. The two near conditions are
disjoint for large $k$, since
$|x_i-x_j|^2+|x_i+x_j|^2\sim4R^2$. Begin with
$y=J-(1-2c_*/d)(U_++U_-)$. Before centering we have
$|A_{ij}|\le1+\epsilon$, and $A$ vanishes outside the near
pairs. Thus the absolute row bound follows from §2. Replace
the diagonal of $y$ by zero. This changes the operator norm
of $A$ by $O(1)$. Now add $\beta_i+\beta_j$ off the diagonal
by solving

$$
 ((n-2)I+J)\beta=-\mathbf1-A\mathbf1.
$$

By the explicit inverse, $\|\beta\|_\infty=O(L/n)$, and
$\|\beta\|_2=O((1+\|A\|)/\sqrt n)$. The operator norm of the
change is $O(\sqrt n\|\beta\|_2)$, so (3) follows from (5).
In particular $|A_{ij}|\le k^{-1+o(1)}$ on far pairs.

For any sum or difference of length at most $(m_0-2\eta)D$
the corresponding cutoff equals one, so $y_{ij}\le3c_*/d$.
The whole class has at most $n$ ordered pairs and
$p^2n=O(d)$. Choose $c_*$ small enough that the weighted cost
times $p^2$ is at most $\tau$. For the other classes the bound
is $1-2\tau+o(1)$ by (2), and $o(1)$ when the length is at least
$R/2$. For a fixed $e=\{i,j\}$, every $f\in\mathcal P_e$ has
either sum $x_i+x_j$ or, with the appropriate orientation,
difference $x_i-x_j$. At least one of these two vectors has
length at least $R/2$. These bounds prove (4).

## 4. Forests and positive corrections

Let $p_s=(k)_s/(n)_s$ with falling factorials. We seek moments
$\mathcal E I_S=p_s D_S$ for $s=|S|\le4$, starting with
$D_\varnothing=D_i=1$ and $D_{ij}=y_{ij}$. To get the size
equations of (1) it suffices to arrange

$$
 \frac1{n-s}\sum_{l\notin S} D_{S\cup\{l\}}=D_S
 \qquad (0\le s\le3). \qquad (6)
$$

This already holds for $s=0,1$ by (3). Write $Y_S$ for the
product of $y_{ij}$ over all unordered pairs in $S$. Define
$F_s$ to be the sum of $\prod_{ij\in E}A_{ij}$ over all simple
forests with edge set $E$ on the $s$ given positions, including
the empty forest. When evaluating $F_s$ with repeated indices we
keep the formal positions distinct. The choice of forests omits
a four-cycle term which would evade the operator estimate below.

We also use symmetric weights $S_{ijhl}$ on four positions
including repetitions. Define $V_i$ as the union of the balls
of radius $(3C+2)D$ about $x_i$ and $-x_i$. For a large fixed
constant $C_0$ set

$$
 \begin{aligned}
 S_{ijhl}={}&C_0p\sum_u
 \left(A_{iu}A_{ju}A_{hu}A_{lu}+|A_{iu}A_{ju}A_{hu}A_{lu}|\right)\\
 &+p\int 1_{V_i}(z)1_{V_j}(z)1_{V_h}(z)1_{V_l}(z)\,dz .
 \end{aligned} \qquad (7)
$$

These weights are nonnegative. As a matrix indexed by pairs,
$S$ is a sum or integral of positive semidefinite outer products,
one for each of the three terms. The first term will control
the mixed block between singletons and pairs. The other terms
ensure nonnegative fourth moments.

The volume of each $V_i$ and the number of these sets containing
any fixed point are at most $L$ by §2, enlarging $L$ when needed.
Consequently the discrete and continuous terms all satisfy

$$
 \max_{ijhl}|S_{ijhl}|\ll pL,\qquad
 \max_{ijh}\sum_l |S_{ijhl}|\ll p L^2,\qquad
 \max_{ij}\sum_{h,l} |S_{ijhl}|\ll p L^3. \qquad (8)
$$

For example, summing over a free index costs at most $L$ at
each center, by (3) or the ball count, with total center mass
$O(L)$ using a fixed index.

On distinct sets define

$$
 \begin{aligned}
 D_{ijh}&=F_3+Y_{ijh}\sum_{e\subset\{i,j,h\},\,|e|=2}\gamma_e,\\
 D_{ijhl}&=F_4+S_{ijhl}
      +Y_{ijhl}\sum_{T\subset\{i,j,h,l\},\,|T|=3}u_T .
 \end{aligned} \qquad (9)
$$

Override the second formula by zero on parallelograms. We solve
for $\gamma,u$ so (6) holds exactly.

## 5. Exact size equations

For symmetric functions on $s$-sets, $s=2,3$, use the operator

$$
 (T_sg)(S)=\frac1{n-s}\sum_{l\notin S}
 1_{\{S+l\ \text{allowed}\}}\left(\prod_{i\in S}y_{il}\right)
 \left[g(S)+\sum_{i\in S}g(S-i+l)\right].
$$

Here $S+l$ means adjoining $l$, and allowed means containing
no parallelogram. For large $k$, $T_s$ has bounded inverse
in sup norm. Indeed ignoring the weights and exclusions changes
the norm of the operator by $O((1+L)/n)$ or less, by telescoping
the product and noting that a triple has at most three forbidden
completions. On the full product with repetitions let $P_i$
average coordinate $i$ independently. Then $I+\sum_i P_i$
has bounded inverse

$$
 \sum_{J\subseteq [s]}\frac1{1+|J|}
 \prod_{i\in J}P_i\prod_{i\notin J}(I-P_i)
$$

by the decomposition into commuting projections. Extend an input
by zero on repetitions, apply this inverse and restrict to distinct
labels. The resulting operator preserves symmetry and gives a right
inverse to the unweighted unrestricted-completion operator up to
$O(1/n)$ in norm, since the averaging domains differ in at most
$s$ places. A geometric series gives a bounded exact right inverse
to $T_s$, hence its inverse by finite dimensionality.

Write $G=A^2/n$. Its sup norm is at most $O(L/n)=k^{-1+o(1)}$
and its absolute row sums are at most $L^2/n=k^{o(1)}$.
The equation for $\gamma$ is obtained by subtracting the average
of $F_3$ from $y_{ij}$ and dividing by $y_{ij}$. Indeed the
resulting left side is $T_2\gamma$. Use

$$
 F_3(i,j,h)=y_{ij}(1+A_{ih}+A_{jh})+A_{ih}A_{jh}.
$$

With $A\mathbf1=-\mathbf1$, the average over the fresh label $h$
is $y_{ij}+G_{ij}+O(1/n)$. Thus the exact solution satisfies

$$
 \gamma_{ij}=-G_{ij}/y_{ij}+O(k^{-2+o(1)}). \qquad (10)
$$

To see this, the displayed leading term already solves the
equation to that accuracy. Each replacement average costs
$k^{o(1)}/n$ by its absolute row bound. The weight change costs
$O((1+L)/n)$ times its sup norm. Apply bounded inversion. It
follows that $\gamma$ has the same power bounds as $G$.

For $T_3u$ the exact target is $D_{ijh}$ minus the average of
$1_{\{\text{allowed}\}}(F_4+S)$ over fresh $l$, divided by $Y_{ijh}$.
The contribution from $S$ before division is $O(pL^2/n)$ in sup
norm and $O(pL^3/n)$ in absolute sums over $h$ at fixed $i,j$,
by (8). Excluding parallelograms and repeats in the forest
average costs $O(1/n)$. Terms with no edge at $l$ give $F_3$,
and those with one such edge give $O(1/n)$ after averaging. Two
fresh edges $il,jl$ give

$$
 G_{ij}(1+A_{ih}+A_{jh})+O(1/n)
$$

since $ij$ and the simultaneous occurrence of $ih,jh$ would create
cycles. Three fresh edges give
$n^{-1}\sum_v A_{iv}A_{jv}A_{hv}+O(1/n)$. Now use
$1+A_{ih}+A_{jh}=y_{ih}y_{jh}-A_{ih}A_{jh}$ to obtain

$$
 (T_3u)(ijh)=\sum_{ab\subset ijh}\Gamma_{ab}+f_{ijh},\qquad
 \Gamma_{ab}=\gamma_{ab}-G_{ab}/y_{ab}.
$$

Here and below $ab\subset ijh$ runs over the three unordered
pairs. The remainder obeys
$\|f\|_\infty\le k^{-1+o(1)}$ and
$\max_{ij}\sum_h|f_{ijh}|\le k^{o(1)}$.
Indeed the three-edge average has absolute sums $O(L^2/n)$
at two fixed indices, as does each residual $G_{ij}A_{ih}A_{jh}$
with any two indices fixed. Division by $Y_{ijh}$ costs at most
$O(d^3)$ and errors of order $k^{-2+o(1)}$ in sup norm fit the
sum bound automatically. Consequently

$$
 u_{ijh}=\tfrac12\sum_{ab\subset ijh}\Gamma_{ab}+f'_{ijh},
 \qquad (11)
$$

where $f'$ satisfies the same bounds as $f$. Applying $T_3$ to
the displayed expression with $f'=f$ gives the target up to
$k^{-2+o(1)}$ in sup norm. A pair survives in exactly one
replacement as well as the unchanged triple. All replacement
averages involving the fresh label cost $k^{o(1)}/n$ and the
weights and exclusions change the result by $k^{-2+o(1)}$.
Use bounded inversion again.

## 6. Positivity on individual assignments

Every positive $A_{ij}$ is $O(\epsilon)$ by (3). Thus

$$
 F_3=Y_{ijh}-A_{ij}A_{jh}A_{hi}\ge Y_{ijh}-O(\epsilon).
$$

On a quadruple disconnected in the near graph of §3, $F_4$
agrees up to $O(L/n)$ with the product of the forest polynomials
on the connected components, since every crossing factor is
$O(L/n)$. This product is $\gg d^{-6}$ by the cubic and pair
bounds. On a connected quadruple all $V_i$ contain the ball of
radius $2D$ about any one of the four points, by paths of length
at most three with signs. Thus $S_{ijhl}\ge p\,2^d k\to\infty$,
dominating the bounded forest polynomial. As the remaining
corrections are $k^{-1+o(1)}$, every allowed normalized moment
through order four lies between $\Omega(d^{-6})$ and $k^{o(1)}$.

For disjoint index sets $U,W$ with $|U|+|W|\le4$, expand
$\mathcal E[I_U\prod_{i\in W}(1-I_i)]$. If $U$ is forbidden
all terms vanish. Otherwise the leading moment on $U$ is positive
and the sum of absolute values of the other terms is smaller
by a factor $O(p k^{o(1)})$. These assignment probabilities
are therefore nonnegative and sum to one.

## 7. Positivity on squares

Use multilinear reduction by Booleanity throughout. The size equations imply that every test of degree at most two can be written, without changing its squared pseudoexpectation, as a scalar plus

$$
 U=\sum_i z_i I_i,\qquad V=\sum_{i<j} w_{ij} I_i I_j,
 \qquad \sum_i z_i=0,\qquad \sum_j y_{ij}w_{ij}=0\quad\forall i,
$$

where $w$ is symmetric with zero diagonal. Indeed subtract edge coefficients $b_i+b_j$ to obtain the weighted row conditions. The associated linear map on $b$ has quadratic form $\sum_{i<j}y_{ij}(b_i+b_j)^2$, positive definite for $n\ge3$. The subtracted polynomial equals $(k-1)\sum b_i I_i$ modulo the size equation and the square and all cross terms are preserved since its multiplier after differencing squares has degree at most three. Center the resulting linear test in the same way. Both $U,V$ have mean zero. Put $H_2^2=\sum_{i<j}y_{ij}w_{ij}^2$, so $\sum_{ij}w_{ij}^2=O(dH_2^2)$. Then

$$
 \mathcal E U^2=p\|z\|_2^2+p_2 z^T A z=(1+o(1))p\|z\|_2^2.
$$

Write $K_{ij,v}=A_{iv}A_{jv}$ for $i<j$. We show

$$
 \begin{aligned}
 \mathcal E[UV]&=p_3\langle z,K^Tw\rangle+o(p^{3/2})\|z\|_2H_2,\\
 \mathcal E[V^2]&\ge(\tau-o(1))p^2H_2^2+C_0 p p_4\|K^Tw\|_2^2.
 \end{aligned} \qquad (12)
$$

To see why this suffices, use $2p_3|\langle z,K^Tw\rangle|\le (p/2)\|z\|_2^2+(2p_3^2/p)\|K^Tw\|_2^2$, so $C_0=10$ suffices since $p_s\sim p^s$ for fixed $s$. We repeatedly bound operator norms by the geometric mean of the largest absolute row sum and the largest absolute column sum.

**Mixed term.** For $UV$ the shared labels vanish by row centering. Use

$$
 F_3(i,j,v)=y_{ij}(1+A_{iv}+A_{jv})+A_{iv}A_{jv}.
$$

On all labels the first term vanishes after summation, by the two centerings. Removing $v=i,j$ costs an operator of norm $O(\sqrt L)$, since $F_3(i,j,i)=A_{ij}^2$, by absolute row and column sums. For the cubic correction $Y_{ijv}(\gamma_{ij}+\gamma_{iv}+\gamma_{jv})$ use $Y=0$ on repetitions. The terms involving $\gamma_{iv}$ or $\gamma_{jv}$ have absolute row sums $k^{o(1)}$ and column sums $n k^{o(1)}$ by (10). In the term with $\gamma_{ij}$ first subtract $y_{ij}\gamma_{ij}$, which sums to zero against $z$. The rest is bounded by $O(|\gamma_{ij}|(|A_{iv}|+|A_{jv}|))$, again with row sums $k^{o(1)}$ and column sums at most $n k^{o(1)}$. Thus all error norms are $\le k^{1+o(1)}$, enough for the first claim of (12).

**Pairs meeting at a vertex.** In $V^2$ the diagonal contributes $p_2 H_2^2$. Two edges meeting at $i$ give $p_3$ times

$$
 F_3(i,j,h)=y_{ij}y_{ih}+A_{jh}(1+A_{ij}+A_{ih})
$$

plus corrections. The first term disappears by row centering when including $j=h$. Removing $j=h$ costs $O(1)$ in operator norm for each fixed $i$. The second has norm $O(\|A\|_{op})$ by diagonal multiplications. In the correction the $\gamma_{jh}$ term has norm $k^{o(1)}$ by row sums. For $\gamma_{ij}$ and $\gamma_{ih}$ replace $y_{jh}$ by $1+A_{jh}$. The term with $1$ disappears by weighted centering after including all $j,h$, and the other costs $O(\|A\|_{op})$. These estimates over all $i$ contribute $o(p^2)H_2^2$ since $pd\|A\|_{op}=o(1)$.

## 8. The disjoint-pair terms

For the forest part of the disjoint term, temporarily sum over all pairs including intersections and forbidden quartets. Use ordered pairs with factor $1/4$ whenever expanding cross terms. Partition by the cross edges between $(i,j)$ and $(h,l)$.

* No cross edges give $y_{ij}y_{hl}$, one gives the same times the corresponding $A$. Both vanish by centering. Two cross edges sharing an endpoint, for example $ih,jh$, give $A_{ih}A_{jh}y_{hl}$ since the other internal edge would create a triangle. This vanishes by centering at $h$.
* Two matching cross edges have norm $O(\|A\|_{op}^2)$ even with either internal multiplier by the tensor product bound and bounded diagonals. Three form a path with the same bound since $A_{ih}A_{il}A_{jl}$ factors as $(I\otimes A)\operatorname{diag}(A_{il})(A\otimes I)$ on ordered pairs. There is no four-cycle. Thus the total times $p_4$ is $o(p^2)H_2^2$.

To remove an intersection $i=h$ the terms with no edge incident to $l$ give $F_3(i,j,i)=A_{ij}^2$. Since $\sum_l w_{il}=-\sum_l A_{il}w_{il}$, their form costs $O(L)\sum_{ij}w_{ij}^2$ by Cauchy–Schwarz. Other terms contain $A_{il}$ or $A_{jl}$. For symmetric control use the exact identity

$$
 F_4(i,j,i,l)=A_{ij}^2+A_{il}^2+O(|A_{ij}A_{il}|+|A_{jl}|).
$$

Indeed the no-$l$ and no-$j$ parts are as given, overlapping in $F_2(i,i)=0$, and each remaining monomial touches both $j,l$. The remainder has absolute row and column sums $O(L)$ for fixed $i$. Double intersections cost $O(1)$ additionally. All are negligible after multiplying by $p_4$.

Removing forbidden quartets from the forest term costs at most $(1-\tau+o(1))p^2H_2^2$. For the no-cross term use

$$
 p_4\sum_e\sum_{f\in \mathcal P_e} y_e y_f |w_e w_f|
 \le p_4\sum_e y_e w_e^2\sum_{f\in \mathcal P_e}y_f
$$

by symmetry and then (4). All other forest terms contain a cross edge factor $A$. Given the first pair and one vertex of the opposite pair there are at most three possible completions. Their absolute row and column sums are thus $O(L)$, negligible.

**Corrections.** Substitute (11) in (9) on distinct labels. Extend $f'$ and $\Gamma$ by zero on repetitions of their own arguments. We can now include intersections since $Y_{ijhl}$ vanishes there. Restoring the forbidden quartets temporarily costs absolute row sums $O(n\|u\|_\infty)=k^{1+o(1)}$, negligible. Consider first a term $f'_{ijh}$ from (11). Expand $Y$ in cross factors, retaining $y_{ij}y_{hl}$. Surviving terms must involve $A_{il}$ or $A_{jl}$ by centering at $h$. Each has absolute row sums $O(L k^{o(1)})$ by summing $l$ first then $h$, and column sums of the same size by summing $j$ first then $i$ for $A_{il}$ (swap $i,j$ for $A_{jl}$). For $\Gamma_{ij}$ the two opposite vertices $h,l$ must both be touched by cross edges, or centering kills the term. Row sums cost $O(\|\Gamma\|_\infty L^2)=k^{1+o(1)}$. Column sums when the cross edges form a matching obey the same bound. If both cross edges touch only $i$ on the first side, sum $j$ first using $\sum_j|\Gamma_{ij}|\le k^{o(1)}$ and then $i$ using $L$. Finally for $\Gamma_{ih}$ each of $j,l$ must be touched. If $A_{jl}$ occurs, sum its row and the row of $\Gamma$ to get $L k^{o(1)}$ on either side. Otherwise $A_{jh},A_{il}$ occur, giving the previous matching bound. Hence all corrections are negligible.

**Positive square.** The full star term in (9) on all pairs is a sum of Gram matrices, including $C_0 p K K^T$. On a fixed pair row, each deleted pairing (intersection or forbidden) gives at most a constant number of completions per free index, up to interchanging endpoints. Thus the omitted star entries before the factor $p_4$ have absolute row sums $O(p L^2)$ by the one-free-index argument of (8). For example when $l$ is determined by $h$, drop the bounded factor at $l$, sum over $h$ and integrate or sum at the center using $i$. This costs $o(p^2)H_2^2$ since $d p^3L^2=o(1)$. This proves (12).

## 9. Extending to larger local laws

**Further assertion.** Above the transition the same moments
through degree four extend to consistent probability laws on
the subsets of every set of size at most $t=\lfloor k^\alpha\rfloor$,
for any fixed $0<\alpha<1/2$. Each law is supported on Sidon
selections. Conditional on any positive-probability assignment
on at most $t-1$ indices, selection probabilities sum to $k$.
Conditional on such an assignment on at most $t-2$ indices,
the sum of pair probabilities in each fixed nonzero difference
class is at most one. Each summand uses the law on the relevant
indices and the conditioned ones. The extended moments constructed
below fail positivity on squares of cubics.

**Top weights.** Enlarge the near threshold to $C'D$, $C'>2(3C+2)$ fixed, using either sign. From here on, near and far refer to this larger cutoff. Every vertex still has degree at most $k^{1+o(1)}$. If an allowed set $A$ of at most four labels splits as a nontrivial union $A_1\sqcup A_2$ with all cross pairs far, then the normalized moments in (9) obey

$$
 D_A=D_{A_1}D_{A_2}+O(k^{-1+o(1)}).
 \qquad (13)
$$

This holds for the forest by setting all crossing $A_{ij}$ to zero at cost $O(L/n)$, and for all corrections by their sup bounds. In a split quartet the continuous star vanishes by disjointness of two center sets. In every discrete star product at least one of the four factors has size $O(L/n)$ by separation of a far pair. Using a different factor's absolute row sum, the cost is $O(pL^2/n)$, as required. All allowed $D$ are between $k^{-o(1)}$ and $k^{o(1)}$.

Call a list admissible if it has no repetitions, is Sidon and at most four vertices are nonisolated in its near graph. For every list $A$ let $N(A)$ denote its sublist of nonisolated vertices (a repeated pair is near). Put $W_A=D_{N(A)}$ if $N(A)$ is admissible and $W_A=1$ otherwise. This auxiliary weight is positive, bounded above and below by $k^{\pm o(1)}$, and unchanged when adding an isolated vertex, including on invalid lists. The actual uncorrected weight is zero for inadmissible lists. By (13),

$$
 D_A/W_A=1+O(k^{-1+o(1)})
$$

for admissible $|A|\le4$.

Complete any admissible list $A$ to $t$ by independent uniform labels. Except with probability

$$
 O(t^2 k^{-1+o(1)}+t^4/n),
$$

the completed list $B$ has no repetition, fresh near edge or fresh forbidden parallelogram, hence remains admissible with unchanged $W$. Indeed a fresh parallelogram determines one fresh coordinate after fixing all others. This bound saves a fixed power of $k$ for every $\alpha<1/2$. Conditioning on distinct labels retains it. In particular every completion weight and its square, divided by the corresponding power of $W_A$, have expectation $1+o(1)$ if the uncorrected weight is used.

## 10. Forcing the fourth marginals exactly

Use independent uniform $X_1,\dots,X_t$. Let $P$ take conditional expectation given the first four labels. Write $R$ for the uncorrected weight on the full list, multiplied by $n^{t-4}/(n-4)_{t-4}=1+O(t^2/n)$. For symmetric $h$ on lists of length $t$, set

$$
 Th(A)=
 \begin{cases}
 P(Rh)(A)/W_A&\text{if }A\text{ admissible},\\
 Ph(A)&\text{otherwise}.
 \end{cases}
$$

We will solve $Th=e^*$ with $e^*(A)=D_A/W_A$ on admissible four-lists, one elsewhere, by a symmetric $h=1+o(1)$ uniformly. On inadmissible four-lists $P(Rh)=0$ holds automatically.

For a symmetric four-variable function $e$, and a split into $s$ fixed labels $U$ (repetitions permitted) and $q=4-s$ independent free labels $V$, write $Q_V=\prod_{i\in V}(I-P_i)$, with $P_i$ averaging over the indicated coordinate. We use positions when indexing subsets of lists. Put

$$
 \|e\|_*=\max_{U,q} t^{q/2}\|Q_V e(U,\cdot)\|_2.
$$

This includes the sup norm. We have $\|e^*-1\|_*\le O(t^2 k^{-1+o(1)})=o(1)$. For any symmetric $h$,

$$
 t^{q/2}\|Q_V Ph(U,\cdot)\|_2\ll (\mathbb E[h^2\mid U])^{1/2}.
 \qquad (14)
$$

Indeed the projection onto each choice of $q$ free positions among $t-s$ has that same unscaled norm, they are mutually orthogonal and their squared norms sum to at most the conditional second moment by Bessel's inequality.

We claim

$$
 \|(T-P)h\|_*=o(1)\|h\|_\infty. \qquad (15)
$$

For $q=0$ this follows from the uniform completion estimate. For $q>0$ assume $U$ admissible, since otherwise $(T-P)h$ vanishes for all completions. Set $Z=1/W_{U\cup V}$. On all four-lists, including invalid ones, we have

$$
 (T-P)h=Z\,P((R-W_U)h)+(W_U Z-1)Ph+
 1_{\{U\cup V\ \text{inadmissible}\}} Ph.
$$

Indeed when the four-list is inadmissible the first two terms add to $-Ph$ since $R$ vanishes for all completions. The last term costs $O(t^2 n^{-1/2})\|h\|_\infty=o(1)\|h\|_\infty$ in the scaled norm since a repetition or forbidden completion has probability $O(1/n)$ with $U$ fixed. The first conditional expectation in this identity is defined with the fixed parameter $W_U$.

Expand $Z=\sum_{S\subseteq V} z_S$ with

$$
 z_S=\sum_{J\subseteq S}(-1)^{|S|-|J|}/W_{U\cup J}.
$$

For $m=|S|>0$ the term $z_S$ is zero if any label of $S$ is isolated within $U\cup S$, by cancellation. Otherwise the probability of this event of no isolated fresh label is at most $k^{-m/2+o(1)}$. To see this, take a spanning forest rooted at fixed labels in components meeting $U$, cutting edges as necessary so each tree contains one such root. In components disjoint from $U$, which have at least two vertices, choose an arbitrary root. Thus at least $m/2$ fresh labels have parents and must lie in a prescribed near neighborhood. Expose children after parents and sum over the bounded list of forests. Consequently $\|z_S\|_2\le k^{-m/4+o(1)}$. First apply $Q_{V\setminus S}$ to the product with the relevant conditional expectation and then use that $Q_S$ is contractive. By (14) conditioned on $U,S$, each nonempty $S$ contributes at most

$$
 O(t^{m/2} k^{-m/4+o(1)})\|h\|_\infty=o(1)\|h\|_\infty
$$

since $R,W_U$ are $k^{o(1)}$ everywhere. For $S=\varnothing$, $W_U z_\varnothing=1$, and the remaining term has conditional second moment bound $\mathbb E[|R/W_U-1|^2\mid U]=o(1)$ by the uniform completion estimate. This proves (15).

## 11. A bounded correction by clipping

On four independent labels write the orthogonal expansion

$$
 e=\sum_{J\subseteq[4]} g_{|J|}(X_J)
$$

where $g_j$ averages to zero in each argument for $j>0$, obtained by averaging outside $J$ and centering in $J$. Then

$$
 G=\sum_{J\subseteq[t],\ |J|\le4}g_{|J|}(X_J)
$$

satisfies $PG=e$. We prove

$$
 \max_U\mathbb E[G^4\mid U]\ll \|e\|_*^4 \qquad (16)
$$

for any four fixed labels $U$. Normalize $\|e\|_*=1$. For any $g_j$ with $q$ free arguments, fixing the other arguments leaves $L^2$ norm $O(t^{-q/2})$. Indeed expand the centering operations on fixed positions and average outside the $j$ positions. Every resulting term is an average of $Q_V e$ with $q$ free arguments and all others fixed, so the bound follows by the triangle inequality. After conditioning on $U$, group the terms of $G$ by their free index sets $J$. The resulting kernels $b_J$ have the same bounds since each is a sum of at most $16$ conditioned kernels, and are centered in each free argument.

Consider a product of four kernels with free sets $J_1,\ldots,J_4$. Its expectation vanishes if some vertex occurs once. Otherwise let $A$ be the vertices occurring only in $J_1,J_2$ (hence both), $B$ those only in $J_3,J_4$, and $C$ all remaining vertices, each in both unions. Conditional on $C$, integrate over $A$ and $B$ separately and apply Cauchy–Schwarz within both pairs. This bounds the absolute expectation by the integral over $C$ of $\prod_{i=1}^4 F_i$, where $F_i$ is the $L^2$ norm of $b_{J_i}$ in $A$ or $B$ respectively. By the slice bounds

$$
 \int_C F_1^2 F_2^2\ll t^{-2|A|-|C|}.
$$

Indeed integrate first over $C\setminus J_2$, all in $J_1$, using the slice bound $O(t^{-|A|-|C\setminus J_2|})$ for the integrated $F_1^2$. The remaining integral of $F_2^2$ costs $O(t^{-|A|-|C\cap J_2|})$. The corresponding estimate for $F_3,F_4$ uses $B$. Cauchy–Schwarz over $C$ thus costs $O(t^{-|A|-|B|-|C|})$, cancelling the number of placements of each of finitely many overlap patterns. This proves (16).

Clip $G$ at $\pm L_0\|e\|_*$ with fixed large $L_0$. By (16) and averaging over any missing conditioned labels, the discarded tail has conditional $L^2$ norm $O(\|e\|_*/L_0)$ given any at most four fixed labels. For the clipped function $h_e$, (14)–(15) give

$$
 \|e-Th_e\|_*\le (O(1/L_0)+o(1)L_0)\|e\|_*\le \tfrac12\|e\|_*.
$$

Starting at $h=1$ with residual of norm $o(1)$, iterate by adding the clipped function of each new residual. The resulting solution is symmetric and uniformly $1+o(1)$.

## 12. Local laws

For each $t$-set take weight $W_B h(B)$ on admissible sets, zero otherwise. For smaller sets let $\widetilde D_A$ be the average over containing $t$-sets. Thus $\widetilde D_A=D_A$ at size four by construction and at all smaller sizes by the exact row identities. Uniformly on all admissible sets of size at most $t$, $\widetilde D_A=(1+o(1))W_A$ by the completion estimate, while all inadmissible sets have zero weight. Define $M_A=p_{|A|}\widetilde D_A$ and form the local laws by inclusion-exclusion as in [the earlier local note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/local.md) §3. Every admissible extension by $j$ labels costs ratio at most $k^{o(1)}p^j$, uniformly in $j$, because all auxiliary weights are $k^{\pm o(1)}$. The errors of inclusion-exclusion are thus at most $k^{o(1)}((1+p)^t-1)=o(1)$ relatively for admissible positive assignments. This proves nonnegativity. By downward averaging, (6) holds with $\widetilde D$ at all sizes below $t$. Expand any conditioning event into monomials and use $\sum_i M_{A\cup\{i\}}=kM_A$ for each monomial to obtain the conditional size identity.

For a fixed difference and conditioning on a positive assignment selecting $A$ and excluding $B$, pairs already covered by $A$ give exactly the trivial bound by Sidon support. Otherwise pairs touching $A$ cost $O(t k^{o(1)}p)=o(1)$ and pairs with an endpoint near a vertex of $A$ cost $O(t k^{1+o(1)}p^2)=o(1)$. For any remaining pair $ij$ with admissible extension,

$$
 W_{A\cup ij}/W_A=(1+o(1))y_{ij}.
$$

If the pair is far this follows by isolation. If it is near, the union of its two vertices with $N(A)$ has size at most four and (13) applies to these two parts, allowing the empty first part. Hence the conditional expectation is at most $(1+o(1))p_2 y_{ij}$ since $p_{|A|+2}/p_{|A|}\le p_2$, with exclusion effects of relative order $o(1)$ as above. Summing uses the uniform difference slack from §3, proving the assertion.

## 13. A cubic obstruction and its higher-order form

Positivity on squares of cubics forces significant moment mass
on six distinct nonisolated vertices. We prove two versions,
one for disjoint edges and one for disjoint triples. Neither
uses the conditional difference bounds. The first does not
even require Sidon support.

**Disjoint edges.** Take any consistent laws on up to $2s$ indices
with the fixed-size identities through $2s-2$, for an integer
$s\ge2$ that may grow with $k$. Write $\mathcal E$ for the
functional defined by their moments. Suppose it is nonnegative
on squares of all polynomials of degree at most $s$.

For a fixed $b\ge2$ let $K_b$ be the convolution of the uniform
probability density of the ball of radius $bD$ with its reflection.
Write

$$
 W_b=\sum_{i,j}\frac{K_b(x_i-x_j)}{K_b(0)}I_i I_j.
$$

The weights are in $[0,1]$ and supported at distance at most
$2bD$. This polynomial including its diagonal is a sum of squares
of linear forms by positive semidefiniteness of the kernel. We
have $\mathcal E W_b\gg_{a,r,b} kb^d$ by [the local note](https://github.com/srfahd/erdos-827/blob/af724f9d6017ba84d3b970b708c16f266dcacacd/local.md)
(7) with radius $bD$. Indeed $K_b(0)=1/(kb^d)$ and the mass
inside $D/2$ is at most $(2b)^{-d}$. Its energy against the
second moment matrix is at least $(\Phi(2br)-o(1))/a$ by the
same rotation argument, which uses positive semidefinite
covariance and total first moment $k$.

Put $W=W_2$, $v_j=\mathcal E W^j$ for $0\le j\le s$. Then
$v_j^2\le v_{j-1}v_{j+1}$ for $1\le j<s$. At $j=2h+1$ apply
Cauchy–Schwarz to $W^h,W^{h+1}$. At $j=2h$ write $W=\sum_u L_u^2$
and use the lists $(L_u W^{h-1})_u,(L_u W^h)_u$ under the direct
sum of the positive semidefinite forms. Each polynomial has degree
at most $j+1\le s$. Since $v_0=1$, this gives $v_j\ge v_1 v_{j-1}$.

Consider the terms of $W^s$ as lists of ordered edges. A term
using fewer than $2s$ vertices has a diagonal edge or an edge
meeting another. Choose such an edge in at most $s$ ways and
place it last. Fix the others, with union of vertices $U$. The
diagonal choices cost $k\mathcal E I_U$ before multiplication
by the other weights. The incident choices cost at most
$2|U|k\mathcal E I_U$ by choosing a shared vertex and its
position and summing the remaining index by the size identity
at $U$. The moments are nonnegative by the local laws.
Thus the contribution to $v_s$ from matchings on $2s$ distinct
indices is at least

$$
 v_s-s(4s-3)k v_{s-1}
 \ \ge\ (v_1-s(4s-3)k)v_{s-1}
 \ \ge\ (1-o(1))v_1^s
$$

whenever $s=o(2^{d/2})$. Every endpoint in a matching of positive
weight is nonisolated in the graph of §9. Hence any cutoff below
$2s$ nonisolated chosen vertices prevents this positivity.
In particular the extension of §12 fails at $s=3$ for large $k$.

**Disjoint triples.** At $s=3$ assume in addition that the local
laws have Sidon support. Use the smaller graph $i\sim j$ if
$i\ne j$ and $|x_i-x_j|\le10D$. Its edges are near in §9.
Put $N_i=\sum_{j\sim i}I_j$ and $S=\sum_i\mathcal E[I_i N_i]$.
Then $S\ge\mathcal E W_5-k\gg_{a,r} k5^d$.
Let $Z=\sum_i I_i N_i(N_i-1)$, a sum over ordered triples of
distinct indices with both other vertices adjacent to the first.
Apply Cauchy–Schwarz to the lists of polynomials $I_i$ and $I_i N_i$
as above. This gives

$$
 S^2\le k\sum_i\mathcal E[I_i N_i^2]
 =k(\mathcal E Z+S),\qquad \mathcal E Z\gg_{a,r} k25^d.
$$

For each $i$ let $Z_i$ count terms of $Z$ containing $i$ in
any position. Write $Z_i=\sum_w U_{i,w}$ by grouping the other
two indices according to their ordered difference $w$, in their
order in the triple. Its length is at most $20D$. There are at
most $H_*=k(20+3B/D)^d/|Q|$ possible differences by the disjoint
translates of $Q$ by elements of $\mathcal L_0$ in this ball.

In each $U_{i,w}$ a monomial has coefficient at most three,
one for each position of $i$, since $w\ne0$ fixes the order of
the remaining pair. The product of two distinct monomials has expectation
zero by Sidon support. Thus $\mathcal E U_{i,w}^2\le3\mathcal E U_{i,w}$.
Cauchy–Schwarz for cubics gives
$\mathcal E Z_i^2\le3H_* \mathcal E Z_i$. The contribution from
overlapping triples to $\mathcal E Z^2$ is therefore at most

$$
 \sum_i\mathcal E Z_i^2\le9 H_*\mathcal E Z=o((\mathcal E Z)^2).
$$

Since $\mathcal E Z^2\ge(\mathcal E Z)^2$, disjoint triples
contribute at least $(1-o(1))(\mathcal E Z)^2$.

The cutoff in §9 is auxiliary. We leave open the existence of
other extensions positive through degree six and of actual
rainbow subsets above the transition.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external
review.
