import sympy as sp, random, cmath, math

# 1. determinant identity: det[[1,p(x1),q(x1)],[1,p(x2),q(x2)],[1,p(x3),q(x3)]]
#    = int_{x1}^{x2} int_{x2}^{x3} p'(u) p'(v) int_u^v b'(t) dt dv du,  b = q'/p'
x1,x2,x3,u,v,t = sp.symbols('x1 x2 x3 u v t', real=True)
I = sp.I
p = lambda z: z + I*z**2 + (2-I)*z**3
q = lambda z: z**2 + I*z**3 - (1+3*I)*z**4/5
det = sp.Matrix([[1,p(x1),q(x1)],[1,p(x2),q(x2)],[1,p(x3),q(x3)]]).det()
integrand = sp.diff(p(u),u)*sp.diff(q(v),v) - sp.diff(q(u),u)*sp.diff(p(v),v)   # = p'(u)p'(v)(b(v)-b(u))
val = sp.integrate(sp.integrate(integrand,(v,x2,x3)),(u,x1,x2))
print("determinant identity:", sp.simplify(sp.expand(det - val)) == 0)

# 2. sector lemma numeric: random complex functions with args in sectors of width pi/6
random.seed(1)
ok = True
for trial in range(2000):
    th1 = random.uniform(0, 2*math.pi); th2 = random.uniform(0, 2*math.pi)
    tot = 0
    for _ in range(50):
        a = cmath.rect(random.uniform(0.01,3), th1 + random.uniform(0, math.pi/6))
        b = cmath.rect(random.uniform(0.01,3), th1 + random.uniform(0, math.pi/6))
        c = cmath.rect(random.uniform(0.01,3), th2 + random.uniform(0, math.pi/6))
        tot += a*b*c
    # projection on bisector direction must be positive
    bis = cmath.rect(1, 2*th1 + th2 + math.pi/4)
    if (tot/bis).real <= 0: ok = False
print("sector sums nonzero:", ok)

# 3. second-jet lift equations
X, Y = sp.symbols('X Y')
f = sp.Function('f')(X)
F = sp.Function('F')
expr = F(X, f)
d1 = sp.diff(expr, X); d2 = sp.diff(expr, X, 2)
print("d1:", d1)
print("d2:", sp.simplify(d2))

# 4. toy: convex position <=> determinant sign for real p,q
