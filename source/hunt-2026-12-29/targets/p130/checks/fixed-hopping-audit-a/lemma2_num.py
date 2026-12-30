import numpy as np
from scipy.linalg import eigh_tridiagonal
from T1norm import cells, overlap_kernel
rng=np.random.default_rng(21)
def eig(V): return eigh_tridiagonal(V,np.ones(len(V)-1))
def Tmat(W,lam,L=8,m=300):
    a,b=cells(L,m); n=len(a); h=n//2; M=overlap_kernel(a,b,W,lam)
    perm=np.concatenate([np.arange(h)[::-1],h+np.arange(h)[::-1]]); return M[:,perm]
for W in (2.,4.,8.):
    n=120; S=400; x=20; acc=np.zeros(n)
    for s in range(S):
        E,U=eig(rng.uniform(0,W,n)); A=np.abs(U); acc+=A@A[x]
    acc/=S
    ds=[1,5,10,20,40,80]; bound=[]
    Ts=[Tmat(W,l) for l in np.linspace(-2,W+2,7)]
    for d in ds:
        bound.append((W+4)/W*max(np.linalg.norm(np.linalg.matrix_power(T,d-1),2) for T in Ts))
    print('W=%g: E sum|phi_j(x)phi_j(x+d)|, d=%s: %s ; right side of (2.3) (discretised T_1): %s'%(W,ds,['%.1e'%acc[x+d] for d in ds],['%.1e'%b for b in bound]))
# Lemma 2: counting inequality and labels with the empirical decay rate gamma: smallest t for which (2.6) holds, then check (2.4),(2.9)
for W,gam in ((2.,0.02),(4.,0.05),(8.,0.2)):
    for N in (300,1000):
        V=rng.uniform(0,W,2*N+1); E,U=eig(V); A=np.abs(U); D=A@A.T; s=np.arange(-N,N+1); w=np.maximum(1,np.abs(s)); r=np.abs(s[:,None]-s[None,:])
        t=(D/(w[None,:]**2*(1+r)**2*np.exp(-gam*r))).max(); t=max(t,3.)
        xb=A.argmax(0)-N; o=np.argsort(xb,kind='stable'); xj=xb[o]
        Pcnt=np.array([(xb<=y).sum() for y in s]); R=8/gam*np.log(t*w)
        up=(Pcnt<=s+N+1+R+.5).all(); lowb=(Pcnt[:-1]>=s[:-1]+N+1-R[1:]-.5).all()
        lab=(np.abs(xj-s)<=2+8/gam*np.log(t*np.maximum(1,np.abs(xj)))).all()
        phi=A[:,o]; dec=(phi<=(t*w[xj+N])**3*np.exp(-gam/2*np.abs(s[:,None]-xj[None,:]))).all()
        dec2=(phi<=(t*w)**24.*np.exp(-gam/2*np.abs(s[:,None]-s[None,:]))).all(); four=((phi**4).sum(0)>=(t*w)**-3.).all()
        print('W=%g N=%d gamma=%g: t=%.2f, (2.9) %s %s, (2.4) labels %s decay %s, (2.5) %s %s, max|x_j-j|=%d'%(W,N,gam,t,up,lowb,lab,dec,dec2,four,np.abs(xj-s).max()))
