# Lemma 3.7: norm of 1+pi(N)+pi(N') on L^2(P^1), compressions to |k|<=K in the basis e^{2ik theta} (lower bounds that increase to the norm)
import numpy as np
from numpy.linalg import svd
def rep(g,K,P):
    th=np.pi*np.arange(P)/P
    gi=np.linalg.inv(g)
    v=np.vstack([np.cos(th),np.sin(th)]); w=gi@v
    r=np.hypot(w[0],w[1]); ph=np.arctan2(w[1],w[0])
    ks=np.arange(-K,K+1)
    F=np.exp(2j*np.outer(ks,ph))/r            # rows: k, columns: theta
    C=np.fft.fft(F,axis=1)/P                  # coefficient of e^{2 pi i j m/P} = e^{2 i j theta}
    return C[:, ks%P].T                       # matrix <pi(g)e_k,e_j>, j rows
for lam in (0.25,0.5,1.0,2.0,3.0,10.0,-1.0):
    N=np.array([[1,0],[-lam,1.0]]); Np=np.array([[1,lam],[0,1.0]])
    out=[]
    for K in (8,32,128,512):
        P=max(4096,64*K*int(1+abs(lam)))
        P=2**int(np.ceil(np.log2(P)))
        T=np.eye(2*K+1)+rep(N,K,P)+rep(Np,K,P)
        out.append(svd(T,compute_uv=False)[0])
    print('lambda=%5.2f  lower bounds of the norm for K=8,32,128,512:'%lam,' '.join('%.5f'%x for x in out),'  (2 sqrt 2 = %.5f)'%(2*2**.5))
