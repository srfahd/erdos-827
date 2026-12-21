# Rounded heights at a fixed phase, central shifts and a counterexample

**Fahd Afwallah · 21 December 2026 · Research note for review**

This note supplements [the height construction](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/height.md) §§3–5 for [Erdős 827](https://erdosproblemaday.com/problem/827). It removes the Hessian upper bound for a class of kernels including the ones that attain the limiting coefficient. For general shifts the single-phase graph bound in the continuous test improves from $2C_*$ to $7C_*/5$ without an upper Hessian restriction. A pointwise counterexample rules out the factor one for all shifts simultaneously. The bounds for the actual Erdős problem 827 are unchanged. The example only concerns a fiber estimate, and says nothing on its own about the existence of a successful kernel.

Use normalized coordinates, replacing the horizontal variable by its quotient by $B$. Write $R,t$ for the resulting radius and horizontal shift length. Absorb the arbitrary phase in the height $g$ and assume $g$ is twice continuously differentiable with $\nabla^2g\succeq 2I$. The graph uses the integer heights $\lfloor g(x)\rfloor$. For a unit vector $e$ and any $h\in\mathbb Z$ put

$$
 J(t,h)=\int_{|x|,|x+te|\le R}
   1_{\{\lfloor g(x+te)\rfloor-\lfloor g(x)\rfloor=h\}}\,dx,
 \qquad
 T^2=R^2-t^2/4,
 \qquad
 Q(t)=\frac{v_{d-1}T^{d-1}}{2t}.
$$

Thus $J/Q$ is the ratio of the two sides of (7) of the height construction. Work in the range $R\asymp d$, $t\asymp\sqrt d$.

**Central shifts.** Uniformly in $g,e$, and integers $|h|\le t^2$,

$$
 J(t,h)\le (1+O(d^{-1}))Q(t). \qquad (1)
$$

The implied constant may depend on the constants in the ranges. In particular the sharp limiting coefficient $C_*$ of the height construction holds for all such convex graphs with kernels whose positive part is supported on $|h|\le |z|^2/B^2$ in the original coordinates. This includes kernels supported on height zero. No upper Hessian control is needed. The same holds for positive parts having $o(1)$ of their normalized integral outside this region, by the factor-two estimate of the height construction.

**Counterexample.** There are smooth heights with $\nabla^2g\succeq 2I$, $\sqrt d\,t/R=\sqrt{12}$ and integer $h=9t^2/4$ such that

$$
 \liminf_{d\to\infty}J(t,h)/Q(t)
 \ \ge\ 1+\frac{5}{43}(1-e^{-7/12})>1.05139 . \qquad (2)
$$

The scale can be taken to satisfy $t/(D/B)\to m_0$ when $D$ and $m_0$ have their meanings in height.md. Thus the counterexample occurs at the relevant optimizing scale, although only at one chosen direction and shift.

## 1. Uniformity modulo one for a strongly convex function

Let $p=d-1$, let $M$ be continuously differentiable and $M(y)-|y|^2$ convex on $\mathbb R^p$. If $I$ is any arc modulo one and $a\asymp d$, then

$$
 \int_{|y|\le a}1_{\{M(y)\bmod 1\in I\}}\,dy
 = v_pa^p\left(|I|+O(p/a^2+2^{-p})\right). \qquad (3)
$$

There is no bound on the center or upper curvature. Let $y_*$ be the minimizer and use polar coordinates $y=y_*+\rho\omega$. Discard the part $\rho<a/2$, of relative volume at most $2^{-p}$. On each remaining ray the allowed radii form at most one interval $[l,u]$. The radial derivative $m'(\rho)$ of $m(\rho)=M(y_*+\rho\omega)$ is increasing and at least $2\rho$. After changing variable to $w=m(\rho)$ the radial weight $\rho^{p-1}/m'(\rho)$ has supremum and total variation $O(u^{p-1}/a)$, by the product of the increasing and decreasing factors. The mean-zero periodic function $1_I(w)-|I|$ has bounded primitive, giving error $O(u^{p-1}/a)$ per ray by integration by parts. The outer endpoint $y_*+u\omega$ lies on the radius-$a$ sphere. Radial projection from that sphere onto the unit sphere about $y_*$ has area Jacobian $|\omega\cdot n|/u^{p-1}$, with $n$ the outer unit normal. Hence integration of $u^{p-1}$ over the allowed directions is at most $pv_pa^{p-1}$. This proves (3), including when $y_*$ lies far outside the ball. Boundaries of arcs have negligible measure.

## 2. The quadratic bounds

Write $x=y+(s-t/2)e$ with $y\perp e$. Set $f_y(v)=g(y+ve)$. There is a unique $s_0=s_0(y)$ with

$$
 f_y(s_0+t/2)-f_y(s_0-t/2)=h,
 \qquad M(y)=f_y(s_0-t/2).
$$

Indeed the derivative of the left side in $s_0$ is at least $2t$, so the solution exists globally and is continuously differentiable. At the ends of this chord the slopes are at most $h/t-t$ and at least $h/t+t$, respectively. For $|h|\le t^2$ they bracket zero, so

$$
 M(y)=\min_s\max\{g(y+(s-t/2)e),\ g(y+(s+t/2)e)-h\}.
$$

The maximum minus $|y|^2$ is jointly convex in $(y,s)$, hence $M(y)-|y|^2$ is convex by partial minimization.

At any successful $s$, the unrounded chord differs from $h$ by less than one, hence $|s-s_0|<1/(2t)$. Write $w=t(s-s_0)$. The interval between the two numbers $f_y(s-t/2)$ and $f_y(s+t/2)-h$ contains the interval with endpoints

$$
 M(y)+h w/t^2+w^2/t^2\ \pm |w| .
$$

Indeed $f_y(v)-v^2$ is convex. For large $d$ we have $t^2>1/2$, so the displacement is shorter than the chord. On the shifted end inside the original chord it is at most its secant, and at the shifted end outside the chord it is at least the continuation of that secant. This gives the stated interval with the endpoints in either order. The integer $h$ ensures both actual heights have the same floor after subtracting $h$ from the second. Therefore the displayed smaller interval must avoid interior integers. For fixed $w$ this is an arc condition on $M(y)$ modulo one, of length $1-2|w|$. All admissible $y$ have $|y|\le T$. Apply (3) and integrate $-1/2<w<1/2$ with measure $dw/t$. The integral of $1-2|w|$ is $1/2$, proving (1).

In the height construction the initial factor-two estimate already reduces the problem to $R\asymp d$ and $D/B\asymp\sqrt d$. On $bD\le|z|\le MD$ in original coordinates, with fixed $0<b<m_0<M$, apply (1) on central shifts. For $|z|>MD$ use the old factor-two bound, taking $M$ large enough that $2Q(MD/B)<Q(bD/B)$. The small-ball estimate (6) of that note is unchanged. This gives the claimed kernel consequence, including signed kernels.

## 3. A plateau for noncentral shifts

Take $t^2$ a positive multiple of four comparable to $d$, choose $R^2=dt^2/12$, and write

$$
 A=25/12,\quad C=29/12,\quad \delta=C-A=1/3,\quad
 h=(A+C)t^2/2=9t^2/4,\quad P=(A-1)t/2.
$$

For $0\le r\le T$ define

$$
 u(r)=\sqrt{P^2+T^2-r^2}-P,\qquad b(r)=-(2+\delta)t u(r).
$$

The function $b$ is increasing and convex, with $b'(0)=0$. Extend it by its tangent line past $T$. Then $b(|y|)$ is convex on the perpendicular space. Initially take the continuous strongly convex function

$$
 g_0(y+ve)=|y|^2+v^2+
       \max\{A t v,\ C t v+b(|y|)\}+c,\qquad
 c=-T^2-(1/4-A/2)t^2.
$$

The shift $c$ simply places the common chord height at zero. Put $V=\delta/4=1/12$ and $v_0=u(|y|)/t$. Then

$$
 |y|^2=T^2-t^2\big((A-1)v_0+v_0^2\big).
$$

On $0<v_0<V$ the chord at $s_0=v_0t$ uses the first affine-in-$v$ branch on the left and the second on the right. Their second-minus-first differences there equal $t^2(-2v_0-\delta/2)$ and $t^2(-2v_0+\delta/2)$, respectively. The two actual heights are exactly $0,h$ by substitution. The right endpoint has squared distance $R^2-(A-2)t^2v_0$ and the left is closer.

Fix small $\epsilon>0$ and restrict temporarily to $\epsilon\le v_0\le V-\epsilon$. Under $s=s_0+w/t$ with bounded $w$ these branch choices and both ball constraints persist for large $d$. The heights after subtracting $0,h$ are

$$
 (A-1+2v_0)w+w^2/t^2,\qquad
 (C+1+2v_0)w+w^2/t^2 .
$$

Both linear coefficients are positive and at most $C+1+2V=43/12$. Hence for $0<|w|<(1-\epsilon)12/43$ their floors agree. The successful $s$-length divided by $1/(2t)$ is at least $(1-\epsilon)48/43$.

On $v_0\ge V+\epsilon$ use $s_*=Vt$. Both endpoints now use the first branch, since at the right endpoint the second-minus-first difference is $t^2(2+\delta)(V-v_0)$. They stay inside the ball with slack growing at least as a positive constant times $t^2$, as checked at $v_0=V$ above. The chord increment at $s_*$ is $(A+2V)t^2=h$. Thus at $s=s_*+w/t$ for $|w|<1/2$ the two heights after subtracting $0,h$ are of the form $|y|^2+\mathrm{const}(w)$ with difference $2w$. Equal floors hold on an arc of length $1-2|w|$ modulo one. The perpendicular domain $v_0\ge V+\epsilon$ is a ball of radius comparable to $d$. Applying (3) to $|y|^2$ and integrating $w$ gives a mean success length $(1/2+o(1))/t$ there.

For any fixed $a\ge0$, the fraction of $|y|\le T$ satisfying $v_0\ge a$ tends to

$$
 \lim_{d\to\infty}
 \left(1-\frac{t^2}{T^2}((A-1)a+a^2)\right)^{(d-1)/2}
 =\exp(-6((A-1)a+a^2)).
$$

At $a=V$ the exponent is $-7/12$. Adding the two disjoint contributions and sending $\epsilon$ to zero gives (2) for $g_0$.

For each fixed $d$ convolve $g_0$ on $\mathbb R^d$ with a smooth compactly supported approximate identity. The result is smooth and still has Hessian at least $2I$, since convolution preserves convexity of $g_0-|x|^2$ and adds only an affine correction to that quadratic. The overlaps tend to the original value by dominated convergence. Indeed each integer level of the strongly convex function has measure zero, for instance by slicing along lines. Choose the approximation so the loss is at most $Q(t)/d$. This proves the claimed smooth counterexample.

Finally take $t^2=4\lceil m_0^4 d/48\rceil$, $R^2=dt^2/12$ and $k$ nearest to $\sqrt{dR^d}$. In the original coordinates $N=R^d$, $D/B=k^{1/d}\sim\sqrt R$, and $t/\sqrt R\to m_0$. Thus the example lies in the same asymptotic range as the optimizer. It does not show excess after integration against a positive definite kernel or minimization over input measures.

## 4. A factor of seven fifths for arbitrary kernels at a single phase

In the same range $R\asymp d$, $t\asymp\sqrt d$, for arbitrary integer $h$ there is an unconditional bound

$$
 J(t,h) \le (7/5+o(1))Q(t). \qquad (4)
$$

In particular the single-phase graph bound of the height construction, with no upper Hessian restriction and with arbitrary signed positive definite kernels, improves from $2C_*$ to $7C_*/5$. Use (4) on the compact range of horizontal shifts in §2 above and take the outer cutoff large as there. This is a restriction on the continuous kernel test. It gives no upper estimate for the actual threshold.

We may reverse the horizontal direction and negate $h$, so take $H=h/t^2\ge0$. The central case was proved already. Write $H=1+2c$ with $c>0$. Use $s_0(y), M(y)$ from §2 and set

$$
 G=M-2ct s_0,\qquad P=M-(2+2c)t s_0,\qquad E=P-G.
$$

Then $M=G-cE$ and $E=-2ts_0$. Both $G$ and $P$ minus $|y|^2$ are convex. In fact for $q=H-1$ and $H+1$ tilt the original height by subtracting $qt$ times the axial coordinate. The tilted chord still occurs at $s_0$ when its difference is prescribed as $h-qt^2=\pm t^2$. The preceding partial-minimization proof applies to this real chord difference, yielding the corresponding convexity after discarding an additive constant.

For any $y$ with a successful $s$ we have

$$
 |s|t\le T^2-|y|^2,\qquad |s-s_0|\le 1/(2t),
 \qquad |E(y)|\le2(T^2-|y|^2)+1. \qquad (5)
$$

### The one-dimensional acceptance length

For fixed $M$ ignore for a moment the error $w^2/t^2$ in the quadratic bounds of §2. Here $w=t(s-s_0)$. Let $B_c(M)$ be twice the length of the set $-1/2<w<1/2$ such that the interval with endpoints $M+2cw$ and $M+2(1+c)w$ contains no integer in its interior. For $r=M\bmod 1$,

$$
 B_c(M)=\frac1{1+c}\left(1+\frac1c\sum_{j\ge1}
      [(c-j+r)_+ + (c-j+1-r)_+]\right). \qquad (6)
$$

For positive $w$ set $z=2w$. The interval between $r+cz$ and $r+(1+c)z$ must lie in some $[j,j+1]$. At $j=0$ the allowed length in $z$ is $(1-r)/(1+c)$. At $j\ge1$ it is $(c-j+r)_+/(c(1+c))$, using that the upper bound $(j+1-r)/(1+c)$ is at most one whenever the length is positive. For negative $w$ replace $r$ by $1-r$. This proves (6), including $r=0$ by the same calculation with endpoint $1$.

The expression is convex in $r$ on $[0,1]$, so the maximum occurs at an endpoint. For $0<c\le1$ it is $2/(1+c)$. For $c\ge1$, writing $q=\lfloor c\rfloor$, the maximum is

$$
 1+\frac{(c-q)(1-c+q)}{c(1+c)}\le 9/8.
$$

For $c$ bounded below by a positive constant, restoring $w^2/t^2$ changes the resulting acceptance length by $O(t^{-2})$, uniformly even when $c$ is unbounded. A change requires at least one endpoint of the linear interval to be within $1/(4t^2)$ of an integer. The number of relevant integers is $O(1+c)$ and both slopes are at least $2c$.

In particular $c\ge 0.429$ already gives $J/Q\le2/1.429+o(1)<7/5+o(1)$. For $0<c<0.429$ we will show the maximum $2/(1+c)$ matters only on a fraction of the transverse ball.

### Equidistribution outside a derivative constraint

We work along subsequences with $c\to c_0\in[0,0.429]$ and $|y_*|/T$ either bounded or tending to infinity, where $y_*$ is the minimizer of $G$. Set $p=d-1$. Use polar rays $y=y_*+\rho\omega$ and discard $\rho<T(1-p^{-1/2})$, costing $o(1)$ relative volume. Let $u$ be the outer endpoint on a retained ray. Primes denote radial derivatives. Both $G'$ and $P'$ are increasing, and $G'\ge 2\rho$.

Fix $3<r<1+1/c_0$, allowing arbitrarily large fixed $r$ when $c_0=0$. Choose a smooth function $\chi$ between zero and one supported inside a sufficiently small fixed neighborhood of $1$, and equal to one on a still smaller neighborhood. Require

$$
 \chi\left(\frac{cP'}{(1+c)G'}\right)>0
 \quad\Longrightarrow\quad P'\ge rG' \qquad (7)
$$

for all large $d$. This is possible by the strict inequality on $r$. Write $\chi$ for this weight on the retained rays.

For any closed arc $I$ modulo one we claim, uniformly,

$$
 \int_{\mathrm{retained}} (1-\chi)1_{\{M\bmod 1\in I\}}\,dy
 \le |I|\int_{\mathrm{retained}}(1-\chi)\,dy+o(v_pT^p). \qquad (8)
$$

Indeed $M'=(1+c)(G'-Z)$ with $Z=cP'/(1+c)$. The function
$\Psi(x,z)=(1-\chi(z/x))/(x-z)$ continued as zero near $x=z$ satisfies
$|\Psi|\ll 1/x$ and $|\nabla\Psi|\ll 1/(x+|z|)^2$ for $x>0$. This follows by homogeneity and smoothness, using $1/(x-z)$ when $|z|/x$ is large. Thus $\Psi(G',Z)$ has supremum and total variation $O(1/T)$ on each ray. For the variation use monotonicity of both arguments and integrate $O(x^{-2})\,dx$ for the first and $O((T+|z|)^{-2})\,dz$ for the second. The hypotheses on $g$ and the implicit function theorem give continuously differentiable arguments.

For a continuous majorant of the arc, bounded by one, subtract its mean and use a bounded periodic primitive. Integration by parts with the weight $\rho^{p-1}\Psi(G',Z)/(1+c)$ costs $O(u^{p-1}/T)$ on each ray, including endpoints. Where $M'$ vanishes both $1-\chi$ and the chosen reciprocal weight are zero. The radial projection argument of §1 bounds the total relative error by $O(p/T^2)=o(1)$. Let the majorant means decrease to $|I|$ to get (8).

At each $w$ apply (8) to the exact arc of §2 and integrate in $w$. Thus the $1-\chi$ part of $J/Q$ is at most the normalized integral of $1-\chi$ plus $o(1)$. The $\chi$ part has no successes away from (5), and on (5) its conditional factor is at most $2/(1+c_0)+o(1)$ by (6), using the trivial bound two if $c_0=0$. Consequently

$$
 J/Q\le 1+\frac{1-c_0}{1+c_0}\Pr(\mathcal A)+o(1), \qquad (9)
$$

where $\mathcal A$ is the part of the retained ball satisfying both (5)'s bound on $E$ and $P'\ge rG'$. The probability uses the uniform measure on the full transverse ball.

### A bound in logarithmic depth

Define

$$
 b_0=1,\quad b_{j+1}=r b_j-2,\quad
 W_r=\sum_{j\ge0}\log\left(1+\frac4{(r-3)r^j}\right),\quad
 A_r=\exp(W_r).
$$

Since $r>3$ the $b_j$ grow geometrically and $(r-1)b_j-2=(r-3)r^j$. We prove

$$
 \limsup \Pr(\mathcal A)\le
 H(A_r),\qquad H(A)=(1-1/A)A^{-1/(A-1)}\qquad(A>1). \qquad (10)
$$

First suppose $|y_*|/T$ is bounded by a fixed $K$. Up to a set of relative volume $o(1)$, the rays meeting the ball have inner endpoint $l$ satisfying $l/u\le1-\eta_K$ for a constant $\eta_K>0$. Here and below endpoint statements before radial deletions are for the untrimmed interval in the ball on the ray. Indeed for uniform $y$ we have $|y|^2\ge 3T^2/4$ and $|y\cdot y_*|\le T^2/4$ with probability tending to one by ball volume and the second moment in a fixed direction. Hence $y\cdot\omega\ge T/(2(1+K))$, and the outer endpoint has at least this projection too. If $l>0$, the length of the chord is twice the outer projection, and $u\le (1+K)T$. This proves the assertion. We estimate the conditional probability on each remaining ray with density $p\rho^{p-1}/(u^p-l^p)$.

On such a ray let $a=u-\rho$. We may ignore $a<u/(p\sqrt p)$ at cost $O(p^{-1/2})$ conditionally. On the retained part $G'\ge D_0=2T(1-p^{-1/2})$. Inequality (5) implies $|E|\le4Ta+1$ because $T^2-|y|^2\le 2Ta$. Put $\tau=-\log a$ and $Y=E/(D_0a)$. At all relevant points we have

$$
 |Y|\le 2+o(1),\qquad
 \frac{dY}{d\tau}=Y+\frac{P'-G'}{D_0}. \qquad (11)
$$

The first estimate is uniform since $u\ge T(1-p^{-1/2})$, $T\asymp p$ and $a\ge u/(p\sqrt p)$.

For precision about the $o(1)$, choose $3<r'<r$ and a fixed $L>2$ so close to two that $L-2<r-r'$ and $L<r'-1$. Temporarily build the bins using $r'$ in place of $r$ in the definition of $b_j$. Bin $j$ has $b_j\le G'/D_0<b_{j+1}$. These are intervals by monotonicity. After any point of $\mathcal A$ in this bin, throughout the rest of the bin, we have

$$
 (P'-G')/D_0\ge r b_j-b_{j+1}=2+(r-r')b_j>L .
$$

Thus $Y$ increases while $|Y|\le L$ there and cannot reenter after exceeding $L$. At the points of $\mathcal A$ themselves, (11) gives $dY/d\tau\ge Y+(r'-1)b_j$. It follows that the $\tau$-measure of $\mathcal A$ in this bin is at most

$$
 \int_{-L}^L\frac{dy}{y+(r'-1)b_j}
 =\log\frac{(r'-1)b_j+L}{(r'-1)b_j-L}.
$$

One may start at arbitrary eligible points tending to the infimum of their $\tau$ values. The estimate follows by integrating the derivative of $\log(Y+(r'-1)b_j)$ on the increasing part. The sum of these bounds tends to $W_r$ as $r'\uparrow r$ and $L\downarrow2$, by geometric domination.

Let $z=pa/u$. Its density along the ray differs in $L^1$ from $e^{-z}1_{z>0}$ by $o(1)$ uniformly, since $l/u\le1-\eta_K$ and $(1-z/p)_+^{p-1}$ converges to $e^{-z}$ in $L^1$ by dominated convergence. The absolute logarithmic differential $|dz|/z$ equals $|d\tau|$. Among sets of logarithmic measure at most $\log A$, the largest exponential probability is attained by an interval $[x,Ax]$ where $x=\log A/(A-1)$. Indeed the density with respect to logarithmic measure is $ze^{-z}$ and this interval is its superlevel set with equal endpoint values. Its probability is $H(A)$. Taking the above limits proves (10).

If $|y_*|/T\to\infty$, first discard $T^2-|y|^2>2\lambda T^2/p$, of relative volume $e^{-\lambda}+o(1)$, for a large fixed $\lambda$. Now $|E|\le L_0=4\lambda T^2/p+1$ on $\mathcal A$ and $G'\ge D_0=|y_*|$ throughout the ball for large $d$. Use the bins $[b_j,b_{j+1})$ for $G'/D_0$ with the original $r$. After an eligible point within the bin, $E'\ge2D_0$ there by the same monotonicity of $P'$. At eligible points $E'\ge(r-1)b_jD_0$. The radial length of eligible points in this bin is thus at most $2L_0/((r-1)b_jD_0)$. Sum the geometric bound and integrate with weight at most $u^{p-1}$ by the radial projection formula of §1. The relative contribution is $O_r(pL_0/(TD_0))=o(1)$. Let $\lambda\to\infty$. This proves (10) in all cases.

### Checking the constant

For $c_0=0$ let $r\to\infty$, which makes the bound in (10) tend to zero. Otherwise let $r\uparrow1+1/c_0$. Then

$$
 A_r\longrightarrow A(c_0)
 =\prod_{j\ge0}\left(1+\frac{4c_0}{1-2c_0}
                    \left(\frac{c_0}{1+c_0}\right)^j\right).
$$

Both $A(c)$ and $H(A)$ are increasing, the latter by its interval description. The following finite rational check bounds (9) by $7/5$. Use $i=1,\ldots,429$, $l=(i-1)/1000$, $c=i/1000$, $a=4c/(1-2c)$ and $q=c/(1+c)$. An upper bound for $A(c)$ is

$$
 R_i=\left(\prod_{j=0}^9(1+a q^j)\right)/(1-aq^{10}/(1-q)).
$$

The sum of omitted increments is less than one and the geometric series bounds the omitted product. Put

$$
 z_i=\frac{R_i-1}{R_i+1},\qquad
 x_i=\frac2{R_i-1}\sum_{j=0}^{11}\frac{z_i^{2j+1}}{2j+1}.
$$

Then $x_i\le\log(R_i)/(R_i-1)$ by the positive series for the logarithm. On $[l,c]$ the upper bound in (9) after taking limits is at most

$$
 1+\frac{1-l}{1+l}\frac{1-1/R_i}{1+x_i+x_i^2/2}.
$$

The maxima of these rational bounds on successive index blocks are below the following values. The [verification script](experiments/phase.py) performs the calculation exactly.

| First index | Last index | Upper bound |
|---:|---:|---:|
| 1 | 50 | 1.076 |
| 51 | 100 | 1.143 |
| 101 | 150 | 1.204 |
| 151 | 200 | 1.261 |
| 201 | 250 | 1.312 |
| 251 | 300 | 1.356 |
| 301 | 350 | 1.387 |
| 351 | 400 | 1.398 |
| 401 | 429 | 1.398 |

This proves (4). The central case, the counterexample and this upper bound leave a gap between $1.05139$ and $1.4$ for the worst pointwise overlap. The counterexample gives no lower bound above one for the optimal kernel coefficient.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
