# Integer powers as labels on the rectangular hyperbola

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

Write
$$
 S(x,y,z)=\frac{(1+xy)(1+xz)(1+yz)}{xyz}
         =x+x^{-1}+y+y^{-1}+z+z^{-1}+xyz+(xyz)^{-1}.
$$
On the positive branch of the rectangular hyperbola, with the squared abscissae as labels, this is four times the squared circumradius. Call a set of labels *rainbow* if its distinct three-element subsets have distinct scores $S$.

**Theorem.** Let $q>1$ and take distinct labels $q^{a_i}$ with integer exponents. Suppose no four distinct exponents sum to zero. Call a subset *separated* if it contains no two distinct exponents that sum to zero.

1. If any separated subset has a tie between two triples, then $q$ is an algebraic unit.
2. If some positive integral power of $q$ has degree at most two over $\mathbb Q$, every separated subset is rainbow.
3. If $q\ge 2$, every separated eight-element subset contains a rainbow six-element subset.

There is at most one pair of opposite exponents, since two such pairs would be disjoint and have sum zero. Thus nine labels contain eight separated labels. In particular, a nine-label example without a rainbow six-set of this form would require an algebraic unit $1<q<2$ all of whose positive integral powers have degree at least three. This conclusion concerns integer powers of a common base, with no arbitrary multiplicative offset.

## 1. Four magnitudes

Work in a separated set throughout. Its exponents have distinct absolute values. For a triple of exponents $A=\{a,b,c\}$, sort the magnitudes
$$
 |a|,\quad |b|,\quad |c|,\quad |a+b+c|
$$
in decreasing order, allowing equality, and denote the resulting list by $V(A)$. Write $f(n)=q^n+q^{-n}$. The score of $A$ is the sum of $f$ over this list, with multiplicities.

The underlying signed numbers $a,b,c,-a-b-c$ sum to zero. The first three have distinct magnitudes. If the fourth repeats the magnitude of $a$, then it equals $a$ itself, since equality to $-a$ would give $b+c=0$. In particular zero cannot repeat. Any repetition consists of two equal signed numbers, and there is at most one such pair. The largest magnitude is unique, since two equal signed numbers of maximum magnitude could not be balanced by two strictly smaller ones.

For a sorted list $(M,p,r,s)$ with unique maximum $M$, the zero signed sum implies
$$
 M=p+r+s\quad\text{or}\quad M=p+r-s.
$$
Indeed, of the other signed combinations only these can exceed $p$.

Two distinct triples with the same score have at most one common label, by
$$
 S(x,y,z)-S(x,y,w)=(z-w)(1+xy)\left(1-\frac1{xyzw}\right).
$$
Also $V(A)\ne V(B)$ for distinct tied triples. Otherwise the three distinct label magnitudes from each triple lie in a common set of size at most four. The triples then share at least two labels, which was just excluded.

## 2. A tie forces an algebraic unit

Cancel common entries from the two lists of a tie, with multiplicity. There is a largest remaining magnitude $L>0$, and it occurs on just one side. We claim its multiplicity is one.

Suppose it is two. At least one cancellation occurred, by uniqueness of the original maximum. If just two entries remain per side, the two copies of $L$ give a strictly larger sum than their counterparts. With three entries left per side, the canceled entry was the common maximum, and the original lists have the form
$$
 (M,L,L,r),\qquad (M,p,u,v),
 \qquad M>L>p\ge u\ge v,\quad r<L.
$$
In particular $M=2L\pm r=p+u\pm v$. If $M=p+u+v$, then $2L+r\ge p+u+v$. If $M=p+u-v$, then $M<2L$ and hence $M=2L-r$, giving $v<r$. In either case all initial sums of $(L,L,r)$ are at least the corresponding sums of $(p,u,v)$, with strict inequality for the first two.

For completeness, this implies a strict inequality for the sums of $f$. For a decreasing nonnegative list $w$, the sum $\sum_i(w_i-t)_+$ is the maximum of $\sum_{i\le j}w_i-jt$ over prefix lengths $j$, including zero. Thus this sum is larger for the first list in the weak sense for all $t\ge0$, and strictly larger for $p<t<L$. Now use
$$
 f(x)=f(0)+\int_0^\infty (x-t)_+ f''(t)\,dt,
 \qquad f'(0)=0,\qquad f''(t)>0.
$$
This contradicts the tie and proves the claim.

The difference of the two scores as a Laurent polynomial in an indeterminate $X$ is
$$
 F(X)=\sum_{n\in V(A)}(X^n+X^{-n})
      -\sum_{n\in V(B)}(X^n+X^{-n}).
$$
It satisfies $F(X)=F(1/X)$ and $F(q)=0$. After choosing the sign, $X^L F(X)$ is a monic polynomial in $\mathbb Z[X]$ with constant term one, proving part 1.

## 3. Excluding powers of degree at most two

