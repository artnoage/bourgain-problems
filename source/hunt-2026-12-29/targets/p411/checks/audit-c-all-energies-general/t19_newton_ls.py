# As t15, but bordered least squares (no projection onto polynomials).  args: lam h dy K om d0 s [parity 1=odd harmonics]
import numpy as np, sys
from gen import curve,st
from t15_newton import a_and_jac,norm_branch
def solve(lam,h,dy,K,om,d0,s,Nx=1024,nit=40,verbose=True,u0=None,ustart=None,dstart=None,Nfac=2):
    N=Nfac*K; level=np.log(lam)+2*np.pi*h
    e=curve({1:lam,3:d0},om,level,N,int(40/level)+30)
    odd=np.arange(1,K+1,2); w=np.exp(-2*np.pi*h*odd); c=np.zeros(K); b=np.zeros(K); c[0]=lam; c[2]=d0
    dirs=[('s',k) for k in odd]
    a,J=a_and_jac(c,b,om,h+dy,h,e,Nx,nit,dirs)
    A=np.array([st(J[:,i]*w[i]) for i in range(len(odd))]).T
    U,S,Vt=np.linalg.svd(A,full_matrices=False)
    if u0 is None: u0=Vt[-1]*np.sign(Vt[-1][np.abs(Vt[-1]).argmax()])
    if verbose: print('three smallest singular values (times 4 pi lam):',S[-3:]*lam*4*np.pi)
    u=s*u0 if ustart is None else ustart; d=d0 if dstart is None else dstart
    for it in range(15):
        b[odd-1]=w*u; c[2]=d
        a,J=a_and_jac(c,b,om,h+dy,h,e,Nx,nit,dirs+[('c',3)]); a=norm_branch(a)
        r=np.concatenate([st(a),[u0@u-s]])
        MM=np.zeros((len(r),len(odd)+1)); MM[:-1,:-1]=np.array([st(J[:,i]*w[i]) for i in range(len(odd))]).T; MM[:-1,-1]=st(J[:,-1]); MM[-1,:-1]=u0
        dx=np.linalg.lstsq(MM,-r,rcond=1e-15)[0]
        if verbose: print(f'it {it}: d={d:.12f} max|a| on curve={np.abs(a).max():.2e} step u {np.abs(dx[:-1]).max():.1e} step d {abs(dx[-1]):.1e}')
        if not np.isfinite(dx).all() or np.abs(a).max()>0.24: return None
        u=u+dx[:-1]; d=d+dx[-1]
        if np.abs(dx).max()<1e-13: break
    b[odd-1]=w*u; c[2]=d
    return dict(d=d,u=u,u0=u0,b=b.copy(),c=c.copy(),e=e,res=np.abs(a).max(),odd=odd,S=S)
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); dy=float(sys.argv[3]); K=int(sys.argv[4]); om=float(sys.argv[5]); d0=float(sys.argv[6]); s=float(sys.argv[7])
    R=solve(lam,h,dy,K,om,d0,s)
    if R:
        print('u =',np.array2string(R['u'],precision=3)); print('b_odd =',np.array2string(R['b'][R['odd']-1],precision=6))
        np.savez(f'hid_{om}_{d0}_{s}_{K}.npz',c=R['c'],b=R['b'],om=om,lam=lam,h=h)
