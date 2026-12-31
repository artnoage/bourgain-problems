import numpy as np
from ps import *
def count(T):
    M=np.array([G[i] for i in range(4)]); L=np.arange(4); tot=0
    while len(M):
        m=np.abs(M[:,1,0])<=T; tot+=m.sum(); M=M[m]; L=L[m]
        MM=[];LL=[]
        for i in range(4):
            k=L!=bar(i); MM.append(M[k]@G[i]); LL.append(np.full(k.sum(),i))
        M=np.concatenate(MM); L=np.concatenate(LL)
        if len(M)==0: break
    return tot
for e in (4,5,6,7,8):
    T=10.**e; N=count(T); print(e,N,N*delta*kappa/T**(2*delta),flush=True)
