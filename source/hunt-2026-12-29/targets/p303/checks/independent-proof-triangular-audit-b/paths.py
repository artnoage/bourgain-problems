# Program of the author of the proof, in double precision. The text of the proof does not use it (it uses paths_mp.py, with 60 digits).
# It reports false failures: 174 of 200 paths for type B and 179 of 200 for type C with e1<1. They are rounding errors close to the end point r*;
# c17_double_vs_mp.py shows that all these paths pass with 50 digits. Run: PYTHONPATH=../../code/independent-proof-triangular python3 paths.py
# follow the paths of section 6 for random parameters and check that the type never changes and S>0
import numpy as np
from chambers import *
from collections import Counter
rng=np.random.default_rng(11)
def fromcusp(l,s1,s2):
    s0=s1*s2/(s1+s2); return np.sqrt(l*l+np.array([s0,s1,s2])**2)
def bounds(T,r):
    t,bm,b1,b2,b3=bs(r)
    return {'I':(0,bm),'A':(0,None if b1 is None else min(b1,b2)),'B':(b1,b2),'C<':(None if b1 is None else max(b1,b2),b3),'C>':(None if b1 is None else max(b1,b2),b3),'D':(b2,b1),'E':(b3,bm)}[T]
Vf=lambda s1,s2:(s1*s1+s1*s2+s2*s2)/(s1+s2)
star=np.array([1/3,2/3,2/3])
def toolT(x,xs,N,ts):
    out=[]; nx=N(x)
    for t in ts:
        y=(1-t)*x+t*xs; nu=(1-t)*nx+t; out.append(nu*y/N(y))
    return out
ts=np.concatenate([np.linspace(0,0.95,40),1-np.logspace(-1.4,-5,20)])
bad=Counter(); done=Counter(); endd=Counter()
while min([done[k] for k in ('I','A','B','C<','C>','D','E')])<60:
    if rng.random()<0.5: r=np.sort(rng.uniform(0,1,3))
    else:
        l,s1,s2=rng.uniform(0,.6),*np.sort(rng.uniform(0,1,2)); r=fromcusp(l,s1,s2)
    if r[1]+r[2]>=1+r[0] or r[2]>=1: continue
    t,bm,*_=bs(r); b=rng.uniform(0,bm); T=typ(r,b)
    if T is None or T=='wall' or done[T]>=200: continue
    lo,hi=bounds(T,r); u=(b-lo)/(hi-lo)
    path=[]
    if T=='I': path=toolT(r,star,lambda r:r[1]+r[2]-r[0],ts)
    else:
        c=np.array(cusp(r)); cs=np.array([0,2/3,2/3])
        rr=lambda c:fromcusp(*c); vM=lambda r:inv(r)[1]/(2*inv(r)[2]); se1=lambda c:np.sqrt(inv(rr(c))[0])
        if T=='A': pc=toolT(c,cs,lambda c:max(rr(c)[1]+rr(c)[2]-rr(c)[0],vM(rr(c))),ts)
        elif T=='E': pc=toolT(c,cs,lambda c:np.sqrt(Vf(c[1],c[2])**2+9*c[0]**2),ts)
        elif T=='C<': pc=toolT(c,cs,se1,ts)
        elif T=='B':
            f=min(1,0.99/se1(c)); pre=[c*(1+(f-1)*t) for t in np.linspace(0,1,30)]; pc=pre+toolT(pre[-1],cs,se1,ts)
        elif T=='C>':
            y=c[0]**2/(1-Vf(c[1],c[2])**2); ss=toolT(c[1:],cs[1:],lambda s:Vf(*s),ts)
            pc=[np.array([np.sqrt((1-Vf(*s)**2)*y),*s]) for s in ss]
        elif T=='D':
            t1=1/np.sqrt(Vf(c[1],c[2])**2+c[0]**2); pre=[c*(1+(t1-1)*t) for t in np.linspace(0,1-1e-9,40)]
            ss=toolT(pre[-1][1:],cs[1:],lambda s:Vf(*s),ts); pc=pre+[np.array([np.sqrt(1-Vf(*s)**2)*(1-1e-9),*s]) for s in ss]
        path=[rr(c) for c in pc]
    okp=True
    for rt in path:
        lo,hi=bounds(T,rt); bt=lo+u*(hi-lo)
        if not(hi>lo) : okp=False; break
        tt=typ(rt,bt)
        if tt!=T and np.linalg.norm(rt-star)>1e-3: okp=False; break
    done[T]+=1; bad[T]+= (not okp); endd[T]=max(endd[T],np.linalg.norm(path[-1]-star)+bt)
print('paths',dict(done)); print('failures',dict(bad)); print('max distance of the end from (r*,0)',{k:round(float(v),5) for k,v in endd.items()})
