# Repeated labels under several simultaneous embeddings

**Fahd Afwallah · 23 December 2026 · Research proof for review**

A high-energy configuration for [Erdős 827](https://erdosproblemaday.com/problem/827)
would have to support many simultaneous conjugate realizations.
We use the [bounded-degree label theorem](../label-degree.md),
including its version with boundedly many arbitrary parameters.
The arithmetic application below is conditional on the same
genus-five input U5. The algebraic and probabilistic lemmas
in §§1–3 do not require U5.

Let $P$ have $n$ real planar points, no three collinear and no
four concyclic, with real algebraic coordinates. Write $u=4R^2$
for a triangle label, $m_u$ for its multiplicity and
$$
                  E=\sum_u m_u^2,\qquad \mu(u)=m_u^2/E .
$$
Let $K$ be any finite Galois extension of $\mathbb Q$ containing
all coordinates, and $G=\operatorname{Gal}(K/\mathbb Q)$.
Fix positive integers $m,d$. Use the identity for $\sigma_1$
and choose $\sigma_2,\ldots,\sigma_m$ independently and uniformly
from $G$. Set
$$
          X_m(u)=(\sigma_1 u,\ldots,\sigma_m u)\in\mathbb C^m.
$$

**Theorem under U5.** Along any sequence with
$E/n^{14/3}\to\infty$, for every fixed $\delta>0$,
$$
 \Pr\left[
    \sup_{0\ne F\in\mathbb C[Y_1,\ldots,Y_m],\ \deg F\le d}
                \mu\{u:F(X_m(u))=0\}\ge\delta
    \right]\longrightarrow0.                                \tag{1}
$$
The polynomial can be chosen after all embeddings have been seen.
The same conclusion holds if all $m$ embeddings are independent
uniform choices. The probability concerns the joint action on the
entire configuration at each coordinate.

The restriction to algebraic input can be removed by first
choosing an algebraic realization of the same equality pattern
(§4). The conjugate realizations may be complex. The conclusion
concerns concentration on algebraic sets of **fixed** degree.
It does not give a new general bound on $E$.

## 1. Capturing a piece of a Galois orbit

We use cardinality divided by $|G|$ as the mass of a subset of $G$.
For $v\in K^N$ use the entrywise action on vectors. Fix a complex
linear hyperplane $H\subset\mathbb C^N$ and a set $B\subseteq G$
of mass at least $\eta>0$ with $\sigma v\in H$ for every
$\sigma\in B$. Then there is a complex linear subspace
$L\subseteq H$ containing $\sigma v$ for some $\sigma\in B$
and defined by linear equations whose coefficients are in $K$
and have degrees over $\mathbb Q$ bounded in terms of $N,\eta$.
This also holds for arbitrary extra restrictions in the definition
of $B$.

Indeed set $t_N=\eta$, $t_{j-1}=t_j^2/4$ down to $j=1$.
Choose the smallest $j$ for which a $j$-dimensional $L\subseteq H$
has
$$
          B_L=\{\sigma\in B:\sigma v\in L\}
              \quad\text{of mass }p\ge t_j .
$$
There is a choice since $H$ itself works. By minimality $L$ is
spanned by the captured vectors, hence is defined over $K$.
For dimension zero the assertion is immediate. Otherwise take
representatives $g_1,\ldots,g_q$ of the distinct translates of
$L$, acting on its $K$-span and then extending scalars to
$\mathbb C$. The sets $g_iB_L$ have mass $p$ and pairwise
intersection mass less than $t_{j-1}$. In fact after multiplication
by $g_i^{-1}$ any element of such an intersection belongs to
$B_L$ and sends $v$ into $L\cap g_i^{-1}g_hL$, a proper subspace
of $L$ for $h\ne i$. Thus Cauchy–Schwarz gives
$$
         q^2p^2\le qp+q(q-1)t_{j-1}\le qp+q^2p^2/4 .
$$
In particular $q\le4/(3p)$. The unique reduced row echelon basis
of the annihilator of $L$ over $K$ is fixed entrywise by the
stabilizer of $L$. Every entry therefore has degree at most $q$
over $\mathbb Q$. This proves the assertion even when the defining
functional of $H$ has arbitrary complex coefficients.

## 2. Bounded descriptions from an extra coordinate

In this section let $U\subset K$ be any nonempty finite set with
a probability measure $\mu$. Call a subset $A\subset U$
**described with bound $D$** if there are at most $D$ anchors
$s=(s_1,\ldots,s_l)$ from $U$ such that each $u\in A$ satisfies
$$
                 f_u(s,u)=0,\qquad f_u(s,Y)\not\equiv0
$$
for a polynomial of total degree at most $D$ whose coefficients
are in $K$ and individually have degree at most $D$ over
$\mathbb Q$. The anchors are common, the polynomials may vary.

Fix $h,d\ge1$ and $0<\delta\le1$. Let $X:U\to\mathbb C^h$ be
any map for which every nonzero polynomial of degree at most $d$
vanishes on a set of $X$-values of $\mu$-mass less than
$\delta/2^{N+1}$, where $N=\binom{h+1+d}{d}$. Suppose that for
at least a $\delta$ fraction of $\sigma\in G$, some nonzero
polynomial of degree at most $d$ vanishes on $(X(u),\sigma u)$
for a set of $u$ of mass at least $\delta$. We show that
a subset of mass at least $c>0$ is described with bound $D$,
where $c,D$ depend only on $h,d,\delta$.

### Obtaining one fixed determinant test

Use the row of all $N$ monomials of degree at most $d$ in
$(X,Y)$. For each of the indicated $\sigma$ choose a witnessing
subset with row rank less than $N$. While a lower-rank subset
has at least half the current mass, pass to it. This leaves
a subset $A_\sigma$ of mass at least $\delta/2^N$ and some
rank $1\le l<N$. Each proper subspace of its row span contains
rows of mass less than half its mass within $A_\sigma$.
Independently sample $l$ anchors from $\mu$. The probability
that they belong to $A_\sigma$ and give a row basis is at
least $(\delta/2^{N+1})^l$, by exposing them one at a time.

Choose $l$ columns giving a nonzero minor on this basis and
one additional column. Appending a variable row gives a
determinant $P_\sigma(X,Y)$ which vanishes on the selected
subset. The coefficient of the monomial of the additional
column is the nonzero minor up to sign. In particular the
coefficient of its power of $Y$, viewed as a polynomial of
$X$, is nonzero, since the columns were distinct monomials.
By the hypothesis on $X$ we still have mass at least
$\delta/2^{N+1}$ of choices of $u$ with
$$
       P_\sigma(X(u),\sigma u)=0,\qquad
       P_\sigma(X(u),Y)\not\equiv0 .                          \tag{2}
$$

There are boundedly many choices of $l$ and the columns. By
averaging over $\sigma$, the sampled anchors and the further
sample $u$, we may fix $l$, all anchors $s$ and the columns so
that (2) holds with probability at least $c_0>0$ over
$(u,\sigma)$. All constants here depend only on $h,d,\delta$.
For instance one can first sample $N$ anchors and use the
initial $l$ for each choice. Consequently a set of $u$ of
mass at least $c_0/2$ satisfies (2) on a set $B_u$ of embeddings
of mass at least $c_0/2$.

### Removing the earlier coordinates

Fix such a $u$. In the determinant the previous coordinates
$X(s_i),X(u)$ are fixed. Expand in the last coordinates of
the anchor rows and the last coordinate of the appended row.
There are complex coefficients $a_{\alpha b}$, independent of
$\sigma$, with
$$
        P_\sigma(X(u),Y)=\sum_{\alpha,b}
                        a_{\alpha b}\,\sigma(s)^\alpha Y^b ,
        \qquad |\alpha|+b\le (l+1)d .
$$
Here $\sigma(s)$ denotes the tuple of images of the anchors.
Take the vector $v=(s^\alpha u^b)_{\alpha,b}$ in $K$ with
all these monomial slots. The linear functional $a$ is nonzero
by (2), and every $\sigma\in B_u$ sends $v$ into its kernel.
Apply §1 with this hyperplane and $B_u$, obtaining $L$ and
one captured $\sigma$.

Some row $c$ of the bounded-degree basis of the annihilator
of $L$ must satisfy
$$
             \sum_{\alpha,b} c_{\alpha b}\,\sigma(s)^\alpha
                      Y^b\not\equiv0 .
$$
Otherwise the same vanishing would hold for $a$, contradicting
(2) at the captured $\sigma$. Evaluating at $\sigma u$ gives
zero since $\sigma v\in L$. Applying $\sigma^{-1}$ to the
coefficients and to the relation gives exactly a description
of $u$ over $s$ of bounded degree, still nonzero as a polynomial
in its last variable. In particular the earlier coordinates
of $X$ need not appear in the final description. The same
anchors serve all the selected $u$, proving the claim.

## 3. Several conjugate coordinates

Consider any sequence of the finite measured sets of §2 on which,
for every fixed $D$, the largest mass of a subset described with
bound $D$ tends to zero. Then (1) holds for these sets.

For one coordinate each polynomial has at most $d$ roots, the
map $u\mapsto\sigma_1u$ is injective and every singleton can
use itself as the only anchor with bound one. Suppose (1)
holds at $h$ coordinates and fails at $h+1$. On a subsequence
we can take $\delta>0$ such that a mass threshold $\delta$ is
exceeded or attained with probability at least $2\delta$.
By induction with threshold $\delta/2^{N+1}$, the probability
that the hypothesis on the preceding $X=X_h$ in §2 fails is
$o(1)$. For all sufficiently large indices on the subsequence
there must be a choice of these earlier coordinates satisfying
that hypothesis with conditional probability at least $\delta$
of the bad event in the next coordinate. This uses independence
of the next uniform embedding. Section 2 then gives a positive
mass subset described with bounded $D$, a contradiction.
The argument treats the first coordinate as either the identity
or an independent uniform embedding.

## 4. Application to repeated circumradii

For real algebraic labels a subset described with bound $D$
satisfies the full hypothesis of
[the label theorem](../label-degree.md#bounded-degree-for-the-repeated-radii-with-unrestricted-points)
with a bound depending only on $D$. Indeed take the anchors
as real parameters. If a coefficient is nonreal, taking real
and imaginary parts uses algebraic numbers of degree at most
$2D^2$, by adjoining the coefficient, its complex conjugate
and $\mathrm i$. Use a part which is still nonzero as a
polynomial in the last variable at the actual parameters.
The real label is a root. Under U5 the mass of such a subset
is therefore at most
$$
                         O_D(n^{14/3}/E).
$$
Section 3 proves (1).

For arbitrary real points first record the finite polynomial
conditions asserting general position and the entire pattern
of equality and inequality between squared circumdiameters.
After clearing the nonzero determinants, these are polynomial
equations and nonvanishings with rational coefficients.
They have a solution in the real algebraic numbers by
quantifier elimination for real closed fields, since they
have a real solution. Alternatively, take a transcendence
basis of the field of the coordinates over $\mathbb Q$,
a primitive element for the resulting finite extension,
and write the coordinates in its power basis. Near the actual
basis tuple the monic minimal polynomial of the primitive
element has a simple real root varying continuously from the
original root. The specialized coordinates preserve the
identities by polynomial division and the nonvanishings by
continuity, after avoiding the finitely many denominators.
Choose the nearby tuple rational. The resulting algebraic
configuration has exactly the same labelled equality pattern,
multiplicities and rainbow subsets. This step does not assert
that the original numerical values of the labels are preserved.

Thus in a putative high-energy sequence we may first choose
such an algebraic realization and then apply (1). In each
conjugate realization the squared-distance polynomials use the
bilinear form $Q(x,y)=x^2+y^2$. Nonzero side squares, triangle
determinants, four-point circle determinants and the full
equality pattern survive every embedding. For each fixed $m$
one may choose realizations in which the maximum mass on a
hypersurface of degree at most $d$ tends to zero for every
fixed $d$, by diagonalizing over degree and mass thresholds.

**One geometric consequence.** In such realizations regard
each vertex as a point of $(\mathbb C^2)^m$ by taking the same
vertex across the $m$ copies. Give each original triangle
of label $u$ weight $m_u/E$. These weights sum to one.
Fix three complex algebraic sets in this vertex space with
dimensions adding to less than $m$. Assume a fixed bound on
the sum of the degrees of **all** their irreducible components,
including those of smaller dimension.
Then the total weight of triangles admitting an ordering with
one vertex in each of the prescribed sets is $o(1)$, uniformly
in the sets.

Indeed, on each product of three components the coordinatewise
rational map to the $m$ squared circumdiameters has image closure of dimension
less than $m$ and bounded degree wherever the determinants
are nonzero. To see the degree bound, use the graph equations
after clearing the denominators and adjoin a variable for
the inverse of their product. Bézout bounds the graph degree
in this fixed dimension and linear projection does not
increase the degree of the image closure. Summing over the
bounded number of products bounds the sum of the degrees
of all image components. A proper algebraic
subset of bounded degree lies in a hypersurface of bounded
degree, for instance by generically projecting each irreducible
component onto a space of dimension one higher than its own
and multiplying the pulled-back equations. The label mass
on that hypersurface bounds the indicated triangle weight.
This is a fixed-degree restriction. It gives no decay rate
for degrees growing with $n$.

## 5. Angles, areas and side ratios

This extension uses the additional
[one-angle theorem](one-angle.md), a proposed proof under U5.
It is conditional on that argument as well as U5. Neither
§§1–3 nor the label conclusion of §4 uses the additional theorem.

Give each triangle $T$ of label $u$ weight $w_T=m_u/E$ as
above. Let $J(T)$ be the following list of ten scalar entries
for $T$, keeping repetitions.

* its squared area,
* the three squared sines of its angles,
* the six ordered ratios of the squared lengths of two
  different sides.

All its entries belong to $K$,
using the determinant formula for squared area and the
bilinear squared-distance formula for squared sine. With
the same hypotheses and embeddings as in (1), we have
$$
 \sup_{0\ne F\in\mathbb C[Y_1,\ldots,Y_m],\ \deg F\le d}
     \sum_{T:\ \exists s\in J(T),\ F(X_m(s))=0}w_T
                   \longrightarrow 0
                   \quad\text{in probability}.               \tag{3}
$$
Here $X_m(s)=(\sigma_1s,\ldots,\sigma_ms)$. Thus (1) holds
simultaneously for each statistic separately, with arbitrary
orderings of the vertices. Even the choice of which scalar
to use can depend on the triangle and the embeddings. For each
triangle use the same entry in all $m$ coordinates. This
asserts no joint independence among different statistics.

Indeed let $\nu$ be the distribution obtained by choosing a
triangle with weights $w_T$ and then one of its ten entries
uniformly. For a subset $A$ of the scalar values described
with bound $D$ as in §2, take
$\mathcal H=\{T:J(T)\cap A\ne\varnothing\}$. A description
for squared area also gives one for four times squared area
by substituting $Y/4$. Taking real or imaginary parts as in
§4, the one-angle theorem applies with a bound depending only
on $D$. With $E_{\mathcal H}=\sum_u m_u(\mathcal H)^2$,
$$
   \nu(A)\le\sum_{T\in\mathcal H}w_T
      =\frac{\sum_u m_u\,m_u(\mathcal H)}{E}
      \le \sqrt{E_{\mathcal H}/E}
      \ll_D \sqrt{n^{14/3}/E}.
$$
Section 3 applies to $\nu$. The mass in (3) is at most
ten times the corresponding $\nu$-mass, proving (3).
A union bound with (1) gives both conclusions for the same
embeddings. When starting with arbitrary real points, these
statistics are evaluated in the algebraic realization of §4.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
