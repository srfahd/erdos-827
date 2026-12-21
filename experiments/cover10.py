"""Finite tests for up to ten tie equations on nine labels. Uses only Python."""
from itertools import combinations as choose, permutations
from collections import Counter
from nine import labels, pairs, triples, inside, relabel

def read(words):
    return tuple(tuple(map(int,word)) for word in words.split())

prism = read('012 035 047 068 137 146 158 234 256 278')
grid = (read('038 046 057 137 148 156 236 247 258'),read('012 345 678'))
split = (read('025 037 124 136 478 568'),read('018 046 157 238 267 345'))
ordered = (read('015 024 078 123 168 267 348 357 456'),read('036 147 258'))
all_sets = set(triples)
all_fours = list(choose(labels,4))

def families():
    level = {((0,1,2),)}
    levels = {}
    for h in range(2,12):
        next_level = set()
        for f in level:
            used = set().union(*(pairs[t] for t in f))
            for t in triples:
                if used.isdisjoint(pairs[t]):
                    next_level.add(relabel(f+(t,)))
        level = next_level
        levels[h] = sorted(level)
    return levels

def misses(f):
    once = twice = 0
    for t in f:
        twice |= once & inside[t]
        once |= inside[t]
    return frozenset(t for i,t in enumerate(triples) if not twice >> i & 1)

def image(t,p):
    return tuple(sorted(p[x] for x in t))

def embeddings(source, target):
    """All permutations p carrying each triple in source into target."""
    if len(source)>len(target):return
    rows=[]
    def count(f):
        return Counter(s for t in f for k in (1,2,3) for s in choose(t,k))
    have,need = count(target),count(source)
    order = sorted(labels,key=lambda i:-need[i,])
    assigned = {}
    for j in order:
        rows.append([(t,need[t]) for t in need if j in t and set(t)<=(set(assigned)|{j})])
        assigned[j]=None
    assigned.clear()
    def visit(k):
        if k==9:
            yield tuple(assigned[i] for i in labels)
            return
        i = order[k]
        for j in labels:
            if j in assigned.values():continue
            assigned[i]=j
            if all(have[image(t,assigned)]>=d for t,d in rows[k]):
                yield from visit(k+1)
            del assigned[i]
    yield from visit(0)

def same(f,g):
    return next(embeddings(f,g),None) is not None

def reduce_isomorphic(families):
    result=[]
    hist={}
    for f in families:
        key=tuple(sorted(Counter(i for t in f for i in t).values()))
        if not any(same(f,g) for g in hist.get(key,[])):
            hist.setdefault(key,[]).append(f)
            result.append(f)
    return result

def double_tests():
    levels=families()
    maximum={h:max(84-len(misses(f)) for f in row) for h,row in levels.items()}
    assert list(maximum.values())==[4,12,24,31,43,56,67,81,83,82]
    def possible(cost=10,largest=11,amount=84):
        if amount<=0:
            yield ()
        for h in range(2,min(largest,cost+1)+1):
            for rest in possible(cost-h+1,h,amount-maximum[h]):
                yield (h,)+rest
    todo=set(possible())
    assert todo=={(10,2),(9,3),(8,4),(7,5),(6,6),(9,2),(9,2,2),(7,4,2)}
    # Single additional ties have support of size at least five.
    residuals=[frozenset(choose(t,3)) for t in all_fours]
    for f in levels[9]:
        m=misses(f)
        if len(m)<=8:
            assert all(not m<=r|s for r in residuals for s in residuals)
    for f in levels[10]:
        m=misses(f)
        if any(m<=r for r in residuals):
            assert same(f,prism)
    # The only option of sizes 7,4,2 would use all separate maxima.
    for f in levels[7]:
        if len(misses(f))!=28:continue
        for g in levels[4]:
            if len(misses(g))!=60:continue
            for r in residuals:
                src=misses(f)-r
                assert not next(embeddings(src,all_sets-misses(g)),None)
    answers={(9,3):grid,(6,6):split}
    for size in [(9,3),(8,4),(7,5),(6,6)]:
        h,k=size
        L=reduce_isomorphic(f for f in levels[h] if len(misses(f))<=maximum[k])
        R=reduce_isomorphic(g for g in levels[k] if len(misses(g))<=maximum[h])
        print('Checking',size,'types',len(L),len(R),flush=True)
        for f in L:
            for g in R:
                for p in embeddings(misses(f),all_sets-misses(g)):
                    a=set(image(t,p) for t in f)
                    if a.intersection(g):continue
                    assert size in answers
                    x,y=answers[size]
                    assert any({image(t,r) for t in g}==set(y) for r in embeddings(a,x))


