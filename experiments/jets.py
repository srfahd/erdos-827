"""Finite exact examples illustrating the multiple-root step in scales.md.

Run with uv run --offline --with sympy==1.14.0 python -B experiments/jets.py.
"""
import sympy as sp

u,y,a,e = sp.symbols("u y a e")
base = u**2 + u + 1
B = y-base
J0 = a-u*y
samples = [
    (J0**2+B**3, 2, 3, 0),
    (J0**3+B**4*J0, 3, 4, 1),
    (J0**4+B**2*J0+B**4, 4, 2, 1),
    (J0**2*(1+a)+B**3, 2, 3, 0),
    (J0*(J0+B**2), 2, 4, 0),
]
for index, (F, r, m, derivative) in enumerate(samples,1):
    F = sp.expand(F)
    Q = sp.diff(F,a,r-1)
    def on_C(poly):
        return sp.expand(poly.subs(a,u*y).subs(y,base))
    def V(poly, x):
        return sp.expand(sp.diff(Q,a)*sp.diff(poly,x)-sp.diff(Q,x)*sp.diff(poly,a))
    assert on_C(Q)==0 and on_C(sp.diff(Q,a))!=0
    A = sp.diff(F,a,derivative)
    for _ in range(m-1):
        assert on_C(A)==0
        A = V(A,y)
    assert on_C(A)==0
    U, Y = on_C(V(A,u)), on_C(V(A,y))
    assert Y!=0 and sp.cancel(-U/Y)==sp.diff(base,u)
    print("case",index,"order",m,"slope",sp.cancel(-U/Y))
