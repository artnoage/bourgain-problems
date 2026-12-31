# all eigenfunctions of a finite box near f(0), f=u*lambda*delta_0, theta_2=theta_1+1/2: spread along the diagonal versus s=lambda(E-f(0))
import numpy as np, scipy.linalg as la
from lyap import lyap,v,dv
gold=(np.sqrt(5)-1)/2
def box(lam,f,eta,om,th,L):
    r=np.arange(L); n=L*L; I=lambda i,j:i*L+j
    A=np.zeros((n,n))
    a=np.arange(n)
    ii,jj=np.divmod(a,L)
    A[a,a]=lam*v(th+ii*om)+lam*v(th+.5+eta+jj*om)+np.array([lam*f.get(int(d),0.) for d in ii-jj])
    for i in range(L):
        for j in range(L):
            if i+1<L: A[I(i,j),I(i+1,j)]=A[I(i+1,j),I(i,j)]=1
            if j+1<L: A[I(i,j),I(i,j+1)]=A[I(i,j+1),I(i,j)]=1
    return A,ii,jj
L=70
for u in (2.5,3.0,0.5,1.0):
    for th in (0.1234,):
        lam=10.; A,ii,jj=box(lam,{0:u},0.,gold,th,L)
        thr=2*u/np.sin(np.pi*gold)**2     # = lambda r_omega in units of s
        win=6*thr/lam
        w,P=la.eigh(A,subset_by_value=(lam*u-win,lam*u+win))
        s=(w-lam*u)*lam
        c=(ii+jj)/2
        diag=(P[np.abs(ii-jj)<=1]**2).sum(0)
        mean=(P**2*c[:,None]).sum(0); sd=np.sqrt((P**2*(c[:,None]-mean)**2).sum(0))
        sel=diag>0.5
        print("u=",u,"lambda=10, box",L,"x",L,": lambda r_omega=%.3f"%thr,"; eigenfunctions in window:",len(w),", with >50% on |n1-n2|<=1:",sel.sum())
        rat=s/thr
        for a,b in ((-6,-2),(-2,-1.1),(-1.1,-0.9),(-0.9,-0.5),(-0.5,-0.1),(-0.1,0.1),(0.1,0.5),(0.5,0.9),(0.9,1.1),(1.1,2),(2,6)):
            m=sel&(rat>a)&(rat<=b)
            if m.sum(): 
                LL=[lyap(v,dv,(0,u,0),x,0.,gold,N=1500,nph=16)[0] for x in s[m][:40]]
                print("   s/(lambda r) in (%.1f,%.1f]: %3d eigenfunctions; std along the diagonal: median %.2f, max %.2f;  Lyapunov exponent of (27.1): min %.3f, median %.3f"%(a,b,m.sum(),np.median(sd[m]),sd[m].max(),min(LL),np.median(LL)))
