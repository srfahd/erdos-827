"""Replay a small symbolic intersection through threshold.decode.

The eight integer substitutions test the local sign compiler and decoder.
They bypass Hermite sampling, so the open unit ball constraint is irrelevant.
Run with the same python-flint and SymPy versions as threshold.py.
"""
from unittest.mock import patch

if __package__:
    from . import threshold as solver
else:
    import threshold as solver


def blocks(x):
    return [[(-1, 0, 1), (1, 0, 1), (0, 1, 1), (x, 1, 1)]]


def fixture(block, sign):
    """Keep four anchors and one intersection instead of a whole block."""
    for point in block:
        yield point, True
    a, b, c, d = block
    u, _ = solver.centres(a, b, (5, 2), sign)
    w, _ = solver.centres(c, d, (17, 4), sign)
    yield next(solver.intersections(u, w, sign))


def contents(table):
    return table.slots, table.blocks, table.forbidden, table.conflicts


def main():
    check = solver.cube.check
    ctx = solver.hermite.ring(1)
    x = ctx.gens()[0]
    compiler = solver.Signs()
    # Only replace slot enumeration. All geometric predicates and both
    # decoding passes go through the production functions.
    with patch.object(solver, "block_slots", fixture):
        solver.decode(blocks(x), compiler)
        check(bool(compiler.tests), "No symbolic tests compiled")
        for n in (-5, -2, -1, 0, 1, 2, 3, 7):
            # The last three variables of the ring are unused parameters.
            values = (p(n, 0, 0, 0) for p in compiler.tests)
            signs = solver.Signs(tuple((v > 0) - (v < 0) for v in values))
            replay = solver.decode(blocks(x), signs)
            direct = solver.decode(blocks(n), solver.Signs())
            check(signs.indices == compiler.indices, f"Predicate order at x={n}")
            check(contents(replay) == contents(direct), f"Table mismatch at x={n}")
            # The second chord is too long at -5 and 7, and collapses at 0.
            enabled = n not in (-5, 0, 7)
            check(len(replay.slots) == 4 + enabled, f"Wrong guard at x={n}")
            pair = replay.slots[2] | replay.slots[3]
            check((pair in replay.forbidden) == (n == 0), f"Anchor coincidence at x={n}")
    print(f"Replay passed for {len(compiler.tests)} predicates and eight substitutions, "
          "including three disabled intersections.")


if __name__ == "__main__":
    main()
