#!/usr/bin/env python3
"""Audit B, item (f): one slow resonance, corner between two directions, Jacobi metric.
Consecutive directions x_{i-1}, x_i (i odd): theta_m = 0 resp. 2^-m, all other levels keep their code, so both edges lie in the 2-plane
   x = v(z, theta(x_{i-1}) z + s Y),  s_j = +-1,  Y = y_m,
on which the potentials of the levels j<m vanish identically and level m gives U=(1-cos Y)(1-cos(Y-2^-m z)).
Jacobi length: int sqrt(1/4+2wU)|dx|.  Edge i-1: Y=0 from z=-Z to 0; edge i: Y=2^-m z from 0 to Z, Z=2 pi 2^m.
E_-(Y0), E_+(Y0): excess (15.33) (chi=0, p=n/2) of the minimal curves (-Z,0)->(0,Y0) and (0,Y0)->(Z,2pi).
Compare: lower bound of Lemma 15.4+(15.34) ~ w^(1/2) r^4/(m+1)^4, upper bound of Lemma 15.5 ~ (m+1) w^(1/2) r^2,
heuristic law for long edges  (2/3) sqrt(10 q w/8) r^3, q=5m+2, and the crossing point of the unconstrained minimum."""
import numpy as np
from scipy.linalg import solveh_banded
from model import Sys

def theta(x,m):
    t=[x]
    for j in range(m): t.append(min(t[-1],2.0**-j-t[-1]))
    return np.array(t)
def vnorm2(z,y):
    m=len(y)-1; yy=np.append(y,0.0); j=np.arange(m+1); a=yy[1:]-yy[:-1]; b=yy[1:]+yy[:-1]-2.0**-j*z
    return 10*np.sum(a*a+b*b+yy[1:]**2+4.0**-j*z*z)
class Corner:
    def __init__(s,m,w,i):
        assert i%2==1
        s.m,s.w=m,w
        t0,t1=theta((i-1)*2.0**-m,m),theta(i*2.0**-m,m); s.sg=np.round((t1-t0)*2.0**m); assert set(np.abs(s.sg))=={1.0} and t0[m]==0
        q11=vnorm2(1,t0); q22=vnorm2(0,s.sg); q12=.5*(vnorm2(1,t0+s.sg)-q11-q22)
        s.q=(q11,q12,q22); s.eps=2.0**-m; s.Z=2*np.pi*2.0**m; assert abs(q22-10*(5*m+2))<1e-9
        s.len0=np.sqrt(q11); s.len1=np.sqrt(q11+2*q12*s.eps+q22*s.eps**2)
        s.p0=np.array([q11,q12])/s.len0/2; s.p1=np.array([q11+q12*s.eps,q12+q22*s.eps])/s.len1/2   # covectors p.(dz,dY)
    def grid(s,n=3000):
        L=s.w**-.5; h0=L/200; r=np.linspace(0,1,n+1); k=np.arcsinh(s.Z/(h0*n/4))      # fine near the corner
        g=np.sinh(k*r)/np.sinh(k)*s.Z; return g
    def solve(s,z,Y,p):
        """minimize over the interior values of Y (ends fixed); returns excess w.r.t. covector p"""
        w=s.w; q11,q12,q22=s.q; dz=np.diff(z); zm=.5*(z[1:]+z[:-1])
        def F(Y,order=2):
            d=np.diff(Y); Ym=.5*(Y[1:]+Y[:-1]); c=Ym-s.eps*zm
            U=(1-np.cos(Ym))*(1-np.cos(c)); S=np.sqrt(.25+2*w*U); N2=q11*dz*dz+2*q12*dz*d+q22*d*d; N=np.sqrt(N2)
            # excess = S N - p.(dz,d) = (S-1/2)N + (N/2 - p.(dz,d)), computed without cancellation
            pn=p[0]*dz+p[1]*d; e=2*w*U/(S+.5)*N+(N2/4-pn*pn)/(N/2+pn)
            if order==0: return e.sum()
            Uy=np.sin(Ym)*(1-np.cos(c))+(1-np.cos(Ym))*np.sin(c)
            Uyy=np.cos(Ym)*(1-np.cos(c))+2*np.sin(Ym)*np.sin(c)+(1-np.cos(Ym))*np.cos(c)
            Sy=w*Uy/S; Syy=w*Uyy/S-Sy*Sy/S; Nd=(q12*dz+q22*d)/N; Ndd=q22/N-Nd*Nd/N
            gA=.5*Sy*N; gD=S*Nd-p[1]                      # derivative wrt Ym (halved) and wrt d
            g=np.zeros_like(Y); g[1:]+=gA+gD; g[:-1]+=gA-gD
            hAA=.25*Syy*N; hAD=.5*Sy*Nd; hDD=S*Ndd
            D=np.zeros_like(Y); D[1:]+=hAA+2*hAD+hDD; D[:-1]+=hAA-2*hAD+hDD; O=hAA-hDD
            return e.sum(),g[1:-1],D[1:-1],O[1:-1]
        lam=0.0; Y=Y.copy(); f,g,D,O=F(Y)
        for it in range(500):
            ab=np.zeros((2,len(D))); ab[0,1:]=O; 
            while True:
                ab[1]=D+lam*np.abs(D)+1e-300
                try: st=solveh_banded(ab,-g); break
                except np.linalg.LinAlgError: lam=max(2*lam,1e-6)
            t=1.0
            while t>1e-12:
                Yn=Y.copy(); Yn[1:-1]+=t*st; fn=F(Yn,0)
                if fn<=f+1e-4*t*g.dot(st): break
                t/=2
            else: break
            dec=f-fn; Y=Yn; f,g,D,O=F(Y); lam/=4
            if lam<1e-9: lam=0.0
            if dec<=1e-15*abs(f) and np.abs(st).max()<1e-9: break
        return f,Y
    def excess(s,Y0,n=3000):
        g=s.grid(n); L=s.w**-.5/max(abs(Y0),1e-3)
        best=[9e9,9e9]
        for sc in (.2,1.,5.):
            z=-g[::-1]; Y=Y0*np.maximum(0,1+z/(sc*L)); Y[0]=0; Y[-1]=Y0; e0,_=s.solve(z,Y,s.p0); best[0]=min(best[0],e0)
            z=g; Y=s.eps*z+Y0*np.maximum(0,1-z/(sc*L)); Y[-1]=2*np.pi; Y[0]=Y0; e1,_=s.solve(z,Y,s.p1); best[1]=min(best[1],e1)
        return best
