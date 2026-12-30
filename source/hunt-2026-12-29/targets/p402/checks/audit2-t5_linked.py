"""Theorem 5 for d=3 (linked circles in S^3): two families of three caps with centres on K1 and K2, |x-y|^2=2 on K1 x K2.
Operator norm on L^2(mu) of the kernel |x-y|^{2iT} chi(x,y); predicted: norm >= c T^{-(delta_G-delta')} for all T.
Control (d=2): the same two families in S^2 on two orthogonal great circles (not linked).  Floating point illustration."""
import numpy as np, sys
sys.path.insert(0,'.')
from capgroup import *
rng=np.random.default_rng(0)
def norm(K):
    v=rng.normal(size=K.shape[1])+1j*rng.normal(size=K.shape[1]); v/=np.linalg.norm(v); l=0
    for _ in range(400):
        w=K.conj().T@(K@v); l2=np.linalg.norm(w); v=w/l2
        if abs(l2-l)<1e-9*l2: break
        l=l2
    return np.sqrt(l2)
def fam(rho,eps,plane,D):
    out=[]
    for x in (-2.2,0,2.2):
        a=np.zeros(D-1); a[0]=x*eps
        n=ball_vec(a,rho*eps); m=np.zeros(D+1)
        m[plane[0]]=n[0]; m[plane[1]]=n[D-1]; m[-1]=n[-1]; out.append(m)
    return out
def run(D,p1,p2,rho,eps,label,ks):
    v1=fam(rho,eps,p1,D); v2=fam(rho,eps,p2,D)
    d1=ps(v1,1e-3*eps)[0]; dG=ps(v1+v2,1e-3*eps)[0]
    print("==",label,"rho=%.2f eps=%.3f  delta'=%.5f  delta_G=%.5f  delta_G-delta'=%.5f"%(rho,eps,d1,dG,dG-d1),flush=True)
    old=None
    for k in ks:
        T=2.0**k
        s,C,th,m,w=ps(v1+v2,0.2/T)
        if len(C)>7000: break
        q=np.sqrt(m); r=np.sqrt(np.maximum(0,2-2*C@C.T))
        chi=np.clip((r-0.3)/0.3,0,1); chi=chi*chi*(3-2*chi)
        with np.errstate(divide='ignore'):
            K=np.where(chi>0,np.exp(2j*T*np.log(np.maximum(r,1e-9)))*chi,0)*q[:,None]*q[None,:]
        f=np.array([x[0]<3 for x in w]); dev=np.abs(r[np.ix_(f,~f)]**2-2)
        n=norm(K); sh=(np.outer(m[f],m[~f])*(dev<1/T)).sum()/(m[f].sum()*m[~f].sum())
        print("   T=2^%-2d N=%5d norm %.4f  slope %s  norm*T^(delta_G-delta')=%.3f  share of pairs with ||x-y|^2-2|<1/T: %.3f"%(k,len(C),n,"  -   " if old is None else "%.4f"%np.log2(old/n),n*T**(dG-d1),sh),flush=True)
        old=n
if __name__=="__main__":
    for eps,ks in ((0.1,range(4,13)),(0.03,range(5,15)),(0.01,range(6,16)),(0.003,range(8,18))):
        run(4,(0,3),(1,2),1.0,eps,"d=3 linked circles",ks)
    for eps,ks in ((0.1,range(4,13)),(0.03,range(5,15)),(0.01,range(6,16))):
        run(3,(0,2),(2,1),1.0,eps,"d=2 control",ks)