def representatives(f,g):
    # Both examples act transitively on the nine labels. To avoid relying on
    # symmetry, take all permutations and identify only exact duplicates.
    def key(p):
        return tuple(sorted(image(t,p) for t in f)),tuple(sorted(image(t,p) for t in g))
    all_orders={key(p) for p in permutations(labels)}
    rev=tuple(reversed(labels))
    for a,b in sorted(all_orders):
        if (a,b)<=(tuple(sorted(image(t,rev) for t in a)),tuple(sorted(image(t,rev) for t in b))):
            yield a,b

signs={t:i+1 for i,t in enumerate(all_fours)}
monotone=[(-i,signs[t[:k]+(x+1,)+t[k+1:]]) for t,i in signs.items()
          for k,x in enumerate(t) if x<8 and x+1 not in t]

def conditions(a,b,strong=False):
    clauses=monotone[:]
    for f in (a,b):
        # q[u] is true when score(u) exceeds the common score of f.
        q={}
        for t in f:
            for i in t:
                for j in labels:
                    if j in t:continue
                    u=tuple(sorted((set(t)-{i})|{j}))
                    lit=signs[tuple(sorted(t+(j,)))]*(1 if i<j else -1)
                    if u in q:
                        clauses.extend([(-lit,q[u]),(lit,-q[u])])
                    q[u]=lit
        if strong:
            for t,p in signs.items():
                for i,j in choose(t,2):
                    u=tuple(x for x in t if x!=j)
                    v=tuple(x for x in t if x!=i)
                    if u in q and v in q:
                        clauses.extend([(-p,-q[u],q[v]),(p,q[u],-q[v])])
    return clauses

def possible_signs(clauses,assigned=()):
    # Unit propagation followed by exhaustive binary branching.
    seen=set(assigned)
    while True:
        old=len(seen)
        todo=[]
        for c in clauses:
            if any(x in seen for x in c):continue
            u=[x for x in c if -x not in seen]
            if not u:return False
            if len(u)==1:seen.add(u[0])
            else:todo.append(u)
        if not todo:return True
        clauses=todo
        if len(seen)==old:break
    x=min(todo,key=len)[0]
    return possible_signs(todo,seen|{x}) or possible_signs(todo,seen|{-x})

def order_tests():
    for fam,expected in [(grid,[ordered]),(split,[])]:
        initial=list(representatives(*fam))
        possible=[(a,b) for a,b in initial if possible_signs(conditions(a,b))]
        strong=[(a,b) for a,b in possible if possible_signs(conditions(a,b,True))]
        print(len(initial),len(possible),len(strong),flush=True)
        assert (len(initial),len(possible)) == ((1696,1) if fam==grid else (2544,2))
        if fam==split:
            assert all(not possible_signs(conditions(a,b),[-signs[2,3,5,7]]) for a,b in possible)
        assert strong==expected
    c=conditions(*ordered,True)
    for t in [(0,1,6,8),(0,2,6,7),(0,3,4,8),(0,3,5,7),(0,4,5,6)]:
        assert not possible_signs(c,[-signs[t]])
    assert not possible_signs(c,[signs[1,2,5,8]])

def certificate():
    # Expand the identity yielding twice the pair difference w34-w08.
    total=Counter()
    def edge(i,j,d):
        total[tuple(sorted((i,j)))]+=d
    def score(t,d):
        for i,j in pairs[t]:edge(i,j,d)
    for word,d in [('057 047',1),('128 127',1),('157 147',1),('258 248',2),
                   ('024 357',1),('267 168',1),('348 015',1),('348 078',1),('147 258',2)]:
        u,v=read(word)
        score(u,d);score(v,-d)
    for i,j,k,l in [(0,1,7,8),(0,4,1,2),(1,2,6,8),(3,6,7,8),(3,7,5,8)]:
        edge(i,k,1);edge(j,l,1);edge(i,l,-1);edge(j,k,-1)
    assert total==Counter({(3,4):2,(0,8):-2})


if __name__=='__main__':
    double_tests()
    order_tests()
    certificate()
    print('All checks passed for tie cost at most ten.')
