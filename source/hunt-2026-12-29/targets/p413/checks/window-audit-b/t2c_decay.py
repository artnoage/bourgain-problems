# Decay rate of the eigenvectors with |E-f(0)|/r_om in [1.8,2.6), measured only at the distances 4..24 from the maximum (nearly degenerate pairs have a second peak far away).
import numpy as np
exec(open('t2_transition.py').read().split("om=(np.sqrt(5)-1)/2\nfor")[0])
om=(np.sqrt(5)-1)/2; L=900; W=3; u=2.1
for lam in (20.,60.):
    H=build(L,W,lam,u,om,0.1234); s2=np.sin(np.pi*om)**2; r=2*u/(lam*s2); got={}
    for sig in np.linspace(u*lam+1.8*r,u*lam+2.6*r,24):
        w,X=eigsh(H,k=60,sigma=sig,which='LM')
        for a,b in zip(w,X.T): got[round(a,10)]=b
    out=[]
    for e,x in got.items():
        z=(e-u*lam)/r
        if not(1.8<=z<2.6): continue
        P=(x.reshape(L,2*W+1)**2).sum(axis=1); n0=int(np.argmax(P))
        if n0<30 or n0>L-30: continue
        d=np.arange(4,25); q=0.25*np.log(P[n0+d]*P[n0-d]); out.append((z,-np.polyfit(d,q,1)[0]))
    out=np.array(out)
    for a,b in ((1.8,2.0),(2.0,2.2),(2.2,2.6)):
        q=out[(out[:,0]>=a)&(out[:,0]<b)]
        if len(q): print("lam=%g |mu| in [%.1f,%.1f): %d states, decay rate median %.3f (min %.3f, max %.3f), log|mu| of these states %.3f..%.3f"%(lam,a,b,len(q),np.median(q[:,1]),q[:,1].min(),q[:,1].max(),np.log(q[:,0].min()),np.log(q[:,0].max())))
