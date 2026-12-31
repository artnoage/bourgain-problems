import sys; sys.path.insert(0,'.')
from cert_a import *
import numpy as np
c=FoldCoin(1,G(0,2),G(0,1),Fr(0),e=-1); K=c.Kreg(); U=data(c)
print('KK (4x4) =',c.KK); print('C=',c.C)
print('A,ws,c,vs',c.A,c.ws,c.c,c.vs,'sig',c.sig,'npol',c.npol)
f=lambda M: np.array([[complex(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
np.set_printoptions(precision=10,suppress=True,linewidth=200)
print('K=\n',f(K)); print({k:v for k,v in c.E.items() if v!=0 and sum(k)<=4}); print({k:f(v).ravel() for k,v in U.items()})
fr=np.array([[1,0,1/np.sqrt(2)],[-1,0,1/np.sqrt(2)],[0,1,-1/np.sqrt(2)],[0,-1,-1/np.sqrt(2)]])/np.sqrt(2)
KK=np.array([[complex(float(e.r),float(e.i)) for e in r] for r in c.KK]); print('K_ij in basis f:\n',fr.T@KK@fr)
B=B3(K,U); Bn=f(B); print('B3=\n',Bn); print(np.linalg.eigvalsh((Bn+Bn.conj().T)/2))
# independence of the u0-components of u2 and w1
U2=dict(U); U2[(2,0)]=U[(2,0)]+U[(0,0)]*acb('0.7','0.4'); U2[(0,1)]=U[(0,1)]+U[(0,0)]*acb('-0.3','1.1'); B2=f(B3(K,U2)); print('change of B3 when u2,w1 -> +c u0: %.2e'%abs(B2-Bn).max())
for x in ('-1000','-1','-0.01','1','3'):
    X=acb_mat([[ (B[i,j]+B[j,i].conjugate())/2-(arb(x) if i==j else 0) for j in range(4)] for i in range(4)]); print('det(B3-%s)='%x,X.det().real.str(12))
def charpoly_disc():
    H=acb_mat([[ (B[i,j]+B[j,i].conjugate())/2 for j in range(4)] for i in range(4)]); return H
