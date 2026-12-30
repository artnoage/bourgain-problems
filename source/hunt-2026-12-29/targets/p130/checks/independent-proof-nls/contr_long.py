# long randomized test of (1.5): N(k*k') <= N(k) N(k') for sparse and heavy-tailed tuple arrays, several weights
import random, itertools, time, sys
from collections import defaultdict
random.seed(12345)
T0=time.time(); best=0; cnt=0
def weights(J):
    g={j:min(1,(random.random()**2+1e-3)*j**-random.choice([0,1,3])) for j in range(1,J+1)}
    fam=[{j:(random.random()+1e-2)*j**-random.choice([0,2,5]) for j in g} for _ in range(3)]+[g]
    return g,fam
def N(k,d,g,fam):
    b=0
    for i in range(d):
        R=defaultdict(float)
        for t,v in k.items():
            B=t[:i]+t[i+1:]; w=0
            for f in fam:
                x=1/f[t[i][0]]
                for q in B: x*=f[q[0]]
                w=max(w,x)
            R[t[i]]+=w*v
        b=max(b,max(R.values()))
        for ip in range(d):
            if ip==i: continue
            S=defaultdict(lambda: defaultdict(float))
            for t,v in k.items():
                o=tuple(t[q] for q in range(d) if q not in (i,ip)); S[o][t[i]]+=v
            tot=0
            for o,dd in S.items():
                w=1
                for q in o: w*=g[q[0]]
                tot+=w*max(dd.values())
            b=max(b,tot)
    return b
while time.time()-T0<float(sys.argv[1]):
    J=random.choice([2,3,4]); Z=[(j,s) for j in range(1,J+1) for s in (1,-1)]
    g,fam=weights(J); d1=random.choice([2,3,4]); d2=random.choice([2,3,4])
    def rnd(d):
        n=random.choice([1,3,10,60]); return {tuple(random.choice(Z) for _ in range(d)):random.random()**random.choice([1,4,10])+1e-9 for _ in range(n)}
    a=rnd(d1); b=rnd(d2); e=random.randrange(d1); f=random.randrange(d2)
    by=defaultdict(list)
    for t,v in b.items(): by[t[f]].append((t[:f]+t[f+1:],v))
    c=defaultdict(float)
    for t,v in a.items():
        z=(t[e][0],-t[e][1]); r=t[:e]+t[e+1:]
        for q,u in by[z]: c[r+q]+=v*u
    if not c: continue
    r=N(c,d1+d2-2,g,fam)/(N(a,d1,g,fam)*N(b,d2,g,fam)); best=max(best,r); cnt+=1
print('trials',cnt,'max ratio',best)
