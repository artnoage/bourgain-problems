# Lemma 3.2 with several phases: total number of disjoint intervals of loss >= T over separated phases, bound 2J.
import numpy as np
om=(np.sqrt(5)-1)/2
rng=np.random.default_rng(7)
def lyap(v,e,n=400000,x=0.1234):
    # Lyapunov exponent at real energy e (many starting phases in parallel, renormalised)
    X=rng.random(200); a=np.ones(200); b=np.zeros(200); s=np.zeros(200); m=4000
    for k in range(m):
        a,b=(e-v(X+k*om))*a-b,a
        r=np.sqrt(a*a+b*b); s+=np.log(r); a/=r; b/=r
    return s.mean()/m
def intervals(v,x,e,L,M,T):
    # greedy: number of disjoint intervals in [-M,M] with loss >= T  (loss = |B|L - log||M_B||)
    cnt=0; start=-M; pot=v(x+np.arange(-M,M+1)*om)
    n=2*M+1; i0=0
    while i0<n:
        # smallest right end point b of an interval in [i0,n) with loss>=T
        found=None
        # propagate products from every left end point simultaneously
        A=np.zeros((n,2,2)); lg=np.zeros(n)
        for b in range(i0,n):
            t=np.array([[e-pot[b],-1.0],[1.0,0.0]])
            A[b]=np.eye(2)
            idx=np.arange(i0,b+1)
            A[idx]=np.einsum('ij,kjl->kil',t,A[idx])
            nr=np.linalg.norm(A[idx],ord=2,axis=(1,2)); A[idx]/=nr[:,None,None]; lg[idx]+=np.log(nr)
            loss=(b-idx+1)*L-lg[idx]
            if loss.max()>=T: found=b; break
        if found is None: break
        cnt+=1; i0=found+1
    return cnt
def dist(a): return abs(a-np.round(a))
pots={'AMO lam=2.5 (2J=2)':(lambda x:5*np.cos(2*np.pi*x),2,[0.0]),
      '6cos4pi x (2J=4)':(lambda x:6*np.cos(4*np.pi*x),4,[0.0,0.5]),
      '4cos2+5cos4 (2J<=4)':(lambda x:4*np.cos(2*np.pi*x)+5*np.cos(4*np.pi*x),4,[0.0])}
M=40
for name,(v,J2,sh) in pots.items():
    best=0; hist={}; worst=None
    for trial in range(14):
        x1=rng.random()
        H=np.diag(v(x1+np.arange(-M,M+1)*om))+np.diag(np.ones(2*M),1)+np.diag(np.ones(2*M),-1)
        w,V=np.linalg.eigh(H); j=np.argmax(np.abs(V[M])); e=w[j]
        L=lyap(v,e)
        # candidate phases: symmetric images + phases where e is an eigenvalue of another branch + random ones
        cand=[x1]+[s*x1+h for s in (1,-1) for h in sh if not (s==1 and h==0.0)]
        # further phases with local eigenvalue e : scan
        g=np.linspace(0,1,2001)[:-1]; m=6
        def near(x):
            h=np.diag(v(x+np.arange(-m,m+1)*om))+np.diag(np.ones(2*m),1)+np.diag(np.ones(2*m),-1)
            ww,VV=np.linalg.eigh(h); k=np.argmax(np.abs(VV[m])); return ww[k]-e
        val=np.array([near(x) for x in g])
        for i in range(len(g)):
            a,b=val[i],val[(i+1)%len(g)]
            if a*b<0 and abs(a)<0.3 and abs(b)<0.3:
                lo,hi=g[i],g[i]+1/2000; fa=a
                for _ in range(45):
                    mid=(lo+hi)/2; fm=near(mid)
                    if fm*fa>0: lo=mid
                    else: hi=mid
                cand.append((lo+hi)/2)
        cand+=list(rng.random(4))
        T=9.0
        # keep phases that are separated: ||x_s-x_t-k om|| >= 3e^{-T} for |k|<=4M
        ks=np.arange(-4*M,4*M+1)
        keep=[]
        q=[(intervals(v,x,e,L,M,T),x) for x in cand]
        q.sort(key=lambda t:-t[0])
        tot=0
        for c,x in q:
            if all(dist(x-y-ks*om).min()>=3*np.exp(-T) for y in keep):
                keep.append(x); tot+=c
        hist[tot]=hist.get(tot,0)+1
        if tot>best: best=tot
    print(name,'T=9, M=40: total number of disjoint intervals of loss>=T over separated phases:',hist,'max',best,'bound',J2,flush=True)
