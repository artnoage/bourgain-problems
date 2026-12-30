"""Module for the test of Lemma 7.2: periods of the K3 surface of a coin (floating point), det C = 1 not required.
AS(t1,t2): pairing of omega_- with the sphere over the arc t1 < theta < t2 (z = e^{i theta}) between two consecutive saddle levels;
Ah(t): pairing with the hidden class of the N-phase through e^{i t}; V: omega_-^2 = const * int A(w) d^2w. All with the same normalisation."""
import numpy as np
from critlib import ABC
GX,GW=np.polynomial.legendre.leggauss(48); GX2,GW2=np.polynomial.legendre.leggauss(400)
def Kc(m):
    """complete elliptic integral K(m) for complex m, by the arithmetic-geometric mean"""
    a=np.ones_like(m,complex); b=np.sqrt(1-m.astype(complex))
    for _ in range(60):
        a,b=(a+b)/2,np.sqrt(a*b); s=np.abs(a-b)>np.abs(a+b); b=np.where(s,-b,b)
        if np.all(np.abs(a-b)<1e-15*np.abs(a)): break
    return np.pi/2/a
class Per:
    def __init__(s,C): s.A=ABC(C); s.nd=np.linalg.det(C)
    def P(s,z): return np.tensordot(s.A,z**np.arange(5),axes=(2,0))
    def Q(s,z):
        P=s.P(z); return (np.convolve(P[1],P[1])-4*np.convolve(P[2],P[0]))/(z**4*s.nd)
    def D(s,q,k): x=np.exp(1j*k); return -(np.polyval(q[::-1],x)/x**2).real                     # D > 0: real points of the curve over e^{ik}
    def phase(s,th):
        """real zeros (angles) and the other zeros of the quartic at the level z = e^{i th}"""
        q=s.Q(np.exp(1j*th)); r=np.roots(q[::-1]); on=[x for x in r if abs(abs(x)-1)<1e-7]; off=[x for x in r if abs(abs(x)-1)>=1e-7]
        return q,np.sort(np.angle(on)) if on else np.array([]),off
    def perv(s,th):
        """|per(v)|"""
        q,on,off=s.phase(th); u=GX2*np.pi/2
        if len(on)==0:
            x=min(off,key=lambda t:abs(np.log(abs(t)))); t0=abs(np.log(abs(x))); y=np.exp(1j*np.angle(x)+t0*np.sin(u))
            f=np.polyval(q[::-1],y)/y**2; h=np.unwrap(np.angle(f)); n=len(u)//2; h-=(h[n]+h[n-1])/2      # continuous branch of the root along the ray, real at |y| = 1
            return abs(2*np.sum(GW2*np.pi/2*t0*np.cos(u)*np.exp(-.5j*h)/np.sqrt(np.abs(f))))
        for i in range(len(on)):
            a=on[i]; b=on[(i+1)%len(on)]+(2*np.pi if i==len(on)-1 else 0)
            if s.D(q,(a+b)/2)<0: k=(a+b)/2+(b-a)/2*np.sin(u); return 2*np.sum(GW2*np.pi/2*(b-a)/2*np.cos(u)/np.sqrt(np.abs(s.D(q,k))))
    def AS(s,t1,t2):
        th=(t1+t2)/2+(t2-t1)/2*GX; return (t2-t1)/2*sum(w*s.perv(t) for w,t in zip(GW,th))
    def I0(s,th):
        """int dk/p_C over the real torus at z = e^{i th}, th complex"""
        n=8192; x=np.exp(2j*np.pi*np.arange(n)/n); z=np.exp(1j*th); P=s.P(z)/(z**2*np.sqrt(s.nd+0j)); a,b,c=[P[l]@np.array([x**-1,x**0,x]) for l in (2,1,0)]
        d=np.sqrt(b*b-4*a*c); i1=abs((-b+d)/(2*a))<1; i2=abs((-b-d)/(2*a))<1
        return np.where(i1&~i2,1/d,np.where(i2&~i1,-1/d,0)).sum()*2*np.pi/n
    def Ah(s,t):
        y=12*((1+GX2)/2)**2; w=GW2*12*(1+GX2)/2; up,dn=[np.sum(w*np.array([s.I0(t+1j*sg*yy) for yy in y])) for sg in (1,-1)]; return abs(up-dn)
    def V(s,n=2400,ny=160):
        yg,wg=np.polynomial.legendre.leggauss(ny); u=(1+yg)/2; th=(np.arange(n)+.5)*np.pi/n
        return 4*sum(w*np.pi/n*s.area(np.exp(1j*(th+1j*y))).sum() for y,w in zip(7*u**3,wg/2*21*u**2))
    def area(s,zz):
        Pz=np.einsum('bam,mn->nba',s.A,zz[None,:]**np.arange(5)[:,None]); q=np.zeros((len(zz),5),complex)
        for i in range(3):
            for j in range(3): q[:,i+j]+=Pz[:,1,i]*Pz[:,1,j]-4*Pz[:,2,i]*Pz[:,0,j]
        q/=(zz**4*s.nd)[:,None]; a=q[:,4]; M=np.zeros((len(zz),4,4),complex); M[:,1,0]=M[:,2,1]=M[:,3,2]=1; M[:,:,3]=-q[:,:4]/a[:,None]
        x1,x2,x3,x4=np.linalg.eigvals(M).T; d=(x1-x3)*(x2-x4); m=(x2-x3)*(x1-x4)/d
        return 16/abs(a*d)*abs((Kc(m)*np.conj(Kc(1-m))).real)
