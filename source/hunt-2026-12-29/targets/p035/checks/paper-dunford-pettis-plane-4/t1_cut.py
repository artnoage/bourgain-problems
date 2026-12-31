"""Lemma 1 of [R] and (3.1), (3.2): random circulations, decomposition into cycles, cutting algorithm.
Curves are resampled on a fine grid, so all checks have a tolerance of the order of the mesh."""
import numpy as np, sys
rng=np.random.default_rng(1)
def sample(V,n):
    V=np.asarray(V,float); W=np.vstack([V,V[:1]]); d=np.hypot(*np.diff(W,axis=0).T); c=np.r_[0,np.cumsum(d)]; L=c[-1]
    s=np.arange(n)*L/n; return L,np.c_[np.interp(s,c,W[:,0]),np.interp(s,c,W[:,1])]
def cut(P,mesh,eps,h0):
    """P: points of a closed polygon at (nearly) equal arc steps mesh; tag -1 = additional segment"""
    P=P.copy(); tag=np.arange(len(P)); chains=[]; steps=0; L0=len(P)*mesh
    while True:
        n=len(P); L=n*mesh
        if L/2<h0: break
        best=None
        for k in range(int(np.ceil(h0/mesh-1e-9)),n//2+1):
            g=np.hypot(*(P-np.roll(P,-k,axis=0)).T); i=np.argmin(g)
            if g[i]<=eps*k*mesh: best=(i,k,g[i]); break
        if best is None: break
        i,k,g=best; P=np.roll(P,-i,axis=0); tag=np.roll(tag,-i)
        chains.append(([P[:k+1].copy()],[tag[:k].copy()],g)); steps+=1
        a,b=P[0],P[k%n]; m=int(round(g/mesh)); seg=a+(b-a)*np.arange(m)[:,None]/max(m,1) if m>0 else np.zeros((0,2))
        P=np.vstack([seg,P[k:]]); tag=np.r_[-np.ones(m,int),tag[k:]]
        if len(P)<8: break
    n=len(P); q=[0,n//4,n//2,3*n//4,n]; PP=np.vstack([P,P[:1]])
    chains.append(([PP[q[r]:q[r+1]+1] for r in range(4)],[tag[q[r]:q[r+1]] for r in range(4)],0.0))
    return chains,steps,L0
bad=0; stats=[]
for trial in range(60):
    eps=rng.choice([1/8,1/16]); kind=trial%4; m=rng.integers(3,12)
    if kind==0: V=rng.normal(size=(m,2))
    elif kind==1: V=np.repeat(rng.normal(size=(2,2)),1,axis=0)              # segment there and back
    elif kind==2: t=np.linspace(0,2*np.pi,40,endpoint=False); V=np.c_[np.cos(t),0.02*np.sin(t)]+0.002*rng.normal(size=(40,2))  # thin
    else: t=np.linspace(0,4*np.pi,60,endpoint=False); V=np.c_[np.cos(t),np.sin(t)]*(1+0.3*np.cos(t/2))[:,None]             # winds twice
    N=1500; L,P=sample(V,N); mesh=L/N; h0=30*mesh
    ch,steps,L0=cut(P,mesh,eps,h0); tol=6*mesh
    tags=np.concatenate([x for c in ch for x in c[1]]); real=np.sort(tags[tags>=0])
    ok_cover=np.array_equal(real,np.arange(N)); add=(tags<0).sum()*mesh; gaps=sum(c[2] for c in ch)
    ca=0; dm=0
    for arcs,_,g in ch:
        rho=max(len(a)-1 for a in arcs)*mesh; X=np.vstack(arcs)
        D=np.hypot(X[:,None,0]-X[None,:,0],X[:,None,1]-X[None,:,1]).max(); dm=max(dm,(D-(1 if len(arcs)==1 else 2)*rho)/mesh)
        for a in arcs:
            n=len(a); I,J=np.triu_indices(n,int(h0/mesh)+1)
            if len(I): ca=max(ca,(eps*(J-I)*mesh-np.hypot(*(a[I]-a[J]).T)).max()/mesh)
    good=ok_cover and add<=2*eps*L+tol*(steps+1) and gaps<=2*eps*L+tol and steps<=2*L/h0 and ca<=6 and dm<=6
    bad+=not good; stats.append((kind,steps,2*L/h0,add/L,gaps/L,ca,dm))
print('Lemma R1: trials',len(stats),'failures',bad); S=np.array(stats)
for k in range(4): s=S[S[:,0]==k]; print(' kind',k,'max steps %.0f (bound %.0f)  additional/L %.4f  gaps/L %.4f  chord-arc defect/mesh %.2f  diameter defect/mesh %.2f'%(s[:,1].max(),s[:,2].min(),s[:,3].max(),s[:,4].max(),s[:,5].max(),s[:,6].max()))
