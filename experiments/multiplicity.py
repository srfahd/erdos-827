"""Maximum multiplicity of one radius on nine positive-branch points."""
from itertools import product, permutations
from collections import Counter
from cover10 import (labels, pairs, families, reduce_isomorphic, read, image, signs, conditions, possible_signs)

def cycles(f):
    graph={}
    variants={}
    for t in f:
        for i in t:
            for j in labels:
                if j in t:continue
                u=tuple(sorted((set(t)-{i})|{j}))
                variants.setdefault(u,[]).append((tuple(sorted(t+(j,))),i,j))
    for options in variants.values():
        u,i,j=options[0]
        for v,k,l in options[1:]:
            graph.setdefault(u,[]).append((v,(i,j),(k,l)))
            graph.setdefault(v,[]).append((u,(i,j),(k,l)))
    path={}
    checks=[]
    for source in graph:
        if source in path:continue
        path[source]=set()
        queue=[source]
        for u in queue:
            for v,a,b in graph[u]:
                walk=path[u]^{a,b}
                if v not in path:
                    path[v]=walk
                    queue.append(v)
                else:
                    check=walk^path[v]
                    if check:checks.append(tuple(sorted(check)))
    return sorted(set(checks),key=len)


ten=read('015 024 078 123 168 258 267 348 357 456')
positive=read('0168 0258 0267 0348 0357 0456')
negative=read('0158 0248 1238')
branches=read('0347 1256 2345')

def orders():
    types=reduce_isomorphic(families()[10])
    assert len(types)==4
    cand=set()
    for f in types:
        checks=cycles(f)
        for p in permutations(labels):
            if any(sum(p[i]>p[j] for i,j in check)%2 for check in checks):continue
            cand.add(tuple(sorted(image(t,p) for t in f)))
    rev=tuple(reversed(labels))
    remain=[f for f in cand if f<=tuple(sorted(image(t,rev) for t in f))]
    survivors=[f for f in remain if possible_signs(conditions(f,()))]
    print('Orders after parity and reversal, and after signs',len(remain),len(survivors))
    assert len(remain)==63 and survivors==[ten]
    c=conditions(ten,())
    for t in positive:assert not possible_signs(c,[-signs[t]])
    for t in negative:assert not possible_signs(c,[signs[t]])

proofs="""
M0134 M0145 2M4567 M4578 M4756 M5678 M5867 E123456 E348078 F058158 F047037 F037034 F138238 F128138 F256156 2F156126 F126125
M0134 M0145 M4567 M4756 M5678 M5867 E258078 F058158 F047037 F037034 F138238 F235245 F234235
M0312 M2367 M3467 M4567 M5678 M5867 E024078 E258015 E267357 F058158 F037034 F138238 F156256 F125126 F345245
M0134 M0145 M4567 M4756 M5678 M5867 E258078 F058158 F047037 F037034 F138238 F235245 F234235
M2367 M3467 2M4567 3M4578 M5678 M5867 E123015 E267078 E348258 E348456 F058158 F018058 F047347 2F037047 F048038 F057037 F128138 2F156126 F245235 F235234
M4567 M4578 M4756 M5678 E348168 F138238 F128138 F156126 F126125 F245345 F235245
M2367 M3467 M4567 2M4578 M5678 M5867 E267015 E348078 F058158 F018058 F047347 2F037047 F048038 F057037 F156256 F125126
M2367 M3467 M4567 2M4578 M5678 M5867 E267078 E348015 F058158 F018058 F047347 2F037047 F048038 F057037 F156256 F125126
""".strip().splitlines()

def certificates():
    assert len(proofs)==8
    for row,choices in zip(proofs,product([1,-1],repeat=3)):
        given={t:1 for t in positive}|{t:-1 for t in negative}|dict(zip(branches,choices))
        total=Counter()
        strict=False
        for word in row.split():
            mult=1
            if word[0].isdigit():
                mult=int(word[0])
                word=word[1:]
            assert mult>0
            typ=word[0]
            args=tuple(map(int,word[1:]))
            if typ=='M':
                i,j,k,l=args
                assert i<j and k<l and len(set(args))==4
                for a,b,n in [(i,k,1),(j,l,1),(i,l,-1),(j,k,-1)]:
                    total[tuple(sorted((a,b)))]+=n*mult
                strict=True
            else:
                u,v=args[:3],args[3:]
                if typ=='E':
                    assert u in ten and v in ten
                else:
                    assert typ=='F' and len(set(u)&set(v))==2
                    group=sorted(set(u)|set(v))
                    d=1 if sum(u)>sum(v) else -1
                    assert any(s==d and all(d*(x-y)>=0 for x,y in zip(group,t)) for t,s in given.items())
                    strict=True
                for t in pairs[u]:total[t]+=mult
                for t in pairs[v]:total[t]-=mult
        assert strict and not any(total.values())
from witnesses import F,q,inverse,derivative
from itertools import combinations as choose,combinations_with_replacement as repeat
def lower():
    center=(-838848363253,283552245822,-31420234263,943582121453,845228392728,395127044594,-241867354280,536208740919,-1044573039859)
    z=[F(x,10**12) for x in center]
    row=[tuple(map(int,t)) for t in '026 035 047 124 136 157 238 458 678'.split()]
    jac=[[derivative(z,t,i) for i in range(9)] for t in row]
    norm=max(sum(map(abs,r)) for r in inverse(jac))
    error=max(abs(q(z,t)-1) for t in row)
    gap=min(min(abs(a-b) for a,b in choose(z,2)),min(abs(sum(f)) for f in repeat(z,4)))
    assert norm<14 and error<F(2,10**12) and gap>F(3,1000)
    rho=F(1,10**10)
    factor=12*norm*rho
    assert norm*error+factor*rho<rho and factor<1
    print('Inverse norm, error, gap', *map(float,(norm,error,gap)))

if __name__=='__main__':
    lower()
    certificates()
    orders()
    print('Maximum multiplicity on nine labels is nine.')
