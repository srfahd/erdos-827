# Five pivots and lists of circumradii

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $x_1,\dots,x_5$ be five points in the real Euclidean plane,
no three collinear and no four concyclic. Give each pivot its
own list of at most $m\ge1$ positive radii. A base is an unordered
pair $a,b$ such that these seven points are distinct and in
general position, and each $R(x_iab)$ belongs to list $i$.

**Theorem.** For every $\epsilon>0$ the number of such bases is
$$
                       O_\epsilon(m^{39/11+\epsilon}).
$$
The constant is uniform in the pivots and the lists. There is
no restriction on the ambient set of endpoints, or between two
different bases. For four pivots the corresponding $O(m^4)$
bound follows from the [four-entry theorem](pivot-signatures.md#1-recovering-a-base-from-four-entries).
This result studies a local obstruction in [Erdős 827](https://erdosproblemaday.com/problem/827).
The general rainbow threshold remains open.

The key is a nonsingularity assertion for five pivots. It gives
bounded repetition of certain plane curves by recovering a base
from a point and two derivatives. The proof uses a special
complex fiber where two radius functions vanish.

## 1. The differential test

Take a longest side among the pivots and relabel its ends 1, 2.
By a similarity normalize them to 0 and 1, rescaling the lists.
In isotropic coordinates $(X+iY,X-iY)$ write the pivots as
$(z_i,w_i)$, so $w_i=\overline{z_i}$. Write the endpoints as
$(u,v),(p,q)$, treating the four variables as independent in
the complexification. Put
$$
 G_i=-4(u-p)(v-q)
 \frac{(z_i-u)(z_i-p)(w_i-v)(w_i-q)}
 {[(z_i-u)(w_i-q)-(z_i-p)(w_i-v)]^2}.
$$
On real eligible bases $G_i=4R(x_iab)^2$. We use lists
transformed accordingly.

Let $N_i$ be the signed maximal minors of the five by four
Jacobian of $G$, chosen so that $\sum_i N_i\,dG_i=0$.
Put $D=\partial/\partial G_4$ in coordinates
$(G_1,G_2,G_3,G_4)$, defined rationally where $N_5\ne0$.
We claim that $N_5$ is not identically zero and that the
following Jacobian is not identically zero either.
$$
            J=\det\frac{\partial(G_4,G_5,DG_5,D^2G_5)}
                              {\partial(u,v,p,q)} .             \tag{1}
$$
In the local $G_1,\dots,G_4$ coordinates the last three rows
restricted to the first three columns are
$$
          D^j(-N_i/N_5),\qquad 0\le j\le2,\quad 1\le i\le3.
$$
Indeed the coordinate derivatives commute. Thus it suffices
to find a fiber of the first three functions on which $N_5$
is generically nonzero and the restrictions of $N_1,N_2,N_3$
are linearly independent over the constants. We will use a
rationally parametrized fiber branch on which $G_4$ is
nonconstant. Linearly independent rational functions have
nonzero Wronskian in characteristic zero. For example, take
linear combinations with distinct orders at an ordinary
point and use the Vandermonde determinant on the leading terms.
Changing the derivative to a nonzero rational multiple of
that in the parameter only multiplies the Wronskian by a
nonzero function.

## 2. A determinant on the special fiber

Set $u=0,p=1$, so $G_1=G_2=0$ where defined. In the full
differential the only possible surviving terms for these two
functions are
$$
 dG_1=A\,du,\qquad dG_2=B\,dp,\qquad
 A=c_1(v-q)q/v,\qquad B=c_2(v-q)(1-v)/(1-q),
$$
with nonzero absolute constants $c_1,c_2$. We first show
$$
 \det\frac{\partial(G_3,G_4,G_5)}{\partial(u,v,q)}
                      \bigg|_{u=0,p=1,q=0}\not\equiv0           \tag{2}
$$
as a rational function of $v$. Define $h_{i,j}=\partial_jG_i/G_i$.
For $i=3,4,5$ put $s_i=1/z_i$ and
$A_i=\bar s_i-|s_i|^2$. Direct differentiation gives
$$
 \begin{aligned}
 K_i(v)&=\frac{h_{i,u}}{v h_{i,v}}=1-s_i-v A_i,\\
 M_i(v)&=\frac{h_{i,q}}{h_{i,v}}=
 -\frac{(1-v/w_i)^2(1-(z_i-1)v/w_i)}
        {1-(z_i+1)v/w_i}.
 \end{aligned}                                                 \tag{3}
$$
Here $G_i$ is nonconstant in $v$ on this slice, as it has
a simple zero at $v=0$. Each $M_i$ has a genuine simple pole
at $P_i=w_i/(1+z_i)$. These poles are distinct. Indeed
$0<\Re z_i<1$ by the choice of a longest side, so $|P_i|<1$,
and $\bar z=P_i(1+z)$ has at most one solution when $|P_i|<1$.

If (2) fails, the determinant of the three rows $(K_i,1,M_i)$
vanishes identically. Taking residues at $P_i$ gives, for the
two remaining indices $j,k$,
$$
        1/P_i=-(A_j-A_k)/(s_j-s_k).                           \tag{4}
$$
The three $s_i$ are noncollinear, since inversion followed by
reflection takes a line back to a line or a circle through 0,
prohibited by general position. Let $O,r$ be their circumcenter
and circumradius in the complex plane. Then
$$
 \begin{aligned}
 \bar s_i&=\bar O+r^2/(s_i-O),\\
 |s_i|^2&=\bar O s_i+O\bar s_i+r^2-|O|^2,\\
 1/P_i&=\bar O+C(s_i-O),\qquad
              C=\frac{(1-O)r^2}{\prod_{j=3}^5(s_j-O)} .
 \end{aligned}
$$
The last identity follows by inserting the first two in (4).
Since $1/P_i=(1+s_i)\bar s_i/s_i$, comparison of leading
coefficients of polynomials of degree at most three having
the indicated three roots yields
$$
 (\bar O(s-O)+r^2)(1+s)-s(s-O)(\bar O+C(s-O))
             =-C\prod_{i=3}^5(s-s_i).
$$
This also holds if $C=0$, since the left side would then have
degree at most two. At $s=O$ it gives
$r^2(1+O)=r^2(1-O)$, forcing $O=0$. Then all $|s_i|$ are
equal and the right side of (4) has modulus one, contrary to
$|P_i|<1$. This proves (2). The same calculations show that
every two rows from $3,4,5$ in columns $v,q$ have generically
nonzero determinant there, since their $M_i$ have different
poles.

## 3. Independence on one rational curve

On $u=0,p=1$ the minors $N_1,N_2$ have factors $B,A$,
respectively, with remaining factors up to sign the determinants
of rows $3,4,5$ in columns $(u,v,q)$ and $(p,v,q)$.
Each of $N_3,N_5$ has factor $AB$, with remaining factors up to
sign the determinants in columns $(v,q)$ of rows $(4,5)$
and $(3,4)$ respectively.

At a generic point of $q=0$ the Jacobian of $G$ is regular, $N_1\ne0$ by (2), and $N_2=N_3=0$. At a generic
point of $v=1$ the reverse holds for the first two and
$N_3=0$, by exchanging endpoints, exchanging pivots 1, 2
and applying the similarity $z\mapsto1-z$. Moreover $N_3,N_5$
are nonzero rational functions of $(v,q)$ by the two-row
calculation at the end of §2 and the generic nonvanishing
of $A,B$.

To put these tests on a single curve, fix $G_3=c$ for
a generic complex constant $c$. On the open set where the
expressions are defined set
$$
 t=(w_3-v)/(w_3-q),\qquad l=w_3-q .
$$
We have
$$
       G_3=4z_3(z_3-1)l\,
               \frac{t(1-t)}{(z_3-(z_3-1)t)^2}.
$$
Thus the open set with $l\ne0$, $t\notin\{0,1,z_3/(z_3-1)\}$
has rational coordinates $t,G_3$. The restrictions of $N_3,N_5$
are generically nonzero on this parametrized curve for all
but finitely many $c$. The curve contains points of both
test lines with all the stated generic properties. Indeed
$G_3$ is nonconstant on each line by §2 and the exchange,
so each line with finitely many exceptions removed maps onto
a cofinite set of $c$ over the complex numbers. Both lines
meet the coordinate open set away from finitely many points.

Evaluation at the two test points and then at a generic point
proves linear independence of $N_1,N_2,N_3$. Where $N_5\ne0$
the first four $G_i$ give local coordinates, so $G_4$ is
nonconstant along the fiber and (1) follows. Only the minors
were evaluated at the two test points where $N_5=0$.

## 4. Counting the bases

All degrees and numbers of variables below are bounded absolutely.
Work with ordered bases. The eligible bases where $N_5$ or $J$
vanishes or is undefined contribute $O(m^3)$. Indeed they lie
on a proper hypersurface in four-space by §§1–3. Its image under
the first four functions, where defined, lies in the zero set
of a nonzero polynomial of bounded degree by dimension and
elimination. This costs $O(m^3)$ grid points, each admitting
$O(1)$ eligible ordered bases by the four-entry theorem.
For these degree assertions form graphs by clearing denominators
with an inverse variable, and take closures of linear projections.
Bézout bounds graph degrees and projection does not increase
degree. A proper image is contained in a hypersurface of bounded
degree by generic further projection to one more than its dimension.

The five functions satisfy a nonzero polynomial relation
$F(G_1,\ldots,G_5)=0$ of bounded degree by the same argument.
Discard triples $r=(r_1,r_2,r_3)$ in the first three lists
for which $F(r,X,Y)$ vanishes identically as a polynomial of
$X,Y$. A nonzero coefficient polynomial bounds their number
by $O(m^2)$, and each costs $O(m)$ bases by the four-entry
theorem. The grid bounds used here follow by induction on the
variables using the leading coefficient in the last variable.

At each remaining base continue the local inverse of the
first four functions along $(r,X)$ while varying $X=G_4$.
Its fifth entry is an analytic germ $Y=g(X)$ on some
absolutely irreducible component of $F(r,X,Y)=0$.
Take complex germs. The component is fixed for that germ
by the identity theorem, and is defined over the reals
since the real arc is infinite. Indeed uniqueness of the inverse
makes it real on real data, by conjugation in the form
$(u,v,p,q)\mapsto(\bar v,\bar u,\bar q,\bar p)$. Assign the base to this
component. There are $O(m^3)$ components, counted with
their triples. Their coefficient vectors in each exact degree
lie in a variety of bounded degree and dimension at most three.
Indeed, stratify by degrees and factor the specialization
as a product of the selected factor and the complementary
factor, using projective coefficient vectors for both.
The fixed-format multiplication equations and the nonzero
specialization condition give a constructible set with finite
fibers over $r$ by unique factorization. Its projection closure
has bounded degree as above.

**Repetition bound.** For one fixed component only $O(1)$
triples have any assigned bases. To see this, at a base assigned
to it use the irreducible algebraic curve containing the local
inverse arc on $G_i=r_i$, $1\le i\le3$. It has dimension one
there by $N_5\ne0$. Its image on $(G_4,G_5)$ is dense in the
specified component. After removing the points where the
rational maps or local coordinates fail, or $J=0$, the image
still contains a cofinite subset by constructibility. Choose
one such curve per contributing triple. There are finitely many
of them, so some smooth point of the component with nonvertical
tangent is reached on every one, after all removals. At that
point the entries
$$
                     (G_4,G_5,DG_5,D^2G_5)
$$
are prescribed by the point, the slope and the second derivative
of the component. Each preimage with $J\ne0$ is an isolated
solution of this fixed system. Bézout bounds their number by
an absolute constant. Different triples need different solutions.
For any one triple and a point of the component, only $O(1)$
eligible bases are counted, again by the first four entries.

Apply [Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
with family dimension at most three to the distinct components
and the at most $m^2$ points from the last two lists. Sum over
the boundedly many exact degrees. Distinct curves in this
application share no irreducible component. For $s=3$, using
$\epsilon/3$ in their bound, the leading term has size
$$
       (m^2)^{6/11}(m^3)^{9/11}\,m^{o(1)}
            =m^{39/11+o(1)} .
$$
The other terms are $O(m^{10/3}+m^3+m^2)$ and all discards
fit the claimed bound. One may equivalently use the
[harmonic incidence theorem](harmonic-incidence.md) with $s=3$
and $H_3=11/6$. This proves the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
