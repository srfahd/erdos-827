"""Exact checks for the limiting determinant of small-models.md.
Requires SymPy 1.14.0. Does not verify the general sampling theorem.
"""
from functools import lru_cache
from itertools import product

from sympy import Poly, Rational, SparseMatrix, symbols

X, Y, Z, u = symbols("X Y Z u")


def require(ok):
    if not ok:
        raise ArithmeticError("small-model check failed")


def limiting_polynomial(f, form, expected_factor):
    # u = 1/((b+1)t). The leading u coefficient gives the t -> 0
    # polynomial up to a nonzero constant after clearing denominators.
    b = 2 * Poly(f, X, Y).total_degree() + 1
    terms = list(product(range(b), repeat=2))
    index = {powers: i for i, powers in enumerate(terms)}
    deriv = [Poly(-f.diff(x), X, Y).terms() for x in (X, Y)]

    @lru_cache(None)
    def reduce_term(i, j):
        if i < b and j < b:
            return {index[i, j]: 1}
        k = 0 if i >= b else 1
        a, c = (i-b, j) if k == 0 else (i, j-b)
        out = {}
        for (di, dj), mult in deriv[k]:
            for pos, coeff in reduce_term(a+di, c+dj).items():
                out[pos] = out.get(pos, 0) + u*mult*coeff
        return out

    matrix = SparseMatrix.zeros(len(terms))
    for row, (i, j) in enumerate(terms):
        for (a, c), mult in Poly(form, X, Y).terms():
            for col, coeff in reduce_term(i+a, j+c).items():
                matrix[row, col] += mult*coeff
    char = Poly(matrix.charpoly(Z).as_expr(), u)
    limit = Poly(char.LC(), Z)
    require(limit.degree() <= b*b)
    require(limit.rem(Poly(expected_factor, Z)).is_zero)
    print("matrix order", b*b, "degree in u", char.degree(),
          "limiting polynomial", limit.as_expr().factor())


if __name__ == "__main__":
    # A noncompact line of zeros. The perturbation picks x=y=3/2.
    limiting_polynomial((X+Y-3)**2, X, Z-Rational(3, 2))
    # Four zeros. Every value of x+y generates Q(sqrt(2),sqrt(3)).
    limiting_polynomial((X**2-2)**2 + (Y**2-3)**2, X+Y, Z**4-10*Z**2+1)
    # Strict nonvanishing x != 0 selects x=1 from x(x-1)=0.
    limiting_polynomial((X*(X-1))**2 + (Y*X-1)**2, X+Y, Z-2)

