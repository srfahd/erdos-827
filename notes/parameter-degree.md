# A degree bound for concentrated families of comparisons

**Fahd Afwallah · 22 December 2026 · Research proof for review**

We consider [Erdős 827](https://erdosproblemaday.com/problem/827).
The main point is a seven-mark bound with **linear** dependence
on the degree of an equation in the eight anchor coordinates.
The equation may be singular, reducible or nonreduced. We obtain
a necessary condition for near equality in the
[harmonic threshold estimate](../harmonic-threshold.md).
The unrestricted exponent remains unchanged.

Throughout, $P$ consists of $n$ points in the real Euclidean
plane, no three collinear and no four concyclic. Write
$\mathcal E=\sum_R m_R^2$ for the sum of squares of radius
multiplicities on unordered triangles. A bound $\lesssim$ allows
a factor $n^\epsilon$ for any fixed $\epsilon>0$. We use
[harmonic incidences](../harmonic-incidence.md), called H,
[the threshold proof](../harmonic-threshold.md), called T,
and [nested partitions](../nested.md), called N.

For an ordered quadruple $\theta=(a,b,c,d)$ of distinct points
of $P$, put $Q_a(X)=|X-a|^2$, $\Delta_{ab}(X)=\det(X-a,X-b)$
and
$$
 F_\theta(X)=|a-b|^2 Q_a(X)Q_b(X)\Delta_{cd}(X)^2
             -|c-d|^2 Q_c(X)Q_d(X)\Delta_{ab}(X)^2 .
$$
In complex coordinates squared lengths here are the same
polynomials, with no conjugation of the coordinate variables.
Call $\theta$ ordinary if $F_\theta$ is an absolutely irreducible
sextic. At pivots $X\in P$ outside the two bases, its zero set
expresses $R(Xab)=R(Xcd)$.

## 1. The incidence estimate

**Proposition.** Let $n^{5/2}\le w\le n^3$ and
$1\le B\le n^{1/4}$. Take at most $w$ distinct ordinary
ordered quadruples lying on the zero set of one nonzero real
polynomial $G(\theta)$ of degree at most $B$. The number of
incidences of the resulting sextics with $P$, counted with
these multiplicities, is
$$
          \lesssim w\left(\frac{B n^7}{w}\right)^{1/q},
           \qquad q=7H_7=363/20,\qquad
           H_j=\sum_{i=1}^j 1/i.                              \tag{1}
$$
The constants are independent of $G$ and $B$. We allow $w$
to be an upper bound because the restricted family could be
very small.

Each sextic has bounded multiplicity. Indeed all four anchors
are singular points on it, and there are boundedly many
such points by Bézout with a nonzero partial derivative.
We can therefore take one representative per distinct sextic.

### Regular parameters

First exclude parameters for which the Hessian of $F_\theta$
at any anchor is singular. This is a fixed proper algebraic
exception independent of $G$. For example, at $a$ the quadratic
part in $h=X-a$ is
$$
 |a-b|^4\Delta_{cd}(a)^2 |h|^2
   -|c-d|^2 Q_c(a)Q_d(a)\det(h,a-b)^2.
$$
For fixed noncollinear $a,c,d$, singularity for distinct
anchors requires $|a-b|^2=4R(acd)^2$, a proper condition on
$b$. The other cases follow by permutation. The closure of
the image of this exceptional locus in projective coefficient
space has bounded degree and dimension at most seven. Indeed
we take the polynomial coefficient map where its vector is
nonzero on a fixed hypersurface, and use elimination in fixed
dimensions and degrees. H with $s=7$ bounds this part by
$\lesssim w(n^7/w)^{1/q}$ since
$n^{6/(1+H_6)}\le w\le n^7$.

For every remaining $\theta$ the derivative of the projective
coefficient map is injective. If a variation $v$ gives
$\partial_v F_\theta$ proportional to $F_\theta$, differentiate
the identity $\nabla_X F_\theta(a)=0$ in this variation.
The partial variation of the polynomial gradient vanishes
at $a$, so the Hessian kills $v_a$. Thus $v_a=0$, and the
same holds at the three other anchors.

### Seven marks, including singular parameters of the constraint

At a remaining parameter $\theta$ let $m\ge1$ be the order of
vanishing of $G$ there. Choose **one** partial derivative
$G_\alpha=\partial^\alpha G$, $|\alpha|=m-1$, with nonzero
gradient at $\theta$. Such a choice follows from a nonzero
derivative of order $m$. Use the tangent space
$V_\theta=\ker dG_\alpha(\theta)$, of dimension seven.
For a real basis $v_1,\ldots,v_7$ the seven variations
$\partial_{v_i}F_\theta$ are independent on every regular
real graph of the sextic. Otherwise a combination vanishing
there would be a scalar multiple of $F_\theta$ by Bézout and
the degree bound, contradicting injectivity.

Apply the initial Wronskian cuts of H §2 to these variations.
For clarity, these are cuts on the graph of $F_\theta=0$ in
the pivot plane. The seven polynomials being differentiated
on it have degree at most six in $X$, regardless of $m,B$.
Their coefficients may depend on the chosen tangent basis.
Each initial Wronskian is not identically zero by analytic
independence and has boundedly many zeros by implicit
differentiation and Bézout. After $O(1)$ cuts, evaluations
at any seven distinct marks of one piece have rank seven
on $V_\theta$, by the successive division and Rolle argument
of H §2. There is no sum of cut costs over derivatives of $G$.

Fix seven distinct marks $X_1,\ldots,X_7$ in the plane.
In complex parameter space take the simultaneous equations
$$
             F_\vartheta(X_i)=0,\qquad 1\le i\le7.             \tag{2}
$$
At every parameter counted with all seven marks on one piece
after the Wronskian cuts, their differentials have rank
seven even when restricted to the complexification of
$V_\theta$. Thus the parameter is a smooth point of (2) of
local dimension one. It belongs to a unique irreducible curve
component $\Lambda$ there and its tangent line on $\Lambda$
is transverse to $G_\alpha=0$. Other components of (2) can
have higher dimension. The number and sum of degrees of its
curve components are $O(1)$ by Bézout, since (2) uses only
fixed-degree equations.

For each such $\Lambda$ choose the **least** order $j$ for
which some partial derivative $\partial^\beta G$ of order $j$
does not vanish identically on $\Lambda$. Order zero means
$G$ itself. Fix one such derivative for the whole component.
This order exists, since sufficiently high derivatives include
a nonzero constant. At every counted $\theta$ on $\Lambda$,
the derivative $G_\alpha$ chosen at that point is nonconstant
on $\Lambda$ by transversality. Hence $j\le m-1$. In particular
$\partial^\beta G(\theta)=0$. Bézout on $\Lambda$ bounds
the number of such parameters by $B\deg\Lambda$. This works
even when the entire component lies in $G=0$, or in its
singular locus. We do not multiply this bound by the number
of possible $m$ or $\alpha$.

We have proved that seven fixed marks occur on a surviving
piece of only $O(B)$ distinct curves. Graphs without real arcs
cost only a bounded number of incidences per curve.

### Inserting the terminal cost

Use the proof of H §§3–4 with
$$
      T_0=(B n^7/w)^{1/q},\qquad p=7,\qquad
      B_j=w/T_0^j\quad(2\le j<7).
$$
Here $1\le T_0\le n^{(19/4)/q}<\sqrt n$,
$n\le wT_0$ and $B_6\ge B$ by the stated ranges.
The planar cuts, marked blocks and independent labels of
orders $2,\ldots,6$ use only the fixed degree of the plane
curves. In particular H's marked comparison is applied to
the partition polynomials on the jet trees, never to $G$.
The discard cost is $\lesssim wT_0$, the number of initial
pairs is $O(n^2/T_0^2)$ and the open-label capacities are
$\lesssim B_j$.

In the block recursion start at $A_7=B$ using the preceding
seven-mark count and disjointness of blocks on a curve.
Keep $M_j=(B_j/A_{j+1})^{1/(j+1)}$ and
$A_j=M_jA_{j+1}=B_j/M_j^j$. The bounds $M_j\ge1$,
$1\le A_j\le B_j$ still hold since $B_6\ge B$.
The same low and high vertex counts of H §4 yield
$$
   A_2=B^{2/7} w^{5/7}T_0^{-2(H_7-H_2)},\qquad
   A_2 n^2/T_0^2=wT_0 .
$$
This proves (1).

## 2. A consequence at the unrestricted energy exponent

Put
$$
 d_*=\frac{2703}{8747},\quad
 \omega=4-4d_*,\quad \tau=3-\omega=4d_*-1,\quad
 \beta_*=\omega-7+q\tau=\frac{1707}{34988}.
$$
Fix $0\le\beta<\beta_*$ and
$$
      0<\delta<\frac{\beta_*-\beta}{q-4},
      \qquad d_0=d_*-\delta,\qquad D=\lceil n^{d_0}\rceil .
$$
Take the partition and the signed groups of T §2 at this
degree, using the motion schedule of N with $S=D^{1/3}$.
For an ordinary quadruple with $a,c$ in a common surviving
leaf and $b,d$ in a common surviving leaf, let $r_\theta$
count the eligible pivots of equality with the same sign of
the two signed reciprocal diameters. Count it as zero for
other quadruples. Write $\mathcal Q$ for those satisfying
$$
               n^{\tau-2\delta}\le r_\theta
                          \le n^{\tau+2\delta}.                \tag{3}
$$
The signs and exact equalities always use the original points.

**Theorem.** Suppose $\mathcal E\ge n^{4+3d_*-o(1)}$ along
a sequence. Then for every nonzero real polynomial $G$ of
degree at most $n^\beta$ in the eight anchor coordinates,
$$
              |\{\theta\in\mathcal Q:G(\theta)\ne0\}|
                         >n^{\omega+2\delta}                  \tag{4}
$$
for all sufficiently large $n$. The threshold in $n$ is
uniform in $G$, which may be chosen after the partition.
This also applies to a union of hypersurfaces whose sum of
degrees is at most $n^\beta$, by taking a product.

First, put $W=n^4/D^4\asymp n^{\omega+4\delta}$. There
are $\lesssim W$ matched quadruples. Proposition (1) gives
$$
       \sum_{G(\theta)=0} r_\theta
          \lesssim n^{3+3\delta-\xi},\qquad
       \xi=\frac{\beta_*-\beta-(q-4)\delta}{q}>0.              \tag{5}
$$
Indeed insert $w=n^{\omega+4\delta+o(1)}$ and $B=n^\beta$.
The number of matched quadruples from the tree has at most
polylogarithmic overhead in $W$, so these are admissible
upper bounds in (1). In comparing the exponents we use
$\omega+(7+\beta_*-\omega)/q=3$.

### A bound for sparse sublists

We record two applications of T §3 with the degree varied.
For $\sigma=0$ or $2\delta$ and any sublist $\mathcal U$ of
at most $n^{\omega+4\delta-\sigma+o(1)}$ matched ordinary
quadruples, we have
$$
 \sum_{\theta\in\mathcal U} r_\theta
 \lesssim n^{3+\nu\delta-b\sigma/2},\qquad
  a=\frac{280}{761},\quad b=\frac{726}{761},\quad
  \lambda=\frac{35}{761},\quad
  \nu=4b+\lambda/3=\frac{8747}{2283}.                          \tag{6}
$$
Here and below the allowance in a sublist size can be taken
to be any fixed subpower function. To check (6), run the
motion assignments on the full matched lists, and then keep
only the weights for $\mathcal U$. In a schedule with product
$P'$, sum of loss indices $v$, and $H_0=P'2^{-v}$, put
$E_0=2^{-v/2}(P'/S)^{1/6}$ as in T §3. The total weight is
at most $n^{o(1)}W E_0$ by positivity, and at most
$n^{o(1)}W n^{-\sigma}$ by the unit total per quadruple.
Thus it is at most $n^{o(1)}W n^{-\sigma/2}E_0^{1/2}$.
No Cartesian product assumption on the sublist is needed.

There are at most $n^{o(1)} H_0^7$ labels, each with at most
$n^{1+o(1)}/H_0$ pivots. Pad the weight bounds per label to
at least $W n^{-\sigma/2}E_0^{1/2}/H_0^7$. This preserves
the last total bound up to $n^{o(1)}$. As $E_0^{1/2}\ge
(H_0/S)^7$, the padding is at least $W n^{-\sigma/2}/S^7$.
Its exponent is at least $4-19d_*/3>980/503$ since
$\sigma\le2\delta$. The upper weights have exponent at most
$4-4d_0+o(1)<8(1-d_0/3)$ and the pivot budgets are at least
$n/S$. Thus H's order-eight term applies just as in T §3,
including the reduction to unweighted incidences by bounded
weight per sextic. Hölder gives the cost per schedule
$$
 \begin{aligned}
   &\lesssim n^a W^b n^{-b\sigma/2} H_0^{-\lambda} E_0^{b/2}\\
   &= n^a W^b n^{-b\sigma/2} S^{-\lambda}
     2^{(\lambda-b/4)v}(P'/S)^{b/12-\lambda}.
 \end{aligned}
$$
The last two factors are at most one since $b/12>\lambda$.
There are $n^{o(1)}$ schedules. The excluded overlapping
horizontal intervals cost $\lesssim n^a(W/D)^b$ by T §3,
which fits since $b d_0>\lambda d_0/3+b\sigma/2$.
The exceptional pivots along the motions cost
$n^{o(1)}W$, also sufficient. Finally
$n^aW^b S^{-\lambda}\asymp n^{3+\nu\delta}$, proving (6).

### Keeping a range of pivot counts

The tuples with $r_\theta<n^{\tau-2\delta}$ cost
$\lesssim W n^{\tau-2\delta}\ll n^{3+2\delta}$.
By (6) at $\sigma=0$ the number with
$r_\theta>n^{\tau+2\delta}$ is
$\lesssim n^{\omega+(\nu-2)\delta}$. This is less than
$n^{\omega+2\delta}$ for large $n$ since $\nu<4$.
Apply (6) with $\sigma=2\delta$ to this upper tail and also
to any other sublist of size at most $n^{\omega+2\delta}$.
Each sublist consequently satisfies
$$
       \sum_{\theta\in\mathcal U}r_\theta
             \lesssim n^{3+3\delta-\chi},
       \qquad \chi=(3-\nu+b)\delta=280\delta/2283>0 .
$$

If (4) fails, the whole ordinary contribution is therefore
$\lesssim n^{3+3\delta-\min(\xi,\chi)}$ by (5) and the two
tails. The sum of squared group sizes has in addition
$O(n^3)$ shared-endpoint terms and $\lesssim n^3$ terms
from proper factors by T §2, since $d_0>1/4$. The sweep
there gives $\lesssim D^3$ groups per pivot and radius.
The lost wall anchors cost $\lesssim n^{4+2d_0}$ in full
energy. Thus T §§2,4 give the conditional improvement
$$
        \mathcal E\lesssim
          n^{4+3d_*-\min(\xi,\chi)} .                         \tag{7}
$$
This contradicts the hypothesis and proves (4) for distinct
ordered tuples. The associated sextics have bounded multiplicity.

**Scope.** The condition for (7) is that some equation of the
stated degree covers all but at most $n^{\omega+2\delta}$
tuples in (3). We have no reason to assume this in general.
For example, unrestricted polynomial interpolation on a list
of $W$ parameter points only guarantees an equation of degree
$O(W^{1/8})$, whose exponent here exceeds $0.34$.
The admissible $\beta_*$ in (4) is about $0.04879$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
