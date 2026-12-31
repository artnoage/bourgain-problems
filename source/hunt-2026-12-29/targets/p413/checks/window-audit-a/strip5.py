# case (III): q=f''(0)/lambda=0, f(-1)=f(0)=f(1)=2.5 lambda ; no cocycle; localization expected for |s|>=eps
import numpy as np
from helper import *
lam=60.
for f in ({-1:2.5,0:2.5,1:2.5},{-1:2.2,0:2.5,1:2.8},{-1:2.5,0:2.51,1:2.5}):
    H,arr=build(v,lam,f,0.0,gold,0.1234,5,800)
    print("f/lambda",f," q=",f[1]+f[-1]-2*f[0],"lambda=",lam)
    for s in (-3,-1,-0.3,-0.1,-0.03,0.03,0.1,0.3,1,3):
        E=lam*f[0]+s/lam
        res=[r for r in near(H,E,60) if r[2]<1e-6]; res.sort(key=lambda r:abs(r[0]-E))
        for ww,x,r in res[:1]:
            c,ipr,k=loc(x,arr,800)
            diag=np.sum(x[arr[:,0]==arr[:,1]]**2); ch=np.sum(x[abs(arr[:,0]-arr[:,1])<=1]**2)
            print("   target s=%6.2f found s=%9.4f participation=%7.1f decay/index=%7.3f mass on line=%.3f, on chain=%.3f"%(s,(ww-lam*f[0])*lam,ipr,2*k,diag,ch))
