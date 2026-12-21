"""Second referee: numerical optimum gamma_r of the packing objective (93) at hierarchy levels r = 0..3
(own Nelder-Mead; pure python floats) and the corresponding coefficient (6/e)^{3/2}/(2 sqrt(pi) m^4), m = 2^(1-gamma)."""
import math, random

random.seed(5)
LOG2 = math.log(2)


def H(u):
    if u <= 0:
        return 0.0
    return ((1 + u) * math.log(1 + u) - u * math.log(u)) / LOG2


def Ainv(x):
    return (math.sqrt(1 + 4 * x) - 1) / 2


def objective(xs, ys):
    """xs (r+1 values) and ys (r values) in quadratic coordinates, strictly interlacing."""
    Gam = 0.0
    for l, xl in enumerate(xs):
        num = 1.0
        for y in ys:
            num *= (xl - y)
        den = 1.0
        for q, xq in enumerate(xs):
            if q != l:
                den *= (xl - xq)
        if den == 0.0:
            return -1e9
        Gam += num / den * 0.5 * math.sqrt(xl / (xl + 0.25))
    if not (0 < 2 * Gam < 1):
        return -1e9
    Phi = sum(H(Ainv(x)) for x in xs) - sum(H(Ainv(y)) for y in ys)
    return 0.5 * math.log(2 / (1 - 2 * Gam)) / LOG2 - Phi


def unpack(u, r):
    """u: 2r+1 reals -> gaps exp(u); order from the bottom: x_{r+1}, y_r, x_r, ..., y_1, x_1."""
    vals = []
    cur = 0.0
    for t in u:
        cur += math.exp(max(-40.0, min(8.0, t)))
        vals.append(cur)
    xs = [vals[2 * (r - i)] for i in range(r + 1)]  # x_1 ... x_{r+1}
    ys = [vals[2 * (r - i) - 1] for i in range(r)]  # y_1 ... y_r
    return xs, ys


def neg(u, r):
    xs, ys = unpack(u, r)
    return -objective(xs, ys)


def nelder_mead(f, x0, step=0.5, iters=20000, tol=1e-15):
    n = len(x0)
    simplex = [list(x0)]
    for i in range(n):
        p = list(x0)
        p[i] += step
        simplex.append(p)
    fs = [f(p) for p in simplex]
    for it in range(iters):
        order = sorted(range(n + 1), key=lambda i: fs[i])
        simplex = [simplex[i] for i in order]
        fs = [fs[i] for i in order]
        if abs(fs[-1] - fs[0]) < tol and it > 200:
            break
        cen = [sum(p[j] for p in simplex[:-1]) / n for j in range(n)]
        refl = [cen[j] + (cen[j] - simplex[-1][j]) for j in range(n)]
        fr = f(refl)
        if fr < fs[0]:
            exp_ = [cen[j] + 2 * (cen[j] - simplex[-1][j]) for j in range(n)]
            fe = f(exp_)
            if fe < fr:
                simplex[-1], fs[-1] = exp_, fe
            else:
                simplex[-1], fs[-1] = refl, fr
        elif fr < fs[-2]:
            simplex[-1], fs[-1] = refl, fr
        else:
            con = [cen[j] + 0.5 * (simplex[-1][j] - cen[j]) for j in range(n)]
            fc = f(con)
            if fc < fs[-1]:
                simplex[-1], fs[-1] = con, fc
            else:
                best = simplex[0]
                simplex = [best] + [[best[j] + 0.5 * (p[j] - best[j]) for j in range(n)] for p in simplex[1:]]
                fs = [fs[0]] + [f(p) for p in simplex[1:]]
    return simplex[0], fs[0]


lam_star = 0.5 * math.log(2 * math.pi / math.e) / LOG2
coef = lambda m: (6 / math.e) ** 1.5 / (2 * math.sqrt(math.pi) * m ** 4)
print(f'lambda* = {lam_star:.10f}; coefficient at m0 = {coef(2 ** (1 - lam_star)):.10f}')
for r in range(0, 4):
    best = None
    for trial in range(40 if r else 5):
        u0 = [random.uniform(-6, 0) for _ in range(2 * r + 1)]
        u, fv = nelder_mead(lambda u_: neg(u_, r), u0)
        u, fv = nelder_mead(lambda u_: neg(u_, r), u, step=0.05)
        if best is None or fv < best[1]:
            best = (u, fv)
    xs, ys = unpack(best[0], r)
    g = -best[1]
    m = 2 ** (1 - g)
    print(f'level r={r}: gamma_r >= {g:.10f}  (deficit {lam_star - g:.3e})  m = {m:.10f}  coefficient = {coef(m):.10f}')
    print('    a =', [round(Ainv(x), 6) for x in xs], ' b =', [round(Ainv(y), 6) for y in ys])
