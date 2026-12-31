"""floating check of (4.1),(4.3) (used for my third derivation of (2.3),(2.4))"""
import numpy as np
rng=np.random.default_rng(5)
mx=0; mx3=0
for tr in range(200):
    a,b=rng.uniform(.3,2,2); n=np.hypot(a,b); ah,bh=a/n,b/n
    f1=np.array([1,-1,0,0])/2**.5; f2=np.array([0,0,1,-1])/2**.5; f3=np.array([bh,bh,-ah,-ah])/2**.5
    Fm=np.stack([f1,f2,f3],1)
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); K=(A+A.conj().T)/2
    u=np.array([a,a,b,b]); uh=u/np.linalg.norm(u)
    C=np.outer(uh,uh)+Fm@(K-1j*np.eye(3))@np.linalg.inv(K+1j*np.eye(3))@Fm.conj().T
    k1,k2=rng.uniform(-3,3,2)
    X=1/np.tan(k1/2); v=1/np.tan(k2/2)
    D=np.diag(np.exp(1j*np.array([k1,-k1,k2,-k2])))
    KT=np.diag([X,-X,v,-v])
    S=Fm.T@KT@Fm
    r=np.array([bh*X,-ah*v])
    S2=np.array([[0,0,r[0]],[0,0,r[1]],[r[0],r[1],0]])
    lhs=np.linalg.det(np.eye(4)-D@C)
    P=np.linalg.det(K-S)
    rhs=16*np.sin(k1/2)**2*np.sin(k2/2)**2*P/np.linalg.det(K+1j*np.eye(3))
    Kp=K[:2,:2]; k=K[:2,2]; adj=np.array([[Kp[1,1],-Kp[0,1]],[-Kp[1,0],Kp[0,0]]])
    P3=K[2,2]*np.linalg.det(Kp)-(k-r).conj()@adj@(k-r)
    mx=max(mx,abs(lhs-rhs)/abs(lhs),abs(S-S2).max()); mx3=max(mx3,abs(P-P3)/abs(P))
print('(4.1) rel err',mx,'(4.3) rel err',mx3)
