# d=2, cubic: vortex W=e^{i m th}R(r). Spectrum of the linearised operator A=-iL in the angular sectors l, number n of negative
# directions of B, dimension of E^u.  Illustration for Prop. B.2 (dim E^u=dim E^s<=n; exponential instability does occur). Evidence only.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def setup(L=22.,N=140):
    # Chebyshev on [0,L] in r, via polar trick (diameter) : use full diameter grid with parity
    M=2*N+1
    x=np.cos(np.pi*np.arange(M+1)/M); c=np.hstack([2,np.ones(M-1),2])*(-1.)**np.arange(M+1)
    X=np.tile(x,(M+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(M+1)); D-=np.diag(D.sum(axis=1)); D/=L; x=x*L
    n2=(M+1)//2; r=x[1:n2]     # r>0, without boundary point r=L
    D2=D@D
    def ops(par):
        # par=+1 even, -1 odd extension
        a=D2[1:n2,1:n2]+par*D2[1:n2,::-1][:,1:n2]; b=D[1:n2,1:n2]+par*D[1:n2,::-1][:,1:n2]
        return a+np.diag(1/r)@b
    return r,ops
r,ops=setup()
def Dk(k): return -ops(1 if k%2==0 else -1)+np.diag(k*k/r**2)
def vortex(m):
    A=Dk(m)+np.eye(len(r)); Ai=np.linalg.inv(A)
    # quadrature weights for int f r dr : from inverse of derivative operator (Clenshaw-Curtis on the diameter)
    R=r**m*np.exp(-((r-np.sqrt(2)*m)**2)/2) if m>0 else 3*np.exp(-r**2)
    w=weights()
    for it in range(2000):
        q=np.sum(w*(A@R)*R)/np.sum(w*R**4); Rn=q**1.5*(Ai@R**3); d=np.max(np.abs(Rn-R)); R=Rn
        if d<1e-12: break
    for it in range(20):
        F=A@R-R**3; dR=np.linalg.solve(A-np.diag(3*R**2),F); R=R-dR
        if np.max(np.abs(dR))<1e-13: break
    return R
def weights():
    # int_0^L f(r) r dr for f with f(L)=0, f r even-extended: Clenshaw-Curtis on [-L,L] applied to |r| f is not smooth; use Gauss via interpolation
    from scipy.interpolate import BarycentricInterpolator
    global _w
    try: return _w
    except NameError: pass
    # Fourier-type weights: solve moments with even polynomials r^2=s: int f(r) r dr = 1/2 int g(s) ds for even f ; the nodes s=r^2
    s=r**2; L2=22.**2; n=len(s)
    T=np.cos(np.outer(np.arange(n),np.arccos(np.clip(2*s/L2-1,-1,1))))
    k=np.arange(n); mom=np.where(k%2==0,2/(1-k.astype(float)**2+(k==1)),0.)*L2/2/2
    _w=np.linalg.lstsq(T,mom,rcond=None)[0]; return _w
def report(m,lmax):
    R=vortex(m); w=weights(); mass=2*np.pi*np.sum(w*R**2)
    print("m=%d mass/(2pi int R0^2) = %.5f"%(m,mass/(2*np.pi*np.sum(w*vortex(0)**2))),flush=True)
    ntot=0; utot=0; ktot=0
    I=np.eye(len(r))
    for l in range(0,lmax+1):
        Hp=Dk(m+l)+I-2*np.diag(R**2); Hm=Dk(m-l)+I-2*np.diag(R**2); V=np.diag(R**2)
        Lb=np.block([[Hp,-V],[-V,Hm]]); Ab=np.block([[-1j*Hp,1j*V],[-1j*V,1j*Hm]])
        eL=np.sort(np.linalg.eigvals(Lb).real); mu=np.linalg.eigvals(Ab)
        nneg=int(np.sum(eL<-1e-3)); nker=int(np.sum(np.abs(eL)<1e-3))
        un=[z for z in mu if z.real>5e-2 and abs(z)<50]
        # real dimensions: sector l>0: complex pair (f,g) -> factor 2; l=0: real structure g=conj f -> factor 1
        fac=1 if l==0 else 2
        ntot+=fac*nneg; ktot+=fac*nker; utot+=fac*len(un)
        print("  l=%d: negative eig of L: %s  kernel dim %d ; eigenvalues of A with Re>0: %s"%(l,np.round(eL[eL<-1e-3],5),nker,np.round(un,5)),flush=True)
    print("  => n(L) = %d (real dim), dim ker L = %d, dim E^u = %d <= n : %s"%(ntot,ktot,utot,utot<=ntot),flush=True)
for m,lm in [(0,2),(1,5),(2,8)]: report(m,lm)
