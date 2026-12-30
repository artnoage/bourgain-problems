# direct test of (LD) for U=0: residual r_M(t)=min_g ||(H-E)g-delta_0||, supp g in Q_M
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, os
os.environ['OMP_NUM_THREADS']='1'
from qp import Pot,GOLD
def h1(v,om,x,M):
    # rows -M-1..M+1, columns -M..M
    n=np.arange(-M,M+1); N=2*M+1
    A=sp.lil_matrix((N+2,N))
    for i in range(N):
        A[i+1,i]=v.real(np.array([(x+n[i]*om)%1.0]))[0]; A[i,i]=1; A[i+2,i]=1
    J=sp.lil_matrix((N+2,N))
    for i in range(N): J[i+1,i]=1
    return sp.csc_matrix(A),sp.csc_matrix(J)
def resid(v1,v2,om,x1,x2,E,M,reg=1e-10):
    A1,J=h1(v1,om,x1,M); A2,_=h1(v2,om,x2,M)
    T=(sp.kron(A1,J)+sp.kron(J,A2)-E*sp.kron(J,J)).tocsc()
    N=2*M+1; b=np.zeros((N+2)**2); b[(M+1)*(N+2)+(M+1)]=1
    G=(T.T@T+reg**2*sp.identity(N*N)).tocsc()
    rhs=T.T@b
    g=sla.spsolve(G,rhs)
    r=b-T@g
    return np.sqrt(max(r@b,0)),np.linalg.norm(g)   # ||f||^2=<f,delta_0>
if __name__=='__main__':
    lam=1.7
    amo=Pot({1:lam}); c12=Pot({1:lam,2:0.1*lam}); a2=Pot({1:2.2})
    rng=np.random.default_rng(0)
    tests=[('AMO,AMO  E=0 theta=(.0,.5) e=(1,1)',amo,amo,0.0,(0.0,0.5),(1,1)),
           ('AMO,AMO  E=0 theta=(.0,.5) e=(1,-1)',amo,amo,0.0,(0.0,0.5),(1,-1)),
           ('AMO,AMO  E=0 theta=(.0,.37) e=(1,1)',amo,amo,0.0,(0.0,0.37),(1,1)),
           ('AMO,AMO  E=0.7 theta=(.0,.5) e=(1,1)',amo,amo,0.7,(0.0,0.5),(1,1)),
           ('cos+.1cos2 E=0 theta=(.0,.5) e=(1,1)',c12,c12,0.0,(0.0,0.5),(1,1)),
           ('AMO1.7,AMO2.2 E=0 theta=(.0,.5) e=(1,1)',amo,a2,0.0,(0.0,0.5),(1,1))]
    ts=rng.random(60)
    for name,v1,v2,E,th,e in tests:
        out=[]
        for M in (5,10,15,20,26):
            r=np.array([resid(v1,v2,GOLD,th[0]+t*e[0],th[1]+t*e[1],E,M)[0] for t in ts])
            out.append((M,round(float(np.median(r)),6),round(float(np.mean(r>np.exp(-0.15*M))),3),round(float(np.mean(r>0.05)),3)))
        print(name,out,flush=True)
