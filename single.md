# One dispersed group and triangle scales

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a planar set $P$ of $n$ points, no three collinear and no
four concyclic, let $\alpha(P)$ be the largest size of a subset
whose triangle circumradii are all distinct. Determining the least
$n_k$ forcing $\alpha(P)\ge k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

Call a sequence with $n\to\infty$ near-extremal if
$\alpha(P)\le n^{212/1025+o(1)}$. Our reference bound is
[nested partitions](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/nested.md). From each set take a sample
$\mathcal S$ as in F §1 of [the three-group argument](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/boxes.md).
It contains $n^{3-o(1)}$ unordered triangles. A large subcollection
means one of size $n^{3-o(1)}$. On every such subcollection
$\mathcal V$ the sum of squared radius multiplicities is
$n^{1018/205+o(1)}$. We use this only through the following
consequence of [the circumdisk bound](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/disks.md).

Write $d_{\mathcal V}(a,b)$ for the probability that a uniformly
chosen open circumdisk from $\mathcal V$ contains exactly one of
$a,b$. For any fixed $0<\tau\le 1/1000$, it is impossible that
each triangle of a large $\mathcal V$ touches some $a$ with at
least $n^{1-3\tau/2}$ points at disk distance at most $n^{-\tau}$
in this same sample. All these assertions apply on subsequences
as well.

## 1. One group suffices

Use disjoint groups $X_1,X_2,X_3$ supporting a large collection
$\mathcal T$ from $\mathcal S$, with one label per group in every
triangle. Map the plane to the unit sphere by a fractional linear
map and inverse stereographic projection. Suppose the three
images lie respectively within chordal distance $\delta=o(1)$ of
the three equatorial vertices $e_i$ of a fixed regular triangle.
The map can depend on the groups.

**Theorem 1.** For every fixed integer $K\ge1$ and **each**
$i$, one spherical ball of chordal radius $\delta^K$ captures
$n^{1-o(1)}$ labels of $X_i$.

Thus a cap of $n^{1-v}$ for fixed $v>0$ in just one group is
impossible. The argument in F §4 needed two groups. We transform only disk tests, keeping the original radii.

In horizontal and vertical coordinates $(u,z)$ write $l(u)$ for
the three affine barycentric coordinates of the projected
equatorial triangle. The plane through the images of a triple
$T$ has equation $z=g_T\cdot l(u)$, with $\|g_T\|_\infty=O(\delta)$
by inversion near the identity. Disk membership is determined
by the sign of this plane residual with an orientation depending
only on $T$. Boundary points are excluded.

Assume the cap holds for $X_1$ along a subsequence. With
$J=2K+3$ and $0<\lambda<v/4$, F §3 gives the following. For any
reference vector $g$, all but $O(n^{3-c})$ triangles of
$\mathcal T$ satisfy

$$
 \|g_T-p\|_\infty\le C_J\delta^J\|g_T-g\|_\infty               \qquad (1)
$$

for some $p$ in a list of at most $n^\lambda$ vectors, for a
fixed $c>0$ independent of $g$. That proof uses only the
spherical neighborhoods, the sign test and the disk consequence
above. Use the maximum norm on plane coefficients below.

### Independent references

Draw $x,a$ uniformly from $X_1$, $y,y_0,b$ from $X_2$ and
$z,z_0,c$ from $X_3$, all independently. Consider the four triples

$$
 T=xyz,\qquad T'=xy_0z_0,\qquad U=abc,\qquad U'=ay_0z_0.
$$

Outside an event of probability $O(n^{-\omega})$ for some
fixed $\omega>0$, whenever all four belong to $\mathcal T$,
we have $x\ne a$ and

$$
 \|g_T-g_{T'}\|\le\delta\max(\|g_T-g_U\|,\|g_{T'}-g_U\|) .    \qquad (2)
$$

The same holds exchanging $T,T'$ with $U,U'$.

