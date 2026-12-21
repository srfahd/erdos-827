# The limit of translations on a shell

**Fahd Afwallah · 21 December 2026 · Research note for review**

This concerns the **method** in [the radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md). The obstruction proved here applies to a fractional method. It gives no upper bound on the Erdős threshold. The companion Fourier construction passes beyond the first barrier by choosing a different kernel.

Let $k\to\infty$ and fix the parameter sequences before sampling.
Write $L=\log k/\log\log k$ and $C=(6/e)^{3/2}/(8\sqrt\pi)$. Let $d\to\infty$ and $v=v_d$ be the volume of the Euclidean unit ball. Put

$$
B=v^{-1/d},\qquad R=TB,\qquad N=T^d,\qquad
\lambda=(1-d^{-1/2})B,
$$

$$
H=\{R^2-\lambda^2<|x|^2\le R^2\},\quad
P=|H|_{\mathrm{vol}}/N.
$$

Assume $T\ge1$ and $c k^2/L\le NP\le 2k^2$ for some fixed $c>0$. This covers the relevant sizes. A set of at least $k^2$ points always passes the fractional tests below by the trivial convolution bound. Take the random lattice $L_0$ and coset $L_b$ of [the radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md) with $q=p^{1/d}\asymp(d+T)^3$. In the fixed-$r$ regime the original choice of $p$ works unchanged. Let $X$ be $H\cap L_b$, optionally with any deletions up to a prescribed $o(NP)$ budget, and $n=|X|$.

**Theorem.** With probability tending to one, $n\sim NP$ and no three points are collinear. Each of the following conclusions holds on the same event, uniformly in the chosen weights.

1. If $n\ge(C+\epsilon)k^2/L$ for a fixed $\epsilon>0$, then $f=k1_X/n$ satisfies

   $$
   \|f*\mu\|_2^2\le 1+(k-1)\|\mu\|_2^2
   \qquad (1)
   $$

   for every finitely supported probability $\mu$ on $L_0$. Thus the fractional mass $f$ passes all the translation-energy inequalities for a Sidon set, including any Cauchy–Schwarz lower tests on arbitrary regions using the same mass.
