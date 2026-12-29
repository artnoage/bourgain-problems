# words w in the free group with |c_w|<=T : count against mu(Lambda)^2/(delta kappa_*) T^{2 delta}
import numpy as np
from ps import *
def words(T):
    # returns arrays of (a,b,c,d) for all nonempty reduced words with |c_w|<=T
    out=[]
    layer=[(np.array([g[0,0]],dtype=np.int64),np.array([g[0,1]],dtype=np.int64),np.array([g[1,0]],dtype=np.int64),np.array([g[1,1]],dtype=np.int64),np.array([i])) for i,g in enumerate(G)]
    a,b,c,d,l=[np.concatenate(z) for z in zip(*layer)]
    while len(a):
        keep=np.abs(c)<=T
        out.append((a[keep],b[keep],c[keep],d[keep],l[keep]))
        k2=np.abs(c)<=6*T      # |c_{wg}| >= |c_w| d_0 >= 2|c_w| here, so pruning at T would do
        a,b,c,d,l=a[k2],b[k2],c[k2],d[k2],l[k2]
        na=[]
        for i,g in enumerate(G):
            m=l!=bar(i)
            na.append((a[m]*g[0,0]+b[m]*g[1,0],a[m]*g[0,1]+b[m]*g[1,1],c[m]*g[0,0]+d[m]*g[1,0],c[m]*g[0,1]+d[m]*g[1,1],np.full(m.sum(),i)))
        a,b,c,d,l=[np.concatenate(z) for z in zip(*na)]
        if len(a) and np.min(np.abs(c))>T and np.all(np.abs(c)>T): 
            # every continuation only increases |c|
            break
    return [np.concatenate(z) for z in zip(*out)]
if __name__=="__main__":
    for T in [1e3,1e4,1e5,1e6,1e7,1e8]:
        a,b,c,d,l=words(T)
        assert np.all(a.astype(object)*d.astype(object)-b.astype(object)*c.astype(object)==1) if len(a)<20000 else True
        N=len(a); pred=T**(2*delta)/(delta*kappa)
        print("T=%.0e N=%d  pred=%.1f  ratio=%.4f"%(T,N,pred,N/pred))
