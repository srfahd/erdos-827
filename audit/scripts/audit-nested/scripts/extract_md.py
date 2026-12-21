import json, sys
src, dst = sys.argv[1], sys.argv[2]
with open(src, 'r', encoding='utf-8') as f:
    data = json.load(f)
md = data.get('markdown', '')
with open(dst, 'w', encoding='utf-8') as f:
    f.write(md)
print(len(md), 'chars written')
