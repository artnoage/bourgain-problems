# Every step of the entropy recursion (elementary version, all abelian groups), floating point.
import math, random, itertools
import numpy as np
from collections import defaultdict
random.seed(8)
R=8; W=[2.0**(-k*k) for k in range(R+1)]; theta=W[0]+2*sum(W[1:])
def red(y,mod): return tuple(a%m if m else a for a,m in zip(y,mod))
def append(f,t,mod,tol=1e-22):
    new=defaultdict(float)
    for x,c in f.items():
        for k in range(-R,R+1):
            v=c*W[abs(k)]
            if v>tol: new[red(tuple(a+k*b for a,b in zip(x,t)),mod)]+=v
    return dict(new)
def H(d):
    v=np.array(list(d.values())); v=v[v>0]; return float(-(v*np.log(v)).sum())
def conv(a,b,mod):
    d=defaultdict(float)
    for x,c in a.items():
        for y,e in b.items(): d[red(tuple(i+j for i,j in zip(x,y)),mod)]+=c*e
    return d
def reps(T0,m,mod):
    L={(0,)*len(mod):()}
    for j in range(m):
        new={}
        for x,rp in L.items():
            for t in T0:
                y=red(tuple(i+j2 for i,j2 in zip(x,t)),mod)
                if y not in new: new[y]=rp+(t,)
        L=new
    return L
from t9_q import q_of
def run(T,mod):
    r=len(mod); q=q_of(T,mod); f={(0,)*r:1.0}; Y=[]
    while True:
        z=f[(0,)*r]; bad=[t for t in T if f.get(red(t,mod),0)/z<.5]
        if not bad: break
        Y.append(bad[0]); f=append(f,bad[0],mod)
    a=len(Y)*math.log(theta)-math.log(z)
    rho={x:min(1.0,v/z) for x,v in f.items() if v/z>1e-16}; E={x:-math.log(v) for x,v in rho.items()}
    Lf=lambda b: math.log(sum(v**b for v in rho.values()))
    def nf(b):
        Z=sum(v**b for v in rho.values()); return b*sum(v**b*E[x] for x,v in rho.items())/Z
    def Qb(b):
        Z=sum(v**b for v in rho.values()); return {x:v**b/Z for x,v in rho.items() if v**b/Z>1e-13}
    for b in (2,3,4.5,6,9): assert nf(b)<=2*(Lf(b/2)-Lf(b))+1e-9
    T0=sorted({(0,)*r}|{red(t,mod) for t in T}|{red(tuple(-c for c in t),mod) for t in T})
    assert len(T0)<=2*math.exp(a)+1e-6
    slack=[]; slack2=[]
    for m in (2,4,8):
        rp=reps(T0,m,mod); N=len(rp)
        if N>250: break
        for law in range(3):
            p={k:(1.0 if law==0 else random.random()**(3*law)) for k in rp}; s=sum(p.values()); x={k:v/s for k,v in p.items()}
            for b in (1.5,2,3):
                V=Qb(b); I=H(conv(x,V,mod))-H(V); xp=defaultdict(float); Ew=0.0
                for k,t in rp.items():
                    for eta in itertools.product((0,1),repeat=m//2):
                        y=(0,)*r
                        for j,e in enumerate(eta): y=red(tuple(i+j2 for i,j2 in zip(y,t[2*j+e])),mod)
                        w=red(tuple(i-2*j2 for i,j2 in zip(k,y)),mod); pr=x[k]/2**(m//2); xp[y]+=pr; Ew+=pr*E[w]
                assert Ew<=2*m*math.log(2)+1e-9
                V4=Qb(4*b); I4=H(conv(xp,V4,mod))-H(V4); rhs=I4+b*Ew+nf(4*b)
                assert I<=rhs+1e-7,(T,mod,m,b,I,rhs); slack.append(rhs-I)
                b1=1.5*b; V1=Qb(b1); I1=H(conv(x,V1,mod))-H(V1); rhs=I+Lf(b)-Lf(b1)+nf(b)
                assert I1<=rhs+1e-7; slack2.append(rhs-I1)
        assert math.log(N)<=14*a+math.log(2)+16*math.log(2)*m
    return q,a,min(slack),min(slack2)
out=[]
for it in range(60):
    mod=random.choice([(0,),(0,),(0,0),(2,),(4,),(12,),(2,2,2),(2,4),(3,3),(0,2),(0,4),(30,)]); r=len(mod)
    T=list(dict.fromkeys(tuple(random.randint(-5,5) if m==0 else random.randrange(m) for m in mod) for _ in range(random.randint(1,3))))
    if q_of(T,mod)==0: continue
    out.append(run(T,mod))
print("cases",len(out),"max a/q",round(max(o[1]/o[0] for o in out),3),"min slack (R1)",round(min(o[2] for o in out),5),"min slack (R2)",round(min(o[3] for o in out),5))
