# Three unequal-length comparisons force independent sign changes

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $S\subseteq\mathbb C^2\times\mathbb C^2$ be irreducible
and project dominantly onto both planes. Write $X,Y$ for the
two points and use the bilinear convention $Q(x)=x_1^2+x_2^2$.
A base is an unordered pair $e=\{a,b\}$ with $L_e=Q(a-b)\ne0$.
Put
$$
       F_e(X)=\frac{L_e Q(X-a)Q(X-b)}{\det(X-a,X-b)^2}.
$$
A candidate is an ordered pair of bases $(e,f)$ with $L_e\ne L_f$
and $F_e(X)=F_f(Y)$ in $\mathbb C(S)$. The bases may be complex.
Dominance ensures that the denominators are generically nonzero.

Choose an ordering and a square root of the squared length for
each base. Its signed offset is the rational function
$$
 \lambda_e(X)=\sqrt{L_e}\,
       \frac{(X-a)\cdot(X-b)}{\det(X-a,X-b)},\qquad
 F_e(X)=L_e+\lambda_e(X)^2.                                   \tag{1}
$$
The identity follows from the Gram determinant in two dimensions.
Changing either choice only changes the sign.

**Lemma.** Given any three distinct candidates $(e_i,f_i)$,
$1\le i\le3$, write $L_i=L_{e_i}$ and $M_i=L_{f_i}$. Both
triples
$$
       (\lambda_{e_i}(X))_{i=1}^3,\qquad
       (\lambda_{f_i}(Y))_{i=1}^3
$$
have joint image closures invariant under all eight independent
sign changes. For the first triple the changes are realized by
automorphisms of $\mathbb C(S)$ fixing $\mathbb C(Y)$, and for
the second by automorphisms fixing $\mathbb C(X)$. Each triple
generates the rational function field of its own plane over
$\mathbb C$, and any two entries generate a subfield of index two
in that plane field.

Here $\mathbb C(X)$ denotes the field of the two coordinates
of $X$, and similarly for $Y$. No reality or general position
condition on the endpoints is used.

## 1. Factoring the square classes

For $e=\{a,b\}$ put $m=(a+b)/2$, $L=L_e$ and
$\ell(X)=\det(X-a,X-b)/\sqrt L$. This affine linear form has
unit normal $n$ and vanishes at $m$. Let
$$
          D_e(X)=Q(X-m)-L/4=(X-a)\cdot(X-b).
$$
For any $M\ne0,L$ we have
$$
 \begin{aligned}
       F_e(X)-M
          &=\frac{V_+(X)V_-(X)}{\ell(X)^2},\\
       V_\pm(X)&=D_e(X)\pm\sqrt{M-L}\,\ell(X)\\
          &= Q\big(X-m\pm\tfrac12\sqrt{M-L}\,n\big)-M/4 .
 \end{aligned}                                                \tag{2}
$$
These are two distinct irreducible complex circles. Indeed they
have nonzero squared radius, so their projective closures are
smooth conics. Both polynomials have quadratic part $Q$, and
their common affine zeros are exactly $a,b$. Subtraction gives
$\ell=0$ and on that line $D_e$ has precisely these two roots.

Form a graph on the normalized circle polynomials, with one edge
joining the factors in (2) for each $(e_i,M_i)$. Form the reverse
graph on the $Y$-plane using $(f_i,L_i)$. Both graphs are simple.
To see this, $F_e$ as a rational function of the full plane
determines $e$. Its unique pole line is the line of $e$, since
the numerator on that line is nonzero generically and has exactly
the two endpoints as roots. Thus on $S$ any repeated first base
forces the same second base by dominance onto the $Y$-plane.
The converse also holds. In particular two distinct candidates
cannot give the same pair of circle factors in either graph.

