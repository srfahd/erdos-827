#!/usr/bin/env bash
# Quick CPU test by default. Use "bash experiments/scan.sh cuda full" on a GPU.
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:-cpu}
size=${2:-small}
case "$mode" in
 cpu) compiler=("${CXX:-c++}" -O3 -std=c++17 -x c++) ;;
 cuda) compiler=(nvcc -O3 -std=c++17 "-arch=${CUDA_ARCH:-sm_89}") ;;
 *) echo "Choose cpu or cuda" >&2; exit 1 ;;
esac
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in scores extend grow; do
    "${compiler[@]}" "$name.cu" -o "$tmp/$name"
done
"$tmp/scores" 18 > "$tmp/small7"
"$tmp/extend" 20 < "$tmp/small7" > "$tmp/small9"
"$tmp/grow" 9 7 2 20 < "$tmp/small7" > "$tmp/check"
cmp "$tmp/small9" "$tmp/check"
python3 - "$tmp" <<'PY'
from pathlib import Path
import hashlib, sys
for file, digest, witness in (
    ("small7", "4eada2db2af0ee7bd721e28533f7103b036169032fc61a0d7f411c3269f87a0d",
     "-9 -4 0 1 5 6 10"),
    ("small9", "35756abe05afc476d929ca7ebc50c968e72ad89e14971e5e331441c694e6493a",
     "-10 -8 -3 -1 4 6 11 -15 18"),
):
    data = (Path(sys.argv[1]) / file).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest or witness.encode() not in data.splitlines():
        raise SystemExit(f"Unexpected result for {file}")
print("Small scan verified. Both witnesses present.")
PY
case "$size" in
 small) exit 0 ;;
 full) ;;
 *) echo "Choose small or full" >&2; exit 1 ;;
esac
"$tmp/scores" 64 > "$tmp/r7"
"$tmp/extend" 64 < "$tmp/r7" > "$tmp/r9"
"$tmp/grow" 8 6 1 128 < "$tmp/r7" > "$tmp/r8"
test ! -s "$tmp/r8"
"$tmp/grow" 10 7 1 128 < "$tmp/r9" > "$tmp/r10"
"$tmp/grow" 11 8 2 64 < "$tmp/r9" > "$tmp/r11"
"$tmp/grow" 12 8 1 64 < "$tmp/r11" > "$tmp/r12"
"$tmp/grow" 13 9 2 48 < "$tmp/r11" > "$tmp/r13"
for n in 7 9 10 11 12 13; do
    gzip -dc "data/labels$n.txt.gz" | cmp - "$tmp/r$n"
done
echo "Full scan matches every recorded row."
