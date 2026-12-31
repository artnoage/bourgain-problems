import numpy as np, time
from dist import *
from finite_form import *
rng=np.random.default_rng(5)
m=5; L=2**19; idx=np.sort(rng.choice(L,m,replace=False)); a=rng.normal(size=(2,m)); a-=a.mean(1,keepdims=True)
for k in (1,2,3,4):
    rho=1-10.0**(-k)
    g=np.array([herglotz(idx,a[j],rho,L)[0] for j in range(2)])
    n1=np.sqrt((abs(g)**2).sum(0)).mean(); im=np.sqrt((g.imag**2).sum(0)).mean()
    s="star 1-rho=1e-%d |Im g|/|g|=%.4f "%(k,im/n1)
    t=time.time()
    for nm,NN in (('N3',N3),('N5',N5),('Nmin',Nmin),('EVEN',Neven)):
        b,l,_=dist(NN(g.real)+0j,200)
        s+=" | %s: dist/|g| in [%.4f,%.4f], dist/|Im g|<=%.3f"%(nm,l/n1,b/n1,b/im)
    print(s,"%.1fs"%(time.time()-t),flush=True)
