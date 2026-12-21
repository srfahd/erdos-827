# A nearly maximal simultaneous obstruction for all the measurements

**Exploratory notes.** Outside the submitted results. These arguments have not had full independent review.

For n large put ℓ=ceil(log(2n)), h=binom(ℓ+2,2), z=exp(−n/4), and choose m≤n markers

  x_i=(t_i,t_i^(ℓ+1)),     t_i=exp(−exp(ni)),     1≤i≤m.

The degree-ℓ monomials restrict to h distinct nonnegative powers of t. Every h-marker evaluation matrix is invertible by Descartes' rule. A selection of markers is always ordered by i, skipping unselected entries. We may choose up to n input slots distributed among the markers, ordered arbitrarily within each marker.

**Claim.** Sufficiently small disks about the markers have this uniform property. Place one point for each slot anywhere in its disk. On any selection of the points and any list of L≥1 measurements from [displacement grids](../displacement.md) §1 with underlying degrees ≤ℓ and all outputs in [0,1] there, discard all the slots in O(Lh) disks. The remaining selection in order splits into O(Lh³) consecutive runs. The joint image of each run has sup-norm diameter ≤exp(−n/7). All constants are absolute. For one slot per marker no discards are necessary, by putting each discarded point in a singleton run.

First consider the exact markers and a single measurement. Changes in the relative order of the absolute monomials in any polynomial with ≤h terms require at most O(h²) cuts. Moreover a pair of distinct monomial magnitudes are comparable within a factor z^(-1) at at most one marker, since consecutive argument ratios are at least exp(n). Isolate every such exceptional index as a singleton. On other runs the leading term of the polynomial is fixed, and the polynomial equals that term times 1+O(hz). Only nonzero terms need be considered.

For a rational function absorb the affine coefficients into numerator p and denominator q. A zero numerator is trivial. On the nonexceptional runs the ratio is c t_i^d (1+O(hz)). If d=0, boundedness forces |c|≤2 and the oscillation is O(hz). If d≠0 the magnitudes change by a factor at least exp(n)/2 between successive indices in monotone order. Isolating the largest leaves oscillation O(exp(−n)).

For α+β log(p/q), apply the cuts above also to the nonzero residual polynomials p−c_r q, where c_r=p_r/q_r for each exponent r appearing in both polynomials. Thus O(h³) cuts suffice. Fix a nonexceptional run. When the leading exponents differ, positivity gives c>0 and

  log(p/q)=log c + d log t_i + O(hz),  d≠0.

The term after log c, including its error, has magnitude changing by a factor ≥exp(n)/2 per step. If the leading exponents agree at r, then c_r>0. The zero residual case is constant. Otherwise the leading exponent of the residual differs from r. Since p/(c_r q)=1+O(hz), expand the logarithm about 1 to obtain

  log(p/q)=log c_r + c' t_i^d (1+O(hz)),   d≠0,   c'≠0,

using the leading term of (p−c_r q)/(c_r q). This again has a varying part whose magnitude changes by a factor ≥exp(n)/2 at each step. After multiplication by β the largest magnitude of that varying part is at most 2 if there are at least two selected indices, since the *difference* of the corresponding outputs is at most one. Isolate that largest entry as a singleton. All others have oscillation O(exp(−n)), regardless of α and β. This proves an O(h³)-run bound with oscillation O(hz) for the exact markers.

For robustness it suffices to prove a single-coordinate claim with O(h) removed disks and O(h³) runs. If a sequence of placements in disks shrinking to the markers violates it, fix the selection and measurement type along a subsequence. Selections occupying fewer than 4h disks may all be removed. Constant functions cause no difficulty. For each nonconstant rational argument decompose the numerator into the components parallel and perpendicular to the denominator in coefficient space. The ratio has the form B(w+U/Q), where B>0, U,Q are orthonormal real coefficient vectors through degree ℓ and w is real. Pass to limits for U,Q and an extended real limit for w. Outside at most h−1 disks of limiting denominator zeros the ratio U/Q tends to a fixed value at each marker, and each limiting value occurs at most h−1 times by independence of evaluation rows. For an affine rational function absorb B,w into the affine coefficients. These coefficients stay bounded by using two different limiting values and the bounded outputs, so pass to their limits.

For a logarithm absorb log B into the additive term. A finite limit w₀ allows discarding at most h−1 further markers where w₀+U/Q vanishes. All other selected limiting arguments are strictly positive. Use two different limiting logarithms to bound the new affine coefficients, then take limits. A limit −∞ for w is impossible by positivity. For a limit +∞ absorb log w as well and rewrite the affine function using w log(1+(U/Q)/w), which converges to the limiting rational U/Q. Again the two coefficients stay bounded. Thus on the remaining finite selection the outputs converge to an admissible exact-marker measurement (or a constant) in [0,1]. Its O(h³) runs of oscillation O(hz) have oscillation ≤exp(−n/7) for sufficiently late placements, a contradiction. Taking the union of discarded disks and common refinement of the runs proves the claim. Restriction to a subsequence never increases the number of ordered runs.

With one slot per disk and m=n, choose a generic placement ensuring general position, all radii distinct and no h points on a degree-ℓ curve. Then for every selected subset S, every list and every r≥exp(−n/7),

  M_S(r) ≥ |S|² / (C L h³).

For polylogarithmic L this is within a polylogarithm of the largest possible pair count on every subset at every polynomial scale. It obstructs the possibility of always obtaining the spacing or projective escape criteria by optimizing a common coordinate list and passing to a large subset. The same setup with many slots per disk permits arbitrary prescribed internal configurations by similarities, with the O(Lh) discarded disks then unavoidable in this argument.