Suppose there is a tie and $q^m$ has degree at most two for some integer $m\ge1$. By part 1, all integer powers of $q$ are algebraic units. A rational algebraic unit must equal $1$ or $-1$, so $K=\mathbb Q(q^m)$ is real quadratic.

### 3.1. Separating residues using the conjugates

Let $d$ be the smallest positive integer with $t=q^d\in K$. We have $[K(q):K]=d$. Indeed, this degree $e$ is at most $d$ by the polynomial $X^d-t$, and all $e$ conjugates of $q$ over $K$ are $q$ times roots of unity. Their product lies in the real field $K$, so it equals $\pm q^e$. Minimality of $d$ gives $e\ge d$. Thus $F$ vanishes at all roots of $X^d-t$.

The other real conjugate of $t$ is $t'=\pm1/t$, since $t$ is a unit. Put $D=d$ if $t'=1/t$ and $D=2d$ otherwise. In the latter case the conjugate polynomial $X^d+1/t$ also has all its roots among the zeros of $F$, by applying the other embedding of $K$ to the divisibility of $X^L F(X)$ by $X^d-t$. Reciprocation gives all roots of $X^d+t$ as well. In both cases,
$$
 F(q\zeta)=0\quad (\zeta^D=1),\qquad
 T=q^D>1,\qquad s=T+T^{-1}\in\mathbb Z.
$$
Indeed, $T$ has norm one in $K$, so $s$ is the trace of an algebraic integer. Consequently $s\ge3$ and
$$
 T\ge T_0=(3+\sqrt5)/2.
$$

In each list replace each magnitude $n$ by the two exponents $n,-n$, counting zero twice. For every residue modulo $D$ separately, the sums of $q^j$ over the exponents $j$ in that residue on the two sides are equal. To see this, multiply $F(q\zeta)=0$ by $\zeta^{-r}$ and average over all $D$-th roots of unity. Only terms with exponent congruent to $r$ remain.

### 3.2. Residues different from their negatives

Fix $r\not\equiv -r\pmod D$. Each magnitude contributes at most one exponent to residue $r$. After division by $q^r$, each side is a sum of at most four powers $T^j$ with integer $j$, possibly negative. At most one exponent can be repeated, and only twice.

Cancel identical exponents. If any remain, the largest power on one side, say $T^k$, exceeds the entire other side, which is at most
$$
 T^k\left(\frac2T+\frac1{T^2}+\frac1{T^3}\right)<T^k.
$$
The strict inequality follows at $T=T_0$ from $T_0^2=3T_0-1$, and the factor decreases with $T$. Hence the exponents in each such residue coincide as multisets. All the corresponding original magnitudes cancel, with multiplicities.

### 3.3. Residues equal to their negatives

The remaining magnitudes lie in residue zero or, for even $D$, residue $D/2$. They have equal total counts on the two sides. Within each residue the sums are separately equal and consist of terms of the form
$$
 h_j=T^{j+\tau}+T^{-j-\tau},\qquad j\in\mathbb Z_{\ge0},
 \qquad \tau=0\ \text{or}\ 1/2
$$
respectively. Here each magnitude is counted once, with its two powers combined.

First the counts agree in each residue. Otherwise both residues occur on both sides by positivity. If four magnitudes remain per side, divide the four original signed numbers by $D/2$. Their sum is zero, so the number that are odd is even. With both residues present this gives two of each on both sides. If at most three remain per side, differing counts would require one term in residue zero to equal the sum of two terms there. This is impossible. In residue zero we have $h_0=2$, $h_1=s$ and $h_{j+1}=s h_j-h_{j-1}>2h_j$ for $j\ge1$, since the sequence increases strictly and $s\ge3$. Also zero cannot occur twice. Thus a single larger index outweighs two smaller ones, and a single index at most as large as one of the two gives a strictly smaller sum.

Now fix one residue. Subtract $h_0$ from each term on both sides, using the equal counts. The resulting sequence $b_j=h_j-h_0$ has $b_0=0$ and
$$
 b_{j+1}-T b_j
   =(T-1)\big(T^\tau+T^{-\tau}-(1+T^{-1})T^{-j-\tau}\big)>0.
$$
Cancel common indices. If some remain, the largest index $k$ is positive and occurs on one side only. With at most three entries left per side, the other sum is at most
$$
 b_k(2/T+1/T^2)< b_k
$$
by the multiplicity bound. With four entries left, these constitute the original lists, each with a unique maximum. The other sum is at most
$$
 b_k(1/T+3/T^2)<b_k.
$$
Both numerical inequalities follow from $T\ge T_0$. The bounds apply also when some lower indices do not exist, by simply dropping those terms. All indices must therefore cancel. This proves $V(A)=V(B)$, contrary to Section 1, and proves part 2.

## 4. A six-set when the base is at least two

