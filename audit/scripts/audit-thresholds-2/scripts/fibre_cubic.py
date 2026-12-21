#!/usr/bin/env python3
"""Exhibit numerically a one-parameter family of quadruples (a,b,c,e), |ab|=|ce|, that all give the
SAME cubic component D_ab A_ce - D_ce A_ab (up to scale).  This shows dim B_G >= 1 for these cubics,
i.e. they belong to the class (s,j)=(6,1) and not to a 7-dimensional bounded-multiplicity class."""
import mpmath as mp
mp.mp.dps = 40

def coeffs(p):
    a1, a2, b1, b2, c1, c2, th = p
    v = (b1-a1, b2-a2)
    e1 = c1+mp.cos(th)*v[0]-mp.sin(th)*v[1]
    e2 = c2+mp.sin(th)*v[0]+mp.cos(th)*v[1]
    # cubic(x,y) = D_ab A_ce - D_ce A_ab ; get coefficients by interpolation on a 4x4 grid (exact for degree<=3)
    def val(x, y):
        Dab = (a1-x)*(b1-x)+(a2-y)*(b2-y)
        Dce = (c1-x)*(e1-x)+(c2-y)*(e2-y)
        Aab = (b1-a1)*(y-a2)-(b2-a2)*(x-a1)
        Ace = (e1-c1)*(y-c2)-(e2-c2)*(x-c1)
        return Dab*Ace-Dce*Aab
    mons = [(i, j) for i in range(4) for j in range(4-i)]
    pts = [(mp.mpf(i)/3-mp.mpf(1)/2, mp.mpf(j)/2+mp.mpf(1)/7) for i in range(5) for j in range(5)]
    M = mp.matrix([[x**i*y**j for (i, j) in mons] for (x, y) in pts])
    rhs = mp.matrix([val(x, y) for (x, y) in pts])
    sol = mp.lu_solve(M, rhs)   # least squares (overdetermined, consistent)
    return [sol[k] for k in range(len(mons))], (e1, e2)

def normalized(p):
    c, e = coeffs(p)
    n = mp.sqrt(sum(x*x for x in c))
    s = 1 if c[-1] > 0 else -1
    return [s*x/n for x in c], e

p0 = [mp.mpf(1)/3, mp.mpf(-2)/5, mp.mpf(7)/4, mp.mpf(3)/2, mp.mpf(-5)/3, mp.mpf(2)/7, mp.mpf(3)/5]
c0, e0 = normalized(p0)

def resid(p):
    c, _ = normalized(p)
    return [c[k]-c0[k] for k in range(10)]

def jac(p, h=mp.mpf(10)**(-15)):
    J = mp.matrix(10, 7)
    for j in range(7):
        pp = list(p); pp[j] += h
        pm = list(p); pm[j] -= h
        rp, rm = resid(pp), resid(pm)
        for i in range(10):
            J[i, j] = (rp[i]-rm[i])/(2*h)
    return J

J0 = jac(p0)
U, S, V = mp.svd_r(J0)
print("singular values of d(normalised cubic)/d(params) at p0:", [mp.nstr(s, 6) for s in S])
kernel = [V[6, j] for j in range(7)]      # right singular vector of the smallest singular value
# continuation along the fibre
p = list(p0)
step = mp.mpf(1)/50
direction = kernel
for it in range(25):
    # predictor
    q = [p[j]+step*direction[j] for j in range(7)]
    # corrector: Gauss-Newton on resid=0 with the constraint of moving orthogonally to direction
    for nit in range(30):
        r = resid(q)
        J = jac(q)
        A = mp.matrix(11, 7)
        bvec = mp.matrix(11, 1)
        for i in range(10):
            for j in range(7):
                A[i, j] = J[i, j]
            bvec[i] = -r[i]
        for j in range(7):
            A[10, j] = direction[j]
        bvec[10] = 0
        dq = mp.lu_solve(A, bvec)
        q = [q[j]+dq[j] for j in range(7)]
        if max(abs(dq[j]) for j in range(7)) < mp.mpf(10)**(-30):
            break
    newdir = [q[j]-p[j] for j in range(7)]
    nn = mp.sqrt(sum(x*x for x in newdir))
    direction = [x/nn for x in newdir]
    p = q
    if it % 6 == 5:
        r = resid(p)
        print("step", it+1, " max residual", mp.nstr(max(abs(x) for x in r), 5),
              " distance from p0", mp.nstr(mp.sqrt(sum((p[j]-p0[j])**2 for j in range(7))), 6),
              " a=", mp.nstr(p[0], 8), mp.nstr(p[1], 8), " b=", mp.nstr(p[2], 8), mp.nstr(p[3], 8))
