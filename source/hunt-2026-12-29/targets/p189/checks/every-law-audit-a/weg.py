# Lemma 4: sup_e P(dist(e,sigma(H_Lambda))<=delta), exact enumeration over all Bernoulli configurations
import numpy as np, itertools
for law in ((0.,1.),(-1.,1.),(0.,.3)):
    for n in (4,8,12,16):
        confs=((np.arange(2**n)[:,None]>>np.arange(n))&1)
        V=np.where(confs==1,law[1],law[0])
        ev=[]
        for i in range(0,len(V),4096):
            blk=V[i:i+4096]; H=np.zeros((len(blk),n,n)); idx=np.arange(n)
            H[:,idx,idx]=blk; H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
            ev.append(np.linalg.eigvalsh(H))
        ev=np.concatenate(ev)
        row=[]
        for k in (1,2,4,6,8,10,12,14,16):
            if k>n: break
            d=np.exp(-k)
            # sup over e: count configurations (not eigenvalues) having an eigenvalue in [e-d,e+d]
            allv=ev.ravel(); conf=np.repeat(np.arange(len(ev)),n); o=np.argsort(allv,kind='stable'); allv=allv[o]; conf=conf[o]
            # count intervals [x,x+2d] ; eigenvalues of one configuration are >= gap apart, handle duplicates approx by eigenvalue count / correct for small windows
            j=np.searchsorted(allv,allv+2*d*(1+1e-12)+1e-13,side='right'); c=j-np.arange(len(allv)); m=np.argmax(c)
            distinct=len(np.unique(conf[m:j[m]]))
            row.append((k,round(distinct/len(ev),4)))
        print("V in",law,"n=%d"%n,"(k: sup_e P(dist<=e^-k)):",row)
