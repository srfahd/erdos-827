"""Tiny exact LP solver (two-phase simplex, Bland's rule, python Fractions).
maximise c.x  subject to  A x <= b,  x >= 0.   Returns (status, value, x)."""
from fractions import Fraction as F


def _pivot(T, basis, row, col):
    piv = T[row][col]
    T[row] = [v / piv for v in T[row]]
    for i in range(len(T)):
        if i != row and T[i][col] != 0:
            f = T[i][col]
            T[i] = [vi - f * vr for vi, vr in zip(T[i], T[row])]
    basis[row] = col


def _simplex(T, basis, ncols, allowed):
    # T: rows 0..m-1 constraints (last column rhs), row m objective (reduced costs, to maximise)
    m = len(T) - 1
    while True:
        col = None
        for j in range(ncols):
            if j in allowed and T[m][j] > 0:
                col = j
                break            # Bland: smallest index
        if col is None:
            return "optimal"
        best = None
        row = None
        for i in range(m):
            if T[i][col] > 0:
                ratio = T[i][-1] / T[i][col]
                if best is None or ratio < best or (ratio == best and basis[i] < basis[row]):
                    best = ratio
                    row = i
        if row is None:
            return "unbounded"
        _pivot(T, basis, row, col)


def lp_max(c, A, b):
    m = len(A)
    n = len(c)
    A = [[F(v) for v in row] for row in A]
    b = [F(v) for v in b]
    c = [F(v) for v in c]
    # columns: x (n), slacks (m), artificials (k)
    art_rows = [i for i in range(m) if b[i] < 0]
    k = len(art_rows)
    ncols = n + m + k
    T = []
    basis = []
    ai = 0
    for i in range(m):
        row = A[i] + [F(0)] * m + [F(0)] * k + [b[i]]
        row[n + i] = F(1)
        if b[i] < 0:
            row = [-v for v in row]
            row[n + m + ai] = F(1)
            basis.append(n + m + ai)
            ai += 1
        else:
            basis.append(n + i)
        T.append(row)
    if k:
        # phase 1: maximise -(sum artificials)
        obj = [F(0)] * (ncols + 1)
        for j in range(n + m, n + m + k):
            obj[j] = F(-1)
        T.append(obj)
        for i in range(m):
            if basis[i] >= n + m:
                T[m] = [o + v for o, v in zip(T[m], T[i])]
        st = _simplex(T, basis, ncols, set(range(ncols)))
        if T[m][-1] != 0:
            # objective row stores -(value); value = -T[m][-1]... sign bookkeeping below
            pass
        val = -T[m][-1]
        # with our convention reduced-cost row r_j = c_j - z_j and rhs = -z ; value z = -T[m][-1]
        if val != 0:
            return "infeasible", None, None
        # drive artificials out of the basis if possible
        for i in range(m):
            if basis[i] >= n + m:
                for j in range(n + m):
                    if T[i][j] != 0:
                        _pivot(T, basis, i, j)
                        break
        T.pop()
    # phase 2
    obj = c + [F(0)] * (m + k) + [F(0)]
    T.append(obj)
    for i in range(m):
        bj = basis[i]
        if bj < ncols and T[m][bj] != 0:
            f = T[m][bj]
            T[m] = [o - f * v for o, v in zip(T[m], T[i])]
    st = _simplex(T, basis, ncols, set(range(n + m)))
    if st == "unbounded":
        return "unbounded", None, None
    x = [F(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][-1]
    val = sum(ci * xi for ci, xi in zip(c, x))
    # verify feasibility exactly
    for i in range(m):
        assert sum(A[i][j] * x[j] for j in range(n)) <= b[i], "infeasible output"
    assert all(v >= 0 for v in x)
    return "optimal", val, x


if __name__ == "__main__":
    # self tests
    st, v, x = lp_max([3, 2], [[1, 1], [1, 0], [0, 1]], [4, 2, 3])
    assert st == "optimal" and v == 10, (st, v, x)
    st, v, x = lp_max([1, 1], [[-1, -1], [1, 2]], [-1, 4])
    assert st == "optimal" and v == 4, (st, v, x)
    st, v, x = lp_max([1], [[-1], [1]], [-3, 2])
    assert st == "infeasible"
    st, v, x = lp_max([1, 0], [[-1, 1]], [1])
    assert st == "unbounded"
    # degenerate
    st, v, x = lp_max([1, 1, 1], [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 1, 1]], [1, 1, 1, F(3, 2)])
    assert st == "optimal" and v == F(3, 2), (st, v, x)
    print("exactlp self-tests passed")
