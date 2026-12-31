from omega import *
rng=random.Random(5)
def randP(D,maxdeg=3,tries=4000):
    for _ in range(tries):
        x=[rnd(maxdeg,rng) for _ in range(D.d)]
        if D.name.startswith("segment"): x=[x[0],x[0]]
        if D.inP(x): return x
    raise RuntimeError(D.name)
def randGamma(D,y,tries=400):
    for _ in range(tries):
        p=[rnd(2,rng) if rng.random()<.8 else O(0) for _ in range(D.d)]
        if D.name.startswith("segment"): p=[p[0],p[0]]
        if any(q.c for q in p) and D.inGamma(y,p): return p
    return None
def add(x,p,t=1): return [a+O.of(t)*b for a,b in zip(x,p)]
for key,D in E.items():
    st=dict(pairs=0,chain=0,full=0,lem4a=0)
    for _ in range(300):
        y=randP(D); y1=randP(D)
        # independent vectors in Gamma_y ?
        vs=[]
        for _ in range(12):
            p=randGamma(D,y)
            if p is None: break
            if not vs: vs=[p]
            elif D.d==2 and len(vs)==1 and (vs[0][0]*p[1]-vs[0][1]*p[0]).c: vs.append(p)
        for v in vs:
            for n in (-7,-1,1,50): assert D.inP(add(y,v,n))
        full=(len(vs)==D.d) or (D.name.startswith("segment") and len(vs)==1)
        if not full: continue
        st["full"]+=1
        diff=add(y1,y,-1)
        # solve diff = sum t_s v_s ; use vectors with monomial determinant only
        if len(vs)==1:
            if len(vs[0][0].c)!=1: continue
            t=[diff[0].divmono(vs[0][0])]
        else:
            det=vs[0][0]*vs[1][1]-vs[0][1]*vs[1][0]
            if len(det.c)!=1: continue
            t=[(diff[0]*vs[1][1]-diff[1]*vs[1][0]).divmono(det),(vs[0][0]*diff[1]-vs[0][1]*diff[0]).divmono(det)]
        y2=y
        for s,v in zip(t,vs): y2=add(y2,v,(s*Fr(1,2)).floor())
        assert D.inP(y2) and D.leq(y,y2) and D.leq(y1,y2), (key,y,y1,y2)          # (3.4)
        for v in vs: assert D.inGamma(y2,v)
        st["pairs"]+=1
        # Lemma 4(a): h = k + (element of Gamma_y)
        h=[rnd(3,rng) for _ in range(D.d)]
        if D.name.startswith("segment"): h=[h[0],h[0]]
        if len(vs)==1: th=[h[0].divmono(vs[0][0])]
        else: th=[(h[0]*vs[1][1]-h[1]*vs[1][0]).divmono(det),(vs[0][0]*h[1]-vs[0][1]*h[0]).divmono(det)]
        p=h
        for s,v in zip(th,vs): p=add(p,v,-1*s.floor())
        assert D.inGamma(y,p); st["lem4a"]+=1
        # chain of Lemma 5(c) from z=y to z'=y2 (y ≼ y2, difference in V): test points tau of all sizes, R a power of w
        T=[(s*Fr(1,2)).floor() for s in t]; R=O({6:1}); assert all(R>x and R>-x for x in T)
        for _ in range(12):
            tau=O({k:Fr(rng.randint(0,5),1) for k in range(0,6)}) if rng.random()<.5 else R*Fr(rng.randint(0,12),12)
            if tau>R: continue
            z=y; z1=y
            for x,v in zip(T,vs):
                a=(tau*x).divmono(R).floor(); b=((tau+1)*x).divmono(R).floor()
                assert (b-a) in (O(-1),O(0),O(1)); z=add(z,v,a)
            assert D.inP(z) and D.leq(y,z),(key,z); st["chain"]+=1
            for v in vs: assert D.inGamma(z,v)
    print(f"{D.name:45s}",st)
