import json, sys, re
path = sys.argv[1]
pats = sys.argv[2:]
d = json.load(open(path))
md = d.get("markdown") or ""
print("LEN", len(md))
for pat in pats:
    for m in re.finditer(pat, md):
        s = max(0, m.start()-200); e = min(len(md), m.end()+1800)
        print("=====", pat, "@", m.start())
        print(md[s:e])
        print()
