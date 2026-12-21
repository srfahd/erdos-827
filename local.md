# Local distributions on a random lattice shell

**Fahd Afwallah · 21 December 2026 · Research follow-up**

This note studies a limitation of the construction in
[Projection kernels and distinct circumradii](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/projection.md), called
P below. Its subject is the Sidon selection step of the lower
bound for [Erdős 827](https://erdosproblemaday.com/problem/827).
The note does not improve the bounds on $n_k$.

Use exactly the random shell model of P §5 with fixed $r,a>0$.
In particular $N=ak^2$, $n=|X|\asymp k^2/d$ with high probability,
$d\sim2\log k/\log\log k$, $v_d D^d=k$, and $B/D\to0$.
A set is Sidon here if its nonzero ordered differences are all
distinct. Put $m_0=\sqrt{2e/\pi}$ and
$\Phi(s)=e^{-s^2/8}/(\sqrt{2\pi}\,s)$.

**Claim.** Fix $a>\Phi(m_0r)$ and $0<\alpha<1/2$. Set
$t=\lfloor k^\alpha\rfloor$. With probability tending to one,
uniformly after deletions as in P, there are probability laws on
the subsets of every $U\subset X$ of size at most $t$, consistent
under restriction. Write $I_x$ for the selection indicator at $x$.
Then the laws have the following properties.

* The chosen subsets are Sidon. All one-point probabilities equal
  $p_*=k/n$. The common matrix of second moments has positive
  semidefinite covariance on the **whole** set $X$.
* Conditional on any positive-probability assignment on at most
  $t-1$ indices, the sum of all conditional selection probabilities
  is $k$. Each term uses only the law including its own index and
  the assigned indices.
* Conditional on any positive-probability assignment on at most
  $t-2$ indices, for every $w\ne0$,

$$
 \sum_{x-y=w}\mathbb E[I_xI_y\mid\text{assignment}]\le1.
$$

Below the transition, even the unconditional constraints with
nonuniform marginals of total $k$ fail by P §5, whose kernel contradiction does not need the row
equation. Above the transition, our construction has no consistent
global law. Section 4 explains the obstruction.

## 1. Controlling all distant pairs

We first refine the feasible side of P §5. Choose a fixed
$2\alpha<b<1$. There are constants $\tau>0$ and $C>0$ such that
the matrix $Y$ in P (6) with uniform $f=p_*\mathbf1$ can be required
to satisfy the following additional inequalities. Call a distinct
pair near if $|x-y|\le CD$, far otherwise. Then

$$
 \sum_{x-y=w}Y_{xy}\le1-\tau\quad(w\ne0),\qquad
 Y_{xy}\le
 \begin{cases}
  2p_*^2 & \text{near},\\
  (1+k^{-b})p_*^2 & \text{far}.
 \end{cases} \qquad (1)
$$

Here $\tau$ is a slack built into a fractional solution. Such slack
is not required of the indicator of an actual Sidon set.

Take $\eta,\tau>0$ small enough that
$m_0-2\eta>1/2$ and $\Phi(r(m_0-2\eta))<(1-\tau)a$.
The choice of $C$ will be large but fixed. In addition to the event
in P §5, work on the event that at most $k^{1+o(1)}$ lattice vectors
have length at most $CD$. Indeed the first moment is at most
$1+v_d(CD+\sqrt d/(2q))^d=k^{1+o(1)}$ for the grid denominator
$q$ there. Apply Markov with a factor $d$. This bounds the number
of near neighbors at each vertex by $k^{1+o(1)}$ simultaneously.

**Separation with caps.** If the strengthened system fails, strict
separation as in P gives a real symmetric matrix

$$
 M_{xy}=\delta+\beta_x+\beta_y+\langle v_x,v_y\rangle,\qquad
 \sum_x\beta_x=0,\qquad \sum_x v_x=0.
$$

Its value $k^2\delta$ exceeds the supremum of the trace inner product
over the compact polytope with the given diagonal, entrywise
nonnegativity and (1). By linear programming duality the off-diagonal
part of this supremum is the minimum cost of nonnegative charges
$A_w=A_{-w}$ and $F_{xy}=F_{yx}$ satisfying

$$
 M_{xy}\le A_{x-y}+F_{xy}\qquad(x\ne y).
$$

For example one may first allow nonsymmetric entries and both
oriented constraints separately, since averaging with the transpose
preserves feasibility and objective. Symmetrize the dual charges too.
The supremum is at least the diagonal contribution, so
$k(k-1)\delta>0$. Scale so the full supremum equals one. With sums
over oriented differences and ordered pairs, write

$$
 \begin{aligned}
 B_0&=k\delta+p_*\sum_x\|v_x\|^2,&
 B_A&=(1-\tau)\sum_{w\ne0} A_w,\\
 B_N&=2p_*^2\sum_{\text{near}}F_{xy},&
 B_F&=(1+k^{-b})p_*^2\sum_{\text{far}}F_{xy}.
 \end{aligned}
$$

Then $B_0+B_A+B_N+B_F=1$ and $N\delta>a$.
Summing off the diagonal in row $x$ gives

$$
 (n-1)\delta+(n-2)\beta_x-\|v_x\|^2
 \le (1-\tau)^{-1}+\sum_{y\ne x}F_{xy}.
$$

Summing where $\beta_x>0$ gives $\|\beta\|_1=O(1)$, since
$\sum F_{xy}/n\le n/k^2=O(1/d)$.

Use $j(w)=N n^{-2}\sum_{x-y=w}M_{xy}$ as in P. For each shift,

$$
 |j(w)|\le \frac{N}{n^2}
 (n\delta+2\|\beta\|_1+\sum_x\|v_x\|^2)
 =O(dB_0/k+d^2/k^2). \qquad (2)
$$

Thus shifts shorter than $D/2$ and exceptions of P (7) cost
$o(B_0)+k^{-1+o(1)}$ in absolute sum by their counts there.
On the remainder, summing the charges using P (7) gives
$\sum j_+\le O(B_A+B_N+B_F)$ there. Thus $N\delta=\sum j=O(1)$.
Define $j_G$ by replacing $M_{xy}$ with $\langle v_x,v_y\rangle$
in $j$. For any shift the cost of the removed terms is
$O(N(n\delta+2\|\beta\|_1)/n^2)=O(d^2/k^2)$, so

$$
 \sum_{|w|\le CD}|j(w)-j_G(w)|\le k^{-1+o(1)}. \qquad (3)
$$

**Localizing the Fourier estimate.** This step keeps errors much
smaller than the slack $k^{-b}$ even though $d=o(\log k)$.
Let $\psi$ be the probability density from P §5, supported on
$|z|\le6B$, and put $T=\sum_w j_G(w)\psi(\,\cdot-w)$.
Its Fourier transform is nonnegative by the Gram representation,
and $T(0)=j_G(0)/|Q|=O(d B_0/k)$ by disjoint translates there.

Use $H$ equal to the normalized autocorrelation of a ball of
radius $CD/3$, divided so $H(0)=1$. This continuous positive
semidefinite function is supported in radius $2CD/3$, takes
values in $[0,1]$, and satisfies

$$
 H(z)\ge(1-3m_0/(2C))^d\qquad (|z|\le m_0D).
$$

Indeed the intersection contains a ball about the midpoint.
The product $HT$ is positive semidefinite, so its Fourier norm
in $L^1$ equals $T(0)$ and its integral is nonnegative. It follows
that

$$
 \|HT\|_1\le2\int(HT)_+
 \le2\sum_{|w|\le CD}(j_G(w))_+
 \ll B_0+B_A+B_N+k^{-1+o(1)}. \qquad (4)
$$

Here $2CD/3+6B<CD$ eventually. Use (3), (2) for the short and
exceptional shifts, and the same charge estimate as before,
now with no far pairs.

Write $\overline T$ for radialization. Take $E=B_0+B_A+B_N+e_k$
where $e_k=k^{-1+o(1)}$ dominates the additive
$k^{-1+o(1)}$ terms in (2)–(4) after
summation over the specified shifts. The radial function
$H\overline T/E$ satisfies P (5) with polynomial norm bounds.
For fixed $\eta$ the exponential decay rate $c_\eta>0$ in P (5)
can be chosen independently of $C$. Indeed it comes from the
Fourier eigenfunction and Gaussian estimates, absorbing fixed
constants and polynomial factors by reducing the rate once.
Choose $C>4$ so large that $1-3m_0/(2C)>e^{-c_\eta/2}$.
Then

$$
 \int_{|z|<(m_0-\eta)D}|\overline T(z)|\,dz
 \le E e^{-c_\eta d/2}.
$$

Use the cutoff
$\lambda(w)=\int_{|z|<(m_0-\eta)D}\psi(z-w)\,dz$.
Its support is within radius $CD$, and it equals one up to
$(m_0-2\eta)D$ eventually. By integrating $T$ on this ball and
using (3),

$$
 \left|\sum_w\lambda(w)j(w)\right|
 \le o(B_0+B_A+B_N)+ k^{-1+o(1)}.
$$

Keeping the smoothed cutoff here avoids an additive error of
order $B/D$. For the complementary sum use P (7), the charges
and the exceptional estimate in (2). We obtain

$$
 \begin{aligned}
 a<N\delta \le {}&
 \frac{\Phi(r(m_0-2\eta))}{1-\tau}B_A+
 \frac a2 B_N+\frac{a}{1+k^{-b}} B_F\\
 &+o(1)(B_0+B_A+B_N)+k^{-1+o(1)} .
 \end{aligned}
$$

The first two displayed coefficients are strictly below $a$ by
fixed amounts. The coefficient of $B_F$ is below $a$ by order
$k^{-b}$, larger than the last error. Since the budgets sum to
one, this is a contradiction. This proves (1).

## 2. A correction chosen directly at level $t$

Write $(u)_s=u(u-1)\cdots(u-s+1)$ and $p_s=(k)_s/(n)_s$,
with $p_0=1$, $p_1=p_*$. Put $y_{xy}=Y_{xy}/p_2$ for distinct
indices, with $y_{xx}=0$ for convenience. By the row equation
the mean off-diagonal entry in each row is one. The entries are
nonnegative, bounded by three for large $k$, and at most
$1+O(k^{-b})$ on far pairs. Thus

$$
 \frac1n\sum_y |y_{xy}-1|=O(k^{-b})
$$

uniformly in $x$, by counting positive deviations, allowing $1/n$ for the diagonal, and using
$k^{1+o(1)}/n=o(k^{-b})$ for the near entries.

For $A\subseteq X$ with $|A|\le t$ define $W_A$ to be the product
of $y_{xy}$ over its unordered pairs if $A$ is Sidon and has at
most one near pair. Set it to zero otherwise. Call $A$ good if
$W_A>0$. Goodness passes to subsets.

**Uniform estimate.** Start with any good $A$ and append
$t-|A|$ independent uniform indices to obtain a list with underlying
set $B$. Set $R_A=0$ on repetitions and otherwise set
$R_A=W_B/W_A$. Uniformly for good $A$,

$$
 0\le R_A\le 4,\qquad
 \mathbb E|R_A-1|=O(t^2 k^{-b}). \qquad (5)
$$

Indeed the new factors include at most one near pair for a
nonzero ratio. The far product is bounded by
$(1+O(k^{-b}))^{t^2}=1+o(1)$. A repetition, new near pair or
nontrivial equality of differences costs probability at most

$$
 O(t^2/n+t^2 k^{1+o(1)}/n+t^4/n)=O(t^2 k^{-b}).
$$

For the last event without repetitions, each new equality gives
a linear equation determining a fresh index from the others.
An index that cancels would force a repetition or a trivial
equality, and coefficient two is harmless in Euclidean space.
On the remaining event telescope the product of the new far
factors. The sum of expected absolute deviations is
$O(t^2 k^{-b})$ by the row estimate and independence. The same
bound holds if $R_A$ is divided by the probability of no
repetitions, since this probability is $1-O(t^2/n)$. Denote the
resulting variable by $R'_A$. Its expectations against functions
of the completed list give the weighted averages for sampling
without replacement.

**Solving for pair marginals.** We need a small bounded correction
to the weights at size $t$. All expectations in this step use
independent uniform labels $X_1,\ldots,X_t$ in $X$. Set

$$
 R=\frac{n^{t-2}}{(n-2)_{t-2}} W_{\{X_1,\ldots,X_t\}}
$$

on distinct labels and set it to zero on repetitions. It is
uniformly bounded. Write $Ph(u,v)$ for the conditional average
of a symmetric function $h$ of the $t$ labels given the first two
labels $u,v$. Define a second operator

$$
 Th(u,v)=
 \begin{cases}
 P(Rh)(u,v)/y_{uv} & y_{uv}>0,\\
 Ph(u,v) & y_{uv}=0.
 \end{cases}
$$

Here we use $y_{uu}=0$ and all diagonal rows are in the second
case. Thus $P(Rh)=y\,Th$ everywhere. On a good pair
$A=\{u,v\}$ the conditional weight $R/y_{uv}$ is
exactly $R'_A$. By (5) its mean absolute deviation from
one is $O(\gamma)$, where throughout this step we may take
$\gamma=t^2 k^{-b}$. In particular
$\|(T-P)h\|_\infty\ll\gamma\|h\|_\infty$.
We prove that $Th=1$ has a solution $h=1+o(1)$ uniformly.
Small operator norm in the sup norm alone would not give the
desired range for $t$.

For a symmetric function $e$ of two labels decompose
$e(u,v)=e_0+e_1(u)+e_1(v)+e_2(u,v)$, with $e_0$ the mean,
$e_1(u)$ the row mean minus $e_0$, and $e_2$ centered in each
argument. With all norms under uniform probability, put

$$
 \|e\|_*=\max\left\{
 \|e\|_\infty,\sqrt t\,\|e_1\|_2,\,
 \sqrt t\,\max_u\|e_2(u,\cdot)\|_2,\,t\|e_2\|_2
 \right\}.
$$

For $e=Ph$ the last three quantities are bounded by a constant
times $\max_u(\mathbb E[h^2\mid X_1=u])^{1/2}$.
Indeed the $t$ first-order projections $e_1(X_i)$ and
$\binom t2$ second-order projections $e_2(X_i,X_j)$ are mutually
orthogonal, and each has inner product with $h$ equal to its own
squared norm. Bessel's inequality bounds the two global norms
with their indicated factors. Given $X_1=u$, apply the same
argument to the $t-1$ centered first-order projections
$e_1(X_i)+e_2(u,X_i)$, $i\ne1$, and use the triangle inequality.
Including the first quantity gives

$$
 \|Ph\|_*\ll \max_{u,v}
 (\mathbb E[h^2\mid X_1=u,X_2=v])^{1/2}.
$$

We claim $\|(T-P)h\|_*=o(1)\|h\|_\infty$. The sup norm was
handled above. For the other three quantities use the identity

$$
 (T-P)h=P((R-1)h)+(1-y)Th .
$$

Since $\mathbb E[|R-1|\mid X_1=u]\ll\gamma+k^{-b}$ by (5)
and the row estimate on $y$, boundedness of $R$ gives the same
bound for the conditional second moment of $R-1$. Thus the first
term contributes $O(\sqrt\gamma\,\|h\|_\infty)$ by the projection
bounds. The second has row $L^2$ norms $O(k^{-b/2}\|h\|_\infty)$,
using boundedness of $y$ and $Th$. Subtracting row means and
the overall mean increases the maximum row norm by at most
a factor of four, so its contribution is
$O(t k^{-b/2}\|h\|_\infty)$. Both estimates tend to zero relative
to $\|h\|_\infty$.

**A bounded approximate inverse.** Given $e$, put

$$
 G=e_0+\sum_i e_1(X_i)+\sum_{i<j}e_2(X_i,X_j).
$$

We have $PG=e$, and we claim

$$
 \max_{u,v}\mathbb E[G^4\mid X_1=u,X_2=v]\ll\|e\|_*^4.
$$

Normalize $\|e\|_*=1$. Given $u,v$, the constant term is $e(u,v)$.
The centered one-variable summands on the free labels are
$e_1+e_2(u,\cdot)+e_2(v,\cdot)$, with bounded supremum and
squared $L^2$ norm $O(1/t)$. Their sum has bounded fourth moment
by independence, since only quadruples and pairs of pairs contribute.

For the other terms put $g=e_2$. In the fourth power of the sum
of $g$ over free pairs, draw an edge for each factor. A vertex of
degree one gives zero by centering. With two vertices a term costs
$O(t^{-2})$ by $\|g\|_\infty=O(1)$ and $\|g\|_2\le1/t$.
With three vertices there are two doubled adjacent edges or a
triangle with one edge doubled. The former costs $O(t^{-3})$
by averaging the square of the row second moment, whose supremum
is at most $1/t$ and mean at most $1/t^2$. For the latter apply
Cauchy–Schwarz in the label opposite the doubled edge, giving
$1/t$ times the second moment of $g$. Four vertices give two
disjoint doubled edges or a four-cycle. Each costs $O(t^{-4})$,
by independence or by Cauchy–Schwarz between the two opposite-edge
matchings. The $O(t^j)$ choices with $j$ vertices cancel these
bounds. This proves the claim.

Clip $G$ at $\pm L_0\|e\|_*$ for a large fixed $L_0$, calling
the result $h_e$. The fourth moment estimate bounds the conditional
$L^2$ norm of the discarded tail, even given two labels, by
$O(\|e\|_*/L_0)$. Thus

$$
 \|e-Th_e\|_*
 \le\left(O(1/L_0)+o(1)L_0\right)\|e\|_*
 \le\tfrac12\|e\|_*
$$

for sufficiently large $k$. Start with $h=1$ and residual
$e=1-T1$, of norm $o(1)$. Repeatedly add $h_e$ and replace $e$
by $e-Th_e$. The corrections converge absolutely in sup norm
with total norm $o(1)$. This gives the required symmetric solution.

For $|B|=t$ put $D_B=W_B h(B)$, where symmetry allows any
ordering. The weights are nonnegative for large $k$. The identity
$P(Rh)=y$ gives conditional average $y_{uv}$ for $D_B$
over sets containing a fixed distinct pair, by the normalization
in $R$.

For $|A|\le t$ let $D_A$ denote the average of these weights on
all $t$-sets containing $A$. At size two this gives exactly
$D_{\{x,y\}}=y_{xy}$. At size one and zero the values equal
one by the row equations and averaging. For all good $A$, (5)
gives $D_A=(1+o(1))W_A$ uniformly, and bad sets have $D_A=0$.
Put $M_A=p_{|A|}D_A$. Then for $|A|<t$ double counting gives

$$
 \sum_{x\notin A}M_{A\cup\{x\}}=(k-|A|)M_A. \qquad (6)
$$

In fact the mean of $D_{A\cup\{x\}}$ over $x\notin A$ is $D_A$.
The factors $p_s$ convert this averaging identity into the exact
size equation.

## 3. Local laws and conditioning

For disjoint sets $A,B$ of total size at most $t$, assign the
probability of selecting all of $A$ and none of $B$ to be

$$
 \nu(A,B)=\sum_{J\subseteq B}(-1)^{|J|} M_{A\cup J}.
$$

This is zero on bad $A$. On good $A$, for any extension by $j$
new vertices within the size limit the moment ratio is at most
$O(1)p_*^j$. Indeed $p_{s+j}/p_s\le p_*^j$ and the new pair
product is bounded by four. Thus
$\nu(A,B)=M_A(1+O(tp_*))$ uniformly by the binomial theorem.
These are nonnegative for large $k$. The empty assignment has
probability one, and summing the two possible outcomes on a new
index gives back the previous value. This proves consistency and
Sidon support. Pair moments and marginals are exactly $Y$ and $f$.
The conditional size equation follows by inclusion-exclusion from
$\sum_x M_{A\cup\{x\}}=kM_A$.

Fix a positive assignment $(A,B)$ of total size at most $t-2$
and a nonzero difference $w$. If $A$ already realizes $w$, only
that ordered pair contributes, by Sidon support. Otherwise at most
$2t$ pairs touch $A$ and they contribute $O(tp_*)$ in total.
Pairs touching $B$ contribute zero. For pairs outside $A\cup B$
with either endpoint near any element of $A$, the contribution is
$O(t k^{1+o(1)}p_*^2)=o(1)$ because each endpoint fixes the other
one. For every remaining pair the conditional expectation is

$$
 \frac{\nu(A\cup\{x,y\},B)}{\nu(A,B)}
 \le (1+o(1))p_2 y_{xy}.
$$

Indeed $p_{|A|+2}/p_{|A|}\le p_2$, and the new factors other
than $y_{xy}$ are far and have product at most
$(1+O(k^{-b}))^{2t}=1+o(1)$. The estimate also holds for a
bad extension. Summing and applying (1) gives at most
$1-\tau+o(1)$. This completes the proof.

## 4. An obstruction to extending these laws

The restriction to one near pair matters. For any nonnegative
vector $f$ of sum $k$ and nonnegative pair matrix $Y$ with
diagonal $f$ and $Y-ff^T\succeq0$, we have

$$
 \sum_{\text{near}} Y_{xy}\gg_{a,r} k\,2^d . \qquad (7)
$$

To see this take the convolution $K$ of the uniform density on
the ball of radius $2D$ with its reflection. This positive
semidefinite kernel is supported up to radius $4D$, has mass one
and satisfies $0\le K\le K(0)=1/(2^d k)$. Its mass inside
$D/2$ is at most $4^{-d}$. By the rotation average and sphere
density calculation of P §2 on $[D/2,4D]$, its energy on $f/k$
times $N$ is at least $\Phi(4r)-o(1)$. Thus

$$
 0<\frac{\Phi(4r)-o(1)}a
 \le\sum_{x,y}K(x-y)Y_{xy}
 \le\frac{k+\sum_{\text{near}}Y_{xy}}{2^dk}
$$

for large $k$, proving (7).

There is consequently a near pair of positive probability in our
construction. Condition on choosing it. For $t\ge4$ every other
near pair then has conditional probability zero. The conditional
marginals still sum to $k$, so (7) rules out positive semidefinite
covariance of the full conditional pair matrix. A global law
would give such a covariance. Thus the local laws constructed
here cannot extend to a global law.

There is also a size limit on this particular way of constructing
the laws. For any laws as in the claim with at most one chosen
near pair in each local outcome and $4\le t\le k$, the moments
$M_A$ of selecting all of $A$ satisfy (6) by the conditional
size equation. For a zero-probability event all extensions also
have zero probability. Iterating (6) gives
$\sum_{B\supseteq A,\,|B|=t}M_B=\binom{k-|A|}{t-|A|}M_A$.
Hence $M_B/\binom kt$ defines a probability distribution over
$t$-sets with pair probabilities $(t)_2Y_{xy}/(k)_2$. It has
at most two ordered near pairs in each outcome, so (7) implies
$t=O_{a,r}(\sqrt{k/2^d})$. This explains the limiting exponent
$1/2$ under the extra restriction. It gives no upper bound for
the original Sidon problem or for general local laws.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
