from mpmath import mp, mpf, pi, e, sqrt, exp, log, findroot, diff, gamma
import sympy as sp
mp.dps = 40
m0 = sqrt(2*e/pi)
c1 = (6/e)**mpf(1.5)/(2*sqrt(pi)*m0**4)
c2 = (6*pi/e)**mpf(1.5)/(8*e**2)
print("m0 =", m0)
print("const form1 =", c1)
print("const form2 =", c2)
# optimise r^4 Phi(m r)/4 over r
Phi = lambda t: exp(-t**2/8)/(sqrt(2*pi)*t)
def val(r, m): return r**4*Phi(m*r)/4
for m, name in [(m0, 'm0 (TA limit)'), (sqrt(2), 'sqrt2 (ball*ball)'), (e/2, 'e/2 (frequency.md)'), (mpf(2)**(1-mpf('0.59905576')), 'KL exponent 0.59905576')]:
    r = sqrt(12)/m
    # check stationarity numerically
    d = diff(lambda x: val(x, m), r)
    print(name, " m=", m, " r*=", r, " val=", val(r, m), " dval/dr=", d, " closed form=", (6/e)**mpf(1.5)/(2*sqrt(pi)*m**4))
# symbolic check of the closed forms
r, m = sp.symbols('r m', positive=True)
expr = r**4*sp.exp(-(m*r)**2/8)/(sp.sqrt(2*sp.pi)*m*r)/4
rs = sp.solve(sp.diff(expr, r), r)
print("critical r:", rs)
vs = sp.simplify(expr.subs(r, sp.sqrt(12)/m))
print("value at r=sqrt(12)/m:", vs, " ; minus claimed:", sp.simplify(vs - (6/sp.E)**sp.Rational(3,2)/(2*sp.sqrt(sp.pi)*m**4)))
print("with m0:", sp.simplify(vs.subs(m, sp.sqrt(2*sp.E/sp.pi)) - (6*sp.pi/sp.E)**sp.Rational(3,2)/(8*sp.E**2)))
# radial.md and frequency.md constants
print("radial.md const (6/e)^{3/2}/(8 sqrt pi) =", (6/e)**mpf(1.5)/(8*sqrt(pi)))
print("frequency.md const 64/e^4 * that =", 64/e**4*(6/e)**mpf(1.5)/(8*sqrt(pi)))
print("lambda* = 1/2 log2(2pi/e) =", log(2*pi/e, 2)/2, " 2/m0 = ", 2/m0, " log2(2/m0)=", log(2/m0, 2))
