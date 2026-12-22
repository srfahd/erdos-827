"""Regime (d) demonstration: wall H = x t + x y - 1  (y'' + y = 1/x), no algebraic solution.

Y_N = sum_{j<=N} (-1)^j (2j)! / x^(2j+1)  (truncated formal solution), L Y_N - 1/x = (-1)^N (2N+2)!/x^(2N+3).
f = Y_5 + p (label +),  g = f - h(x - x0),  h = A*C20 + B*S21 (Taylor polynomials of 1-cos, sin).
Shows: three shared points with opposite labels, no zero of u_f, u_g and no zero of f - Y_N,
g - Y_N (N=0..4) inside the triple interval; the pair is cut only by the Y_5 test or by a
window rule reaching the nearest real zero of u_g.
"""
import mpmath as mp

mp.mp.dps = 80
x0 = mp.mpf(1000)
A, B = mp.mpf('1e-25'), mp.mpf('2e-26')
p = 4 * mp.factorial(12) / x0 ** 13


def Y(N, x, der=0):
    s = mp.mpf(0)
    for j in range(N + 1):
        n = 2 * j + 1
        c = (-1) ** j * mp.factorial(2 * j)
        # d^der/dx^der of x^-n
        s += c * (-1) ** der * mp.rf(n, der) * x ** (-(n + der))
    return s


def h(t, der=0):
    s = mp.mpf(0)
    for j in range(1, 11):          # A*(1-cos) to degree 20
        n = 2 * j
        if n >= der:
            s += A * (-1) ** (j + 1) * t ** (n - der) / mp.factorial(n - der)
    for j in range(0, 11):          # B*sin to degree 21
        n = 2 * j + 1
        if n >= der:
            s += B * (-1) ** j * t ** (n - der) / mp.factorial(n - der)
    return s


f = lambda x, d=0: Y(5, x, d) + (p if d == 0 else 0)
g = lambda x, d=0: f(x, d) - h(x - x0, d)
u_f = lambda x: f(x, 2) + f(x) - 1 / x
u_g = lambda x: g(x, 2) + g(x) - 1 / x


def sign_changes(fun, lo, hi, n=4000):
    xs = [lo + (hi - lo) * mp.mpf(i) / n for i in range(n + 1)]
    out, prev = [], fun(xs[0])
    for a, b in zip(xs, xs[1:]):
        cur = fun(b)
        if prev == 0 or prev * cur < 0:
            out.append(mp.findroot(fun, (a, b), solver='anderson'))
        prev = cur
    return out


th2 = 2 * mp.pi - 2 * mp.atan(B / A)
zeros = [mp.mpf(0)] + [mp.findroot(lambda t: h(t), t0) for t0 in (th2, 2 * mp.pi)]
print('shared points t =', [mp.nstr(z, 12) for z in zeros])
lo, hi = x0 + zeros[0], x0 + zeros[2]
grid = [lo + (hi - lo) * mp.mpf(i) / 400 for i in range(401)]
print('min u_f on [x1,x3] =', mp.nstr(min(u_f(x) for x in grid), 6),
      '  max u_g on [x1,x3] =', mp.nstr(max(u_g(x) for x in grid), 6))
for N in range(0, 7):
    zf = sign_changes(lambda x: f(x) - Y(N, x), lo, hi)
    zg = sign_changes(lambda x: g(x) - Y(N, x), lo, hi)
    print(f'N={N}: zeros of f-Y_N in (x1,x3): {len(zf)};  of g-Y_N: '
          f'{[mp.nstr(z - x0, 6) for z in zg]}')
zl = sign_changes(u_g, x0 - 14, lo, 3000)
zr = sign_changes(u_g, hi, x0 + 22, 3000)
print('real zeros of u_g nearest the interval: left', [mp.nstr(z - x0, 6) for z in zl[-1:]],
      ' right', [mp.nstr(z - x0, 6) for z in zr[:1]])
print('relative variation of v=-u_g on [x1,x1+1]:',
      mp.nstr(max(abs(u_g(lo + mp.mpf(i) / 50) / u_g(lo) - 1) for i in range(51)), 6))
