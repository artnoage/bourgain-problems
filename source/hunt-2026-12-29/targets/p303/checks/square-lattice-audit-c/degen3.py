"""as degen.py, with 50-digit structure (structmp.py) and V from the area integral"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sys
import numpy as np, mpmath as mp
from degen_core import cases, rng, expi, randherm, coeffs
from structmp import Coin
from flowlib import Ival
from per import area
import warnings; warnings.filterwarnings('ignore')
def robust(a,f=1e3):
    m=np.nanmedian(a); return np.where(np.isfinite(a)&(a<f*m),a,m)      # isolated failures of the double-precision cubic
def V2(C,A,flat,nr=160,nt=1501,R=7.0):
    """V = 4 int_{|w|<1} area dlog|w| darg w; for coins near a flat band (non-minimal fibre at w = 1) log-polar coordinates around w = 1"""
    d=np.linalg.det(C); x,g=np.polynomial.legendre.leggauss(nr); u=(1+x)/2; rho=-R*u**3; wr=g/2*R*3*u**2; th=(np.arange(nt)+.5)*2*np.pi/nt-np.pi; s=0
    for r,wg in zip(rho,wr):
        a=robust(area(A,d,r+1j*th),1e6 if flat else 1e3)
        if flat: a=np.where(r*r+th*th>1,a,0)
        s+=wg*a.sum()*2*np.pi/nt
    if flat:
        L=np.log(10.)*5; x,g=np.polynomial.legendre.leggauss(300); lr=-L*(1+x)/2; ph,gp=np.polynomial.legendre.leggauss(200); ph=np.pi+ph*np.pi/2; gp=gp*np.pi/2
        for l,wl in zip(lr,g*L/2): s+=wl*np.exp(2*l)*(gp@robust(area(A,d,np.exp(l)*np.exp(1j*ph)),1e4))
    return 4*s
def show(C,eps,flat):
    c=Coin(C); re,no,ty,ph=c.struct(); N=[p for p in ph if p[2]=='N']; G=[p for p in ph if p[2]=='G']
    if len(N)!=2 or len(G)!=2: return "  eps %.0e r=%d types %s: N %d G %d ??"%(eps,len(re),''.join(ty),len(N),len(G))
    C=np.array([[complex(c.C[i,j]) for j in range(4)] for i in range(4)]); A=coeffs(C); d=np.linalg.det(C); sq=np.sqrt(d+0j)
    IN=[Ival(C,A,1j*float(p[0])-1e-9,sq).real for p in N]; IG=[Ival(C,A,1j*float(p[0])-1e-9,sq).imag for p in G]
    V=V2(C,A,flat); n=[2*abs(x)/np.sqrt(V) for x in IN+IG]
    return "  eps %.0e r=%2d V=%9.2f  V*min^2 %8.2f  z1,z2 = %.4f %.4f  g1,g2 = %.4f %.4f  min %.4f | N at %.3f %.3f (lengths %.1e %.1e)  G at %.3f %.3f (%.1e %.1e)"%(eps,len(re),V,V*min(n)**2,*n,min(n),*[float(p[0]) for p in N],*[float(p[1]) for p in N],*[float(p[0]) for p in G],*[float(p[1]) for p in G])
if __name__=="__main__":
    for name,f in cases[1:]:
        for rep in range(2):
            Cb=f(); H=randherm(rng); H/=np.linalg.norm(H); print(name,flush=True)
            for eps in (1e-1,1e-2,1e-3,1e-4,1e-5):
                try: print(show(Cb@expi(H,eps),eps,'Grover' in name),flush=True)
                except Exception as e: print("  eps %.0e exception %s"%(eps,str(e)[:80]),flush=True)
