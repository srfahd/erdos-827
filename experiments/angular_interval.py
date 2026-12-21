"""Enclose both coefficients and the scalar minimum by Arb ball arithmetic.

Run with uv run --with python-flint==0.9.0 python -B experiments/angular_interval.py.
Uniqueness of the interior zero and the reduction to this scalar computation
are proved in angular-limit.md. None of the assertions relies on binary floats.
"""

from flint import arb, ctx

ctx.prec = 256


def derivative_factor(x):
    return -x.log() - (1-x)*(1+x)**3/(4*x*(1+x*x))


def constants(alpha):
    s = 2*(alpha*(1+alpha)).sqrt()/(1+2*alpha)
    entropy = (1+alpha)*(1+alpha).log() - alpha*alpha.log()
    m = entropy.exp()*(2-2*s).sqrt()
    coefficient = (6/arb(1).exp())**3
    return m, coefficient.sqrt()/(2*arb.pi().sqrt()*m**4)


if __name__ == "__main__":
    fixed_m, fixed_c = constants(arb(61176)/10**6)
    assert arb("0.30436538386589627") < fixed_c < arb("0.30436538386589628")
    print("Fixed parameter", fixed_m, fixed_c)

    left, right = arb(1)/8, arb(1)/2
    assert derivative_factor(left) < 0 < derivative_factor(right)
    for _ in range(182):
        middle = (left+right)/2
        test = derivative_factor(middle)
        if test > 0:
            right = middle
        else:
            assert test < 0
            left = middle
    assert derivative_factor(left) < 0 < derivative_factor(right)
    x = left.union(right)
    alpha = x*x/(1-x*x)
    m, c = constants(alpha)
    assert arb("1.3203718015292") < m < arb("1.3203718015293")
    assert arb("0.30436538386589633") < c < arb("0.30436538386589634")
    assert c > fixed_c
    print("Stationary root", x)
    print("Minimizing parameter", alpha)
    print("Optimal within this family", m, c)
