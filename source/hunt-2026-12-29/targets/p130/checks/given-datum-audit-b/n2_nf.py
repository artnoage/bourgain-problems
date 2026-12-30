# N2: exact rational check of the recursion in Lemma 3.3 (three sites, K=5)
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict
from math import factorial
import random
random.seed(3)
n=3; I=[Fr(1),Fr(3,7),Fr(1,11)]; v=[Fr(17,100),Fr(61,97),Fr(89,103)]
# series: dict (l,m)->(re,im)
def add(F,G,c=Fr(1)):
    H=dict(F)
    for k,(a,b) in G.items():
        x=H.get(k,(Fr(0),Fr(0))); y=(x[0]+c*a,x[1]+c*b)
        if y==(0,0): H.pop(k,None)
        else: H[k]=y
    return H
def br(F,G):   # {F,G}=sum I^{-1}(F_theta G_y - F_y G_theta)
    H=defaultdict(lambda:[Fr(0),Fr(0)])
    for (l,m),(a,b) in F.items():
        for (lp,mp),(c,d) in G.items():
            re=a*c-b*d; im=a*d+b*c
            for k in range(n):
                w=l[k]*mp[k]-m[k]*lp[k]
                if w==0: continue
                key=(tuple(l[i]+lp[i] for i in range(n)), tuple(m[i]+mp[i]-(i==k) for i in range(n)))
                f=Fr(w)/I[k]           # times i
                H[key][0]+=-f*im; H[key][1]+=f*re
    return {k:(x[0],x[1]) for k,x in H.items() if x!=[0,0]}
def ad(F,G): return br(G,F)
def e(i): return tuple(1 if j==i else 0 for j in range(n))
N0={((0,)*n,e(j)):(v[j]*I[j],Fr(0)) for j in range(n)}
# a real P_*
P={}
for l,m,c in [((1,-1,0),(1,0,0),Fr(2,5)),((0,1,-1),(0,1,0),Fr(1,3)),((0,0,0),(1,1,0),Fr(1,2)),((0,0,0),(0,0,1),Fr(3,4)),((1,-1,0),(0,0,0),Fr(1,7)),((0,2,-2),(0,0,1),Fr(-2,3))]:
    ml=tuple(-x for x in l)
    ph=(c,Fr(random.randint(-3,3),7)) if any(l) else (c,Fr(0))
    P=add(P,{(l,m):ph}); 
    if any(l): P=add(P,{(ml,m):(ph[0],-ph[1])})
K=5
def comps(p,nn):
    if nn==0:
        if p==0: yield ()
        return
    for a in range(1,p-nn+2):
        for rest in comps(p-a,nn-1): yield (a,)+rest
F={};Z={};Y={}
def nested(ps,G):
    for q in reversed(ps): G=ad(F[q],G)
    return G
for p in range(1,K+1):
    Yp={}
    for nn in range(2,p+1):
        for ps in comps(p,nn): Yp=add(Yp,nested(ps,N0),Fr(1,factorial(nn)))
    for nn in range(0,p):
        for ps in comps(p-1,nn): Yp=add(Yp,nested(ps,P),Fr(1,factorial(nn)))
    Y[p]=Yp; Z[p]={k:x for k,x in Yp.items() if not any(k[0])}
    Fp={}
    for (l,m),(a,b) in Yp.items():
        if any(l):
            d=sum(l[i]*v[i] for i in range(n)); Fp[(l,m)]=(b/d,-a/d)   # divide by i d
    F[p]=Fp
    # reality
    assert all(Fp.get((tuple(-x for x in l),m))==(a,-b) for (l,m),(a,b) in Fp.items())
    assert add(ad(Fp,N0),add(Yp,Z[p],Fr(-1)))=={}
    print("p",p,"terms Y",len(Yp),"Z",len(Z[p]))
# independent check: expand exp(ad_F)(N0+lam P) in powers of lam with F=sum lam^p F_p
def mul_ad(series):  # series: dict order->function, apply ad_F
    R={}
    for q,Fq in F.items():
        for o,G in series.items():
            if q+o<=K and G: R[q+o]=add(R.get(q+o,{}),ad(Fq,G))
    return R
tot={0:N0,1:P}; cur={0:N0,1:P}
for nn in range(1,K+1):
    cur=mul_ad(cur)
    for o,G in cur.items(): tot[o]=add(tot.get(o,{}),G,Fr(1,factorial(nn)))
for p in range(1,K+1):
    diff=add(tot[p],Z[p],Fr(-1)); print("order",p,"sum minus Z^(p) is zero:",diff=={})
