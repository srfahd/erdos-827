"""Light sanity checks of the parts of incidences.md Section 2 that nested.md relies on."""
import sympy as sp

x, y = sp.symbols('x y')


def Q(p):
    return (x - p[0]) ** 2 + (y - p[1]) ** 2


a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)
# unnormalised line forms
lab = (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])   # 4(y-1)-3(x-1) = 4y-3x-1
lcd = (d[0] - c[0]) * (y - c[1]) - (d[1] - c[1]) * (x - c[0])   # 2(y-5)+3x = 3x+2y-10
print('l_ab ~', sp.expand(lab), '  l_cd ~', sp.expand(lcd))
nab2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
ncd2 = (d[0] - c[0]) ** 2 + (d[1] - c[1]) ** 2
print('|a-b|^2 =', nab2, ' |c-d|^2 =', ncd2)
# F = Qa Qb lcd^2/|c-d|^2 - Qc Qd lab^2/|a-b|^2 ; clear denominators
H = sp.expand(nab2 * Q(a) * Q(b) * lcd ** 2 - ncd2 * Q(c) * Q(d) * lab ** 2)
Hnote = sp.expand(25 * Q(a) * Q(b) * (3 * x + 2 * y - 10) ** 2 - 13 * Q(c) * Q(d) * (4 * y - 3 * x - 1) ** 2)
print('matches the polynomial displayed in incidences.md:', sp.expand(H - Hnote) == 0)
print('total degree:', sp.Poly(H, x, y).total_degree())
fl = sp.factor_list(H)
print('number of irreducible factors over Q:', len(fl[1]), [sp.Poly(f, x, y).total_degree() for f, _ in fl[1]])
print('H(20,1) =', H.subs({x: 20, y: 1}), ' H_x(20,1) =', sp.diff(H, x).subs({x: 20, y: 1}))
# endpoints are singular points of F
for name, p in (('a', a), ('b', b), ('c', c), ('d', d)):
    s = {x: p[0], y: p[1]}
    print('at', name, ': H =', H.subs(s), ' grad =', (sp.diff(H, x).subs(s), sp.diff(H, y).subs(s)))
# restriction to the line ab: a + t(b-a)
t = sp.symbols('t')
restr = sp.factor(H.subs({x: a[0] + t * (b[0] - a[0]), y: a[1] + t * (b[1] - a[1])}))
print('restriction to line ab:', restr)
