# Two pivots with the relative angle recorded

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ real planar points, no three collinear and
no four concyclic. For a base $e=\{a,b\}\subset P$ and a pivot
$x\in P\setminus e$, write $o_e(x)$ for the circumcenter of $xab$,
$v_e(x)=o_e(x)-x$ for its displacement from $x$, and
$R_x(e)=|v_e(x)|$. Use complex notation for the plane.
For distinct pivots $x,y$ outside $e$ define the relative phase
$$
       \lambda_{xy}(e)=
          \frac{v_e(y)/R_y(e)}{v_e(x)/R_x(e)}\in S^1 .
$$
It is unchanged by a common [rotation](rotated.md) of all vectors
on the same base. Let $k_{xy}(R,S,\lambda)$ be the number of
eligible unordered bases giving these two radii and this phase.
We allow $R=S$. Write $H_j=\sum_{i=1}^j 1/i$ and let $\lesssim$
allow a factor $C_\epsilon n^\epsilon$ for every $\epsilon>0$.

**Theorem.** Fix $\delta>0$. For $T\ge n^\delta$, the total
number of choices of ordered pivots, two radii and phase with
$k_{xy}(R,S,\lambda)\ge T$ satisfies
$$
   N(T)\lesssim\sum_{j=1}^7 n^j T^{-jH_j}.                     \tag{1}
$$
In particular all signatures of multiplicity exceeding
$n^{80/343+\epsilon}$ together contain $o(n^3)$ records
$(x,y,e)$. The total number of records is of order $n^4$.

