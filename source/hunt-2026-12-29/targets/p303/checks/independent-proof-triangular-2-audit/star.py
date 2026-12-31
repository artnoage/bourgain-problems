"""Lemma 5.2 (at most one zero of f on (0,t1)), Lemma 5.3 (f=4(gh+ek)^2>0 on Phi=1): 2 million random rays, incl. nearly degenerate ones"""
import numpy as np
from crit import mu
rng=np.random.default_rng(3)
def V(n,deg=0):
    a=rng.normal(size=(n,3)); a-=a.mean(1,keepdims=True)
    return a
tot=0; maxroots=0; bad=0; minsl=9
for rep in range(20):
    n=100000; x=V(n); y=V(n)*10**rng.uniform(-4,4,(n,1))
    if rep%4==1: x[:,1]=x[:,0]*(1+1e-6*rng.normal(size=n)); x[:,2]=-x[:,0]-x[:,1]
    if rep%4==2: y[:,1]=y[:,0]*(1+1e-6*rng.normal(size=n)); y[:,2]=-y[:,0]-y[:,1]
    if rep%4==3: x*=0; 
    s=np.sqrt((x**2).sum(1)+(y**2).sum(1)); x/=s[:,None]; y/=s[:,None]
    I,J=np.meshgrid(range(3),range(3),indexing='ij')
    b=x[:,(-I-J)%3]+y[:,(J-I)%3]            # n x 3 x 3
    t1=1/np.max(-3*b.reshape(n,9),axis=1)
    nx=(x**2).sum(1); ny=(y**2).sum(1); c3=4*(x.prod(1)+y.prod(1)); c2=-(nx+ny)/3; c4=-(nx-ny)**2/4
    # roots in u=1/t of u^4/27 + c2 u^2 + c3 u + c4 = 0
    A=np.zeros((n,4,4)); A[:,0,1:]=-27*np.stack([c2,c3,c4],1); A[:,0,0]=0; A[:,1,0]=A[:,2,1]=A[:,3,2]=1
    u=np.linalg.eigvals(A)
    real=abs(u.imag)<1e-7
    cnt=(real&(u.real>1/t1[:,None]*(1+1e-7))).sum(1)
    tot+=n; maxroots=max(maxroots,cnt.max()); bad+=(cnt>1).sum()
    if (cnt>1).any():
        i=np.nonzero(cnt>1)[0][:3]; print("rep",rep,"rays with >1 root:",(cnt>1).sum()); print(u[i],1/t1[i])
print("rays",tot,"max number of zeros in (0,t1):",maxroots,"bad",bad)
# Lemma 5.3
mn=9; er=0; mB=9
for _ in range(20000):
    x=V(1)[0]*10**rng.uniform(-2,2); y=V(1)[0]
    m1,m2=mu(x),mu(y); P=3*(m1+m2); x=x/P; y=y/P; m1/=P; m2/=P
    B=np.array([[1/3+x[(-i-j)%3]+y[(j-i)%3] for j in range(3)] for i in range(3)])
    L2=B[0]*B[1]; f=4*L2[0]*L2[1]-(L2[2]-L2[0]-L2[1])**2
    def sg(v,m):
        s=np.sqrt(np.maximum(v+m,0)); s[np.argmin(v)]*=-1; return s
    s,r=sg(x,m1),sg(y,m2); e,g,h,k=s.sum(),r.sum(),s.prod(),r.prod()
    er=max(er,abs(f-4*(g*h+e*k)**2),abs(e*e+g*g-1)); mn=min(mn,f); mB=min(mB,B.min())
print("Lemma 5.3: min f on 20000 random points of Phi=1: %.2e, min B_ij %.2e, max error of the identity %.1e"%(mn,mB,er))
