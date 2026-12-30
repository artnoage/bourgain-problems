"""case (g2) again with S placed such that points with theta=0 exist and S passes through A for all radii (own code)"""
import numpy as np
from test_c_blocks import Sph, theta, grid, opnorm, cubes_mask, orth
def run(d,p,q,L,Rrel,eps,a=0.15,seed=0,r=1):
    xc=np.zeros(d); yc=np.zeros(d); yc[0]=1.0; e=np.zeros(d); e[0]=1
    bp=1.0/L; h=a*bp/L; RT=1.5
    Q2=orth(d,seed+200); T=Sph(yc-RT*Q2[0],RT,Q2[:q+1])
    NT=T.normals(yc[None])[0]; RN=NT-2*np.outer(e,e@NT)       # must lie in T_xS at some x of S
    k=RN.shape[1]
    B=np.linalg.qr(np.column_stack([RN,np.random.default_rng(seed+5).normal(size=(d,d-k))]))[0]
    P=B[:,:p+1]                                               # contains R_e N_yS'
    w=B[:,k] if k<p+1 else None                               # direction orthogonal to RN inside P
    R=Rrel*a
    if R<a/2: z=xc
    else: z=xc-R*w                                            # S passes through xc with theta(xc)=0
    S=Sph(z,R,P.T)
    XA=grid(xc,a,L); YB=grid(yc,bp,L)
    m1=cubes_mask(XA,a/L,S,(lambda X: theta(S,T,X,yc)<eps) if eps else None); m2=cubes_mask(YB,bp/L,T)
    X=XA[m1]
    if r>1:
        off=grid(np.zeros(d),a/L,r); X=(X[:,None]+off[None]).reshape(-1,d)
    return opnorm(X,YB[m2],yc,h,(r*L)**(-d/2)), m1.sum(), m2.sum()
for (d,p,q) in [(2,1,1),(3,1,2),(3,2,1),(3,2,2)]:
    print('g2 d,p,q',d,p,q)
    for Rrel in (0.45,1.5,5.0):
        for ef in (None,0.25,0.125,0.0625,'L'):
            row=[]
            for L in ((16,32,64,128) if d==2 else (8,16,32)):
                eps={'L':2.0/L/Rrel}.get(ef,ef)
                N,g,hh=run(d,p,q,L,Rrel,eps)
                pred=1 if eps is None else min(1,np.sqrt(eps*Rrel+1/L))
                row.append('L=%d N=%.3f N/pred=%.2f (%d,%d)'%(L,N,N/pred,g,hh))
            print('  R/a',Rrel,'eps',ef,' | '.join(row),flush=True)
