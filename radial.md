# A radial refinement of the lattice shell bound

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

For natural logarithms,
$$
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
\ge \frac{(6/e)^{3/2}}{8\sqrt\pi}=0.23127049\ldots.
$$
This refines the coefficient in the lattice argument of [Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md), using the
parallelogram obstruction and generic projection of [SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019). The order of
growth is unchanged.

## Parameters and radial counts

Fix $r>0$ and $0<a<e^{-r^2/4}/(2\sqrt\pi r)$. Let $N=ak^2$, and take the
largest integer $d$ with $d^4(d/r^2)^d\le N$. With $v_d$ the unit ball
volume put $T=N^{1/d}$, $R=T v_d^{-1/d}$, $D=rR/\sqrt d$ and
$\lambda=(1-d^{-1/2})v_d^{-1/d}$. Maximality gives
$$
T\sim d/r^2,\qquad d\sim 2\log k/\log\log k,\qquad
M:=v_d D^d=N(r/\sqrt d)^d\ge\sqrt N d^2.
$$
In particular $R\asymp d^{3/2}$ and $D\asymp d$. Set
$$
s(z)=\tfrac d2(\|z\|^2/R^2-1),\qquad
H=\{x:R^2-\lambda^2<\|x\|^2\le R^2\}.
$$
For each fixed bounded interval $I=(u,v]$ write $A_I=\{z:s(z)\in I\}$,
$h_I=\int_I e^s ds$ and $p_I=\int_I f(s)ds$, where
$$
 f(s)=\frac1{r\sqrt{2\pi}}\exp\left(-\frac{(s-r^2/2)^2}{2r^2}\right).
$$
Ball volumes give
$$
|H|_{\rm vol}\sim\frac{Nr^4}{2d},\qquad
|A_I|_{\rm vol}\sim N h_I.
$$
Indeed $d\lambda^2/R^2\sim r^4/d$ and
$(1+2u/d)^{d/2}\to e^u$. Uniformly for $x\in H$,
$$
|\{y:\|y\|\le D,\ x+y\in A_I\}|_{\rm vol}=(p_I+o(1))M.
$$
For uniform $y$ in this ball, $\|y\|/D\to 1$ in probability. Its direction is
a normalized vector of independent standard normal variables, so $\sqrt d$
times its projection on the direction of $x$ converges in law to a standard
normal. Expand $s(x+y)=s(x)+d\|y\|^2/(2R^2)+d\langle x,y\rangle/R^2$.
The first term is uniformly $o(1)$ and $\|x\|/R\to1$ uniformly, proving
the claim.

## One lattice and one coset

Fix any finite family of disjoint bounded intervals $I$ of positive length,
independent of $k$. Take a prime $d^{3d}<p<2d^{3d}$, put $q=p^{1/d}$,
and choose $c\in\mathbb F_p^d$ and $b\in\mathbb F_p$ independently and
uniformly. Define
$$
L_j=\{z/q:z\in\mathbb Z^d,\ c\cdot z=j\pmod p\},\qquad
Y=L_0\cap B(D).
$$
All the volume estimates above also hold for the counts on
$q^{-1}\mathbb Z^d$ divided by $p$. Indeed a cube has circumradius
$\eta=\sqrt d/(2q)=O(d^{-5/2})$. Any ball used above of radius
$U$ comparable to one of $R,D,\lambda$ contributes boundary error at most
$v_d[(U+\eta)^d-(U-\eta)^d]=O(d\eta/U)v_dU^d$.
For $H$ this is $o(N/d)$. For the intersection inside $B(D)$, bound its
error by the boundary layer of $B(D)$ together with the volume inside
$B(D+\eta)$ where $s(x+y)$ lies within $O(d\eta/R)$ of either endpoint.
The latter is $o(M)$ by the same uniform convergence in distribution and
continuity of the limiting density. Using the full boundary layer of the
larger translated ball here would give too large an error.

All grid numerators used lie in a box of side $O(qR)<p$. Membership in
$L_b$ is pairwise independent for distinct grid points, by the two
independent rows $(z,-1)$ over the field. Thus the counts in $L_b\cap H$
and $L_b\cap A_I$ have variance at most their respective means, and are
simultaneously asymptotic to the volumes with probability tending to one.
The expected number of nonzero points of $L_0$ shorter than $\lambda$ is
at most $v_d(\lambda+\eta)^d=o(1)$.

For any fixed subset of the grid inside $B(D)$, membership of nonzero
points in $L_0$ has probability $1/p$, and two indicators are independent
unless their numerators are proportional modulo $p$. For each nonzero
numerator, choose a coordinate where it is nonzero modulo $p$. There
are $O(qD+1)$ possible integer values for that coordinate of the other
numerator. Each determines the proportionality factor, hence at most one
other grid point. Consequently the count has variance $O((qD+1)M)$,
with the origin deterministic. Chebyshev gives $|Y|=(1+o(1))M$, and for
each fixed $x\in H$ the counts
$$
\#\{y\in Y:x+y\in A_I\}=(p_I+o(1))M
$$
hold simultaneously except with probability $o(1)$ uniformly in $x$.
For example allow deviation $M/d$ from each expectation. Call $x$ bad
if any such deviation is exceeded. Badness depends on $c$ alone, so
conditional on $c$ each bad grid point has probability $1/p$ of lying
in $L_b$. The expected number of bad points in $L_b\cap H$ is
$o(N/d)$. Markov's inequality permits fixing all the estimates at once
and discarding $o(N/d)$ bad points. Let $X$ be the remaining points in
$L_b\cap H$. Then $|X|\sim Nr^4/(2d)$ and the displayed estimates hold
for every $x\in X$ with a common error bound.

## Weighted collision count

Three distinct collinear points $x,y,z$ with $y=(1-t)x+tz$, $0<t<1$,
would have
$$
(1-t)\|x\|^2+t\|z\|^2-\|y\|^2=\|x-y\|\|z-y\|\ge\lambda^2,
$$
impossible in $H$. Suppose $S\subset X$ has size $k$ and all nonzero
ordered differences distinct. Let $F(z)$ count pairs $(x,y)\in S\times Y$
summing to $z$. Each ordered pair of distinct shifts gives at most one
collision. Since $M/k\to\infty$,
$$
\sum_z F(z)^2\le k|Y|+|Y|(|Y|-1)=(1+o(1))M^2.
$$
All sums belong to $L_b$. For each $I$ the sum of $F$ over $A_I$ is
$(p_I+o(1))kM$. Applying Cauchy–Schwarz separately in the disjoint regions,
$$
1+o(1)\ge\frac{k^2}N\left(\sum_I\frac{p_I^2}{h_I}+o(1)\right).
$$
But one can fix a finite partition of a sufficiently large bounded interval
with $\sum_I p_I^2/h_I>a$, by Riemann sums and
$$
\int_{\mathbb R} f(s)^2 e^{-s}ds=
\frac{e^{-r^2/4}}{2\sqrt\pi r}.
$$
Choose this partition before the lattice. The contradiction excludes
every such $S$. A repeated nonzero difference yields four distinct
vertices of a parallelogram because no three are collinear. The generic
linear projection and plane metric change from the [shell construction](https://github.com/srfahd/erdos-827/blob/b82b4256898e1ae019ca84458fcab1038424a27e/construction.md)
preserve these parallelograms and ensure general position.

Thus the liminf is at least $ar^4/4$. Letting $a$ increase to its allowed
supremum gives $r^3e^{-r^2/4}/(8\sqrt\pi)$, maximized at $r=\sqrt 6$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked this refinement at Fahd Afwallah’s request. It awaits external review.
