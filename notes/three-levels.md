# Three lists after prescribing two circumradii

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Fix five distinct real pivots $x,y,z_1,z_2,z_3$, no three collinear
and no four concyclic. Fix positive radii $R,S$ at $x,y$, allowing
$R=S$. Give the three remaining pivots lists of positive radii of
sizes $m_1\le m_2\le m_3$. Count unordered bases whose two endpoints
together with the pivots are in general position and whose five
radii obey these requirements. Different bases need satisfy no
joint condition.

**Proposition.** The number of bases is
$$
 O\left((m_1m_2m_3)^{4/7}+m_2 m_3^{1/2}\right).
$$
In particular lists of size at most $m$ give $O(m^{12/7})$ bases,
uniformly in both prescribed radii and in the pivots.

The point here is uniformity on each prescribed pair. For five
lists of the same size, summing over the first two would give
$26/7$, weaker than the [joint bound](../five-columns.md).
At four pivots an arbitrary table of distinct rows is possible
by the [four-column construction](four-columns.md).

## 1. Two centers as parameters

Normalize $x=0,y=1$ by a similarity, scaling all radii. Let $a,b$
be the two prescribed **squared** radii after scaling. Complexify in
isotropic coordinates $(X+iY,X-iY)$ with $Q(U,V)=UV$. The remaining
pivots have coordinates $(u_i,v_i)$ where $v_i=\overline{u_i}$.
None of these coordinates equals $0$ or $1$.

The two centers of the circles through the base and $x,y$ are
respectively
$$
 C=(t,a/t),\qquad D=(s,1+b/(s-1)).
$$
Treat $s,t$ as independent complex variables. At an eligible real
base the circles are distinct by general position and the base is
their pair of intersections. For $z=(u,v)$ put
$$
 P=Q(z-C)-a,\qquad T=Q(z-D)-b,\qquad H=Q(C-D).
$$
The squared radius at $z$ is
$$
       f=\frac{bP^2+aT^2+(H-a-b)PT}{(P-T)^2}.                 \tag{1}
$$
Indeed the circle through $z$ in the pencil is the affine
combination of the two monic circle equations with weights
$-T/(P-T),P/(P-T)$. Completing the square gives (1).
The equality $P=T$ puts $z$ on the radical axis, the base line,
and is excluded. Thus every eligible triple of squared radii lies
in the image of the three rational functions $f_i$ of (1).

We prove that no local identity
$$
              \sum_{i=1}^3 \phi_i(f_i)=\mathrm{constant},
              \qquad \phi_i'\ne0                             \tag{2}
$$
holds on a complex open set with analytic one-variable functions.
The argument uses two different limits of the centers. The first
determines the behavior of any changes of variables in (2) at
infinity. The second contradicts that behavior.

## 2. A degree test for rational functions of a level

For each $f=f_i$, if a rational function $p(t,s)$ satisfies
$dp\wedge df=0$, then
$$
                         p\in\mathbb C(f).                   \tag{3}
$$
Here are two degrees that prove this. For fixed generic $s$,
the degree of $f$ in $t$ is four. In fact
$$
 P=uv-vt-au/t,\qquad
 T=(u-s)(v-1)-b(u-1)/(s-1).
$$
The equation $P=T$ gives two simple roots for generic $s$, both
nonzero and finite, since $T$ is nonconstant. The numerator at
either root equals $HP^2$. The value $P=T$ is generically nonzero.
Also $H$ cannot vanish at either root for generic $s$. Its vanishing
requires $t=s$ or $a/t=1+b/(s-1)$. In the first substitution
$P-T=-s+O(1)$ as $s\to\infty$, and in the second
$P-T=(v-1)s+O(1)$. There are thus two double poles. There are no
other poles since multiplication of numerator and denominator
by $t^2$ gives polynomials of degree at most four.

At $s=\infty$ the degree drops to three. Directly from (1),
$$
       f(t,\infty)=a+\frac{(1-a/t)P}{1-v}.
$$
This has a double pole at $t=0$ and a simple pole at infinity.

To deduce (3), take the image closure of $(f,p)$ in
$\mathbb P^1\times\mathbb P^1$. It is an irreducible curve by
the differential condition in characteristic zero and the
nonconstancy of $f$. On both a generic line of constant $s$ and
the boundary line $s=\infty$ the map to this curve is dominant
since $f$ varies. The restrictions are taken at generic points
of the lines, where each rational function has a value in
$\mathbb P^1$ after canceling common factors. Hence the degree of
the curve over the $f$-line divides both four and three, by
multiplicativity of function field degrees. It equals one, proving
(3).

## 3. The first limit and a necessary asymptotic formula

