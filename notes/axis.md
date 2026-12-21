# When only the horizontal coordinate is separated

This is a local extension of [the three-function lemma](../transverse.md)
(T §§1–2), motivated by the projected chart in
[binary hierarchies](../binary.md) §4. It does not give a new
circumradius threshold by itself. Use $B,C,b_*,\eta$ as in T.
The counting argument of T §1 works also for $B=2$.
The constants can be fixed independently of the size and aspect
ratio of the set.

## Multiple points above a prefix

Consider a finite nonempty set $H$ of pairs $(U,V)$ indexed by
words of length $\ell\ge1$ on $B$ symbols with possible repetitions.
Require $\rho_{j+1}\le r_*\rho_j$ for every $0\le j<\ell-1$,
even at levels without any split. For distinct words first
splitting at depth $j$ require

$$
 \rho_j/C\le |U-U'|\le C\rho_j .
$$

Write $\Delta=\rho_{\ell-1}$. Within a single word, require that
distinct pairs have $|V-V'|\ge \Delta_0$ and
$|U-U'|\le\sigma\Delta_0/10$, for some $0<\Delta_0\le\Delta$.
There is no upper bound on vertical gaps. Take three differentiable
functions $f_i$ on a convex disk containing $H$ satisfying

$$
 |\nabla f_i-v_i|\le \zeta\sigma^2,\quad |v_i|=1,\quad
 |\det(v_i,v_j)|\ge\sigma\quad(i\ne j),\qquad 0<\sigma\le1 .
$$

Suppose also that $|(v_1)_V|, |(v_2)_V|\ge\sigma$. It suffices to
start with the pairwise determinant assumption at $3\sigma$ and
permute the indices. Indeed two rows with smaller vertical components
would have absolute determinant less than $2\sigma$.
If each image $f_i(H)$ lies in at most $L$ intervals of length
$0<w\le\zeta\sigma^2\Delta_0$, then for sufficiently small
$r_*,\zeta>0$ depending only on $B,C$,

$$
 L\gg |H|^{1/2+\eta}.
$$

**Proof.** Follow the rounding argument of T §2 with the same
coefficients $A,D,E$. Distinct pairs are separated by at least
$\Delta_0/C$, so the rounded graph is simple and the error
estimate T (3) holds unchanged. In a row $y$ the difference
vector $p-p'$ has component along $v_2$ of size
$O_C(\zeta\sigma)|p-p'|$. In particular

$$
 |U-U'|\asymp |(v_2)_V|\,|p-p'|,\qquad
 |x-x'|\asymp |A\det(v_1,v_2)|\,|p-p'|.
$$

In the first comparison the lower constant can be taken to be
$1/2$ by making $\zeta$ small. Thus two distinct points in the
row cannot come from the same word. A row neighborhood inherits
the tree distances with multiplier
$|A\det(v_1,v_2)|/|(v_2)_V|$. A column neighborhood inherits them
with multiplier $|D\det(v_1,v_2)|/|(v_1)_V|$. The block induction
in T only uses those two comparisons on the two individual
neighborhoods and T (3) for edges in their product. It never uses
a comparison of the multipliers. Thus (4) and the rectangle sum
of T hold without change.

## Obtaining one separated coordinate on a shell

Here is a way to avoid an $n$-dependent loss at each horizontal
split, even for completely flat templates. Let a planar label set
have distinct words and the **planar** distance bounds of T §2,
without any strip hypothesis, and lie in a shell
$D/C\le |p-a|\le CD$ about a pivot $a$. On inversion

$$
 I(p)=D(p-a)/|p-a|^2
$$

the split distances remain within factors $C^3$ of $\rho_j/D$,
by the exact difference formula. For any fixed $\epsilon>0$
and sufficiently small $r_*=r_*(B,C,\epsilon)$ there is a subset
of size at least $|H|B^{-\epsilon\ell}/2$ and a unit vector $u$
on which $U=u\cdot I(p)$ satisfies the scalar distance comparisons,
with constants depending on $B,C,\epsilon$.

To see this take a list of $m$ directions equally spaced modulo
sign. In each node use one inverted representative per occupied child.
Call a direction bad there if it projects some representative
difference to length less than $\sin(\pi/(3m))$ times its norm.
Each difference rules out at most one direction. For a single
leaf the total number of bad ancestors summed over all directions
is at most $\ell\binom B2$. Choose $m>\binom B2/\epsilon$ so
that every leaf has a direction bad at at most $\epsilon\ell$
ancestors. In fact for $m>2\binom B2/\epsilon$ one direction
works for at least half the leaves by averaging. At each bad
node independently choose a single child uniformly from all
$B$ symbols and retain only leaves following those choices.
Each qualifying leaf survives with probability at least
$B^{-\epsilon\ell}$. A choice realizing the claimed size exists.
Any split of the survivors is at a good node, and the original
projected gaps there persist with half the lower constant by
taking $r_*\le \sin(\pi/(3m))/(4C^6)$. The same argument works with arbitrary
nonnegative weights, replacing size by total weight.

This step constructs a useful coordinate in an inverted shell.
It does not guarantee that the angle functions in that chart
have transverse gradients. A change of chart that magnifies the
thin direction must also be compatible with the disk metric on
a common host, including the points being tested for separation.

## A caution about unused levels