The proof uses the [harmonic incidence theorem](../harmonic-incidence.md).
The main geometric point is bounded repetition of a curve of
degree at most six, proved in §§1–2. We give an unconditional
selection with bounded multiplicities, a conditional estimate
for [Erdős 827](https://www.erdosproblems.com/827), and a
restriction on the angles in
[large families of pair agreements](../robust-pairs.md).

## 1. The curve of either endpoint

Fix a signature. Put $A=R,\ B=S\lambda$. For some unit complex
number $u$ the two centers must be $x+Au,\ y+Bu$.
For either endpoint $p$ set
$$
       \alpha=(p-x)/A,\qquad \beta=(p-y)/B .
$$
The points $0,\alpha,\beta$ all belong to the unit circle
centered at $u$. Consequently
$$
       |\alpha|^2|\beta|^2|\alpha-\beta|^2
                           =4[\alpha,\beta]^2,                \tag{2}
$$
where $[\alpha,\beta]=\operatorname{Im}(\bar\alpha\beta)$.
This follows from the circumradius formula when the points
are distinct and holds also for coincidences. We use only
necessity.

Write $Q_r(p)=|p-r|^2$. If $A\ne B$, put
$$
 b=B/A,\qquad t=\frac{b x-y}{b-1},\qquad
 L(p)=[p-x,(p-y)/b].
$$
The three points $x,y,t$ are distinct. Multiplying out (2)
gives the endpoint equation
$$
     F=Q_xQ_yQ_t-cL^2=0,\qquad c=\frac{4A^2|b|^4}{|b-1|^2}.
                                                                    \tag{3}
$$
Here $L$ is a nonzero equation of a circle or line through
$x,y,t$. Its quadratic part is $\operatorname{Im}(1/b)|p|^2$.
When $b$ is real it is a nonconstant affine function by
$x\ne y$. In all cases it has nonzero gradient at the three
anchors. Conversely an ordered triple $x,y,t$ determines
$b=(t-y)/(t-x)$ and $L$. Given also $c$, the positive $A$
is fixed, hence so are $B$, $S$ and $\lambda$.

If $A=B$, (2) instead gives
$$
     F=Q_xQ_y-cL^2=0,\quad L(p)=[p-x,p-y],\quad
                              c=\frac{4A^2}{|x-y|^2}.         \tag{4}
$$
Here $L$ is an equation of the line $xy$. Again the ordered
anchors and $c$ determine the signature.

## 2. Bounded repetition of a component

Let $G$ be an absolutely irreducible real factor with a real
arc, different from a line or circle. We claim that $G$ can
occur for only $O(1)$ signatures **including the pivots**.
In independent isotropic variables $z=p_1+ip_2,\ w=p_1-ip_2$
we have $Q_r=(z-r)(w-\bar r)$. A real polynomial has the same
degree in each variable, since conjugation interchanges them.
In bidegree at most $(1,1)$ its real locus is a line, circle,
point, the empty set or the full plane. Thus $G$ has bidegree
at least $(2,2)$.

In (4) it must be all of $F$ up to scalar. Both anchors are
singular on this irreducible quartic, hence there are only
boundedly many choices for them by Bézout with a nonzero
partial derivative.

In (3) the bidegree of $F$ is $(3,3)$, and
$$
                 [w^3]F=(z-x)(z-y)(z-t).
$$
Indeed $L$ has degree at most one in each variable. If $G$
has bidegree $(3,3)$ we read off the three anchors, up to
order. Otherwise $F=G H$ with $H$ real of bidegree $(1,1)$.
Since $[w^2]G$ and $[w]H$ have degrees at most two and one
in $z$ and their product has degree three, both degrees are
attained. Two anchors are therefore roots of $[w^2]G$.
Write $r$ for the remaining one. Up to real scaling, reality
and $[w]H$ force
$$
                         H=Q_r-h,\qquad h\in\mathbb R .
$$
We have $h\ne0$. Indeed $F(r,w)=-c L(r,w)^2$ is a nonzero
polynomial, since $L$ has a nonzero real gradient at $r$ and
is affine in $w$. Thus $H$ does not vanish at the real point
$r$. Since $F$ vanishes there to order at least two by (3),
$r$ is singular on $G$. This again leaves $O(1)$ choices.

Finally the same $G$ cannot divide two polynomials with the
same ordered anchors in the same case and different $c$.
Subtracting would force $G$ to divide $L$, excluded by
bidegree. This proves bounded repetition.

## 3. The joint tail

Each endpoint has at most two partners in a signature, since
there are at most two circles of radius $R$ through it and $x$,
each allowing only one further point of $P$. Thus every
signature counted in (1) gives at least $T$ distinct points
on its endpoint polynomial. All but $O(1)$ lie on factors
eligible in §2. Indeed lines and circles have bounded population.
An absolutely irreducible factor not definable over the reals
has real zeros only on its intersection with its distinct
conjugate. A real factor without real arcs has only singular
real points. These exceptions are bounded by Bézout. Choose
one eligible factor carrying $\gg T$ points for each signature,
assuming $n$ sufficiently large in terms of $\delta$.

For each fixed degree, the projective coefficients of the
selected factors lie in a bounded-degree complex variety of
dimension at most seven. Vary the six real coordinates of
$x,y,t$ and $c$ in (3), or the four coordinates of $x,y$
and $c$ in (4), complexifying these real coordinates. The
polynomials have bounded degree in the parameters after
clearing denominators. On the open sets with the required
degrees and nonzero denominators impose a projective
factorization with exact factor degrees adding to the total.
For each parameter there are only finitely many projective
factorizations by unique factorization. Projection and closure
give the dimension bound and bounded degree by elimination in
fixed format, as in [rotated vectors, §6](rotated.md#6-partition-and-energy).

For $W$ distinct selected curves of one degree we have
$W\le n^4$ by choosing two pivots and a base. The
[harmonic bound](../harmonic-incidence.md) with $s=7$ gives
$$
              TW\lesssim W+
              \sum_{j=1}^7 n^{1/H_j}W^{1-1/(jH_j)}.
$$
Absorb the first term using a loss smaller than $\delta$ and
solve for $W$. By §2 and the bounded number of degrees this
proves (1).

We will use the following form of the first moment. For
$0\le c_0\le1/4$ put
$$
  D_7=7H_7-1=343/20,\qquad
  \sigma=(4+c_0)/D_7,\qquad T=n^{\sigma+\eta}
$$
with $\eta>0$ sufficiently small. Then
$$
 \sum_{x\ne y,R,S,\lambda:\ k_{xy}(R,S,\lambda)\ge T}
            k_{xy}(R,S,\lambda)
                    \lesssim n^{3-c_0-D_7\eta}.                \tag{5}
$$
Indeed sum (1) dyadically from $T$ up to $n$. The $j=1$ term
costs $\lesssim n$. For the others the first dyadic block
dominates and its exponents increase up to $j=7$, because
$(H_6+1)(\sigma+\eta)<1$. This proves (5) and the threshold
in the theorem by taking $c_0=0$.

## 4. Selection and a conditional energy bound

**Unconditional selection.** For any fixed $\epsilon>0$ there
is a subset of size $\gg_\epsilon n^{44/53-\epsilon}$ in which
every signature has multiplicity $O_\epsilon(1)$, including
those with $R=S$. Take $T=n^{18/53}$. Then (1) gives
$N(T)\lesssim n^{62/53}$, maximizing at $j=4$ since successive
exponents differ by $1-(18/53)(H_j+1)$.

Sample with probability $p=n^{-9/53-\epsilon}$ for small fixed
$\epsilon$. The expected number of surviving pivot pairs with
a signature of original size at least $T$ is at most
$p^2 N(T)=o(np)$. If a smaller signature retains $3h$ bases,
they contain a matching of size $h$ by the degree-two property
in §3. The probability is at most $(Tp^2)^h=n^{-2h\epsilon}$,
by a union bound over possible matchings. Take $h>3/\epsilon$
an integer and sum over at most $n^4$ signatures. With probability
tending to one the sample has at least $np/2$ points, no such
matching, and fewer than $np/4$ surviving pairs from the large
signatures. Delete one point per such pair.

**Conditional estimate for lengths.** For each $x\ne y$ and
$R\ne S$ suppose the bases at these two radii occupy at most
$V$ relative phases. Then, writing $m_R$ for the number of
unordered triangles of radius $R$,
$$
                 \sum_R m_R^2
                    \lesssim n^{6677/1372} V^{1/2}.            \tag{6}
$$
In fact one can allow the stated phase sets to miss $O(n^3)$
records in total. Take $U=\lceil V n^{80/343+\eta}\rceil$
for arbitrarily small fixed $\eta>0$, with $V\ge1$. By (5)
the total excess of the two-radius multiplicities above $U$
is $O(n^3)$, counting only $R\ne S$. Apply
[paired pivots, Theorem 1](../paired-pivots.md) and let
$\eta$ tend to zero. This also gives a rainbow subset of
size $\gtrsim n^{311/1372} V^{-1/10}$, using $\gtrsim$ for
the reverse of $\lesssim$. At subpower $V$ the resulting
conditional threshold is $k^{1372/311+o(1)}$. This argument
does not yield a bound below the fourth power.

## 5. At high energy the witnesses can avoid prescribed phases

We strengthen [the pair configuration](../robust-pairs.md)
at one specific energy for clarity. This section also uses
the radius-only triple estimates of that proof. Suppose along
a sequence that
$$
                        \sum_R m_R^2\ge n^{4.92-o(1)}.
$$
Fix any integer $\ell\ge3$. Take
$$
          r=0.03/\ell,\qquad b=0.08,\qquad m=\lfloor n^r\rfloor.
$$
After passage to a subsequence take a list, $u=n^{-c_0+o(1)}$
with $0\le c_0\le0.08$, central bases and groups as in
[robust pairs, §1](../robust-pairs.md#1-statement). More
explicitly there are $\gg un^2$ central bases $e$, each with
$\gg un/m$ disjoint groups $A$ of $m$ pivots giving distinct
list radii on $e$. For each unordered pair of $A$ choose an
orientation $xy$, at most $n^{0.08}$ forbidden phases, and
at most $n^{0.08}$ forbidden extra pivots outside $\{x,y\}$.
These decisions may depend on $e,A$ and on the pair.

For **every** pair we can select $m$ other bases such that

* Each agrees with $e$ in radius at $x,y$ and nowhere else
  among $A$ or its forbidden extra pivots.
* Both endpoints avoid $A$, the extra pivots for this pair
  and $e$. All selected bases throughout the group have
  disjoint endpoints.
* On a pair the $m$ phases $\lambda_{xy}$ are distinct and
  avoid all its forbidden phases.
* On **every** simple cycle of length at most $\ell$ in $A$,
  the product of phases in cycle order differs from one for
  **every** choice of one of these bases per edge. Use the
  inverse phase when traversing an edge in reverse.

Thus even with agreement of both lengths on every edge, no
such cycle admits unit labels on its pivots whose consecutive
ratios give the chosen phases.

### Keeping enough candidates

Use the notation of [robust pairs, §§1–3](../robust-pairs.md)
with $g=1.08$, $c=c_0$ and the above $b,r$. In particular
$$
  D_9=6849/280,\qquad
  \tau=(6+c_0-b)/D_9,\qquad
  U=n^{\tau+b+2\eta},\qquad t=un^3.
$$
Its strict inequality (1) holds since
$$
            \tau+b+3r/2 < 0.34+1.5c_0.
$$
At $c_0=0$ the left side is below $0.338$, and its slope in
$c_0$ is less than $1.5$. Choose $\eta>0$ small enough for
both that proof and (5).

Make one additional exclusion in the grouping argument, before
packing the independent sets. Call an ordered pair and two
radii bad if at least one quarter of their bases belong to
relative-phase signatures of multiplicity at least
$T=n^{\sigma+\eta}$ from (5). Count only nonempty choices.
The total number of records $(x,y,e)$ in bad choices is at
most four times (5), hence $o(t)$. In the cited packing,
a group before subdivision has $p\ge n^{r+\eta/2}$ recorded
pivots, and a pair is charged weight $1/p$. Each record
appears at most once because the pivot cells are disjoint.
The new exclusions therefore cost $o(t/m)$ weight, as
required by [§3 of that proof](../robust-pairs.md#3-grouping-pivots-and-controlling-small-pair-multiplicities).
The same bounds on central bases and groups follow.

Each surviving pair has at least $4U$ candidates before
exclusions and is unspoiled in the sense of that proof.
Delete the candidates in phase signatures of size at least
$T$. At least $3U$ remain. By the unspoiled property, fewer
than $U$ agree at any additional pivot among the rest of $A$
and the forbidden extra pivots taken together. Avoiding endpoints
in these sets or in $e$ costs $O(n^b)=o(U)$ by the two-circle
rule. At least $U$ candidates remain, fewer than $T$ per phase.
Uniformly for $0\le c_0\le0.08$ we have
$$
        \tau+b-\sigma=
            \frac{6+c_0-0.08}{D_9}+0.08-
            \frac{4+c_0}{D_7}>0.087 .                         \tag{7}
$$
The minimum is at $c_0=0.08$.

### Avoiding short cycle identities

Select one base at a time in any order until every pair has
$m$. For a pair $xy$ exclude its prescribed phases, its
previously used phases and all products along already selected
simple paths from $x$ to $y$ of lengths $2,\ldots,\ell-1$
with any choice of one selected base per edge. There are at most
$$
           n^{0.08}+m+\sum_{j=2}^{\ell-1}m^{j-1}m^j
                  =O_\ell(n^{0.08})
$$
excluded phases since $(2\ell-3)r<0.06$. This costs
$O_\ell(n^{0.08}T)=o(U)$ by (7). Previously used endpoints
cost at most $O(m^3)=o(U)$ candidates, again by the two-circle
rule. A choice remains. The last selected edge of any proposed
cycle rules out product one.

This conclusion describes configurations that must occur at
the indicated energy. It does not exclude them on arbitrary
inputs. The unrestricted rainbow exponent is unchanged.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
