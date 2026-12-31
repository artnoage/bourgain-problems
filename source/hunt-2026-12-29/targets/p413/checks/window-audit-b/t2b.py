import numpy as np
exec(open('t2_transition.py').read().split("om=(np.sqrt(5)-1)/2\nfor")[0])
om=np.sqrt(2)-1
for (L,lam,u) in ((500,20.,2.02),(1000,20.,2.02),(2000,20.,2.02)):
    o=run(L,3,lam,u,om,0.4321)
    print("  number of eigenvalues found:",len(o))
    bins=[0,0.3,0.6,0.8,0.9,0.95,1.0,1.05,1.1,1.2,1.4,1.6,1.8,2.0,2.2,2.6]
    for a,b in zip(bins[:-1],bins[1:]):
        q=o[(o[:,0]>=a)&(o[:,0]<b)]
        if len(q): print("  [%5.2f,%5.2f)  #%4d  median PR %9.1f sites   median decay %8.4f  mean log|mu| %8.4f"%(a,b,len(q),np.median(q[:,1])*L,np.median(q[:,2]),np.mean(np.log(np.abs(q[:,0])))))