2. If $n\ge(4C+\epsilon)k^2/L$, then $f$ satisfies

   $$
   \sum_{x,x'}f(x)f(x')K(x-x')\le kK(0)+\sum_{w\ne0}K_+(w)
   \qquad (2)
   $$

   for every real positive definite kernel $K$ on $L_0$. Here $K_+=\max(K,0)$. In fact it suffices to have $|K(w)|\le K(0)$.

Both right sides are immediate for the indicator of a $k$-element Sidon set. For fixed $r,a$ in the scaling of [the radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md), the proof gives the sharper respective sufficient conditions

$$
a>J(r)=\frac{e^{-r^2/4}}{2\sqrt\pi r},
\qquad a>\Phi(r)=\frac{e^{-r^2/8}}{\sqrt{2\pi}r}.
$$

Together with the proof for $a<J(r)$ in [the radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md), the first threshold is sharp for this fractional relaxation. Applying (1) separately to the positive and negative parts also treats real signed shifts if the negative cross term is discarded in the Sidon upper bound. Distinct lattice cosets of shifts give disjoint outputs.

## Overlap of concentric shells

Let $\sigma=1_H/(NP)$ denote the Lebesgue probability density, and $G(t)=(\sigma*\sigma)(w)$ for $|w|=t$. Write $s=\sqrt{R^2-\lambda^2}/R$, so $P=1-s^d$. For $d\ge3$ and $0<t<2R$,

$$
 NG(t)\le A_d\frac{c_d}{d}\frac R t
 \left(1-\frac{t^2}{4R^2}\right)^{(d-3)/2},
 \quad c_d=\frac{\Gamma(d/2)}{\sqrt\pi\,\Gamma((d-1)/2)},
 \quad A_d=\left(\frac{2d}{d+1}\frac{1-s^{(d+1)/2}}{1-s^d}\right)^2.
 \qquad (3)
$$

In particular $A_d\le4$, $A_d\to1$ when $P\to0$, and $c_d\sim\sqrt{d/(2\pi)}$. For $t\ge2R$ the overlap is zero.

To prove (3), condition on two radii $a,b\in[sR,R]$. The cosine $z=(a^2+b^2-t^2)/(2ab)$ of independent uniform directions has density $c_d(1-z^2)^{(d-3)/2}$. Change variables to $t$ and divide by the sphere area $dv t^{d-1}$. On the feasible interval,

$$
1-z^2\le\frac{t^2}{ab}\left(1-\frac{t^2}{4R^2}\right).
$$

Indeed, scale by the larger radius so $b=1,a=u\le1$, and use $R=1$ for the stronger estimate. The difference between the right and left sides multiplied by $4u^2$ equals

$$
 (1-u)\left[(t^2-(1-u))^2+(1-u)(3u+u^2)\right].
$$

The resulting bound contains $(ab)^{-(d-1)/2}$. Averaging over the two independent radii of density $a\mapsto d\,a^{d-1}/(R^d P)$ gives (3).

## A uniform estimate on lattice differences

Use a prime $p$ with $q=p^{1/d}\asymp(d+T)^3$, available by Bertrand's postulate. With $a_0\in\mathbb F_p^d$ and $b\in\mathbb F_p$ independent uniform, put
$$
 L_j=\{z/q:z\in\mathbb Z^d,\ a_0\cdot z=j\bmod p\}.
$$
The event $a_0=0$ has probability $p^{-d}$ and is excluded from all high probability conclusions.

For now assume $d<\log k/\sqrt{\log\log k}$, so $d=o(\log k)$. The final part of the proof treats larger dimensions.

Let $X_0=H\cap L_b$ and $r_X(w)=|X\cap(X+w)|$. With probability tending to one, apart from at most $k^{o(1)}$ lattice differences $w$,

$$
 \frac{N r_X(w)}{n^2}\le (1+o(1))NG(|w|)+O(E),\qquad E=\frac1{d^2}+\frac{d}{P^2 T(d+T)^3}.
 \qquad (4)
$$

All errors are uniform. Since $P\asymp\min(1,d/T^2)$ we have $E=O(1/d)$, and for $d\ge L$,

$$
 LPE\ll L/d^2+LT/(d+T)^3=o(1).
$$

To prove (4), $P\asymp\min(1,d/T^2)$ gives $T\le (O(k^2))^{1/(d-2)}$, hence $T,q,R,P^{-1}=k^{o(1)}$. The grid cube circumradius is $\eta=\sqrt d/(2q)$. For $H$ and for every intersection $H\cap(H+w)$, the grid count divided by $p$ differs from its volume by

$$
 O(Nd\eta/R)=O\left(\frac{Nd}{T(d+T)^3}\right)=o(NP^2).
$$

This follows by at most four spherical boundary layers. As in [the radial note](https://github.com/srfahd/erdos-827/blob/17ccd8511bb87fa8826aa10d3f0767f94c985460/radial.md), pairwise independence and the short-vector first moment give $|X_0|\sim NP$ and the lattice minimum at least $\lambda$ with high probability. The interpolation identity then excludes collinear triples.

For every fixed nonzero grid vector $w$ of length at most $2R$, condition on $w\in L_0$. Its numerator is nonzero modulo $p$. The conditional expected count $r_{X_0}(w)$ is the intersection grid count divided by $p$, since $b$ is still uniform. Two distinct membership indicators in this intersection are independent unless their numerator difference is proportional to the numerator of $w$ modulo $p$. Choosing a nonzero coordinate of the latter bounds the number of these partners for each point by $O(qR+1)$, as the entire box has numerator side less than $p$. The conditional variance is therefore $O((qR+1)N)$. A deviation larger than $NP^2/d^2$ has conditional probability $k^{-2+o(1)}$. The expected number of candidate lattice differences of length at most $2R$ is at most $1+O(2^d N)=k^{2+o(1)}$. Multiplication and Markov's inequality give $k^{o(1)}$ exceptions with high probability, including $w=0$. Now use $r_X\le r_{X_0}$ and $n\sim NP$ to get (4).

## Short differences of arbitrary weights

Put $D=B k^{1/d}$, so $vD^d=k$. The following properties hold with probability tending to one. The lattice has at most $1+k\exp(-d^{3/4}/2)$ vectors of length at most $(1-d^{-1/4})D$. Indeed the first moment for the nonzero count is at most $v((1-d^{-1/4})D+\eta)^d$. Also there is a measurable set $Q\subset B(0,2B+\eta)$ of volume $1-o(1)$ whose $L_0$-translates are disjoint up to boundaries. For a uniform random coset, the number of its points of length at most $2B$ has mean $(1+o(1))2^d$ and variance at most the mean. Thus the expected fraction of residues missed by the ball goes to zero. Fix one representative per attained residue and take the union of their grid cubes. This proves the claim without requiring a covering-radius theorem.

Let $h\le A L/k$ for a fixed $A$, and let $\nu$ be a probability on $L_0$ with $\|\nu\|_\infty\le h$. Then the $\nu$-mass of the exceptions in (4) and of vectors shorter than $(1-d^{-1/4})D$ is at most

$$
 O(L)(k^{-1+o(1)}+e^{-d^{3/4}/2}).
 \qquad (5)
$$

If $\nu=\mu*\widetilde\mu$, $\widetilde\mu(w)=\mu(-w)$ and $\|\mu\|_2^2=h$, the radius in (5) improves to $(\sqrt2-o(1))D$, with error $O(L)(k^{-1+o(1)}+e^{-c_1\sqrt d})$ for some absolute $c_1>0$. In fact if $Y,Y'$ are independent with law $\mu$, adding independent uniform noise on $Q$ to each gives a density of squared $L^2$ norm $h/|Q|$. By [Riesz rearrangement, Theorem 2.10](https://www.math.utoronto.ca/almut/rearrange.pdf#page=18), the probability that the smoothed points are within a prescribed distance is bounded above by that for the symmetric decreasing rearrangement of this density. A rearranged point lies within $(1-d^{-1/4})D$ of the origin with probability at most

$$
 \sqrt{h k/|Q|}\,(1-d^{-1/4})^{d/2}
$$

by Cauchy–Schwarz. The cosine of two independent uniform directions exceeds $d^{-1/4}$ with probability $O(e^{-c_1\sqrt d})$, by the density above. On the complementary events the distance is at least $\sqrt2(1-d^{-1/4})^{3/2}D$. Subtract $4B+2\eta=o(D)$ for the smoothing. This proves the assertion.

## Optimizing the barrier

For (2) normalize $\sum_w K_+(w)=1$ and let $\nu=K_+$, $h=K(0)$. The zero and infinite-mass cases are immediate. For (1) use $\nu=\mu*\widetilde\mu$, $h=\|\mu\|_2^2$. In either case it suffices to prove

$$
 k^2\sum_w\nu(w)\frac{r_X(w)}{n^2}\le 1+(k-1)h .
 \qquad (6)
$$

If $kh$ exceeds a sufficiently large fixed multiple of $L$, this follows from $r_X(w)\le n$. Otherwise set $m=1$ in the general kernel case and $m=\sqrt2$ in the shift case.

For clarity, first restrict to $d\ge L$. The short and exceptional mass above contributes $o(1)$ to (6), since $k^2/n=O(L)$. Put $z=\sqrt d\,k^{-1/d}$. From $NP\asymp n$, the size bounds and $P\gg T^{-2}$ it follows that

$$
 T=(1+o(1))k^{2/d},\qquad
 \sqrt d\,D/R=(1+o(1))z,\qquad
 P\le (1+o(1))z^4/(2d).
$$

The first estimate uses $d\ge L$, hence $\log k/d^2=o(1)$ and $\log L/d=o(1)$. By (3) and (4), for the remaining mass

$$
 N\sum_{\mathrm{remaining}}\nu(w)\frac{r_X(w)}{n^2}
 \le (1+o(1))A_d\frac{e^{-(1-o(1))m^2z^2/8}}{\sqrt{2\pi}\,m z}+O(E).
$$

If (6) fails, multiply this estimate by $LP$ to obtain

$$
 (1-o(1))\frac{nL}{k^2}
 \le(1+o(1))A_d\frac Ld\,
 \frac{z^3 e^{-(1-o(1))m^2z^2/8}}{2\sqrt{2\pi}\,m}+o(1).
 \qquad (7)
$$

Here $LPE=o(1)$ absorbs the lattice error. Along a failing subsequence $z$ must be bounded above and separated from zero. Consequently $d\sim2L$, $P=O(1/d)$, and $A_d\to1$. The upper bound from (7) becomes

$$
 \sup_{z>0}\frac{z^3 e^{-m^2z^2/8}}{4\sqrt{2\pi}\,m}
 =\frac{4C}{m^4}.
$$

For fixed $r,a$ the same comparison before multiplying by $LP$ gives $a\le\Phi(mr)+o(1)$, as claimed.

Finally suppose $d<L$. Here $T\gg (k^2/L)^{1/d}$, and the factor $O(L)$ in (5) may be too costly. Use the smaller radius $D'=B(k/L^5)^{1/d}$ instead. Markov's inequality shows there are at most $1+k/L^3$ lattice vectors shorter than $D'$ with high probability, using $d\eta/D'=o(1)$. Their contribution to (6) is $o(1)$ even after multiplication by $k^2/n$. The exceptions are harmless as well. If (6) fails, (3) and (4) without the exponential factor yield

$$
 1\ll L P\left(1+\frac{R}{D'\sqrt d}\right)
 \ll L\left(\frac d{T^2}+\frac{\sqrt d}{T}(L^5/k)^{1/d}\right)=o(1).
$$

Indeed $d<L$, $T\ge(c k^2/L)^{1/d}$ and $k^{1/L}=\log k$. This rules out failure in the smaller dimensions.

## Large dimensions

It remains to consider $d\ge\log k/\sqrt{\log\log k}$. Now $T\le(O(k^2))^{1/(d-2)}\le\exp(O(\sqrt{\log\log k}))$, so $d/T^2\ge(\log k)^{1-o(1)}$, $P\to1$ and $N\asymp n$. The count of $X_0$ and the lattice minimum still follow by the same first and second moments for balls, since $d\eta/R=O(d^{-2})$ and $qR\ll p$. With high probability at most $o(n/L)$ points of $X_0$ satisfy $|x|^2<R^2-\lambda^2/2$, by the volume estimate for this smaller ball enlarged by $\eta$ and Markov's inequality.

For a uniform bound in all directions, consider the order-eight tensor

$$
 M=N^{-1}\sum_{x\in X_0}(x/R)^{\otimes 8}.
$$

By pairwise independence and the diagonal contribution, its squared Euclidean norm satisfies

$$
 \mathbb E\|M\|^2
 =N^{-2}\mathbb E\sum_{x,x'\in X_0}
 \left(\frac{\langle x,x'\rangle}{R^2}\right)^8
 \ll N^{-1}+d^{-4}.
$$

Indeed, the off-diagonal terms are bounded by the double grid sum over $B(0,R)$ with weight $p^{-2}$. Replace each point by its cube and enlarge the two balls to $B(0,R+\eta)$. Normalized inner products change by $O(\eta/R)$, so their eighth powers are bounded by a constant times the new eighth powers plus $O((\eta/R)^8)$. The normalized volumes are bounded and the eighth moment of the cosine of independent uniform directions is $105/[d(d+2)(d+4)(d+6)]$. Consequently $LT^8\|M\|=o(1)$ with high probability. For every unit vector $e$, the average eighth moment in direction $e$ with denominator $N$ is $\langle M,e^{\otimes8}\rangle\le\|M\|$.

For $0\ne w\in L_0$ and $x,x-w\in X_0$ outside the exceptional inner points for $x$,

$$
 2\langle x,w\rangle=|x|^2-|x-w|^2+|w|^2\ge |w|^2/2.
$$

Hence $\langle x,w/|w|\rangle\ge\lambda/4\gg R/T$. The moment bound implies $r_X(w)=o(n/L)$ uniformly for nonzero $w$. Thus (6) has left side at most $k^2h/n+o(1)$, which is at most its right side since $n\gg k^2/L$. This completes the proof.

## One test on actual subsets

There is a consequence using integrality. Under the respective size hypothesis of the theorem and $h\le A L/k$ after the normalization above for a fixed $A$, a uniform random $k$-subset $S\subset X$ passes the corresponding test **in expectation**. In particular every single such test has some genuine $k$-subset passing it. The subset may depend on the test.

Indeed, the bounds proving (7) show uniformly in this range of $h$ that

$$
 k^2\sum_w\nu(w)\frac{r_X(w)}{n^2}\le 1-\delta
$$

for some $\delta>0$ depending on $\epsilon$. Otherwise there would be a subsequence where the left side is at least $1-o(1)$, yielding (7) and the same contradiction. The arguments in smaller and larger dimensions give $o(1)$ directly. Under the normalization used for (6), the expected energy of $1_S$ is at most

$$
 kh+\frac{k(k-1)}{n(n-1)}\sum_{w\ne0}\nu(w)r_X(w)
 \le kh+(1+o(1))(1-\delta)\le 1+(k-1)h,
$$

as $h=o(1)$. The same expectation argument works for any fixed nonnegative linear combination of these tests.

## Sharpness at a fixed scale

Take fixed $r,a>0$ with $N=ak^2$, $T\sim d/r^2$,
$d\sim2L$, and $nL/k^2\to ar^4/4$ in probability. We give
the converse for (1) even for arbitrary nonnegative mass on the
uncut shell, and for (2) for uniform mass and the entire class
$|K(w)|\le K(0)$. We make no claim of sharpness for the smaller
class of positive definite kernels.

In the radial note replace the shift radius by
$D_* = B(kd^{10})^{1/d}$, and put $M_*=v D_*^d=k d^{10}$.
Let $Y=L_0\cap B(0,D_*)$. The radial limit is unchanged since
$\sqrt d D_*/R\to r$. Fix $a<J(r)$ and use the finite partition from
that proof. Conditional on $a_0$, the badness of any given grid
point is known, and its membership in the random coset still
has probability $1/p$. The variance bound for the shifts is
$O((qD_*+1)M_*)=O(d^4M_*)$, so deviations above $M_*/d$ have
probability $O(d^6/M_*)$. Thus with high probability only $o(k)$
points of $X_0$ are bad, by the first moment $O(k/d^5)$.

Any nonnegative $f$ of mass $k$ on $X_0$ satisfying (1) for
$\mu=\delta_0$ has $\|f\|_2^2\le k$. The bad points carry $o(k)$
of its mass by Cauchy–Schwarz. For $\mu=1_Y/|Y|$, the mass of
$f*\mu$ on each radial interval $I$ is thus $(p_I+o(1))k$ in
the notation of the radial note. The sum of squares is at least
$(1/a)(\sum_I p_I^2/h_I+o(1))>1+\delta$ for a fixed $\delta>0$.
This contradicts (1) since $|Y|\sim M_*\gg k d^{10}$. Together
with the theorem this proves sharpness for (1).

For the wider kernel class take $K=1_Y$. Uniformly for $x\in H$,
the fraction by volume of $y\in B(0,D_*)$ with $x+y\in H$ is
$P(\Phi(r)+o(1))$. Indeed the radius $\rho=|y|$ is between
$(1-d^{-1/2})D_*$ and $D_*$ except with probability
$e^{-\Omega(\sqrt d)}=o(P)$. On this range the radial variable
$$
 \frac{d}{2R^2}(|x+y|^2-R^2)
 =\frac{d}{2R^2}(|x|^2+\rho^2-R^2)+
 \frac{\sqrt d\,|x|\rho}{R^2}(\sqrt d\cos\theta)
$$
has density converging uniformly near zero to that of
$\mathcal N(r^2/2,r^2)$, by the cosine density in (3).
The limit density at zero is $\Phi(r)$ and the target interval
has length $d\lambda^2/(2R^2)\sim P$. The grid boundary costs
a fraction $O(d\eta/D_*+d\eta/R)=o(P)$ by the same density bound
on enlarged balls. The origin contributes at most one extra point.
Using tolerance $M_*/d^2$ in the variance estimate now gives
exceptional probability $O(d^8/M_*)=o(P)$ for each $x$.
Hence with high probability $o(nP)$ input points are exceptional.
Deleting $o(n)$ points loses $o(nPM_*)$ ordered pairs with difference
in $Y$, since good vertices have degree $O(PM_*)$ and exceptions
have degree at most $|Y|$. Therefore
$$
 \sum_{w\in Y}r_X(w)\sim nM_*P\Phi(r).
$$
For uniform $f=k1_X/n$, dividing (2) by $|Y|$ now forces
$\Phi(r)/a\le1+o(1)$. Maximizing $r^4\Phi(r)/4$ gives $4C$.
The two converse arguments are separate and only address fixed
parameters strictly away from the boundary.

## Continuous corollary

The same $C$ bounds the analogous volume test in every dimension $d\ge3$, including bounded dimensions and dimensions outside $o(\log k)$. Take any shell $H$ of outer radius $R$ and positive squared thickness at most $B^2$. Write $P=|H|_{\mathrm{vol}}/N$ as before. Suppose a nonnegative probability density $g\in L^2(\mathbb R^d)$ has $h=\|g\|_2^2$ and

$$
 k^2\|\sigma*g\|_2^2>1+(k-1)h .
$$

Then $\limsup |H|_{\mathrm{vol}} L/k^2\le C$ along any sequence satisfying this strict inequality. Indeed one may assume $c k^2/L\le NP\le k^2$ and $h=O(L/k)$, by the trivial estimate $\|\sigma*g\|_2^2\le1/(NP)$. The upper bound $T\le(O(k^2))^{1/(d-2)}$ used above need no longer hold for arbitrarily thin shells. Instead, when $d\ge L$, define $u=\sqrt d\, k^{1/d}/T$ and $z=\sqrt d\, k^{-1/d}$. The volume lower bound implies $u\le(1+o(1))z$. Riesz rearrangement applies directly to $g$, with no smoothing. Discarding $o(1)$ of the tested energy as above and using $P\le d/(2T^2)=u^2z^2/(2d)$ gives, with $m=\sqrt2$,

$$
 (1-o(1))NP L/k^2
 \le A_d\frac{L}{d}\frac{u z^2\exp(-(1-o(1))m^2u^2/8)}{2\sqrt{2\pi}m}.
$$

The original comparison also implies

$$
 (z/u)^d=N/k^2\ll u^{-1},
$$

and the preceding positive lower bound ensures $z\gg1$ as $L/d\le1$ and $u\exp(-c_2u^2)$ is bounded. Thus $(z/u)^{d-1}\ll1/z$ gives $u\ge(1-o(1))z$, and the optimization in (7) applies unchanged. For $d<L$, the probability of distance below $D'$ is at most $h v(D')^d=O(L^{-4})$ by Cauchy–Schwarz. The same small-dimension argument works directly using $P\le d/(2T^2)$ and (3), with no discrete errors.

**Scope.** The conclusion concerns fractional translation tests on typical random lattice shells. A proof may still exploit integrality, correlations beyond pair differences, special lattices, different point sets, or further geometric coincidences. No optimality claim about the actual lower bound follows.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
