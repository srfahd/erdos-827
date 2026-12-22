"""Cross-check the upper bound against a direct count. Standard library only."""

import argparse
import os
import subprocess as sp
import sys
from itertools import combinations_with_replacement
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SIZES = (13, 14, 15)
WITNESS = (
    0,
    1,
    6,
    10,
    21,
    23,
    24,
    36,
    43,
    45,
    51,
    58,
    61,
    62,
    71,
    79,
    80,
    91,
    92,
    102,
    105,
    108,
    112,
    115,
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table(data, sizes, width):
    rows = [list(map(int, row.split())) for row in data.splitlines()]
    require([row[0] for row in rows] == list(sizes), "unexpected sizes")
    require(all(len(row) == width for row in rows), "malformed output")
    return rows


def compare(direct, covered):
    require(direct[-1] == [16, 0], "size 16 has not been excluded")
    require([row[:2] for row in covered] == direct[:-1], "incomplete coverage")
    for t, count, orbits in covered:
        print(f"t={t}   rooted={count}   orbits={orbits}   partners=0")


def run(work, jobs, original):
    def build(name):
        binary = work / name
        sp.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-pthread",
                HERE / (name + ".cpp"),
                "-o",
                binary,
            ],
            check=True,
        )
        return binary

    require(
        len(set(WITNESS)) == 24 and all(0 <= x < 128 for x in WITNESS), "invalid points"
    )
    points = [tuple((x >> j) & 1 for j in range(7)) for x in WITNESS]
    sums = {
        tuple(a + b for a, b in zip(x, y))
        for x, y in combinations_with_replacement(points, 2)
    }
    require(len(sums) == 300, "invalid witness")
    print("24 vertices, 300 different sums.", flush=True)

    root = build("rooted")
    cover = build("cover")
    if original:
        generator = [sys.executable, HERE / "generate.py"]
        flags = ["--deduplicate"]
    else:
        generator = [build("quartets"), "--emit"]
        flags = []
    data = sp.check_output(generator)
    print(f"{len(data.splitlines())} candidate masks", flush=True)
    first = data.splitlines(keepends=True)[0]
    for invalid in [first + first, b"0000000000001fff\n", first[:12]]:
        test = sp.run([cover], input=invalid, capture_output=True, check=False)
        require(test.returncode == 1, "negative control was not rejected")
    totals = table(sp.check_output([cover, *flags], input=data), SIZES, 3)
    direct = table(sp.check_output([root, str(jobs)]), (*SIZES, 16), 2)
    compare(direct, totals)
    print("No rooted set of size 16. All counts agree. f(7) = 24.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--jobs",
        type=int,
        default=4,
        choices=range(1, 129),
        metavar="N",
        help="threads for rooted count, from 1 to 128",
    )
    parser.add_argument(
        "--original",
        action="store_true",
        help="use the original first filter with no cost cap",
    )
    options = parser.parse_args()
    with TemporaryDirectory() as directory:
        run(Path(directory), options.jobs, options.original)
