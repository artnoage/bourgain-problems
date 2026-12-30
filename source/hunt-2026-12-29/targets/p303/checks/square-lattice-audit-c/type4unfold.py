"""Explicit coins near a coin with a fibre of type IV over the circle: count and kind of the critical points near the triple point, levels, position of the non-real pair.
C(pi) as in 3.1 with a=3/5, b=4/5, tau=1/2, x=(1/3,-2/5), y=(3/4,5/7), T_00=-1/6 (Re T_2=0).  Critical points: complex solutions (k1,k2,th) of F=F_1=F_2=0, F=det(1-e^{i th}D(k)C)."""
import numpy as np, sys
from scipy.linalg import expm
a,b,tau=.6,.8,.5; x=np.array([1/3,-2/5]); y=np.array([3/4,5/7]); T00=-1/6
s2=np.sqrt(2); phi=np.array([a,a,b,b])/s2; e1=np.array([1,-1,0,0])/s2; e2=np.array([0,0,1,-1])/s2; e0=np.array([b,b,-a,-a])/s2
T=np.array([[0,1j*tau,x[0]+1j*y[0]],[-1j*tau,0,x[1]+1j*y[1]],[x[0]-1j*y[0],x[1]-1j*y[1],T00]]); V=(T+1j*np.eye(3))@np.linalg.inv(T-1j*np.eye(3)); E=np.array([e1,e2,e0]).T
C0=np.outer(phi,phi)+E@V@E.T; assert np.abs(C0@C0.conj().T-np.eye(4)).max()<1e-12
from itertools import combinations
SG=np.array([[1,0,1],[-1,0,1],[0,1,1],[0,-1,1]])
def coeffs(C):
    L=[(np.zeros(3),1.)]
    for r in range(1,5):
        for S in combinations(range(4),r): L.append((SG[list(S)].sum(0),(-1)**r*np.linalg.det(C[np.ix_(S,S)])))
    return np.array([l for l,_ in L]),np.array([c for _,c in L])
def crit(C,R,rng,ntry=60):
    M,c=coeffs(C); sols=[]
    for t in range(ntry):
        q=np.concatenate([R*(rng.normal(size=2)+1j*rng.normal(size=2)),[0]]).astype(complex)
        for it in range(60):
            e=c*np.exp(1j*M@q); g=1j*M.T@e; H=-(M.T*e)@M; f=np.array([e.sum(),g[0],g[1]]); J=np.array([g,H[0],H[1]])
            try: d=np.linalg.solve(J,f)
            except np.linalg.LinAlgError: break
            n=np.abs(d).max(); q=q-d*min(1,3*R/max(n,1e-300))
            if n<1e-13: break
        if n<1e-11 and np.abs(q[:2]).max()<12*R and not any(np.abs(q-s[0]).max()<1e-7*R**.5 for s in sols):
            # sign of the Hessian of the level: th(k): H_k = -F_kk/F_th
            h=-H[:2,:2]/g[2]; sols.append((q,np.linalg.det(h).real))
    return sols
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for eps in (1e-2,1e-3,1e-4):
        R=eps**.5; cnt={}; mn=9
        for t in range(40):
            H=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(H+H.conj().T)/2; C=C0@expm(1j*eps*H); S=crit(C,R,rng)
            re=[s for s in S if np.abs(s[0].imag).max()<1e-8]; nr=[s for s in S if np.abs(s[0].imag).max()>=1e-8]
            key=(len(S),'real: '+''.join(sorted('s' if s[1]<0 else 'e' for s in re)),'non-real: %d'%len(nr)); cnt[key]=cnt.get(key,0)+1
        print("eps",eps,cnt)
