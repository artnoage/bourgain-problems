"""case (g3): S flat at the scale of A (a=1/L), x_*=xc on S fixed; S' young (radius Rrel*b', passes through B'), y restricted to
theta_{S,S'}(x_*,y)<eps.  Prediction of Lemma 9 (E2) with Lemma 3: N(m) <~ (eps/(D_{S'}(x_*) b')+1/L)^{1/2}.  Own code, numerics only."""
import numpy as np
from test_c_blocks import Sph, theta, grid, opnorm, cubes_mask, orth
def run(d,p,q,L,Rrel,eps,bp=0.15,seed=0,r=1):
    xc=np.zeros(d); yc=np.zeros(d); yc[0]=1.0; e=np.zeros(d); e[0]=1
    a=1.0/L; h=a*bp/L; RT=1.5
    Q1=orth(d,seed+200); S=Sph(xc-RT*Q1[0],RT,Q1[:p+1])              # flat sphere through xc
    NS=S.normals(xc[None])[0]; RN=NS-2*np.outer(e,e@NS)              # must lie in T_yS' at some y of S'
    k=RN.shape[1]
    B=np.linalg.qr(np.column_stack([RN,np.random.default_rng(seed+5).normal(size=(d,d-k))]))[0]
    P=B[:,:q+1]; w=B[:,k] if k<q+1 else None
    R=Rrel*bp; z=yc if R<bp/2 else yc-R*w
    T=Sph(z,R,P.T)
    XA=grid(xc,a,L); YB=grid(yc,bp,L)
    m1=cubes_mask(XA,a/L,S); m2=cubes_mask(YB,bp/L,T,(lambda Y: theta(T,S,Y,xc)<eps) if eps else None)
    X=XA[m1]
    if r>1:
        off=grid(np.zeros(d),a/L,r); X=(X[:,None]+off[None]).reshape(-1,d)
    V=xc-T.z; par=np.linalg.norm(V@T.P); per=np.linalg.norm(V@T.N) if T.N.shape[1] else 0.0
    D=np.hypot(par-R,per)*np.hypot(par+R,per)/R                      # D_{S'}(x_*), Lemma 1(ii)
    return opnorm(X,YB[m2],yc,h,(r*L)**(-d/2)), m1.sum(), m2.sum(), 1/(D*bp)
mx={}
for (d,p,q) in [(2,1,1),(3,1,2),(3,2,1),(3,2,2)]:
    print('g3 d,p,q',d,p,q)
    for Rrel in (0.45,1.5,5.0):
        for ef in (None,0.25,0.125,0.0625,'L'):
            row=[]
            for L in ((16,32,64,128) if d==2 else (8,16,32)):
                eps={'L':2.0/L/Rrel}.get(ef,ef)
                N,g,hh,w=run(d,p,q,L,Rrel,eps)
                pred=1 if eps is None else min(1,np.sqrt(eps*w+1/L)); mx[(d,p,q)]=max(mx.get((d,p,q),0),N/pred)
                row.append('L=%d N=%.3f N/pred=%.2f (%d,%d)'%(L,N,N/pred,g,hh))
            print('  R/b\'',Rrel,'1/(D b\')=%.2f'%w,'eps',ef,' | '.join(row),flush=True)
print('max N/pred',mx)
