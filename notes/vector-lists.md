# Three lists of rotated circumcenter vectors

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Fix three distinct pivots in the real Euclidean plane. At each
pivot $x$ prescribe a finite list of nonzero complex numbers.
Consider an unordered base $e=\{a,b\}$ whose two endpoints
together with the pivots are in general position, with no three
collinear and no four concyclic. Let $o_e(x)$ be the circumcenter
of $xab$. The base qualifies if there exists a **single** unit
complex number $t$ such that
$$
                        t(o_e(x)-x)
$$
belongs to the list at each pivot. The rotation may depend
on the base. Different bases need satisfy no joint condition.

**Theorem.** A prescribed triple of vectors permits at most
three bases. If each list has size at most $L$, there are at most
$$
                       O_\epsilon(L^{56/25+\epsilon})
$$
qualifying bases for each fixed $\epsilon>0$. In particular
any $N$ bases with an arbitrary choice of one rotation per base
give at least $N^{25/56-o(1)}$ different vectors at one of
these three pivots.

The estimate uses the [harmonic incidence theorem](../harmonic-incidence.md).
The main geometric point is that one branch at infinity of a
rational curve recovers two input vectors up to bounded ambiguity.
The [angular energy estimate](rotated.md) concerns all pivots
at once. Neither estimate here applies directly to lists of
lengths in [Erdős 827](https://www.erdosproblems.com/827).

## 1. A rational curve for the third vector

Translate the third pivot to zero. Write $x,y$ for the other
two and $z,w$ for their prescribed vectors. Rotate all positions
about zero by multiplication by $t$. The first two circumcenters
in these coordinates are
$$
             a_t=tx+z,\qquad b_t=ty+w .
$$
Their circles have radii $|z|,|w|$. Write $X=\bar x,\ Y=\bar y$,
$r=\bar z,\ s=\bar w$. The powers of zero are
$$
        P=xX+txr+t^{-1}Xz,\qquad Q=yY+tys+t^{-1}Yw .
$$
The two circles are distinct by the condition on concyclicity.
Their radical axis is the line of the rotated base, which misses
zero by noncollinearity. Thus $H=Q-P\ne0$ at any actual solution.
The circle of the third triangle has monic equation equal to
$Q/H$ times that of the first circle minus $P/H$ times that
of the second. Indeed this affine combination vanishes at the
two endpoints and zero. Hence the third vector and its conjugate
are given by
$$
    c(t)=N/H,\qquad C(t)=M/H,\qquad
    N=Q(tx+z)-P(ty+w),\quad
    M=Q(t^{-1}X+r)-P(t^{-1}Y+s).                              \tag{1}
$$
We may omit inputs where $H$ is identically zero. Treat $t$
as a free complex parameter for the rational identities.

Using subscripts for coefficients of powers of $t$, we have
$$
\begin{aligned}
 H_1 &=ys-xr, & H_0&=yY-xX,\\
 N_2 &=xy(s-r), &N_1&=xy(Y-X)+ys z-xr w,\\
 M_1 &=rs(y-x), &M_0&=(y-x)(Xs+Yr).
\end{aligned}                                                  \tag{2}
$$
If $z\ne w$, then $N_2\ne0$ and $H$ has no quadratic term,
so $c(t)$ is nonconstant. If $z=w$ we have $H_1=(y-x)r\ne0$.
Constancy would also give $C(t)=\bar c$ identically by conjugacy
on the unit circle. Then $\bar c=M_1/H_1=r$ but
$N_1-zH_1=xy(Y-X)\ne0$, impossible.

For any prescribed $c$, the nonzero polynomial $t(N-cH)$
has degree at most three. For every allowable root, the two
first circles determine the rotated base as their intersections,
then the original base by undoing the rotation. This proves
the bound for a single triple.

## 2. Bounded repetition of a curve

For nonconstant (1) take the complex image closure in the plane
of the two independent isotropic coordinates $c,C$. It is an
irreducible algebraic curve of bounded degree by (1), defined
over the reals in the original Cartesian coordinates, since the
unit circle supplies infinitely many real image points.
We exclude for now the inputs
$$
                     z=w\quad\text{or}\quad ys=xr.             \tag{3}
$$
These give at most $2L$ choices for $(z,w)$ since each relation
determines $w$ from $z$.

For all remaining inputs $c(t)$ has a simple pole at infinity
and $C(t)$ is finite there. In the coordinates $a=1/c,\ C$,
the parameter $a$ has a simple zero at $t=\infty$.
The curve thus has a branch with the following value and
slope at $a=0$, computed from (2).
$$
\begin{aligned}
 C_0 &=\frac{M_1}{H_1}=\frac{rs(y-x)}{ys-xr},\\
 C'_0 &=\frac{N_2(M_0H_1-M_1H_0)}{H_1^3}
       =xy(y-x)\frac{(s-r)(Xys^2-Yxr^2)}{(ys-xr)^3}.         \tag{4}
\end{aligned}
$$
The curve alone determines a bounded number of possible pairs
$(C_0,C'_0)$. Indeed replace $c$ by $1/a$ in an irreducible
equation, clearing negative powers with the least power of $a$.
The result is a bounded-degree equation nonzero at $a=0$
as a polynomial in $C$. Its roots give the possibilities for
$C_0$. At each such point the lowest nonzero homogeneous part
in $(a,C-C_0)$ must vanish at $(1,C'_0)$. This is a nonzero
polynomial test in $C'_0$, also at a singular point.

The slope in (4) is a nonconstant rational function of $h=s/r$,
$$
             xy(y-x)\frac{(h-1)(Xyh^2-Yx)}{(yh-x)^3}.
$$
It vanishes at $h=1$ and is not identically zero. Hence there
are at most three choices of $h$ for each slope. The value
$C_0=r h(y-x)/(yh-x)$ now determines $r$ uniquely, since
$h\ne0$ and $yh-x\ne0$. Thus $z,w$ are recovered up to
bounded ambiguity.

## 3. Counting

Each exceptional pair in (3) contributes at most $3L$ bases
by §1. For the other pairs we have at most $L^2$ curves,
each occurring only a bounded number of times by §2.
For each fixed degree their projective coefficient vectors
lie on a bounded-degree variety of dimension at most four.
Indeed complexify the four real parameters of $z,w$ and use
(1). For each exact image degree $d$ the equation up to
scalar is obtained as the unique relation of degree at most
$d$ after substituting (1) and clearing denominators. These
are linear constraints on its coefficients of bounded size
and bounded degree in the four parameters. The kernel is
one-dimensional for an image curve of degree $d$, by
irreducibility. On the finitely many choices of a nonzero
maximal minor, projective coordinates are given by minors.
Taking image closures yields the stated complexity bounds.

Apply the [harmonic bound](../harmonic-incidence.md) to the
third list and these curves, separately by degree. For upper
bounds $L,L^2$ on the numbers of points and curves the term
at $j=4$ dominates. The result is
$$
     O_\epsilon\left(L^{1/H_4}(L^2)^{1-1/(4H_4)}L^\epsilon\right)
          =O_\epsilon(L^{56/25+\epsilon}),
     \qquad H_4=25/12.
$$
Each incidence contributes only a bounded number of bases
by §§1–2. The exceptional $O(L^2)$ term fits, proving the
theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
