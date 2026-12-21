"""
Sanity experiment (standard-world shadow of the 'two additive scales' case).
Cubic graphs, linear constant-coefficient wall  H = y'' + g*y' + b*y - l(x).
A bad triple is  f - g = T,  T = +-x(x-r)(x-1) on the normalised window [0,1],
with  w := T'' + g T' + b T = (H f) - (H g) > 0 on [0,1]  and  Hf = u > 0 > Hg = -v.
If u and v were both constant to small relative error on the window (featureless
graphs), w = u+v would be nearly constant.  We measure how constant w can be.
"""
import itertools

def w_fun(r, g, b, sign):
    # T = sign * x (x-r)(x-1) = sign*(x^3 - (1+r) x^2 + r x)
    def w(x):
        T = sign*(x**3 - (1+r)*x**2 + r*x)
        T1 = sign*(3*x**2 - 2*(1+r)*x + r)
        T2 = sign*(6*x - 2*(1+r))
        return T2 + g*T1 + b*T
    return w

N = 400
xs = [i/N for i in range(N+1)]
best = None
count_feasible = 0
for sign in (1, -1):
    for ri in range(1, 200):
        r = ri/200
        for gi in range(-400, 401):
            g = gi/8.0            # g in [-50, 50]
            # quick necessary conditions at the three zeros
            w = w_fun(r, g, 0.0, sign)
            if not (w(0) > 0 and w(r) > 0 and w(1) > 0):
                continue
            for bi in range(0, 400):
                b = bi*1.0
                wf = w_fun(r, g, b, sign)
                vals = [wf(x) for x in xs]
                mn = min(vals)
                if mn <= 0:
                    continue
                count_feasible += 1
                mx = max(vals)
                ratio = mn/mx
                if best is None or ratio > best[0]:
                    best = (ratio, sign, r, g, b, mn, mx)
print("feasible grid points:", count_feasible)
print("largest min(w)/max(w) over the window found:", best)
