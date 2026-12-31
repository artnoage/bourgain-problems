"""Direct search (Newton in (theta,beta1,beta2)) for critical zeros from random starts, det evaluated directly."""
import numpy as np
from crit import *
rng=np.random.default_rng(77)
def pt(C,th,b1,b2):
    rho,gam,phi,delta=data(C)
    b=np.stack([-b1-b2,b1,b2]); a=b+gam[:,None]-(th+phi)/2
    A=(3*th+phi)/2; r=rho[:,None]
    f=np.sin(A)+(r*np.sin(a)).sum(0)
    c=r*np.cos(a); s=r*np.sin(a)
    F=np.stack([f,c[1]-c[0],c[2]-c[0]])
    # jacobian wrt (th,b1,b2)
    J=np.zeros((3,3,len(th)))
    J[0,0]=1.5*np.cos(A)-.5*c.sum(0); J[0,1]=c[1]-c[0]; J[0,2]=c[2]-c[0]
    J[1,0]=.5*(s[1]-s[0]); J[1,1]=-s[1]-s[0]; J[1,2]=-s[0]
    J[2,0]=.5*(s[2]-s[0]); J[2,1]=-s[0]; J[2,2]=-s[2]-s[0]
    return F,J
tot=0
for it in range(40):
    C=haar(rng); x,y=coords(C); P=Phi(x,y); Z=crit(C); Z=Z[~np.isnan(Z[:,0])]
    n=6000; X=rng.uniform(0,2*np.pi,(3,n))
    for _ in range(60):
        F,J=pt(C,*X); 
        try: dX=np.linalg.solve(np.moveaxis(J,2,0)+1e-13*np.eye(3),F.T[...,None])[...,0].T
        except Exception as e: break
        st=np.minimum(1,.5/np.maximum(1e-9,abs(dX).max(0))); X=X-st*dX
    F,J=pt(C,*X); ok=abs(F).max(0)<1e-12; X=np.mod(X[:,ok],2*np.pi)
    # cluster on the torus
    E=np.exp(1j*X).T; reps=[]
    for e,xx in zip(E,X.T):
        if not any(abs(e-r[0]).max()<1e-6 for r in reps): reps.append((e,xx))
    # evaluate with the determinant
    phi=data(C)[2]; vals=[]
    for e,xx in reps:
        th,b1,b2=xx; D=np.diag(np.exp(1j*np.array([-b1-b2,b1,b2]))); 
        vals.append(abs(np.linalg.det(np.eye(3)-np.exp(1j*th)*D@C)))
    ths=np.sort([r[1][0] for r in reps]); gap=np.diff(np.append(ths,ths[0]+2*np.pi)).min()
    exp_=3*len(Z)//2
    # predicted angles: e^{3 i theta}=e^{-2i Omega - i phi}
    pred=np.sort(np.mod(np.concatenate([(-2*Z[:,7]-phi)/3+2*np.pi*k/3 for k in range(3)]),2*np.pi))
    pred=pred[np.insert(np.diff(pred)>1e-9,0,True)]
    match=len(pred)==len(ths) and max(min(abs(np.exp(1j*t)-np.exp(1j*pred))) for t in ths)<1e-6
    tot+=(len(reps)==exp_) and match
    if it<8 or not match: print("coin",it,"Phi=%.3f"%P,"direct:",len(reps),"predicted:",exp_,"max|det|=%.1e"%max(vals),"min angle gap=%.2e"%gap,"angles match:",match)
print("agreement for",tot,"of 40 coins")
