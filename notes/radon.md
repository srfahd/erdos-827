# Radon concentration for triples of clusters

**Exploratory notes.** Outside the submitted results. These arguments have not had full independent review.

All transforms below are one-dimensional Fourier transforms or Fourier transforms on the plane, with the convention exp(-2πi x·ξ).

Let m planar clusters each lie in a disk of radius δ around a marker, all markers in the unit ball. Write μ for their uniform probability, counting multiplicity. Suppose for some constants 1<d≤2, C≥1

  μ(B(x,r))≤C r^d for all x and δ≤r≤1.

For every fixed 0<b<1 there is an exceptional set of at most O(m³ δ^c) ordered triples of cluster indices, c=c(b,d)>0, such that at **every** radius R the number of remaining triples supporting R is ≤m³ δ^b. The same exceptional set and bound work for any radii witnessed by arbitrary choices of points in the indicated disks, provided the three points form a nondegenerate triangle.

Proof. Choose κ=(1−b)/4, ε=κ(d−1)/24, η=δ^ε, h=10δ η^(-2), N=δ^(−κ). Work for small δ. Discard triples for which either of the last two markers is within η of the first, costing O(m³ η^d). Fix a first marker a. Invert all remaining markers z about a by B(z)=(z−a)/|z−a|² and call the pushforward of the restricted μ measure ν. Its mass is ≤1, support in the 1/η disk. It still satisfies ν(B(y,r))≲r^d for r≥δ: between original markers inversion expands all distances by at least 1/4, using |B(z)−B(w)|=|z−w|/(|z−a||w−a|).

Let t=(2R)^(-1). For a triangle on the three disks, invert about its actual first vertex. Its circle becomes a line at signed offset t in some direction ω, since the circle equation about the first vertex is |x|²=2v·x with |v|=R. The inverted other two vertices differ from their inverted markers by at most 4δ/η², again by the inversion identity. Take the nearest point t_j in hℤ to t. Thus each inverted marker is in the strip |ω·x−t_j|≤h. Call a pair admissible at j if some unit ω satisfies this for both. Let p_j be the ν×ν probability of such pairs (subprobability). We can alternatively count as admissible pairs with errors ≤2h.

Take a nonnegative Schwartz function φ on ℝ, ≥1 on [−4,4], with Fourier support in [−1/4,1/4] by squaring and dilating a real Schwartz function with smooth compact Fourier support and nonzero value at zero. Put

  L(ω,t)=∫ h^(-1) φ((t−ω·x)/h) dν(x).

For an admissible pair the two kernels at t_j are both ≥1/h for all directions within angular distance ηh of the witness. Integrating gives

  p_j ≲ (h/η) ∫ L(ω,t_j)² dω.

Split L into low and high frequencies in t, at |τ|=N, with the low part bounded pointwise by O(N) from the Fourier formula
  L̂(ω,τ)=φ̂(hτ) ν̂(τω).
Therefore p_j≤O((h/η)N²)+O((h/η)∫ |L_hi(ω,t_j)|²dω). The first term is O(δ^(1−3ε−2κ))=o(δ^b). At all heavy indices p_j≥δ^b absorb it. Since L_hi is bandlimited in [−1/(4h),1/(4h)], Parseval for Fourier series on [−1/(2h),1/(2h)] gives h ∑_j |L_hi(ω,t_j)|²=∫ |L_hi(ω,t)|²dt. By polar coordinates

  ∑_{heavy j} p_j ≲ η^(-1) ∫_{N≤|ξ|≤1/(4h)} |ν̂(ξ)|² |ξ|^(-1) dξ ≲ η^(-1) N^(1−d).

The last step follows by dyadic summation using ∫_{|ξ|≤T}|ν̂|²≲T^(2−d) for 1≤T≤1/δ. Indeed majorize the ball by a constant times exp(−π|ξ/T|²) and use the Fourier transform of the Gaussian, then sum the Frostman bound over shells of scale 1/T.

Discard all triples with first index a and last two forming an admissible pair at any heavy j. The union bound and summation over a show the cost is O(m³(η^d+η^(-1)N^(1−d))). For every R, remaining pair counts at its nearest j are ≤m²δ^b for each a. This proves the claim with c=εd.

Variant. If each cluster has at most s points, m s≈n, δ=m^(−1/d), and 1<d<205/122, choose b strictly between (122/205)d and 1. Then good triples at any R cost at most m^(3−b/d) times the total within-triple energy by Cauchy–Schwarz. If that sum is ≲m^(3−90/205)s^e with e=6−212/205, this saves a power of m as 6−(90/205)−b/d<e. The bad triples support only O(n³ δ^c) individual triangles and therefore admit a power energy saving via the sparse-triangle lemma for n^θ≤m. No lower bound on cluster size, spacing of individual points, marker gaps among radii, angular separation or general position of the markers is needed in this argument.
