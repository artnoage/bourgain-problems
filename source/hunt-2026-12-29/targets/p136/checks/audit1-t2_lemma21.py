# test of the algorithm of Lemma 2.1, with vectors of R_K that reach outside [-L,L]
import itertools, random, numpy as np, math
from fractions import Fraction
def RK_vectors(K,box):
    # all k = sum e_m - sum e_n, d<=K/2, entries in [-box,box], with equal power sums 0,1,2
    from collections import defaultdict
    vecs=set()
    for d in range(1,K//2+1):
        D=defaultdict(list)
        for c in itertools.combinations_with_replacement(range(-box,box+1),d):
            D[(sum(c),sum(x*x for x in c))].append(c)
        for key,lst in D.items():
            for a in lst:
                for b in lst:
                    if a==b: continue
                    k=defaultdict(int)
                    for x in a:k[x]-=1
                    for x in b:k[x]+=1
                    t=tuple(sorted((x,c) for x,c in k.items() if c))
                    if t: vecs.add(t)
    return vecs
random.seed(1)
def run(K,L,box,trials,r0fac):
    R=RK_vectors(K,box)
    rest=set()
    for t in R:
        k=[0]*(2*L+1)
        for x,c in t:
            if abs(x)<=L: k[x+L]=c
        if any(k): rest.add(tuple(k))
    rest=np.array(sorted(rest),dtype=float)
    A=math.sqrt(5)*K
    maxsteps=0;worst=0
    for _ in range(trials):
        J=np.array([random.random()*math.exp(-0.7*abs(n)) for n in range(-L,L+1)])
        r0=r0fac*random.random(); r=r0
        Ji=J.copy(); S=[]; steps=0; hist=[]
        while True:
            val=rest@Ji
            bad=np.where((np.abs(val)>1e-11)&(np.abs(val)<=2*K*r))[0]
            if len(bad)==0: break
            k=rest[random.choice(list(bad))]
            kk=k.copy()
            for _ in range(2):
                for s in S: kk-= (kk@s)/(s@s)*s
            d=np.linalg.norm(kk); assert d>1e-9
            assert abs(kk@Ji-k@Ji)<1e-9
            Jn=Ji-(kk@Ji)/(d*d)*kk
            assert np.linalg.norm(Jn-Ji)<=2*K*r/d+1e-12
            r=r*math.sqrt(1+4*K*K/d/d); S.append(kk); Ji=Jn; steps+=1; hist.append(d)
            assert np.linalg.norm(J-Ji)<=r+1e-9
        assert steps<=2*L+1
        assert r<=A**(2*L+1)*r0*(1+1e-9)
        assert np.prod(hist)>=1-1e-6 if hist else True
        assert np.linalg.norm(Ji)<=np.linalg.norm(J)+1e-9
        maxsteps=max(maxsteps,steps); worst=max(worst, math.log(r/r0)/math.log(A) if steps else 0)
    print(f'K={K} L={L} box={box}: #restrictions={len(rest)}, max steps={maxsteps}/{2*L+1}, max log_A(r/r0)={worst:.2f}')
run(6,2,8,300,1e-3); run(6,3,8,300,1e-3); run(6,4,9,200,1e-4); run(8,3,7,200,1e-4); run(6,2,8,200,1e-1)
