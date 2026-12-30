"""Test 8 (Prop. 3.4, evidence only): residual r_M(s)=min{ |(K_{x+s e1,y+s e2}-d)g-delta_0| : supp g in Q_M(0)} (with the penalty of J), d=0,
fraction of s in [0,1] with r_M(s) > exp(-0.1 M).  Off resonance the fraction should go to 0, on a line in F_M(0) it stays 1."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
from scipy.linalg import solveh_banded
from common import *
from t2_zeros import POT_C
def residual(pot,x,y,d,M,c=0.1):
    n=np.arange(-M,M+1); N=2*M+1
    big=np.arange(-M-1,M+2); B=2*M+3
    E=sp.csr_matrix((np.ones(N),(np.arange(N)+1,np.arange(N))),shape=(B,N))      # inclusion
    H1=sp.diags([pot.v(x+big*OMEGA)],[0])+sp.diags([np.ones(B-1),np.ones(B-1)],[1,-1])
    H2=sp.diags([pot.v(y+big*OMEGA)],[0])+sp.diags([np.ones(B-1),np.ones(B-1)],[1,-1])
    A=sp.kron(H1@E,E)-sp.kron(E,H2@E)-d*sp.kron(E,E)
    b=np.zeros(B*B); b[(M+1)*B+(M+1)]=1
    kap2=np.exp(-2*c*M-2*M**0.95*0.1)    # mild penalty instead of exp(-2 M^b)
    C=(A.T@A+kap2*sp.identity(N*N)).tocoo()
    bw=2*N
    ab=np.zeros((bw+1,N*N)); m=C.row>=C.col
    ab[C.row[m]-C.col[m],C.col[m]]=C.data[m]
    g=solveh_banded(ab,A.T@b,lower=True,overwrite_ab=True,check_finite=False)
    r=A@g-b
    return np.linalg.norm(r),np.linalg.norm(g)
if __name__=="__main__":
    S=(np.arange(160)+0.37)/160
    for pot in (POT_A2,POT_B,POT_C):
        print("==",pot.name,flush=True)
        x0=0.1234567
        cases=[("e=(1,1), x-y=0.2718 (off)",x0,x0-0.2718281,1,1),
               ("e=(1,1), x-y=3w (resonant)",x0,x0-3*OMEGA,1,1),
               ("e=(1,-1), x+y=c_r+0.2718, resp. generic",x0,(pot.cr if getattr(pot,'cr',None) is not None else 0.0)+0.2718281-x0,1,-1),
               ("e=(1,-1), x+y=c_r+3w (resonant if symmetric)",x0,(pot.cr if getattr(pot,'cr',None) is not None else 0.0)+3*OMEGA-x0,1,-1)]
        for name,x,y,e1,e2 in cases:
            out=[]
            for M in (10,20,40,60):
                t=time.time()
                r=np.array([residual(pot,x+s*e1,y+s*e2,0.0,M)[0] for s in S])
                out.append("M=%d: frac(r>e^{-0.1M})=%.3f median r=%.1e"%(M,np.mean(r>np.exp(-0.1*M)),np.median(r)))
            print("  %-48s"%name," | ".join(out),flush=True)
