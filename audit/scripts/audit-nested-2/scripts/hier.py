from fractions import Fraction as F
import math
def hier(z0):
    # z0 = log2 S (real >= 0). Returns J, list of log2 k_i, log2 Q, and checks (6) and k^10 <= S^2
    z = F(z0); P = 0; ks = []
    while z0 - P >= 6:
        k = (z0 - P)//6  # log2 k_i = floor(log2(S/P_{i-1})/6)
        k = int(k)
        assert k >= 1
        # k_i^10 <= (S/P')^(5/3) <= S^2
        assert 10*k <= F(5,3)*(z0-P) <= 2*z0
        # failed mass exponent (log2, units of N): 2P' + Q + 10k - 3S with Q <= S
        assert 2*P + z0 + 10*k - 3*z0 <= F(P - z0, 3)
        ks.append(k); P += k
    assert 0 <= z0 - P < 6   # S/64 < Q <= S
    return len(ks), ks, P
for z0 in [6, 7, 12, 36, 100, 1000, 10**6]:
    J, ks, P = hier(z0)
    print(z0, "J =", J, " first k's:", ks[:6], " log2(S/Q) =", z0-P, " bound 6+8*bitlen:", 6+8*z0.bit_length())
# growth of J vs log log
import random
mx = 0
for z0 in range(6, 20000):
    J,_,_ = hier(z0)
    mx = max(mx, J/ math.log(z0+2))
print("max J/log(z0+2) over z0<20000:", mx)
