"""Optional producer for the untrusted list of candidate slices."""

import os
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "experiments/cubes67.cpp").read_text()
# Keep the original program unchanged. Work on a private copy, lifting
# all weight restrictions and recording masks before the partner search.
for old, new in [
    ("9,10,11,12,16,15,14,13", "15,14,13"),
    ("t==13?35:(t<=12?(10*t-82)/3:1000)", "1000"),
    ("require(3*cost>=10*t-81);", ""),
    ("require(!compatible_slice(s));", 'std::printf("%016llx\\n",s);'),
    ('std::printf("size ', 'std::fprintf(stderr,"size '),
]:
    if src.count(old) != 1:
        raise ValueError(f"Unrecognized generator source: {old}")
    src = src.replace(old, new)
with TemporaryDirectory() as work:
    path = Path(work)
    code = path / "produce.cpp"
    code.write_text(src)
    binary = path / "produce"
    sp.run(
        [os.environ.get("CXX", "c++"), "-std=c++17", "-O3", code, "-o", binary],
        check=True,
    )
    sp.run([binary], check=True)
