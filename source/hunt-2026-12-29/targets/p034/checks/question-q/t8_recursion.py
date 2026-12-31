# Numerical test of every step of the proof for Question Q on small sets (Z and Z^2), floating point with long tails.
import math, random, itertools
import numpy as np
from collections import defaultdict
random.seed(4)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def bes(j,x):
    from scipy.special import ive
    return ive(j,x)
def plaw(T,lam,R=22,tol=1e-19):
    # law of W_lambda: product of exp(lam(Re t-1)) = sum_j e^{-lam} I_j(lam) t^j
    r=len(T[0]); d={(0,)*r:1.0}
    for t,l in zip(T,lam):
        if l==0: continue
        I=[bes(j,l) for j in range(R+1)]; new=defaultdict(float)
        for x,c in d.items():
            for j in range(-R,R+1):
                v=I[abs(j)]*c
                if v>tol: new[tuple(a+j*b for a,b in zip(x,t))]+=v
        d=new
    return dict(d)
def qi(Q):
    r=len(Q[0]); sums={(0,)*r:1}
    for b in Q:
        new=defaultdict(int)
        for x,c in sums.items():
            for k in(-1,0,1): new[tuple(a+k*bb for a,bb in zip(x,b))]+=c
        sums=new
    return sums[(0,)*r]==1
def q_of(T):
    fam=[()]
    for t in T: fam+=[Q+(t,) for Q in fam if qi(Q+(t,))]
    return max(map(len,fam))
def maximise(T,s,it=400):
    # maximise h on |lam|=s by multiplicative updates on the gradient 1-rho(t)
    lam=np.ones(len(T))*s/len(T)
    for k in range(it):
        P=plaw(T,lam); z=P[(0,)*len(T[0])]
        gr=np.array([1-P.get(t,0)/z for t in T]); m=(lam*gr).sum()/s
        if gr.max()-m<1e-4: break
        lam=lam*np.exp(2.0*(gr-gr.max())); lam*=s/lam.sum()
    return lam,P,gr,-math.log(z)
def H(d):
    v=np.array(list(d.values())); v=v[v>0]; return float(-(v*np.log(v)).sum())
def conv(a,b):
    d=defaultdict(float)
    for x,c in a.items():
        for y,e in b.items(): d[add(x,y)]+=c*e
    return d
def reps(T0,m):
    # one representation of each element of mT_0
    r=len(next(iter(T0))); L={(0,)*r:()}
    for j in range(m):
        new={}
        for x,rp in L.items():
            for t in T0:
                y=add(x,t)
                if y not in new: new[y]=rp+(t,)
        L=new
    return L
def run(T,verbose=True):
    q=q_of(T); s=12*q
    lam,P,gr,a=maximise(T,s); z=math.exp(-a)
    assert a<=q*math.log(4*math.e*s/q)+math.log(2)+1e-9
    assert gr.max()<=a/s+2e-3 and gr.max()<=.5
    rho={x:p/z for x,p in P.items() if p/z>1e-13}
    E={x:-math.log(min(1.0,v)) for x,v in rho.items()}
    def Lf(b): return math.log(sum(v**b for v in rho.values()))
    def nf(b):
        Z=sum(v**b for v in rho.values()); return b*sum(v**b*E[x] for x,v in rho.items())/Z
    def Qb(b):
        Z=sum(v**b for v in rho.values()); return {x:v**b/Z for x,v in rho.items() if v**b/Z>1e-11}
    assert abs(Lf(1)-a)<1e-3
    for b in (2,3,4.5,6,9,13.5): assert nf(b)<=2*(Lf(b/2)-Lf(b))+1e-9
    T0=sorted({(0,)*len(T[0])}|set(T)|{tuple(-c for c in t) for t in T})
    slack=[]
    for m in (2,4,8):
        rp=reps(T0,m); N=len(rp)
        if N>400: break
        x={k:1/N for k in rp}
        for b in (2,3,4.5):
            V=Qb(b); Ixb=H(conv(x,V))-H(V)
            # (R1) with the actual law of x'
            xp=defaultdict(float); Ew=0.0
            for k,t in rp.items():
                for eta in itertools.product((0,1),repeat=m//2):
                    y=(0,)*len(k)
                    for j,e in enumerate(eta): y=add(y,t[2*j+e])
                    w=sub(k,tuple(2*c for c in y)); pr=1/N/2**(m//2)
                    xp[y]+=pr; Ew+=pr*E[w]
            V4=Qb(4*b); Ixp=H(conv(xp,V4))-H(V4)
            assert Ew<=2*m*math.log(2)+1e-9
            sharp=Ixp+b*Ew+nf(4*b)
            assert Ixb<=sharp+1e-6,(T,m,b,Ixb,sharp)
            slack.append(sharp-Ixb)
            # (R2)
            for b2 in (b/1.5,b/2):
                if b2<=1: continue
                V2=Qb(b2); I2=H(conv(x,V2))-H(V2)
                assert Ixb<=I2+Lf(b2)-Lf(b)+nf(b2)+1e-6
        # final bound (with the constants of the proof)
        assert math.log(N)<=14*a+math.log(2)+16*math.log(2)*m
    if verbose: print("T=",T,"q=",q,"a=",round(a,3),"a/q=",round(a/q,3),"min rho on T=",round(1-gr.max(),3),"min slack in (R1)",round(min(slack),4))
for T in ([(1,)],[(1,),(2,)],[(1,),(2,),(3,)],[(1,),(3,)],[(1,),(2,),(3,),(4,),(5,),(6,),(7,)],[(2,),(3,),(7,)],[(1,0),(0,1)],[(1,0),(0,1),(1,1)],[(1,0),(0,1),(1,1),(1,-1)]):
    run(T)