In the field $\mathbb C(X)$ a product of the functions
$F_{e_i}(X)-M_i$ is a square precisely when the chosen edges
give every vertex even degree. This follows by unique factorization
in $\mathbb C[X_1,X_2]$ and (2). The analogous statement holds
on the other side. In particular the square classes of any two
different edges are independent over $\mathbb F_2$. For three
edges the only possible dependence is a triangle of circles.

## 2. A triangle of circles is impossible

Suppose the first graph has such a triangle. Denote its vertices
by $V_1,V_2,V_3$ and order the edges cyclically, writing $V_4=V_1$.
Since the sum of the two ends of each edge is $2D_{e_i}$ and
their difference is a nonzero constant times $\ell_i$, there
are constants $c_i\ne0$ such that
$$
        \lambda_i:=\lambda_{e_i}(X)
           =c_i\frac{V_i+V_{i+1}}{V_i-V_{i+1}} .
$$
Multiply the three identities
$(\lambda_i+c_i)/(\lambda_i-c_i)=V_i/V_{i+1}$ and expand to get
$$
       c_1\lambda_2\lambda_3+c_2\lambda_3\lambda_1
         +c_3\lambda_1\lambda_2+c_1c_2c_3=0 .                 \tag{3}
$$
In the extension of $\mathbb C(Y)$ obtained by adjoining the
three $\lambda_i$, each satisfies
$$
                      \lambda_i^2=F_{f_i}(Y)-L_i .
$$
By the reverse graph any two such square classes are independent.
Each product $\lambda_i\lambda_j$ for $i\ne j$ thus generates a
quadratic subextension and has trace zero down to $\mathbb C(Y)$,
also from the whole extension by transitivity of trace. Taking
the trace in (3) contradicts $c_1c_2c_3\ne0$ in characteristic
zero. The same proof excludes a triangle in the reverse graph.

## 3. Generating the plane fields

We recall why any two distinct bases $e_i,e_j$ satisfy
$$
  [\mathbb C(X):\mathbb C(\lambda_{e_i}(X),\lambda_{e_j}(X))]
       \le 2 .                                                \tag{4}
$$
A finite level of $\lambda_e$ has equation $D_e-s\ell=0$,
a member of the pencil of circles through the endpoints.
It is a smooth conic for generic $s$, since its squared radius
is $(L+s^2)/4$. The common affine points of the pencil are
exactly the two endpoints. Distinct bases therefore have
distinct pencils, with at most one common normalized member.
At a generic $X$ the two levels determined by $X$ are distinct
smooth conics. Subtracting their normalized equations gives
a line through $X$, since the quadratic parts agree. Substituting
in either conic leaves a nonzero equation of degree at most two.
This proves (4), including the algebraic independence of the
two level functions. The same applies on the $Y$-plane.

By §§1–2 the three square classes on each side are independent.
In particular adjoining the three $\lambda_i$ to $\mathbb C(Y)$
gives degree eight with all sign changes. Indeed the extension
is Galois as a splitting field of three separable quadratics.
A proper subgroup of the sign group fixes a product indexed
by a nonempty subset, contrary to independence of the classes.

Put $K=\mathbb C(Y)$ and $E=\mathbb C(X)$. The compositum $KE$
is $\mathbb C(S)$, since the four coordinates generate its
function field. For any two of the three indices,
$$
   8\le[KE:K]\le
     [K(\lambda_i,\lambda_j):K]\,
     [E:\mathbb C(\lambda_i,\lambda_j)]
        \le4\cdot2 .
$$
Here the second factor bounds the remaining degree after
extending the ground field. Thus $KE=K(\lambda_1,\lambda_2,\lambda_3)$
and equality holds in (4). The third entry cannot lie in the
field of the first two, by the independent signs over $K$.
Hence the three entries generate $E$. Each sign change on
$KE$ over $K$ restricts to an automorphism of $E$. It preserves
the polynomial relations of the triple, so its image closure
is invariant. Exchanging the two planes proves the lemma.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