The contraction at every level is essential to the formulation.
For example append two zero digits to every binary word of length
$d$ and locate the points at $(\sum_{j=0}^{d-1} b_j r^j,0)$,
where $0<r<\min(r_*,1/10)$. With $C=2$ take $\rho_j=r^j$
through $j=d$ but then $\rho_{d+1}=\Delta=\Delta_0=1$.
This last increase would be invisible in a rule checking ratios
only at actual splits. The projections at angles $90,30,-30$
degrees satisfy the gradient and vertical conditions with
$\sigma=1/2$. For fixed $\zeta>0$ the interval length
$w=\zeta/4$ would give only $O(1+1/\zeta)$ occupied bins per
image regardless of $d$, contradicting the conclusion.

## A projective ratio compatible with a specified height

There is a useful variant on the same shell with the same
planar tree hypothesis and distinct words. Write
$L(p)=(y,|y|^2)$ where $y=(p-a)/D$, and let $F$ be any
invertible three by three matrix. Think of $L=Fv$ with $v$
the old coordinates centered at the pivot, and keep $v_3$
as the specified height. There is a finite list of orthonormal
frames $(b_1,b_2,b_3)$ depending only on $B,C,\epsilon$ with
the following property. For each fixed $F$ and nonnegative
weighting we may select a frame from the list and a subset of
weight at least $B^{-\epsilon\ell}/2$ times the original weight.
For each retained leaf we have

$$
 |b_1\cdot L(p)|\gg 1,\qquad
 U(p)=\frac{b_2\cdot L(p)}{b_1\cdot L(p)} .
$$

For two retained leaves splitting at depth $j$ we have
$|U(p)-U(p')|\asymp\rho_j/D$. For this frame the
linear map

$$
 v\longmapsto (b_1\cdot Fv,b_2\cdot Fv,v_3)
$$

has norm at most $1+\|F\|$ and inverse norm
$O(1+\|F^{-1}\|(1+\|F\|))$. All implicit constants can depend
on $B,C,\epsilon$. The original contraction bound has to be
sufficiently small in terms of these constants.

Indeed $L(p)=|y|^2(I(p),1)$, so on this shell the cross product
of two lifts has norm comparable to $|p-p'|/D$. The lower bound
follows from its first two coordinates. The upper bound follows
by subtracting the first lift from the second. For each node
and pair of occupied children choose one representative from each,
and consider the unit cross product of their lifts. A frame fails
at that node if the dot product of $b_3$ with any of these unit
vectors is smaller in absolute value than $\lambda$. Also require
the absolute dot product of $b_1$ with the unit lift of the leaf
under test to be at least $\lambda$, and that of $b_3$ with the
unit normal to $F(\{v_3=0\})$ to be at least $\lambda$.

For a uniform random rotation each such absolute dot product is
uniform on $[0,1]$ by the area of spherical zones. First test
with $2\lambda$. For any given leaf, the chance of failing either
individual requirement or failing at more than $\epsilon\ell$
ancestors is at most
$4\lambda+2\lambda\binom B2/\epsilon$ by the union bound and
Markov. Take this below $1/2$. For zero total weight use unit weights in the argument.
By averaging one frame qualifies
on half the weight or more. Replace it by a member of a fixed
finite $\lambda$-net of rotations in operator norm. All required
bounds survive with threshold $\lambda$. Thin at failing nodes
as above. At a surviving split the determinant in the numerator
of the ratio difference has absolute value
$|b_3\cdot(L(p)\times L(p'))|\gg\lambda\rho_j/D$
since replacing representatives by leaves costs
$O_C(r_*\rho_j/D)$. The denominator bounds prove the scalar
comparison. On the horizontal two-space the first two rows of
the linear map have least singular value at least
$\lambda/\|F^{-1}\|$ by the normal condition. Recovering $v_3$
first and subtracting its contribution proves the inverse bound.

The finite list allows use after the fact on a candidate
intersection of three sets of rich bins, provided that the
functions under consideration are controlled in every qualifying
frame. It does not by itself control denominators at other labels
or the changes of gradient in those frames.

## Proposed application, still open

For the second chart of the binary proof, assign the two earlier
graph classes $i,j$ and last pivot $A$ as in its §2.
For that pair of classes and the pivot, write $Z=0,g$ for the
two approximating graphs. Split the triangle sample in two.
If $|Z_A|$ exceeds a small cutoff, use the class on graph zero
for the heavy vertex test. Otherwise $\|g\|=1$ and the cutoff
on $|g(u)|$ lets us test on the other class. In either case,
a tested point stays away from $A$ in the old chart even when
their original planar positions almost agree. The pivot stays
fixed while averaging over the two other vertices. In the first
chart the three vertices are symmetric, so the pivot can be
chosen away from the test point.

What remains to prove is a power bound for the fraction of
surviving triangles whose planes separate a prescribed pair
in a common terminal cell. One must sum over the ordered roles,
pay for small classes, and control the error of the change to
shell coordinates. The projective ratio above handles the height on
the selected shell subset. For other labels one may need to
work with homogeneous coordinates instead of dividing by a
denominator that could vanish. No selection
claim from this proposal is used in the submitted result.

[Exact illustrations](../experiments/axis.py) cover one rational
frame on 81 shell labels and a repeated-word example. They do
not prove the uniform estimates.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
