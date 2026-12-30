"""Two-generation example, d=2 (own code; numerics, not proof).
S_1 = unit circle. At M ~ sqrt(pi/h) equidistant points x_i of S_1 a small object of size ~h^{1/2} orthogonal to S_1:
  'arc'     : arc of a circle of radius R2=0.4*Delta orthogonal to S_1 (Delta=2pi/M): Lemma 5(a) holds with N_0 independent of h;
  'segment' : straight segment orthogonal to S_1 (many long lines near each point: Lemma 5(a) FAILS).
X=Y=union of the h/2-neighbourhoods of these pieces (length R2).  x follows S_1 at scales >= h^{1/2} and the small circle at scales <= h^{1/2}.
M is chosen such that the points x_i form a resonant comb for the phase on S_1 x S_1 near antipodal points.
At y=x_j the angle theta_{S_1,S_2'}(x,y) vanishes for ALL x in S_1 (S_2' orthogonal to S_1): the most degenerate situation.
Block-circulant structure -> norm = max_xi ||K_xi||, all xi treated simultaneously by power iteration.
"""
import numpy as np, time, sys
def piece(kind,h,D,R2):
    ds=.35*h; L=R2; n=max(4,int(np.ceil(L/ds))); s=((np.arange(n)+.5)/n-.5)*L; ws=L/n
    g=.5*h*np.array([-.5,.5])/np.sqrt(3); wg=.25*h
    S,G=np.meshgrid(s,g,indexing='ij'); S=S.ravel(); G=G.ravel()
    if kind=='arc':      # centre at distance R2 in the tangential direction; coordinates (tangential,normal)
        r=R2+G; t=R2-r*np.cos(S/R2); nn=r*np.sin(S/R2)
    else: t=G; nn=S
    return t,nn,np.full(len(t),ws*wg)
def chi(r):
    u=np.clip((r-.5)/.2,0,1); return u*u*u*(10-15*u+6*u*u)
def norm(kind,h,M,it=14,seed=0):
    D=2*np.pi/M; R2=.4*D; t,nn,w=piece(kind,h,D,R2); P=len(t)
    X=np.stack([1+nn,t],1)                      # piece at angle 0: normal=e1, tangent=e2
    a=D*np.arange(M); ca,sa=np.cos(a),np.sin(a)
    Yx=ca[:,None]*X[:,0]-sa[:,None]*X[:,1]; Yy=sa[:,None]*X[:,0]+ca[:,None]*X[:,1]   # M x P
    sw=np.sqrt(w).astype(np.float32)
    rng=np.random.default_rng(seed); v=(rng.normal(size=(M,P))+1j*rng.normal(size=(M,P))).astype(np.complex64); v/=np.linalg.norm(v,axis=1)[:,None]
    ch=max(1,int(6e7/(M*P)))
    blocks=[(i,min(P,i+ch)) for i in range(0,P,ch)]
    store=(M*P*P*8<2.0e10); cache={}
    def rows(i,j):
        if (i,j) in cache: return cache[(i,j)]
        r2=(X[i:j,0][None,:,None]-Yx[:,None,:])**2+(X[i:j,1][None,:,None]-Yy[:,None,:])**2
        ph=np.log(np.maximum(r2,1e-12))/h
        K=(np.exp(1j*np.remainder(ph,2*np.pi))*chi(np.sqrt(r2))/(2*np.pi*h)).astype(np.complex64)
        K*=sw[None,i:j,None]; K*=sw[None,None,:]
        K=np.fft.fft(K,axis=0).astype(np.complex64)
        if store: cache[(i,j)]=K
        return K
    for k in range(it):
        u=np.empty((M,P),np.complex64); z=np.zeros((M,P),np.complex64)
        for (i,j) in blocks:
            K=rows(i,j); ub=np.einsum('mst,mt->ms',K,v,optimize=True); u[:,i:j]=ub
            z+=np.einsum('mst,ms->mt',K.conj(),ub,optimize=True)
        s=np.linalg.norm(u,axis=1); v=z/np.maximum(np.linalg.norm(z,axis=1),1e-30)[:,None]
    return float(s.max()),P
if __name__=='__main__':
    for kind in ('arc','segment'):
        prev=None
        for e in range(6,14):
            h=2.0**-e; M=int(round(np.sqrt(np.pi/h))); best=(0,0); t0=time.time()
            for M1 in ((M-1,M,M+1) if e<11 else (M,)):
                v,P=norm(kind,h,M1); best=max(best,(v,M1))
            ex='' if prev is None else ' exponent %.3f'%np.log2(prev/best[0])
            print('%-8s h=2^-%d M=%d points/piece=%d norm=%.4f%s  (%.0fs)'%(kind,e,best[1],P,best[0],ex,time.time()-t0),flush=True); prev=best[0]
