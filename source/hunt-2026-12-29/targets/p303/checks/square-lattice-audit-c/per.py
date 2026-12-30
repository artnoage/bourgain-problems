"""periods of X_C: V=omega_-^2, pairings of h_j, b_j, a_j, c_j, E_i^(j) (positive), own normalisation Omega = Res dlog w dlog x dlog y /F, F=p/(z^2 sqrt det)."""
import numpy as np
from lib import *
from scipy.integrate import quad
def agm(a,b):
    a=np.array(a,complex); b=np.array(b,complex)
    for _ in range(60):
        a,b=(a+b)/2,np.sqrt(a*b); s=np.abs(a-b)>np.abs(a+b); b=np.where(s,-b,b)
        if np.all(np.abs(a-b)<=1e-15*np.abs(a)): break
    return a
def ij_arr(A,d,lw):
    """lw = log w = rho + i theta (array). invariants of the quartic D(x)=sum Q_j z^(j-2)/(w^2 det C) x^(j-2)"""
    w=np.exp(lw); z=np.exp(lw/2); P=np.einsum('ijn,nm->ijm',A,np.array([w**0,w,w*w])); 
    a,b,c=P[:,2],P[:,1],P[:,0]; Q=np.zeros((5,len(w)),complex)
    for i in range(3):
        for j in range(3): Q[i+j]+=b[i]*b[j]-4*a[i]*c[j]
    q=np.array([Q[j]*z**(j-2) for j in range(5)])/(w*w*d); e,dd,c,b,a=q
    I=12*a*e-3*b*dd+c*c; J=72*a*c*e+9*b*c*dd-27*a*dd*dd-27*e*b*b-2*c**3; return I/12,-J/432   # invariants of -D (positive on real points)
def cubroots(g2,g3):
    M=np.zeros((len(g2),3,3),complex); M[:,1,0]=M[:,2,1]=1; M[:,0,2]=g3/4; M[:,1,2]=g2/4; return np.linalg.eigvals(M)
def area(A,d,lw):
    g2,g3=ij_arr(A,d,lw); r=cubroots(g2,g3); e1,e2,e3=r[:,0],r[:,1],r[:,2]
    w1=np.pi/agm(np.sqrt(e1-e3),np.sqrt(e1-e2)); w3=1j*np.pi/agm(np.sqrt(e1-e3),np.sqrt(e2-e3)); return np.abs((np.conj(w1)*w3).imag)
def V(C,A,nr=200,nt=800,R=7.0):
    d=np.linalg.det(C); x,g=np.polynomial.legendre.leggauss(nr); u=(1+x)/2; rho=-R*u**3; wr=g/2*R*3*u**2; th=(np.arange(nt)+.5)*2*np.pi/nt; s=0
    for r,wg in zip(rho,wr): s+=wg*area(A,d,r+1j*th).sum()*2*np.pi/nt
    return 4*s
def per_rv(A,d,th):
    """(|per_r|,|per_v|) on the circle"""
    g2,g3=ij_arr(A,d,np.array([1j*th])); g2=g2[0].real; g3=g3[0].real; out=[]
    for sg in (1,-1):
        r=np.roots([4,0,-g2,-sg*g3]); re=[x.real for x in r if abs(x.imag)<1e-10*max(1,np.abs(r).max())]; e1=max(re); o=list(r); o.pop(int(np.argmin([abs(x-e1) for x in r]))); out.append(np.pi/abs(agm([np.sqrt(e1-o[0]+0j)],[np.sqrt(e1-o[1]+0j)])[0]))
    return out   # invariants of -D: real period = per_r ; imaginary = per_v
def arcint(A,d,a,b,which,pts=()):
    f=lambda t: per_rv(A,d,t)[which]
    p=sorted(t for t in pts if a+1e-9<t<b-1e-9); return quad(f,a,b,points=p if p else None,limit=800,epsabs=1e-10,epsrel=1e-10)[0]
def W0(C,lw,n=512):
    """per_{delta_0}(w)=2 pi i w sqrt(det) <1/p_C>, |w|<1; y-integral by residues, x by trapezoid"""
    z=np.exp(lw/2); k=2*np.pi*(np.arange(n)+.5)/n; x=np.exp(1j*k); A=coeffs(C); P=A@np.array([1,z*z,z**4]); X=z*x   # q=XY p ; Y=z y
    al=P[:,2]@np.array([X**0,X,X*X]); be=P[:,1]@np.array([X**0,X,X*X]); ga=P[:,0]@np.array([X**0,X,X*X])
    # p = q/(XY), dy/y: <1/p>_y = (1/2 pi i) oint X Y/(al Y^2+be Y+ga) dY/Y  over |Y|=|z|
    D=np.sqrt(be*be-4*al*ga); y1=(-be+D)/(2*al); y2=(-be-D)/(2*al); i1=np.abs(y1)<abs(z); i2=np.abs(y2)<abs(z); v=X*np.where(i1&~i2,1/D,np.where(i2&~i1,-1/D,0)); return 2j*np.pi*z*z*np.sqrt(np.linalg.det(C)+0j)*v.mean()
def Iint(C,lw1,n=1024,m=60,far=16.0):
    """I(w1)=int_0^{w1} per_{delta0} dlog w along the ray"""
    x,g=np.polynomial.legendre.leggauss(m); u=(1+x)/2; t=far*u**3; wt=g/2*far*3*u**2; return -sum(a*W0(C,lw1-b,n) for a,b in zip(wt,t))*(-1)
