# plausibility tests (floating point, no proof) for arXiv:2612.48329v1
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
np.seterr(all='ignore')
from math import gamma,pi
HLS=lambda l: pi**(l/2)*gamma((1-l)/2)/gamma(1-l/2)*(gamma(1)/gamma(.5))**(1-l)  # sharp constant (1.1) of Frank-Lieb for N=1
# T2: discrete HLS step in d=1: sum_{i<=j} T_i T_j / V_ij^{2-q} <= C (sum (T_i^a/W_i^{a-q})^{1/q})^q ; sup should stay bounded for q>1, grow like log for q=1
def ratio(T,W,a,q):
    V=(T**(2-a)*W**(a-q))**(1/(2-q)); c=np.concatenate([[0],np.cumsum(V)])
    n=len(T); L=c[1:][None,:]-c[:-1][:,None]          # L[i,j]=V_i+..+V_j for i<=j
    M=np.triu(np.ones((n,n)))>0
    num=np.where(M,np.outer(T,T)/np.where(M,L,1)**(2-q),0).sum()
    return num/((T**a/W**(a-q))**(1/q)).sum()**q
print('T2 sup of the discrete ratio (local maximisation), a=1.7')
for q in (1.02,1.2,1.5,1.7):
    out=[]
    for n in (4,16,64):
        best=0
        for tr in range(4):
            x0=rng.normal(size=2*n)*2
            f=lambda x: -np.log(ratio(np.exp(x[:n]),np.exp(x[n:]),1.7,q))
            r=minimize(f,x0,method='L-BFGS-B',options=dict(maxiter=300)); best=max(best,np.exp(-r.fun))
        for p in np.linspace(.3,2,18):                  # power profiles
            i=np.arange(1,n+1.); best=max(best,ratio(i**-p,np.ones(n)*i**-p,1.7,q))
        out.append(round(best,3))
    print('  q=%.2f n=4,16,64:'%q,[float(x) for x in out],' HLS bound %.2f'%HLS(2-q))
# T3: three translated dyadic grids: margin >= r/3 for every dyadic r <= rmax
bad=0
for _ in range(20000):
    rmax=2.0**rng.integers(0,12); r=rmax/2.0**rng.integers(0,12); x=rng.uniform(-50,50)
    m=max(min((x-t)%r,r-(x-t)%r) for t in (0,rmax/3,2*rmax/3))/r; bad+= m<1/3-1e-7
print('T3 violations of the margin r/3:',bad)
# T4: disjointness of cubes of one colour, d=2, phi=|xi|^2/2 (velocity=xi, Lambda=1), C_*=3>2*sqrt2; and with C_*=0.4 (should fail sometimes)
def test(Cs,trials=60):
    viol=0;pairs=0
    for _ in range(trials):
        m=rng.integers(1,30); th=rng.uniform(0,np.pi,m); b=rng.uniform(-1,1,m); n=np.c_[np.cos(th),np.sin(th)]
        P=rng.uniform(-1,1,(400,2)); l=2.0**-9
        dist=np.min(np.abs(P@n.T-b),axis=1); e=np.floor(np.log2(np.maximum(dist/(Cs*l),1))).astype(int); r=l*2.0**e; rm=r.max()
        col={}
        for p,ri,ei in zip(P,r,e):
            t=tuple(max(range(3),key=lambda s:min((x-s*rm/3)%ri,ri-(x-s*rm/3)%ri)) for x in p)
            o=np.array(t)*rm/3; cell=tuple(np.floor((p-o)/ri).astype(int)); col.setdefault((t,ei%2),set()).add((ei,cell))
        for S in col.values():
            S=list(S)
            for i in range(len(S)):
                for j in range(i):
                    (e1,c1),(e2,c2)=S[i],S[j]
                    if e1==e2: continue
                    if e1<e2: (e1,c1),(e2,c2)=(e2,c2),(e1,c1)
                    pairs+=1; viol+= all(int(np.floor(y/2**(int(e1-e2))))==x for x,y in zip(c1,c2))
    return viol,pairs
print('T4 nested pairs of one colour: C_*=3:',test(3.0),' C_*=0.4:',test(0.4))
# T5: sampling lemma (19) and (10) on random positive data
w=0
for _ in range(3000):
    r=rng.integers(2,5);a=rng.uniform(1.01,1.99);q=rng.uniform(1.001,a);g=(q-1)/(r-1);Nz,Na=6,5
    G=[np.exp(rng.normal(size=(Na,Nz))*2) for _ in range(r)];W_=[np.exp(rng.normal(size=(Na,Nz))*2) for _ in range(r)];pr=[rng.dirichlet(np.ones(Na)) for _ in range(r)]
    W=np.max([p@x for p,x in zip(pr,W_)],axis=0); Z=[(x**(2*a)/y**(a-q))**(1/r) for x,y in zip(G,W_)]
    K=max((p@z**r).sum() for p,z in zip(pr,Z)); lhs=(np.prod([(p@x**2)**(a/r) for p,x in zip(pr,G)],axis=0)/W**(a-q)).sum()
    rhs=K**(1-g)*np.prod([p@z for p,z in zip(pr,Z)],axis=0).sum()**g; w=max(w,lhs/rhs)
print('T5 max of lhs/rhs in (19):',round(w,4))
