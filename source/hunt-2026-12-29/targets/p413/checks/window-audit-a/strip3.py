import numpy as np, sys
from helper import *
def run(lam,f,eta,om,th,T,W,ratios,vv=v,dvv=dv,vd=0.5,d=1,m=60):
    fm,f0,f1=[f.get(j,0.) for j in(-1,0,1)]; q=f1+fm-2*f0
    H,arr=build(vv,lam,f,eta,om,th,W,T)
    thr=abs(q)/(4*vd**2*np.sin(np.pi*d*om)**2)
    print("f/lambda=",f,"lambda=",lam,"eta*lambda^2=",eta*lam**2,"T=",T,"W=",W," lambda r_omega=",round(thr,3))
    for ratio in ratios:
        E=lam*f0+ratio*thr/lam
        res=[r for r in near(H,E,m) if r[2]<1e-6]
        res.sort(key=lambda r:abs(r[0]-E))
        if not res: print("  target s/thr=%5.2f: no eigenvalue found near"%ratio); continue
        for w,x,r in res[:2]:
            c,ipr,k=loc(x,arr,T)
            s=(w-lam*f0)*lam
            L=lyap(vv,dvv,(fm,f0,f1),s,eta*lam**2,om,N=3000,nph=32)[0]
            diag=np.sum(x[np.abs(arr[:,0]-arr[:,1])<=1]**2)
            print("  target s/thr=%5.2f  found s/thr=%7.3f res %.0e  participation=%7.1f  decay/index=%7.4f  Lyap=%7.4f  mass on chain=%.3f"%(ratio,s/thr,r,ipr,2*k,L,diag))
R=(-3,-2,-1.5,-1.2,-0.8,-0.5,-0.2,0.2,0.5,0.8,0.95,1.05,1.2,1.5,2,3)
if __name__=="__main__":
    f={0:2.5,1:1.2,-1:1.2}
    run(10.,f,0.0,gold,0.1234,1200,5,R)
    run(40.,f,0.0,gold,0.1234,1200,5,R)
    run(200.,f,0.0,gold,0.1234,1200,5,R)
