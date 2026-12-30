# numerical tests of Lemma 1 and Lemma 2 (discrete measures)
import numpy as np
rng=np.random.default_rng(7)
def Q(pts,w,rho):
    k=np.floor(pts/rho).astype(np.int64)
    _,inv=np.unique(k,axis=0,return_inverse=True)
    m=np.bincount(inv.ravel(),weights=w); return (m**2).sum()
def randO(d):
    q,r=np.linalg.qr(rng.standard_normal((d,d))); return q*np.sign(np.diag(r))
def J(nu,wn,Xs,ps,P,wP,M):
    # |E exp(iM<xi,Xu>)| with X uniform-weighted list Xs (weights ps)
    acc=0
    for X,p in zip(Xs,ps):
        acc=acc+p*np.exp(1j*M*(nu@X@P.T))
    return (np.abs(acc)*wn[:,None]*wP[None,:]).sum()
# Lemma 1 (i),(ii): exact finite laws
bad=0; worst1=worst2=worst3=0
for trial in range(300):
    d=int(rng.choice([2,4])); M=10**rng.uniform(0,3)
    n1,n2=rng.integers(1,7,2)
    nu=rng.uniform(-1,1,(n1,d)); wn=rng.dirichlet(np.ones(n1)); P=rng.uniform(-1,1,(n2,d)); wP=rng.dirichlet(np.ones(n2))
    a,b=rng.integers(1,5,2)
    X1=[rng.uniform(.5,2)*randO(d) for _ in range(a)]; q1=rng.dirichlet(np.ones(a))
    X2=[rng.uniform(.5,2)*randO(d) for _ in range(b)]; q2=rng.dirichlet(np.ones(b))
    X12=[A@B for A in X1 for B in X2]; q12=[s*t for s in q1 for t in q2]
    J0=J(nu,wn,X12,q12,P,wP,M)
    flat=np.array([X.T@x for X in X1 for x in nu]); wf=np.array([s*t for s in q1 for t in wn])
    J1=J(flat,wf,X2,q2,P,wP,M)
    dif=np.array([x-y for x in flat for y in flat]); wd=np.array([s*t for s in wf for t in wf])
    J2=J(dif,wd,X2,q2,P,wP,M)
    sym=np.array([x-y for x in nu for y in nu]); ws=np.array([s*t for s in wn for t in wn])
    J3=J(sym,ws,X12,q12,P,wP,M)
    worst1=max(worst1,J0/J1); worst2=max(worst2,J1/np.sqrt(J2)); worst3=max(worst3,J0/np.sqrt(J3))
print("Lemma 1: max J0/J1, J1/sqrt(J2), J0/sqrt(J3) =",worst1,worst2,worst3)
# Lemma 2 (i): lower bound on constant, d=2, grids
def ball_grid(basis,w,rho,step,R=1.0):
    # points of the w-neighbourhood of span(basis) in R^d on a rho*step grid
    d=basis.shape[0]; k=basis.shape[1]
    full=np.linalg.qr(np.column_stack([basis,rng.standard_normal((d,d-k))]))[0]
    full[:,:k]=np.linalg.qr(basis)[0]
    a=np.arange(-R,R+1e-9,rho*step); b=np.arange(-w,w+1e-9,rho*step) if w>0 else np.array([0.])
    g=np.meshgrid(*([a]*k+[b]*(d-k)),indexing='ij'); c=np.stack([x.ravel() for x in g],1); return c@full.T
def I(nu,wn,H,P,wP,M,chunk=2000):
    s=0
    for i in range(0,len(nu),chunk): s+=wn[i:i+chunk]@(np.exp(1j*M*(nu[i:i+chunk]@H@P.T))@wP)
    return abs(s)
for rho in (1/16,1/32,1/64,1/128,1/256):
    M=1/rho; best1=best2=0
    for t in range(60):
        d,p=2,1
        V=rng.standard_normal((d,1)); W=rng.standard_normal((d,1)); w=rho**(1-1/64) if t%2 else rho*rng.uniform(1,4)
        nu=ball_grid(V,w*(t%3>0),rho,.8); P=ball_grid(W,w*(t%3>0),rho,.8)
        wn=np.ones(len(nu))/len(nu); wP=np.ones(len(P))/len(P)
        sgn=rng.uniform(0,1)
        if t%5==0:   # modulated / sparse weights
            wn=rng.random(len(nu))**4; wn/=wn.sum(); wP=rng.random(len(P))**4; wP/=wP.sum()
        H=rng.uniform(.1,1)*randO(d) if t%4 else rng.standard_normal((d,d))*.5
        s=np.linalg.svd(H)[1]; r0=s[-1]
        val=I(nu,wn,H,P,wP,M); qn,qp=Q(nu,wn,rho),Q(P,wP,rho)
        if r0>rho: best1=max(best1,val/(rho**-p*r0**-p*np.sqrt(qn*qp)))
        PV=V@V.T/(V.T@V); PW=W@W.T/(W.T@W); sig=np.linalg.norm(PV@H@PW,2)
        if sig>rho: best2=max(best2,val/(rho**(-2*p)*max(w,rho)**p*np.sqrt(rho/sig)*np.sqrt(qn*qp)))
    print("rho=1/%d  max ratio Lemma2(i): %.3f   Lemma2(ii): %.3f"%(round(1/rho),best1,best2))
