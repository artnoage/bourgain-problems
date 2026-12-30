# Track zeros d*(omega) of the linearised operator at v0 = 2 lam cos 2 pi x + 2 d cos 6 pi x (odd harmonics)
import numpy as np, sys
from gen import *
def mat(lam,om,d,h,dy,K,N,e):
    M=Tmat({1:lam,3:d},om,h+dy,h,e,K,1024,40); idx=np.arange(0,K,2)
    return st_mat(M[:,idx])*lam
def st_mat(M): return np.concatenate([M.real,M.imag])/np.sqrt(len(M))
def curve_for(lam,om,h,N,d): return curve({1:lam,3:d},om,np.log(lam)+2*np.pi*h,N,int(40/(np.log(lam)+2*np.pi*h))+30)
def mu(A,l,r):
    m,n=A.shape; B=np.zeros((m+1,n+1)); B[:m,:n]=A; B[:m,n]=l; B[m,:n]=r; rhs=np.zeros(m+1); rhs[-1]=1
    x=np.linalg.lstsq(B,rhs,rcond=1e-14)[0]; return x[-1],x[:-1]
def zero(lam,om,h,dy,K,d0,l,r,step=2e-4,it=12,fixcurve=True):
    N=2*K; e=curve_for(lam,om,h,N,d0)
    a=d0; fa=mu(mat(lam,om,a,h,dy,K,N,e),l,r)[0]; b=d0+step; fb,x=mu(mat(lam,om,b,h,dy,K,N,e),l,r)
    for _ in range(it):
        if fb==fa: break
        c=b-fb*(b-a)/(fb-fa)
        if abs(c-b)>0.01: c=b+0.01*np.sign(c-b)
        a,fa=b,fb; b=c; fb,x=mu(mat(lam,om,b,h,dy,K,N,e),l,r)
        if abs(b-a)<1e-11: break
    A=mat(lam,om,b,h,dy,K,N,e); U,S,Vt=np.linalg.svd(A,full_matrices=False)
    return b,fb,(fb-fa)/(b-a) if b!=a else np.nan,S,U[:,-1],Vt[-1]
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); dy=float(sys.argv[3]); K=int(sys.argv[4]); d=float(sys.argv[5]); oms=np.arange(float(sys.argv[6]),float(sys.argv[7])+1e-12,float(sys.argv[8]))
    e=curve_for(lam,oms[0],h,2*K,d); U,S,Vt=np.linalg.svd(mat(lam,oms[0],d,h,dy,K,2*K,e),full_matrices=False); l,r=U[:,-1],Vt[-1]
    prev=None
    for om in oms:
        d1,f,sl,S,l,r=zero(lam,om,h,dy,K,d if prev is None else 2*d-prev,l,r)
        prev,d=(d,d1) if prev is not None else (d1,d1)
        pk=(np.abs(r).argmax()*2+1)
        print(f'om={om:.5f} d*={d1:.8f} mu={f:.1e} S last3 {S[-3]:.2e} {S[-2]:.2e} {S[-1]:.2e} peak k={pk} y_c={np.log(lam/(3*abs(d1)))/(4*np.pi):.3f}'); sys.stdout.flush()
