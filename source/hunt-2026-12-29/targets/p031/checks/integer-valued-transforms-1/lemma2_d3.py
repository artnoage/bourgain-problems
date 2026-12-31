# d=3: scaled octahedron-type bodies conv(±u,±v,±w,±(u+v+w)); shows that some shrinking is necessary and tests Lemma 2 with 2d=6.
import itertools, random
from fractions import Fraction as Fr
from scipy.optimize import linprog
import numpy as np
from lemma2 import hnf_span, member, closure
random.seed(2)
def inconv(V,p):
    # p in conv(V)? (LP feasibility; vertices integer and small)
    A=np.vstack([np.array(V,float).T, np.ones(len(V))]); b=np.append(np.array(p,float),1.0)
    r=linprog(np.zeros(len(V)),A_eq=A,b_eq=b,bounds=[(0,None)]*len(V),method="highs"); return r.status==0
# explicit example
V=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]; V+= [tuple(-a for a in v) for v in V]
inB=lambda p: inconv(V,p)
T0=closure([(1,0,0),(0,1,0),(0,0,1)],inB)
print("local group:",sorted(T0)); print("(1,1,1) in B:",inB((1,1,1)),", in T0:",(1,1,1) in T0,", in <T0>: True")
# random bodies s*conv(...), 6-fold shrinking
bad=0; nontriv=0; n=0
for trial in range(25):
    s=random.choice([6,7,8,9])
    U=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),tuple(random.randint(-1,1) for _ in range(3))]
    U=[u for u in U if any(u)]; U+=[tuple(-a for a in u) for u in U]
    W=[tuple(s*a for a in u) for u in U]
    R=range(-s,s+1); 
    # facets by brute force to get exact membership
    import itertools as it
    H=set()
    for a,b,c in it.combinations(W,3):
        a_,b_,c_=map(np.array,(a,b,c)); nrm=np.cross(b_-a_,c_-a_)
        if not nrm.any(): continue
        g=np.gcd.reduce(nrm); nrm=nrm//g; h=int(nrm@a_)
        vals=[int(nrm@np.array(w)) for w in W]
        if h<0: nrm=-nrm; h=-h; vals=[-v for v in vals]
        if h>0 and max(vals)<=h: H.add((tuple(int(t) for t in nrm),h))
    def inBf(p,f=1): return all(abs(f*sum(x*y for x,y in zip(nm,p)))<=h for nm,h in H)
    B=[p for p in it.product(R,repeat=3) if inBf(p)]
    small=[p for p in B if inBf(p,6)]
    gens=random.sample(B,2)+random.sample(small,min(1,len(small)))
    if len(B)>1200: continue
    T=closure(gens,inBf)
    if len(T)>900: 
        pass
    T0s={t for t in T if inBf(t,6)}
    K=hnf_span(list(T0s),3); KB={p for p in small if member(p,K)}
    n+=1; bad+= KB!=T0s; nontriv+= len(T0s)>1
print("random d=3 bodies:",n,"violations:",bad,"nontrivial:",nontriv)
