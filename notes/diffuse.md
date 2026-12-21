# A one-sided reduction after the nested partitions

These exploratory calculations are pending independent review and are outside the submitted proofs. They give a structural restriction on any obstruction to a further gain. They do not prove an improved general exponent.

Use [the nested construction](../nested.md), with $X=P$, $q=n$, $D=n^{d}$ rounded up, $d=66/205-1/100000$, $W=n^4/D^4$, $S=D^{1/3}$ and $K=\lceil n^{1/1000}\rceil$. Keep the same position partition. Append a single extra motion step with parameter $K$ after the $J$ steps of the paper. Do not refine the positions in that extra step. Call the depth-$J$ nodes histories. Each history has an extra planar obstruction of degree $O(K^{10})$. Call a history marked at anchor $a$ if

* a matched pair involving $a$ has positive weight in that history, and
* the final local position chamber of $a$ meets the obstruction.

Use each orientation including the orientation in which $a$ is second on the increasing path. All pairs failing the extra step are marked at both ends.

### Three bounds without a new incidence estimate

1. The total number of marks, over all anchors and histories, is $\lesssim n K^{10}$. By (5) there are $\lesssim Q^4$ compatible depth-$J$ position and motion nodes. For each such incidence the number of final local chambers of the position node meeting the extra wall is $O(K^{10} D/Q)$ by Barone–Basu. Each holds $\lesssim n/D^2$ anchors and $Q^3\asymp D$.

2. Exclude all products whose last successful depth $j$ has $P_j/S\le n^{-1/1000}$, all products with $u=\sum_{i\le j}s_i>(\log_2 n)/200$, and all products reaching $J$ in which both assignments at the appended step succeed. Their total sextic incidence cost is $\lesssim n^{3}$. For early failures near $J$, the marking argument applies at every sufficiently late step, as detailed below.

3. After the exclusions, every product with a marked first history restricts its pivot to the previous label list, up to $O(J)$ exceptional pivots per quadruple within a history product. The exceptional costs $\lesssim W$ apply to every prefix. At $j=J$ the previous list has size $\lesssim n^{1+1/200}/S$. If both histories are marked, remove all triangles $xab$ with $a,b$ marked in those histories and $x$ on that list. This removes $\lesssim n^{3+1/200}K^{20}/S$ triangles over all orientations.

In fact the preceding deletion can be strengthened. Write $m=n/D^2$. For history $h$ in plane A and an anchor $b$ in plane B let $\lambda_j(b,e)$ denote the mass assigned to history $j$ in plane B by the matched pair $b,e$. For a pivot $x$ let

$$
 U(x;h,b)=\sum_{e,j}\lambda_j(b,e)1_{x\in L(h,j)}
$$

where $L$ is the previous pivot list and all incompatible products and $u$ above threshold have empty lists. Then $\sum_x U(x;h,b)\lesssim mn^{1+1/200}/S$. Delete all triangles $xab$ with $a$ marked in $h$ and $U(x;h,b)>m n^{-1/25}$. This costs $\lesssim n^{3+1/200+1/25}K^{10}/S$ by Markov's inequality. In particular every remaining comparison with a marked first history and its pivot on the respective list must use a second history assigning mass at most $mn^{-1/25}$ to pairs involving $b$, and even the sum of all pivot-compatible second histories has this bound. This applies with the planes exchanged as well. If a partner $e$ could be first or second in an oriented pair, include both conventions throughout.

### Early stops

Put $P'=P_j$ at the last successful step, allowing $j=0$. Stop the old summation at any failure for which $P'/S\le n^{-1/1000}$, or $u>(\log_2 n)/200$. Its cost is

$$
 \lesssim n^{4/9}W^{17/18}S^{-1/18} n^{-11/108000},
$$

using the decay in §5 of [the nested construction](../nested.md) and retaining half of the decay in $u$ to sum the geometric series. The exponent in the first three factors is $3+(205/54)/100000$. For every other early failure the failing history is now the depth-$j$ node and the extra obstruction is that at step $j+1$. Its degree is $O((S/P')^{10/6})=O(K^{10})$. Sum the marks as above with the additional factor $(Q/P')^2$ for the intervening position descendants, replacing $Q^4$ by $(P')^4$. This still gives $\lesssim nK^{10}$ marks and the previous lists now have size $\lesssim n^{1+1/200+1/1000}/S$. The same triangle deletions work after summing all such depths. In particular the *total* number of deleted triangles is $\lesssim n^{3-0.05}$ since $1/200+1/1000+1/25+10/1000-d/3<-0.05$.

At the appended step, for products with two successes, apply the same dyadic list reduction with initial parameter $K$. At reductions $u$ before this step and $s$ at this step, the mass is $\lesssim W2^{-u-s}$, the number of labels $\lesssim (QK2^{-u-s})^7$, and the list size $\lesssim n/(QK2^{-u-s})$. The old padding is still justified, since $4-4d-7(d/3+1/1000)>1.75$ and $1-d/3-1/1000>0.87$. The incidence cost is

$$
 \lesssim n^{4/9}W^{17/18}S^{-1/18}K^{-1/18}\le n^3
$$

up to the allowed logarithms. This proves the claimed bound on all costs other than a late one-sided failure. The smaller components require only $qn^2/W\gg n^{0.287}$, which still holds.

### Open case

It would suffice to bound the remaining weighted one-sided failures by $\lesssim n^3$ incidences. In that case the number of triangles left on any list of $L$ radii is $\lesssim n^2D^{3/2}\sqrt L$. The deletion sets above can be fixed independently of the radius list by preserving separators between all the actual distinct radii in the original partition. One can instead use the additive error in the ordered rank estimates. Each deleted triangle costs $O(n^2)$ in energy by the two-circle rule, so that total energy would be $\lesssim n^{4+3d}$, giving a conditional gain of $3/100000$ in the distinct-radius exponent. While the surviving opposite history is necessarily diffuse, this alone does not force any further saving on the one-sided incidence count.
