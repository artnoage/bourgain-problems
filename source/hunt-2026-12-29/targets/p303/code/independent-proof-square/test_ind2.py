import sys; sys.path.insert(0,'.')
import numpy as np
from mnum import *
from cert_q1 import *
from cert_c0cond import C0coin
F=Fr
def num(c): return np.array([[complex(float(e.r),float(e.i)) for e in r] for r in c.C])
def nm(M): return np.array([[complex(M[i][j]) if not isinstance(M[i][j],G) else complex(float(M[i][j].r),float(M[i][j].i)) for j in range(4)] for i in range(4)])
def fit(C,brk,K=5):
    S=[];Y=[]
    for rho in np.geomspace(1e-4,8e-3,12):
        for ph in np.linspace(0.12,np.pi-0.12,7): s=rho*np.exp(1j*ph); S.append(s); Y.append(Mnum(C,s,tol=1e-14,brk=brk).ravel())
    S=np.array(S);Y=np.array(Y); L=np.log(S); A=np.stack([S**k*L for k in range(K)]+[S**k for k in range(K)],1); sc=abs(A).max(0)
    sol,_,rk,sv=np.linalg.lstsq(A/sc,Y,rcond=1e-15); sol=sol/sc[:,None]; return sol[0].reshape(4,4),sol[K].reshape(4,4),abs(A@sol-Y).max()
L=[(n,s) for n,s in L6().items()]
for q0 in (10,-10): L.append(('C0 q0=%d'%q0,C0coin(F(1),F(1,2),F(1),F(7,10),F(q0),F(1,3))))
for n,s in L:
    s.points(); m=nm(s.M0()); C=num(s); k2=2*np.arctan2(1,float(s.v0)); a,M0,res=fit(C,[0.0,k2])
    pred=np.zeros((4,4),complex)
    for i in range(2):
        u=np.array([complex(float(e.r),float(e.i)) for e in s.u[i]]); e=complex(float(s.eps[i].r),float(s.eps[i].i)); pred+=e/(2*np.pi*float(s.sH[i]))*np.outer(u,u.conj())/float(s.n2[i])
    print(n,''.join(s.typ),'M_0 fit-certificate %.1e'%abs(M0-m).max(),'log coefficient - d1 u1u1*-d2 u2u2*: %.1e'%abs(a-pred).max(),'residual %.1e'%res,'|M0| %.2f'%abs(m).max(),flush=True)
