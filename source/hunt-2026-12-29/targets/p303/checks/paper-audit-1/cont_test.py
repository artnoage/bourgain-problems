# Theorem 3 (continuity of R) at special coins: C e^{i eps H} -> C.   R_N is a lower bound of R, N=400 and 800 are compared.
import numpy as np, scipy.linalg as sl
from evolve import *
rng=np.random.default_rng(7)
def herm(d):
    X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); H=(X+X.conj().T)/2; return H/np.linalg.norm(H,2)
G4=np.ones((4,4))/2-np.eye(4); cyc=np.roll(np.eye(3),1,axis=0)
W5=np.array([(1,0),(2,1),(-1,3),(0,-1),(-3,-2)])   # five channels with other steps
cases=[('identity, square',np.eye(4),SQ_EWNS),('Grover, square (flat band)',G4,SQ_EWNS),('3-cycle, triangular (all bands flat)',cyc,TRI),
       ('identity, triangular',np.eye(3),TRI),('diag(-1,1,1,1) block swap E<->W, square',np.array([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1.]]),SQ_EWNS)]
for name,C,V in cases:
    d=len(C); H=herm(d); print(name)
    for eps in (0,.3,.1,.03,.01):
        R,a,_=Rseq(C@sl.expm(1j*eps*H),V,400); e=np.linalg.eigvalsh(R[-1])[::-1]; e2=np.linalg.eigvalsh(R[200])[::-1]
        print('   eps %.2f  R_400'%eps,np.round(e,4),'  R_400-R_200 max %.1e'%np.max(e-e2))
