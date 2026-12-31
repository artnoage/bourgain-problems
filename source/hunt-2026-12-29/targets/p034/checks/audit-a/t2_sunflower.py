# Section 4.1 executed literally: pruning, choice of X, sunflowers by the inductive proof, (4.1).
import random, math, itertools
random.seed(7)
def sunflower(fam,d):
    # fam: set of frozensets of equal size k>=1, |fam|>k!(d-1)^k ; returns list of d distinct sets & kernel
    fam=set(fam); k=len(next(iter(fam)))
    assert len(fam)>math.factorial(k)*(d-1)**k
    # maximal disjoint subfamily
    used=set(); sub=[]
    for A in fam:
        if not (A&used): sub.append(A); used|=A
    if len(sub)>=d: return sub[:d],frozenset()
    assert len(used)<=k*(d-1) and all(A&used for A in fam)
    cnt={v:sum(1 for A in fam if v in A) for v in used}
    v=max(cnt,key=cnt.get)
    assert cnt[v]>math.factorial(k-1)*(d-1)**(k-1)
    assert k>=2
    S,c=sunflower({A-{v} for A in fam if v in A},d)
    return [A|{v} for A in S],c|{v}
def run(j,d,sizes,prob):
    V=[(i,a) for i in range(j) for a in range(sizes[i])]
    H={frozenset((i,a) for i,a in enumerate(t)) for t in itertools.product(*[range(s) for s in sizes]) if random.random()<prob}
    D=math.factorial(j-1)*(d-1)**(j-1)
    if not len(H)>D*len(V): return None
    Vp=set(V); Hp=set(H); removed=0
    while True:
        deg={v:0 for v in Vp}
        for e in Hp:
            for v in e: deg[v]+=1
        low=[v for v in Vp if deg[v]<=D]
        if not low: break
        v=low[0]; kill={e for e in Hp if v in e}; assert len(kill)<=D
        removed+=len(kill); Hp-=kill; Vp.discard(v)
    assert removed<=D*len(V) and Vp and Hp
    i0=max(range(j),key=lambda i:sum(1 for v in Vp if v[0]==i))
    X=[v for v in Vp if v[0]==i0]; Y=[v for v in Vp if v[0]!=i0]
    assert X and len(Y)<=(j-1)*len(X)
    empt=0
    for x in X:
        fam={e-{x} for e in Hp if x in e}
        assert len(fam)>D and all(len(A)==j-1 and A<=set(Y) for A in fam)
        S,c=sunflower(fam,d)
        assert len(set(S))==d
        P=[A-c for A in S]
        for a,b in itertools.combinations(S,2): assert a&b==c
        for p in P: assert p and len(p)<=j-1 and not (p&c) and frozenset({x})|c|p in H
        for a,b in itertools.combinations(P,2): assert not a&b
        empt+= (not c)
    return len(H),len(V),D,len(X),len(Y),empt
ok=0;ker=0;tot=0
for t in range(400):
    j=random.choice((2,2,3,3,4)); d=random.choice((2,3,4)) if j<4 else 2
    sizes={2:[random.randint(4,30) for _ in range(2)],3:[random.randint(5,16) for _ in range(3)],4:[random.randint(3,8) for _ in range(4)]}[j]
    r=run(j,d,sizes,random.choice((.3,.6,.9,1.0)))
    if r: ok+=1; ker+=r[5]; tot+=r[3]
print("4.1 executed",ok,"times without a violated assertion; vertices x:",tot,", with empty kernel c_x:",ker)

# structured hypergraphs with forced kernels: second vertex is a function of the first
def run2(d,n,m,prob):
    global product_backup
    V=[(0,a) for a in range(n)]+[(1,a) for a in range(m)]+[(2,a) for a in range(n)]
    f=[random.randrange(m) for _ in range(n)]
    H={frozenset(((0,x),(1,f[x]),(2,y))) for x in range(n) for y in range(n) if random.random()<prob}
    j=3; D=math.factorial(j-1)*(d-1)**(j-1)
    if not len(H)>D*len(V): return None
    Vp=set(V); Hp=set(H)
    while True:
        deg={v:0 for v in Vp}
        for e in Hp:
            for v in e: deg[v]+=1
        low=[v for v in Vp if deg[v]<=D]
        if not low: break
        v=low[0]; Hp-={e for e in Hp if v in e}; Vp.discard(v)
    assert Vp and Hp
    i0=max(range(j),key=lambda i:sum(1 for v in Vp if v[0]==i))
    X=[v for v in Vp if v[0]==i0]; Y=[v for v in Vp if v[0]!=i0]
    assert X and len(Y)<=(j-1)*len(X)
    ne=0
    for x in X:
        fam={e-{x} for e in Hp if x in e}
        S,c=sunflower(fam,d)
        P=[A-c for A in S]
        assert len(set(S))==d and all(a&b==c for a,b in itertools.combinations(S,2))
        assert all(p and not(p&c) and frozenset({x})|c|p in H for p in P)
        assert all(not a&b for a,b in itertools.combinations(P,2))
        ne+=bool(c)
    return len(X),ne
ok=0;tot=0;ne=0
for t in range(200):
    r=run2(random.choice((2,3)),random.randint(20,45),random.randint(1,12),random.choice((.6,.9,1.0)))
    if r: ok+=1; tot+=r[0]; ne+=r[1]
print("structured, j=3:",ok,"runs; vertices x:",tot,", with nonempty kernel c_x:",ne)
