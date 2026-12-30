# Norm of 1_X B 1_X with X = h-neighbourhood of (a) one circle, (b) two orthogonal circles; |x-y|>=0.5 cut-off (smooth).
import numpy as np
def X_of(h,circles):
    P=[]
    for c,r in circles:
        n=int(np.ceil(2*np.pi*r/h)); t=2*np.pi*np.arange(n)/n
        for z in (-0.5*h,0.5*h): P.append(c+(r+z)*np.exp(1j*t))
    return np.concatenate(P)
def smooth(d,a=0.5,b=0.8):
    t=np.clip((d-a)/(b-a),0,1); return t*t*(3-2*t)
rng=np.random.default_rng(0)
for name,circles in [('two orthogonal circles',[(0,1.),(np.sqrt(2),1.)]),('two disjoint circles',[(0,1.),(2.5,1.)])]:
    prev=None; print(name)
    for k in range(4,10):
        h=2.0**-k; T=2/h; x=X_of(h,circles)
        D=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(D,1.0)
        K=(np.exp(1j*T*np.log(D))*smooth(D)).astype(np.complex64)
        v=rng.normal(size=len(x))+1j*rng.normal(size=len(x)); v=v.astype(np.complex64)/np.linalg.norm(v); s=0
        for it in range(300):
            w=K.conj().T@(K@v); s2=np.sqrt(np.linalg.norm(w)); v=w/np.linalg.norm(w)
            if abs(s2-s)<1e-5*s2: break
            s=s2
        nrm=float(s2*h/(2*np.pi)); print('   h=2^-%d N=%d norm=%.4f exponent=%s'%(k,len(x),nrm,'-' if prev is None else '%.3f'%np.log2(prev/nrm)),flush=True); prev=nrm