Assume $q\ge2$ and fix eight separated exponents. Here set $g(n)=q^n+q^{-n}-2$, so $g(0)=0$ and
$$
 g(n+1)>q g(n)\ge2g(n)\qquad(n\ge0).
$$
This follows by subtraction, as in Section 3.3 with $T=q$ and $\tau=0$. A tie is an equality of sums of four values of $g$.

Orient each tie from the triple $U$ with lexicographically smaller list to the triple $W$ with larger list. Their lists cannot agree in the first two positions. Indeed, after these are dropped and any further identical entries canceled, a single largest remaining term outweighs two lower terms. There are two cases.

### 4.1. The common maximum case

The two lists must be
$$
 V(U)=(M,p,p,r),\qquad V(W)=(M,p+1,a,b).
$$
Indeed, if the smaller second entry is $p$, the larger cannot be at least $p+2$, since $3g(p)<g(p+2)$. If the third entry of $V(U)$ were smaller than $p$, its three entries below $M$ would contribute at most $g(p)+2g(p-1)<g(p+1)$. Here $p\ge1$ because zero cannot repeat.

The tie implies $g(r)>g(a)+g(b)$, so $r>a,b$. The signed zero sum gives $M=2p\pm r$. The plus sign would give
$$
 M=2p+r>p+1+a+b,
$$
since $a,b\le r-1$ and $r<p$. This contradicts the signed zero sum for $W$. Hence $M=2p-r$, and $p\le M-2$ because $M>p+1$.

For fixed $U$, at most one $W$ occurs in this case. Two such triples would be tied with the same first two list entries. The union of $U,W$ has at least five labels, so at most three of the 28 six-sets contain both.

### 4.2. Different maxima

Let the larger maximum be $L$. The smaller maximum is at least two since the original three magnitudes are distinct nonnegative integers. Thus $L\ge3$. Uniqueness of the smaller maximum and
$$
 g(L-1)+g(L-2)+2g(L-3)<g(L)
$$
force
$$
 V(U)=(L-1,L-2,L-2,r),\qquad V(W)=(L,a,b,c).
$$
In detail, if the third entry of $V(U)$ were at most $L-3$, the displayed bound would apply. Otherwise the second and third entries are both $L-2$, and the maximum is $L-1$.

The signed zero sum gives $r=L-3$, and
$$
 g(L-1)+2g(L-2)<g(L)
$$
gives $g(r)>g(a)+g(b)+g(c)$. In particular $r>0$, and the lists have disjoint magnitudes. The two triples are disjoint, so they occur together in just one six-set.

For fixed $U$ all such $W$ have the same maximum $L$. At most two occur. If three did, the lexicographically smallest of the three would force the other two to have identical first two entries by Section 4.1. Those two are tied, which is impossible. Thus at most two six-sets are covered for each such $U$.

### 4.3. Counting the possible smaller triples

In both cases
$$
 V(U)=(M,p,p,r),\qquad M>p>r>0,\qquad M+r=2p.
$$
The cases are exclusive for a fixed $U$, because $p\le M-2$ in Section 4.1 and $p=M-1$ in Section 4.2. Thus each $U$ covers at most three six-sets in total.

One copy of $p$ must come from the fourth signed number, since the three original magnitudes are distinct. Its sign agrees with that of the other $p$, by Section 1. Consequently the original exponents of $U$ have magnitudes $r,p,M$ in arithmetic progression, with signs alternating in that order.

Color the eight magnitudes by the sign of their exponents, assigning zero either color if necessary. We count pairs of one color whose midpoint belongs to the opposite color. There is at most one possible $U$ for each pair.

If the smaller color class has size $j\le3$, at most
$$
 \binom j2+j\left\lfloor\frac{8-j}{2}\right\rfloor\le 9
$$
pairs qualify. Indeed, the pairs in the larger class with a given midpoint are disjoint.

For two classes of size four, at most five of either class's six pairs qualify. Among four distinct ordered numbers $u_1<u_2<u_3<u_4$, the only possible equality between two different pair sums is $u_1+u_4=u_2+u_3$, so all six pairs would require at least five distinct midpoints. Five qualifying pairs already require at least four distinct midpoints, placing the entire other class strictly inside the first class's range. This cannot happen in both directions. There are at most nine qualifying pairs altogether.

At most $9\cdot3=27$ of the $\binom86=28$ six-sets can therefore contain a tie. The remaining six-set is rainbow, proving part 3.


## 5. Conjugate bases

This also excludes any $q$ with a positive real conjugate outside
$(1/2,2)$. In fact, a tie of two triples persists under each embedding
of the field generated by $q$, since the equality uses only Laurent
polynomials with integer coefficients. Inverting the base also
preserves the equality. For any positive real conjugate $z$ with
$\max(z,1/z)\ge2$, take the rainbow six-set given by part 3 at that
larger base. A tie there would be necessary for a tie at $q$, so the
same six-set works at $q$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked these arguments at Fahd Afwallah’s request. They await external review.
