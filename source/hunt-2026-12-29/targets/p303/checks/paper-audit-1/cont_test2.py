# Theorem 3 at a coin whose critical points (Def. 2.2) fill an INTERVAL of levels: C = B1 (on E,W) + B2 (on N,S).
# The eigenphases a(k1), b(k2) cross along curves of T^2; every crossing is a critical point of p_C, but Lambda(C) (Def. 3.1) is finite (Lemma 3.2).
import numpy as np, scipy.linalg as sl, time
from evolve import *
rng=np.random.default_rng(11)
def B(t,p,q): return np.array([[np.cos(t),np.sin(t)*np.exp(1j*p)],[np.sin(t)*np.exp(1j*q),-np.cos(t)*np.exp(1j*(p+q))]])
C=sl.block_diag(B(.6,.3,-.8),np.exp(.4j)*B(1.1,1.,.2)); assert np.allclose(C.conj().T@C,np.eye(4))
# bands of a 2x2 block with the determinant e^{i d}: the phases are d/2 +- acos(...), so we cut the argument at d/2+pi (no wrap-around)
def bands(B2):
    c=np.angle(np.linalg.det(B2))/2; ks=np.linspace(0,2*np.pi,2001)
    e=np.sort([np.angle(np.linalg.eigvals(np.diag([np.exp(1j*x),np.exp(-1j*x)])@B2)*np.exp(-1j*c)) for x in ks],1)+c
    return [(e[:,i].min(),e[:,i].max()) for i in (0,1)]
a=bands(C[:2,:2]); b=bands(C[2:,2:]); lev=[]
for (l1,h1) in a:
    for (l2,h2) in b:
        for m in (-1,0,1):
            lo=max(l1,l2+2*np.pi*m); hi=min(h1,h2+2*np.pi*m)
            if hi>lo: lev.append((round(float(lo),3),round(float(hi),3)))
print('intervals of eigenphases omega for which D(k)C has the double eigenvalue e^{i omega} at some k (critical points in the sense of Def. 2.2):',lev)
print('Lambda(C) contains only the ends of the bands (Lemma 3.2: finite):',[round(float(x),3) for t in a+b for x in t])
X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(X+X.conj().T)/2; H/=np.linalg.norm(H,2); t0=time.time()
for eps in (0,.3,.1,.03,.01,.003):
    R,_,_=Rseq(C@sl.expm(1j*eps*H),SQ_EWNS,700); e=np.linalg.eigvalsh(R[-1])[::-1]; e2=np.linalg.eigvalsh(R[350])[::-1]
    print('eps %.3f  R_700'%eps,np.round(e,4),'  R_700-R_350 max %.1e'%np.max(e-e2),' |R_700(C_eps)-R_700(C)| %.4f'%(0 if eps==0 else np.linalg.norm(R[-1]-R0,2)),' time %.0f'%(time.time()-t0))
    if eps==0: R0=R[-1]; print('   R(C) =',np.round(R0,5).tolist())
