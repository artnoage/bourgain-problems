# Linearised hidden case at the even potential v0 = sum_j 2 c_j cos(2 pi j x):  T b = sum_k b_k g_k(e),
# g_k(e) = k-th Fourier coefficient (upper) of G_0(e,x+iy) minus the reflected one.  Singular values and sign of a finite-section determinant.
import numpy as np, sys
from t12_svd import curve
def pot(c,z): return sum(2*a*np.cos(2*np.pi*j*z) for j,a in c.items())
def Tmat(c,om,y,h,e,K,Nx=768,nit=40):
    # columns scaled by exp(-2 pi k h); g_k(e)= [G_0(e,.+iy)]^_k e^{2 pi k y} - [..]^_{-k} e^{-2 pi k y}
    x=np.arange(Nx)/Nx; z=x+1j*y; ks=np.arange(1,K+1); rows=[]
    V=[pot(c,z+j*om) for j in range(-nit,nit+1)]
    for ce in np.array_split(e,max(1,len(e)//80)):
        E=ce[:,None]
        mp=E-V[2*nit][None,:]; mm=E-V[0][None,:]
        for j in range(nit-1,0,-1):
            mp=E-V[nit+j][None,:]-1/mp; mm=E-V[nit-j][None,:]-1/mm
        G=1/(E-V[nit][None,:]-1/mp-1/mm)
        g=np.fft.fft(G,axis=1)/Nx
        rows.append(g[:,1:K+1]*np.exp(2*np.pi*ks*(y-h))[None,:]-g[:,Nx-ks]*np.exp(-2*np.pi*ks*(y+h))[None,:])
    return np.concatenate(rows)
def polybasis(e,K):
    # real-coefficient polynomials orthonormal for Re sum conj(p) q / N on the points e (upper half) -- Arnoldi
    N=len(e); s=np.abs(e).max(); Q=np.zeros((N,K),complex); q=np.ones(N,complex); Q[:,0]=q
    ip=lambda a,b: (np.conj(a)*b).real.sum()/N
    for k in range(1,K):
        q=e/s*Q[:,k-1]
        for _ in range(2):
            for j in range(k): q=q-ip(Q[:,j],q)*Q[:,j]
        Q[:,k]=q/np.sqrt(ip(q,q))
    return Q
def analyse(c,om,h,dy,e,K,Ks=None,lam=1.0,Nx=768,nit=40):
    M=Tmat(c,om,h+dy,h,e,K,Nx,nit); N=len(e); Q=polybasis(e,K)
    A=np.concatenate([M.real,M.imag])/np.sqrt(N); QQ=np.concatenate([Q.real,Q.imag])/np.sqrt(N)
    B=QQ.T@A
    ks=np.arange(1,K+1); res={}
    for par in (1,0):
        idx=np.where(ks%2==par)[0]
        sv=np.linalg.svd(A[:,idx],compute_uv=False)*lam
        # parity: g_k has parity k-1 in e -> polynomials of degree k-1 same index
        sg=[np.linalg.slogdet(B[np.ix_(idx[idx<k],idx[idx<k])])[0] for k in (Ks or (K,))]
        res[par]=(sv[-3:],sg)
    return A,B,res
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); dy=float(sys.argv[3]); K=int(sys.argv[4]); om=float(sys.argv[5])
    N=2*K; e=curve(lam,om,h,N,int(40/(np.log(lam)+2*np.pi*h))+30)
    for d in [float(s) for s in sys.argv[6:]]:
        A,B,r=analyse({1:lam,3:d},om,h,dy,e,K,(K//2,3*K//4,K),lam)
        print(f'd={d:+.5f} odd k: '+' '.join(f'{s:.3e}' for s in r[1][0])+' sgn '+' '.join(f'{int(s):+d}' for s in r[1][1])+'| even k: '+' '.join(f'{s:.3e}' for s in r[0][0])+' sgn '+' '.join(f'{int(s):+d}' for s in r[0][1])); sys.stdout.flush()