Take $s=h t$ with $h$ in a small disk about a generic finite value,
and put
$$
       t=-\frac{1}{h(1-h)w^2},\qquad
       d_i=\frac{v_i-1}{v_i}.
$$
The $d_i$ are distinct and nonzero. We use $w\to0$, avoiding
$h=0,1$ and $1-d_i h=0$. Since $P=-v_i t+O(1)$,
$T=-(v_i-1)ht+O(1)$ and $H=-(1-h)t+O(1)$,
$$
 f_i=\frac{d_i}{(1-d_i h)^2w^2}\left(1+O(w^2)\right),\qquad
 g_i=\sqrt{d_i/f_i}=(1-d_i h)w+O(w^3).                       \tag{4}
$$
Take the local analytic square roots with these leading terms.
All expansions in this proof are analytic in $h$ near the chosen
generic value. The coefficient of $dw\wedge dh$ in
$dg_i\wedge dg_j$ is
$$
                  (d_i-d_j)w+O(w^3).
$$
In particular every two $f_i$ are algebraically independent.
The parameter change is locally invertible for $w\ne0$.

Suppose (2) holds. Write $J_{ij}$ for the coefficient of
$df_i\wedge df_j$ in the same local area form for all pairs.
For each cyclic $(i,j,k)$, the unique dependence up to scale
between the three differentials gives
$$
 \frac{\phi_i'(f_i)}{\phi_j'(f_j)}=\frac{J_{jk}}{J_{ki}},
 \qquad
 d\log(J_{jk}/J_{ki})=p_i\,df_i-p_j\,df_j,
 \qquad p_i=\frac{\phi_i''(f_i)}{\phi_i'(f_i)}.                \tag{5}
$$
Here $d\log F=dF/F$. Since $df_i,df_j$ are generically independent,
the coefficients on the right are rational by solving the two
linear equations in the original coordinates. The expressions for
$p_i$ from different pairs agree as rational functions since they
agree on an open set. Also $dp_i\wedge df_i=0$ there and hence
identically. By (3) we have $p_i=L_i(f_i)$ for a one-variable
rational function $L_i$.

We claim that
$$
                L_i(F)=-\frac{3}{2F}+O(F^{-2})
                           \qquad(F\to\infty).               \tag{6}
$$
Only the rational identities in (5) need be transported to (4).
For any separate local replacements $g_i=\sqrt{c_i/f_i}$ with
$c_i\ne0$, denote the corresponding Jacobians by $J^g_{ij}$.
Since $dg_i/df_i$ is proportional to $f_i^{-3/2}$, (5) becomes
$$
 \begin{aligned}
 d\log(J^g_{jk}/J^g_{ki})&=B_i(g_i)\,dg_i-B_j(g_j)\,dg_j,\\
 B_i(g)&=\left(L_i(c_i/g^2)+\frac{3g^2}{2c_i}\right)
                                      \frac{-2c_i}{g^3}.     \tag{7}
 \end{aligned}
$$
In (4) use $c_i=d_i$. The left side of (7) is
$O(w)\,dw+O(w^2)\,dh$, because the ratio is a nonzero constant
plus $O(w^2)$. The $dw,dh$ coefficients of each $dg_i$ are
$O(1),O(w)$ respectively and the two-by-two determinant vanishes
to order exactly one. Solving gives $B_i(g_i)=O(w)$.
As $g_i$ vanishes simply in $w$, (7) gives (6).

In particular for **any** nonzero $c_i$ the rational function
$B_i(g)$ in (7) is holomorphic near $g=0$ and is $O(g)$ there.
This is where (3) is used. It gives the same one-variable
function $L_i$ in the two different limits.

## 4. The second limit

This time write
$$
 C=(t,a/t),\qquad D=(1+b/(ht-1),ht),\qquad
 w=\frac1{ht},\qquad r_i=\frac{u_i-1}{v_i}.
$$
Again these are valid local parameters away from $w=0$ for
generic $h$. Set $g_i=\sqrt{-r_i/f_i}$ with the branches giving
$$
 g_i=(1-r_i h)w+
           \frac{v_i-r_i(1+u_i)h^2}{2}\,w^2+O(w^3).          \tag{8}
$$
For the calculation with one pivot suppress subscripts. Here
$$
 \begin{aligned}
 P&=-vt+uv+O(1/t),\\
 T&=-(u-1)ht+(u-1)v+O(1/t),\\
 H&=-ht^2+ht+O(1).
 \end{aligned}
$$
The leading term of (1) is $-h^2rt^2/(1-rh)^2$.
The relative coefficient of $1/t$ is
$-1-u-v/h+2/(1-rh)$. Inverting the square root gives (8),
using $rv=u-1$.

By (6) and (7) with $c_i=-r_i$ we can take analytic functions
$\psi_i$ near zero satisfying
$$
 \psi_i(0)=0,\qquad
 \psi_i'(0)\ne0,\qquad \psi_i''/\psi_i'=B_i .
$$
They have no quadratic term. We can choose their nonzero initial
derivatives so that $\sum_i\psi_i(g_i)=0$ throughout a small
bidisk about $(0,h_0)$ for generic $h_0$. Indeed, at one nearby
point with all the Jacobians nonzero, rescale the derivatives
so their ratios are $J^g_{jk}/J^g_{ki}$ as in (5). Such a point
exists by the pairwise independence already proved. Then (7)
gives the ratios on an open neighborhood of that point. The sum
has zero differential there and hence throughout the bidisk by
analyticity. It is zero at $w=0$. This recovers the local identity
without assuming continuation of the original $\phi_i$.

Put $\lambda_i=\psi_i'(0)$, all nonzero. Taking coefficients of
$w$ and $w^2$ in (8) as identities in $h$ gives
$$
 \sum_i\lambda_i=\sum_i\lambda_i r_i=
 \sum_i\lambda_i v_i=\sum_i\lambda_i r_i u_i=0.               \tag{9}
$$
If precisely two $r_i$ agree, the first two equations force the
remaining $\lambda_i$ to vanish. If all agree then
$u_i-u_j=r_i(v_i-v_j)$ implies $|r_i|=1$, so all three pivots
are equidistant from $0,1$ and collinear.

Thus the $r_i$ are distinct. By (9), both vectors $(v_i)$ and
$(r_i u_i)$ lie in the span of $(1,1,1)$ and $(r_i)$. Write
$v_i=A+B r_i$ with $B\ne0$. Since $u_i=1+r_i v_i$,
$$
             r_i u_i=r_i+A r_i^2+B r_i^3 .
$$
For this to be affine in $r_i$ on three distinct arguments we
need $A=-B(r_1+r_2+r_3)$, by subtracting that affine polynomial
and comparing the quadratic coefficient. Therefore for distinct
$i,j,k$,
$$
 u_i-u_j=-B r_k(r_i-r_j),\qquad v_i-v_j=B(r_i-r_j).
$$
Conjugacy implies $|r_k|=1$ for every $k$, again impossible by
noncollinearity. This excludes (2) for every choice of $a,b>0$.

## 5. Counting

The image closure of $(f_1,f_2,f_3)$ is an irreducible complex
surface since the parameter space is irreducible of dimension two
and every two functions are algebraically independent. Its equation
involves all three coordinates. Its degree is bounded absolutely,
by taking the graph with denominators inverted by an auxiliary
variable and applying Bézout and the degree bound for linear
projection. The local additive alternative on the surface would
pull back to (2) on an open set of the parameter plane, using
dominance and generic rank two.

When $m_3>m_2^2$, just fix entries in the first two additional
lists. The [four-entry bound](../pivot-signatures.md#1-recovering-a-base-from-four-entries)
at $x,y,z_1,z_2$ gives at most $648m_1m_2$ bases, which is at
most $648m_2\sqrt{m_3}$. Empty lists are trivial.

In the remaining case use the published
[Solymosi–Zahl estimate](https://www.sciencedirect.com/science/article/abs/pii/S009731652300081X)
on the three real lists of squared radii. For precision, the
coordinatewise analytic alternative used in the proof is
[Raz–Sharir–de Zeeuw, Theorem 1.2(ii) and Proposition 2.5](https://arxiv.org/pdf/1504.05012#page=8),
invoked in the [proximity argument](https://arxiv.org/pdf/2211.13294#page=5).
It would give the forbidden relation (2). Thus the number of grid
triples on the surface is at most
$$
 O((m_1m_2m_3)^{4/7}+m_2\sqrt{m_3}+m_3).
$$
Here $m_3\le m_2\sqrt{m_3}$. Each triple accounts for at most
648 eligible bases by the same four-entry bound. This proves the
proposition. The separate argument for a long third list matters
because the image closure can include lines parallel to a
coordinate axis.

## 6. A consequence for repeated entries

Keep the first two prescribed radii and take any $N\ge1$ distinct
eligible bases. At each of the other three pivots call an entry
frequent if it occurs on at least $K$ of the bases, $1\le K\le N$.
At most $N/K$ entries per pivot are frequent. Applying the proposition
to those lists bounds the number of bases with **all three** entries
frequent by
$$
                         O((N/K)^{12/7}).
$$
In particular for $K=C N^{5/12}$ this number is $O(C^{-12/7}N)$,
with the assertion trivial if $K>N$. This estimate is for three
specified additional pivots. Summing over choices of pivots requires
accounting for the number of available choices for each base.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