Indeed coincidences $x=a$ cost $n^{-1+o(1)}$. Condition on $U$
alone. Both $T$ and $T'$ separately have the uniform product
law, so failures of (1) with $g=g_U$ for sampled triples cost
$O(n^{-c+o(1)})$ in probability. Suppose (2) fails and the
approximations are $p,p'$. Each approximation error is at most
$C_J\delta^{J-1}\|g_T-g_{T'}\|$. Thus with
$b_0=(p-p')/\|p-p'\|$ the common vertex $x$ satisfies

$$
 |z_x-p\cdot l(u_x)|+|b_0\cdot l(u_x)|\ll_K\delta^{2K+2}.
$$

Here $\|p\|=O(\delta)$ and $(b_0)_1=O(\delta)$ by the second
test. Since $\|b_0\|=1$, the horizontal gradient of $b_0\cdot l$
is bounded below in norm. The first plane has near-vertical
normal. The two tests confine $x$ within $O_K(\delta^{2K+2})$
of the intersection line. Parametrize the line by arclength
from its point nearest the origin. The square of the coordinate
of the projection of $x$ on this line lies in an interval of
length $O_K(\delta^{2K+2})$ by the sphere equation. Even for a
tangent line this gives at most two balls of radius
$O_K(\delta^{K+1})$ in space, which can be recentered on the
sphere at cost at most two in radius. For large $n$ these radii
are below $\delta^K$.

Given $U$, both tests are fixed by the two list indices.
Apply the cap to $x$ and sum over at most $n^{2\lambda}$ pairs.
This costs $O(n^{2\lambda-v+o(1)})$ in probability. The reverse
estimate conditions only on $T$. This proves (2) with the
stated exception, without conditioning on membership of the
other triangles in the sample.

### An order on the first group

Outside those exceptions and on the four membership events put
$D=\|g_T-g_U\|>0$ by general position. The triangle inequality in
(2) and its reverse give

$$
 \|g_T-g_{T'}\|+\|g_U-g_{U'}\|\le 2\delta D/(1-\delta).
$$

The difference $g_{T'}-g_{U'}$ has norm $(1+O(\delta))D$ and
annihilates $l(u_{y_0}),l(u_{z_0})$. The common nullspace is
spanned by a vector $b_*=(1,O(\delta),O(\delta))$. For every
$a\in X_1$ we have $b_*\cdot l(u_a)=1+O(\delta)$. Hence the
residual of $T'$ at $a$ has absolute value $(1+O(\delta))D$,
using $U'$ through $a$. The residual of $T$ at $a$ has the
same strict sign.

Let $p$ be the density of $\mathcal T$ in the product. For fixed
$y_0,z_0$ let $\mathcal V$ consist of the $T$ with both
$T,T'\in\mathcal T$. Its expected product density is at least
$p^2=n^{-o(1)}$, by averaging the squared row densities over
$x$. With probability at least $p^2/2$ it has density at least
$p^2/2$. By Markov we can fix $y_0,z_0$ with this property
and conditional exceptional probability at most $n^{-\omega/2}$
over the other six independent draws. Thus for independent
uniform $T,U\in\mathcal V$ the probability of a residual sign
error for $T$ at the first label $a$ of $U$, counting zeros
as errors, is at most $n^{-\omega/3}$.

Remove members $U$ whose first label has error probability
above $n^{-\omega/6}$ over $T$. The remaining $\mathcal W$
is large. For each of its first labels the error probability
over $\mathcal W$ is at most $2n^{-\omega/6}$. Keep the
original orientation sign of $T$ when using the residual of
$T'$ in a disk test.

The primed planes lie on one affine line in coefficient space
of direction $b_*$. Their parameters for distinct first labels
are different by no four concyclic. Order the first labels
occurring in $\mathcal W$ by this parameter. For two of them
$m$ ranks apart, a reference test can separate them only when
the sampled first label lies between their ranks, including
endpoints, since $b_*\cdot l$ is positive throughout this group.
Consequently

$$
 d_{\mathcal W}(a,a')\le 4n^{-\omega/6}+(m+1)n^2/|\mathcal W|.
$$

Take $0<\tau<\min(1/1000,\omega/10)$. At rank distances up to
$\lfloor n^{1-5\tau/4}\rfloor$ the bound is below $n^{-\tau}$.
Since there are $n^{1-o(1)}$ first labels this contradicts the
circumdisk consequence at the start. This proves Theorem 1.

## 2. A restriction with rapid changes of scale

For $0<v<1$ let $d_v(x)$ denote the least radius of a closed
disk about $x$ containing $\lceil n^{1-v}\rceil$ original labels.
A large label set means one with $n^{1-o(1)}$ members.

**Theorem 2.** On a subsequence of every near-extremal sequence
there is a large set $H$ of diameter $D$ such that, for every
fixed $0<v,c<1$, some fixed $0<u<v$ satisfies eventually,
simultaneously for all $x\in H$,

$$
 \frac{d_u(x)}D\ \ge\ \left(\frac{d_v(x)}D\right)^c.          \qquad (3)
$$

The radii here remain those in the original host. Thus one may
restrict $H$ further to any large set, even replacing $D$ by
its smaller diameter. No tree or distance separation is assumed.

**Proof.** By [common distance scales](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/sync.md) §1, for each
sufficiently small fixed $p>0$, outside $O(n^{1-p})$ labels we
can partition into $n^{O(p)}$ cells each of diameter at most
$r$ with $r\le d_p(x)\le 2r$ in the cell. The number $r$ can
vary by cell. We can make the diameter bound $r/\log n$ at
an additional cost $O(\log^2 n)$ in cell count by subdivision.

Take $p=p_n\to0$ sufficiently slowly that the original partition
conclusion holds with $n^{o(1)}$ cells and the following omissions
are negligible relative to $\mathcal S$. Omit triples meeting an
exceptional label, or containing a pair at distance less than
the larger $d_p$ of its endpoints. This costs $O(n^{3-p})$ for
each fixed $p$, by the open disk count. The slow choice is
possible by taking $p$ from a sequence of fixed values tending
to zero.

Order the three roles of each surviving triangle by a fixed
rule. Enumerate all rational tests $0<u<v<1$, $0<c<1$ of the form

$$
 d_u(x)\ge d_p(x)^{1-c}d_v(x)^c .                              \qquad (4)
$$

Further split cells by the first $J_n\to\infty$ truth values,
with $J_n=o(\log n)$. One ordered product supports a large
subcollection. Pass to a subsequence making each fixed test
eventually constant in each of the three roles. If one role
has, for every rational $v,c$, some rational $u$ with a true
test, take this role as $H$. Its diameter is at most $d_p(x)$
for every $x$ in it. Thus (3) follows first for rational
parameters and then for real ones by taking smaller rational
$v,c$ and using $d_v(x)\le D$ eventually.

Otherwise each role has a fixed rational pair $v_i,c_i$ for
which every rational choice of $u$ fails eventually. Taking
$v=\min v_i$ and $c=\min c_i$ preserves these failures by
$d_p\ge d_v\ge d_{v_i}$ for large $n$. Choose a rational
$u\to0$ sufficiently slowly that $p<u<v$, all three tests
fail throughout their roles, and the partition at $u$ with
the improved diameter bound costs only $n^{o(1)}$ cells with
negligible omissions relative to the selected subcollection.
Again each condition holds eventually for each sufficiently
small fixed rational $u$.

Refine by these cells and keep one product with a large
subcollection. Use only its participating labels. In role $i$
we have $r_i\le d_u(x)\le 2r_i$ and diameter at most
$r_i/\log n$. Roles in the same refined cell would violate
the pair omission since $r_i/\log n<d_u\le d_p$. Choose centers $c_i'$ from a participating triangle,
write $D_{ij}=|c_i'-c_j'|$ and put

$$
 M_i=D_{ij}D_{ik}/D_{jk},\qquad e_i'=r_i/M_i,\qquad
 e=\max_i e_i',
$$

where $i,j,k$ are distinct. By the pair omission and the
triangle inequality $M_i\ge\min(D_{ij},D_{ik})/2\ge r_i/2$.
Also $M_i\ge d_p(x)/3$ throughout that role, by the original
pair omission and the 1-Lipschitz property of $d_p$.

Send the centers to the equatorial vertices as in F §2.
For two points in role $i$ the spherical distance is comparable
to their original distance divided by $M_i$. Indeed the cross
ratio there uses only that the displacements from $c_i'$ are
small relative to **both incident distances**, which follows
from the cell bound. Thus we can take $\delta=C e/\log n$
for an absolute $C$, since $e\le2$. On a role attaining $e$
the failure of (4) gives

$$
 d_v(x)/M_i>3^{-(1-c)/c}e^{1/c}.
$$

Take an integer $K>1/c$. All labels of this role in any
spherical ball of radius $\delta^K$ lie in the original open
disk of radius $d_v(x)$ about any one such label $x$, since
$\delta^K=o(e^{1/c})$. This caps their number below
$\lceil n^{1-v}\rceil$, contrary to Theorem 1.

## 3. A consequence with increasing branching

Index the points by leaves of finite rooted trees with at most
$n^{o(1)}$ children per node. At each internal node $t$ let
$\rho_t>0$ be a scale such that distances between leaves in
different children are in $[\rho_t/C_n,C_n\rho_t]$, with
$C_n\ge1$. For an internal child $s$ of $t$ write
$L_s=\log(\rho_t/\rho_s)>0$.

**Corollary.** Assume uniformly over the internal edges that

$$
 \frac{\min_s L_s}{1+\log C_n}\to\infty,\qquad
 \log(\rho_t/\rho_z)\le K_0 L_s
$$

for all internal descendants $z$ of $s$ including $s$, with
$K_0\ge1$ fixed. Then $\alpha(P)\ge n^{212/1025+\xi}$ eventually
for some fixed $\xi>0$ along the sequence.

Otherwise pass to a near-extremal subsequence and use Theorem 2.
Let $t$ be the lowest common ancestor of $H$, so
$\rho_t/C_n\le D\le C_n\rho_t$. Some child $s$ contains a
large subset of $H$ and is therefore internal. For every $x$
of that subset and every fixed $v>0$ sufficiently small,

$$
 C_n^{-2}\exp(-K_0L_s)\le d_v(x)/D\le C_n^2\exp(-L_s).
$$

The upper bound uses the whole large subset. The lower bound
holds even for the nearest other label, by monotonicity of the
scales outside $s$ and the hypothesis within $s$. Apply (3)
with $c=1/(2K_0)$ to contradict these inequalities.

For example, take depth $j$, branching $B=j^2$, $n=B^j$ and
root scale one. At level $k$ starting with zero, set
$L_{ti}=n^{(j-k-1)B+i}$ for internal child $i=1,\ldots,B$.
Along any path these exponents of $n$ strictly decrease. Thus
$K_0=2$ works. One can put child sites on a square grid of spacing
$\rho_t/j$, rotating independently, or put them on a line with
spacing $\rho_t/B$. Final perturbations of at most
$\rho_t/(100B)$ at the parent of each leaf allow general
position. Summing the displacements below any split gives
$C_n=O(B)$, which is sufficient.

[Finite checks](https://github.com/srfahd/erdos-827/blob/feat/circumradii/experiments/single.py) illustrate the common-pair
averaging, the tangency loss and the last scale calculation.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
wrote the arguments at Fahd Afwallah's request. They await external review.
