# Equal circumradii with a common side length

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ consist of $n\ge 3$ points in the real Euclidean plane, with
no three collinear and no four concyclic. Let $T$ count pairs of
triangles in $P$ that share exactly one vertex, have equal circumradii
and have a side length in common. The two sides can have different
endpoints.

**Theorem.** For every $\epsilon>0$,
$$
                         T\ll_\epsilon n^{13/4+\epsilon}.
$$
More precisely, if $h_\lambda$ counts unordered pairs of points at
distance $\lambda$ and $B=\sum_\lambda h_\lambda^2$, then
$$
            T\ll_\epsilon n^3+n^{1/2+\epsilon}B^{11/12}.       \qquad (1)
$$
Indeed $h_\lambda\le 3n/2$ since every circle contains at most three
input points, so $B=O(n^3)$. This improves the $O(n^{7/2})$ estimate
in [the product rigidity note, §10](rigidity.md) for this class of
five-point conflicts. The case with no common side length remains
outside the estimate.

## 1. Reduction to a cubic

Write the triangles as $xab,xcd$, with five distinct vertices, and
choose two sides of the same length, one in each triangle. A given
side and circumradius permit at most two triangles. There are at most
two possible circles through the side, each with at most one further
point of $P$.

If both chosen sides contain $x$, there are $O(n^2)$ choices for
the two sides, by the circle bound at $x$. Choose one more vertex
and use the side and circumradius rule to complete the other triangle.
If just one side contains $x$, the two sides already determine one
triangle, leaving at most two completions for each of $O(B)$ choices.
These cases cost $O(n^3)$.

Thus assume $|a-b|=|c-d|$. Identify the plane with $\mathbb C$.
By the sine rule the directed angles at $x$ have equal absolute
sines. Interchanging $c,d$ if necessary, the angles agree modulo
$\pi$. Equivalently, with
$$
      p(z)=(z-a)(z-d),\qquad q(z)=(z-b)(z-c),
$$
we have
$$
      G(x)=0,\qquad G(z)=\operatorname{Im}\big(p(z)\overline{q(z)}\big).
                                                                  \qquad (2)
$$
There are at most $4B$ ordered quadruples to consider. The two monic
quadratics have disjoint roots, and their difference has degree at
most one.

If $p-q$ is constant, then $a+d=b+c$ and $p(b)$ is that nonzero
constant. Equation (2) gives $p(x)/p(b)\in\mathbb R$. Thus the
directed angles subtended by the side $bx$ at $a$ and $d$ sum to
zero modulo $\pi$, since
$$
             \frac{p(x)}{p(b)}
             =\frac{x-a}{b-a}\frac{x-d}{b-d}.
$$
In particular $R(xab)=R(xdb)$. Given $x,a,b$ there are at most
two choices of $d$ by the side and circumradius rule, and then
$c=a+d-b$. This costs $O(n^3)$ in total.

Otherwise write $p-q=\lambda(z-v)$ with $\lambda\ne0$. Since
$G=\operatorname{Im}((p-q)\overline q)$, its cubic part is
$|z|^2\operatorname{Im}(\lambda\bar z)$. In any real factorization
of this cubic the quadratic factor must have highest part proportional
to $|z|^2$, by unique factorization over the reals. Its real zero set
is a circle, a point or empty. The other factor is linear. So reducible
cubics contribute $O(B)$, and each remaining cubic is absolutely
irreducible. Indeed an irreducible real polynomial splitting over
$\mathbb C$ consists of two conjugate factors and has even degree.

## 2. Recovering a pencil from the cubic

Fix a remaining cubic $\Gamma$ with defining polynomial $G$ up to
real scale, and put $r_\Gamma=|P\cap\Gamma|$. We show that at most
$3r_\Gamma$ ordered quadruples give this cubic.

Write $u,w$ for the complex coefficient columns of $p,q$ in increasing
degree. The coefficient matrix of (2) in the monomials $z^i\bar z^j$,
$0\le i,j\le2$, is
$$
                 H=\frac{u w^*-w u^*}{2i},
$$
where the star denotes conjugate transpose. These coefficients are
unique since $z,\bar z$ are an invertible complex linear change of
the two real coordinate variables. The columns $u,w$ are independent,
so $H$ has rank two and its image is their complex span.

Consequently $\Gamma$ determines the pencil spanned by $p,q$.
The members of degree at most one form the one-dimensional space
spanned by $p-q$, so the root $v$ is fixed. Every monic quadratic
in the pencil takes the same value $K$ at $v$, and $K\ne0$ since
$p,q$ have no common root. In particular
$$
          (a-v)(d-v)=(b-v)(c-v)=K.
$$
The map $z\mapsto v+K/(z-v)$ sends $a,b$ to $d,c$. Hence
$$
          |c-d|=\frac{|K|\,|a-b|}{|a-v|\,|b-v|}.
$$
The equality of side lengths forces $|b-v|=|d-v|$. Choose $a$
among the $r_\Gamma$ points, since $p(a)=0$ implies $G(a)=0$.
Then $d$ is determined, $b$ has at most three choices on the
circle about $v$ through $d$, and $c$ is determined. This proves
the multiplicity bound.

The same matrix gives a family of dimension at most six. Hermitian
$3\times3$ matrices with $H_{22}=0$ (indices starting at zero)
form a real vector space of dimension eight. The map to real cubic
polynomials above is linear and injective. Its projectivization
has dimension seven, and our matrices satisfy $\det H=0$. This is
a proper hypersurface, since the matrix with ones on the reverse
diagonal and zeros elsewhere is invertible and has $H_{22}=0$.
It has a smooth real point given by $H_{12}=H_{21}=1$ with all
other entries zero, where the derivative in $H_{00}$ is $-1$.
Thus the projective coefficients lie on a fixed algebraic variety
of dimension six and bounded degree.

## 3. Weighted incidences

For $u\ge1$ let $M$ count distinct remaining cubics with
$u\le r_\Gamma<2u$. They have no shared components. By
[Sharir and Zahl, Theorem 1.3 and Definition 3.1](https://arxiv.org/pdf/1604.07877#page=13)
with family dimension six, for every $\eta>0$ their incidences with
$P$ satisfy
$$
       uM\le I\ll_\eta
       n^{6/13}M^{12/13+\eta}+n^{2/3}M^{2/3}+n+M.
$$
For $u$ sufficiently large absorb the last term. Using
$M\le4B=O(n^3)$ to bound $M^\eta$ and solving separately for
each remaining term gives
$$
       M\ll_\eta n^{6+39\eta}u^{-13}+n^2u^{-3}+n/u.
$$
Each cubic in this range contributes $O(u^2)$ choices of the
quadruple and pivot together by §2.

Set $U=(n^6/B)^{1/12}$, which tends to infinity since $B=O(n^3)$.
Below $U$ use the bound $4B$ on the number of ordered quadruples,
for a total cost $O(BU)$. At and above $U$ sum the preceding estimate
times $O(u^2)$ over $u=2^jU\le n$, $j\ge0$. Geometric summation gives
$$
       O_\eta\big(n^{6+39\eta}U^{-11}+n^2/U+n^2\big).
$$
Since $n^6 U^{-11}=BU=n^{1/2}B^{11/12}$, choosing
$\eta=\epsilon/39$ and adding the cases of §1 proves (1).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed this
argument under Fahd Afwallah's direction. It awaits external review.