if __name__=="__main__":
    for m,i,ratio in [(8,77,1e-1),(8,77,1e-2),(10,333,1e-2),(10,333,1e-3),(14,5461,1e-3),(14,5461,1e-4),(20,349525,1e-4)]:
        w=(2.0**-m/ratio)**2; c=Corner(m,w,i); q=5*m+2
        print("m=%d i=%d 2^-m/w^.5=%.0e  w^.5=%.3g"%(m,i,ratio,w**.5))
        print("     Y0     E_-/w^.5     E_+/w^.5    E_-/(w^.5 r^4)  E_-/(w^.5 r^3 law)  E_-/((m+1)w^.5 r^2)  total/w^.5 (gain+E_-+E_+)")
        tot=[]
        ys=np.array([-.1,-.03,-.01,.001,.003,.01,.02,.03,.05,.1,.3,1.0])
        for Y0 in ys:
            e0,e1=c.excess(Y0); gain=(c.p0[1]-c.p1[1])*Y0; r=abs(Y0); W=w**.5
            tot.append((gain+e0+e1)/W)
            print("  %7.3f  %.4e  %.4e   %.4e      %.4f            %.3e           % .4e"%(Y0,e0/W,e1/W,e0/W/r**4,e0/(2/3*np.sqrt(10*q*w/8)*r**3),e0/W/r**2/(m+1),tot[-1]))
        f=lambda Y0:(c.p0[1]-c.p1[1])*Y0+sum(c.excess(Y0))
        from scipy.optimize import minimize_scalar
        o=minimize_scalar(f,bounds=(1e-5,1.0),method='bounded',options=dict(xatol=1e-7))
        print("  minimum over Y0 in (0,1): Y0=%.5f, value/w^.5=%.4e; (2^-m w^-.5)^.5=%.5f, ratio %.3f\n"%(o.x,o.fun/w**.5,ratio**.5,o.x/ratio**.5))
