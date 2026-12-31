"""(S2.1): minimal norm of a projection of W = l^inf(leaves)+l^inf(nodes) onto Z(kappa,k), by a linear programme over ALL projections (no averaging),
compared with 1+k*kappa*(1-kappa)/(1-kappa+k*kappa^2)."""
import numpy as np, itertools
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def direct(kappa,k):
    leaves=list(itertools.product([1,-1],repeat=k))
    nodes=[w for n in range(k) for w in itertools.product([1,-1],repeat=n)]
    nl,nn=len(leaves),len(nodes); D=nl+nn; d=1+nn
    Z=np.zeros((D,d)); Z[:nl,0]=1
    for j,J in enumerate(nodes):
        for i,w in enumerate(leaves):
            if w[:len(J)]==J: Z[i,1+j]=kappa*w[len(J)]
        Z[nl+j,1+j]=1
    nA=d*D; nv=nA+D*D+1
    c=np.zeros(nv); c[-1]=1
    rows=[];cols=[];vals=[];b=[];r=0
    for i in range(D):
        nz=np.nonzero(Z[i])[0]
        for m in range(D):
            for sg in (1,-1):
                for q in nz: rows.append(r);cols.append(q*D+m);vals.append(sg*Z[i,q])
                rows.append(r);cols.append(nA+i*D+m);vals.append(-1);b.append(0);r+=1
        for m in range(D): rows.append(r);cols.append(nA+i*D+m);vals.append(1)
        rows.append(r);cols.append(nv-1);vals.append(-1);b.append(0);r+=1
    Aub=csr_matrix((vals,(rows,cols)),shape=(r,nv))
    rows=[];cols=[];vals=[];be=[];r=0
    for p in range(d):
        for q in range(d):
            for m in range(D):
                if Z[m,q]!=0: rows.append(r);cols.append(p*D+m);vals.append(Z[m,q])
            be.append(1.0 if p==q else 0.0); r+=1
    Aeq=csr_matrix((vals,(rows,cols)),shape=(r,nv))
    return linprog(c,A_ub=Aub,b_ub=b,A_eq=Aeq,b_eq=be,bounds=[(None,None)]*nA+[(0,None)]*(D*D)+[(0,None)],method='highs').fun
if __name__=="__main__":
    for kappa in (0.5,0.25,0.1):
        for k in (1,2,3,4):
            cf=1+k*kappa*(1-kappa)/(1-kappa+k*kappa**2)
            print(kappa,k,'direct LP %.5f'%direct(kappa,k),'closed formula %.5f'%cf,'bound of the text %.5f'%(k*kappa/(1+k*kappa**2)))
