"""Executes Steps 1 to 3 of Section 5.4 on planted examples (with sigma, tau of moderate size, since the constants of the
proof need astronomically large d). Elements are integer vectors (dict coordinate->coefficient) over a basis; H' = basis
vectors e_0..e_{d-1}, extra basis vectors x_0,x_1,.. for the translates."""
import random, itertools, math
from collections import defaultdict, Counter
rng=random.Random(7)
def V(d): return tuple(sorted((k,v) for k,v in d.items() if v))
def comb(*terms):
    r=Counter()
    for c,v in terms:
        for k,x in v: r[k]+=c*x
    return V(r)
def e(i): return ((('e',i),1),)
def x(i): return ((('x',i),1),)
def rep(h,z,k):
    """n with h=z+n.H', values in {-1,0,1}, at most k points, or None"""
    r=comb((1,h),(-1,z))
    if all(c[0]=='e' and abs(v)==1 for c,v in r) and len(r)<=k: return {c[1]:v for c,v in r}
    return None
def run(name,H,d,u,signs,signs2,k,sigma,tau):
    Hset=set(H); assert len(Hset)==len(H)
    # solutions: enumerate h-tuples, solve for h' (H' is a basis)
    T={}
    for t in itertools.permutations(H,k):
        r=comb((1,u),*[(-c,h) for c,h in zip(signs,t)])
        if len(r)==k and all(c[0]=='e' and c[1]<d for c,v in r):
            if sorted(v for c,v in r)==sorted(signs2): T[t]=r
    eta1=len(T)/len(H)**k
    print(name,'d=%d k=%d |T|/d^k=%.3f'%(d,k,eta1))
    # Step 1
    zs=[]
    for t in list(T)[:]:
        for j in range(k):
            z=comb((signs[j],u),*[(-signs[j]*signs[i],t[i]) for i in range(k) if i!=j]); zs.append(z)
    zs=list(dict.fromkeys(zs)); rng.shuffle(zs)
    U=set(); classes=[]; thr=eta1/(4*k)*len(H)
    changed=True
    for z in zs:
        D={h:rep(h,z,k) for h in H}; D={h:n for h,n in D.items() if n is not None}
        C={h:n for h,n in D.items() if h not in U}
        if len(C)>=thr: classes.append((C,z,'')); U|=set(C)
    assert len(classes)<=4*k/eta1+1e-9
    inU=sum(all(h in U for h in t) for t in T); assert inU>=0.75*len(T)-1e-9
    J=len(classes)
    # Step 2
    final=[]; stack=classes[:]; nu=math.ceil(math.log(1/tau)/sigma)
    while stack:
        C,z,hist=stack.pop()
        pop=None
        if len(C)>tau*len(H):
            cnt=Counter((g,s) for n in C.values() for g,s in n.items())
            P=sorted(p for p,c in cnt.items() if c>=sigma*len(C))
            if P: pop=P[0]
        if pop is None: final.append((C,z,hist)); continue
        g,s=pop
        yes={h:{a:b for a,b in n.items() if a!=g} for h,n in C.items() if n.get(g)==s}
        no={h:n for h,n in C.items() if n.get(g)!=s}
        stack.append((yes,comb((1,z),(s,e(g))),hist+'y'))
        if no: stack.append((no,z,hist+'n'))
    for C,z,hist in final:
        assert hist.count('y')<=k and hist.count('n')<=nu
        for h,n in C.items(): assert comb((1,z),*[(v,e(g)) for g,v in n.items()])==h
    assert sum(len(C) for C,_,_ in final)==len(U)
    # Step 3
    big=[c for c in final if len(c[0])>tau*len(H)]
    where={h:i for i,c in enumerate(big) for h in c[0]}
    dens=Counter();
    for t in T:
        if all(h in where for h in t): dens[tuple(where[h] for h in t)]+=1
    P,_=max(dens.items(),key=lambda a:a[1]/math.prod(len(big[i][0]) for i in a[0]))
    cl=[big[i] for i in P]; TP=[t for t in T if tuple(where.get(h) for h in t)==P]
    def fun(t):
        r=Counter({c[1]:v for c,v in T[t]})      # sum c'_j 1_{h'_j}
        f=Counter(r)
        for j,h in enumerate(t):
            for g,v in cl[j][0][h].items(): f[g]+=signs[j]*v
        return {g:v for g,v in f.items() if v}
    nstar=fun(TP[0]); assert all(fun(t)==nstar for t in TP)
    good=0
    for t in TP:
        S=[set(nstar)]+[set(cl[j][0][h]) for j,h in enumerate(t)]
        if all(S[1:]) and sum(map(len,S))==len(set().union(*S)):
            good+=1; assert k==len(S[0])+sum(len(s) for s in S[1:]); assert all(len(s)==1 for s in S[1:])
    firsts={}
    for t in TP: firsts[t[0]]=cl[0][0][t[0]]
    sg=Counter(list(n.values())[0] for n in firsts.values() if len(n)==1)
    print('   J=%d, final classes %d (large: %d), histories %s'%(J,len(final),len(big),sorted(set(c[2] for c in final))[:8]))
    print('   density of T in P: %.2f, good tuples %d of %d, N*=%s, translate with %s elements (sign:number)'%(len(TP)/math.prod(len(c[0]) for c in cl),good,len(TP),nstar,dict(sg)))

for d in (24,60,90):
    H=[comb((1,x(0)),(1,e(i))) for i in range(d//2)]+[comb((1,x(1)),(-1,e(i))) for i in range(d//2,d)]
    run('two halves',H,d,comb((1,x(0)),(1,x(1))),(1,1),(-1,1),2,.2,.1)
    H=[comb((1,x(0)),(1,e(i))) for i in range(d//3)]+[comb((1,x(1)),(-1,e(i))) for i in range(d//3,2*d//3)]+[x(5+i) for i in range(d-2*(d//3))]
    run('two thirds, rest fresh',H,d,comb((1,x(0)),(1,x(1))),(1,1),(-1,1),2,.2,.1)
    H=[comb((1,e((i+1)%d)),(1,e(i)),(1,x(0))) if i<d//2 else comb((1,x(1)),(1,e(i))) for i in range(d)]
    run('half path + half translate',H,d,comb((2,x(1))),(1,1),(-1,-1),2,.2,.1)
for d in (24,40):
    H=[comb((1,x(0)),(1,e(i))) for i in range(d//2)]+[comb((1,x(1)),(1,e(i))) for i in range(d//2,d)]
    run('two translates, k=3',H,d,comb((2,x(0)),(1,x(1))),(1,1,1),(-1,-1,-1),3,.2,.1)
    H=[comb((1,x(0)),(1,e(i))) for i in range(d//2)]+[comb((1,x(1)),(1,e(i)),(1,e((i+1)%d if i+1<d else d//2))) for i in range(d//2,d)]
    run('translate + path, k=3',H,d,comb((3,x(0))),(1,1,1),(-1,-1,-1),3,.2,.1)
