# d=5 (p=1.8<2, n=3): full PDE in (rho1,rho2,z), sinc collocation, even in z, tensor preconditioner, Newton-GMRES.
# Test of (A.1): M - c m1 m2 - c'(t+1/t) -> 0. Numerical evidence only.
import numpy as np, sys, time
from scipy.sparse.linalg import LinearOperator, gmres
from scipy.interpolate import BarycentricInterpolator
from math import pi, sqrt
from ground import ground, consts
d=5; p=1+4/d
q=consts(d,N=200); c=q['c']; cp=q['cp']
r,u,ur,wq=ground(d-2,p,2.0,N=200)
bi=BarycentricInterpolator(r,u)
def U2(R):
    R=np.asarray(R); out=np.zeros_like(R); s=R<r[0]-1e-9; out[s]=bi(R[s]); return out
def sincD2(N,h):
    i=np.arange(N); K=i[:,None]-i[None,:]
    D=-2*(-1.)**K/(h*h*np.where(K==0,1,K)**2); D[i,i]=-pi**2/(3*h*h); return D
def sincD1(N,h):
    i=np.arange(N); K=i[:,None]-i[None,:]
    D=(-1.)**K/(h*np.where(K==0,1,K)); D[i,i]=0; return D
def sincD2even(N,h):
    # grid z_i=(i+1/2)h, i=0..N-1, even functions: full grid index i and -i-1
    full=sincD2(2*N,h); a=full[N:,N:]; b=full[N:,:N][:,::-1]; return a+b
def solve(m1,m2,N=100,Lh=11.0,tol=1e-10,verbose=False,G0=None):
    x=np.linspace(-Lh,Lh,N); h=x[1]-x[0]; Nz=N//2; z=(np.arange(Nz)+.5)*h
    t1=sqrt(2)*m1+x; t2=sqrt(2)*m2+x; assert t1[0]>0 and t2[0]>0
    D=sincD2(N,h); Dz=sincD2even(Nz,h)
    A1=-D+np.diag(1/3+(m1**2-.25)/t1**2); A2=-D+np.diag(1/3+(m2**2-.25)/t2**2); A3=-Dz+np.eye(Nz)/3
    e1,Q1=np.linalg.eigh(A1); e2,Q2=np.linalg.eigh(A2); e3,Q3=np.linalg.eigh((A3+A3.T)/2)
    E=e1[:,None,None]+e2[None,:,None]+e3[None,None,:]
    def T(f,a,b,cc):
        g=np.tensordot(a,f,axes=(1,0)); g=np.einsum('jk,ikl->ijl',b,g,optimize=True); return g@cc.T
    Ainv=lambda f: T(T(f,Q1.T,Q2.T,Q3.T)/E,Q1,Q2,Q3)
    sc2=2*m1*m2; w1=(sc2/np.outer(t1,t2))**((p-1)/2); w1=w1[:,:,None]
    X1,X2,Z=np.meshgrid(x,x,z,indexing='ij')
    G=U2(np.sqrt(X1**2+X2**2+Z**2))
    shp=G.shape; n=G.size
    if G0 is not None: G=G0.copy()
    else: G=U2(np.sqrt((X1-.12)**2+(X2-.12)**2+Z**2))
    s1=s2=0.0
    for it in range(25):
        F=G-Ainv(w1*np.abs(G)**(p-1)*G)
        k=p*w1*np.abs(G)**(p-1)
        op=LinearOperator((n,n),matvec=lambda v:(v.reshape(shp)-Ainv(k*v.reshape(shp))).ravel())
        dg,info=gmres(op,F.ravel(),rtol=1e-8,atol=0,restart=60,maxiter=10)
        dg=dg.reshape(shp); G=G-dg; nr=np.max(np.abs(dg))/np.max(np.abs(G))
        if verbose: print(it,nr,info,flush=True)
        if nr<tol: break
    M=4*pi**2*sc2*2*np.sum(G*G)*h**3
    P=4*pi**2*sc2*2*np.sum(w1*np.abs(G)**(p+1))*h**3
    s1=np.sum(G*G*X1)/np.sum(G*G); s2=np.sum(G*G*X2)/np.sum(G*G)
    return M, 2/(d+2)*P/M-1, G.min()/G.max(), nr, s1, s2, G
if __name__=="__main__":
    print("d=5: c=%.8f c'=%.8f c'/c=%.6f"%(c,cp,cp/c),flush=True)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 90; Lh=float(sys.argv[2]) if len(sys.argv)>2 else 11.
    G=None
    for (m1,m2) in [(12,12),(16,16),(24,24),(36,36),(48,48),(24,48),(12,24),(12,36),(24,72)]:
        t0=time.time(); M,chk,gm,nr,s1,s2,G=solve(m1,m2,N=N,Lh=Lh,G0=G); t=m1/m2; D=M-c*m1*m2-cp*(t+1/t)
        print("m=(%d,%d) N=%d: M=%.6f M-c m1m2=%.4f c'(t+1/t)=%.4f diff=%.4f diff*m1m2=%.1f | Pohozaev %.1e, min/max %.1e, step %.1e, centre %.4f %.4f, %.0fs"%(m1,m2,N,M,M-c*m1*m2,cp*(t+1/t),D,D*m1*m2,chk,gm,nr,s1,s2,time.time()-t0),flush=True)
