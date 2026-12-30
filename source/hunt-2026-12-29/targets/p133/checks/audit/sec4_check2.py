"""continuation in mu from mu=3 down to 0.15 (d=2 vortex profiles); all identities of Section 4"""
import numpy as np
from numpy.linalg import solve
from sec4_check import sinc_D1, sinc_D2
def grid(mu,n,L=45.0):
    sq=np.sqrt(mu); y1=sq*np.log(np.sqrt(2*mu)+45.0); y0=sq*np.log(np.sqrt(2*mu))-L
    return np.linspace(y0,y1,n)
def newton(mu,y,R):
    n=len(y); h=y[1]-y[0]; r=np.exp(y/np.sqrt(mu)); w=r**2/mu; D2=sinc_D2(n,h)
    for it in range(60):
        G=D2@R-(1+w)*R+w*R**3
        dR=solve(D2-np.diag(1+w-3*w*R**2),-G); R=R+dR
        if np.max(np.abs(dR))<1e-13: break
    return R,it,np.max(np.abs(dR))
def report(mu,y,R):
    n=len(y);h=y[1]-y[0];sq=np.sqrt(mu);r=np.exp(y/sq);ds=h/sq
    Rs=sq*(sinc_D1(n,h)@R)
    # left tail: R = const*exp(y)*(1+O(r^2)).  Rounding errors of R there are amplified by the weight r^(-2/3), so for R < 1e-7 max R
    # the computed values are replaced by the exponential, and the part of the sum to the left of the grid is added (geometric series).
    ic=np.where(R>1e-7*R.max())[0][0]; Rt=R.copy(); Rt[:ic]=R[ic]*np.exp(y[:ic]-y[ic])
    def P(k):
        q=np.exp(-(2+k/sq)*h); return (np.sum(Rt**2*r**k)+Rt[0]**2*r[0]**k*q/(1-q))*ds
    T0=np.sum(Rs**2)*ds;F=np.sum(R**4*r**2)*ds;M=2*np.pi*P(2);lead=8*np.sqrt(3)*np.pi*sq
    EY=P(2/3)/P(0);EY2=P(4/3)/P(0);EY3=P(2)/P(0);EYm=P(-2/3)/P(0);V=EY2-EY**2
    up=1/(1-1/(3*mu)) if mu>1/3 else float('inf')
    print(f"{mu:6.3f} minR={R.min():8.1e} G/(2sqrt3)={M/lead:.10f} up={up:9.6f} (4.3):{(T0+mu*P(0))/P(2)-1:9.1e},{2*P(2)/F-1:9.1e} L4.2:{P(4/3)/((2*mu-2/9)*P(-2/3))-1:9.1e} D/muH={T0/(mu*P(0)):.7f} 3V={3*V:.6f}<=E3E-1-E2={EY3*EYm-EY2:.6f}; V={V:.6f}>=E^2 P0/(9T0)={EY**2*P(0)/(9*T0):.6f}")
    return M/lead
y=grid(3.0,800);R=np.sqrt(3.0)/np.cosh(np.sqrt(1.5)*(np.exp(y/np.sqrt(3))-np.sqrt(6)))
mu=3.0;R,it,e=newton(mu,y,R);vals={}
vals[mu]=report(mu,y,R)
targets=[2.5,2.0,1.7,1.5,1.3,1.15,1.0,0.9,0.8,0.7,0.6,0.5,0.45,0.4,0.35,0.3,0.25,0.2,0.17,0.15]
for t in targets:
    # move in small steps
    while mu>t+1e-12:
        mu2=max(t,mu*0.93)
        y2=grid(mu2,800 if mu2>0.4 else 1000)
        # interpolate in r, multiply by power correction near 0
        r_old=np.exp(y/np.sqrt(mu)); r_new=np.exp(y2/np.sqrt(mu2))
        lR=np.interp(np.log(r_new),np.log(r_old),np.log(np.abs(R)+1e-300))
        R2=np.exp(lR)
        R2,it,e=newton(mu2,y2,R2)
        if e>1e-10: print('no conv',mu2,e)
        mu,y,R=mu2,y2,R2
    vals[mu]=report(mu,y,R)
    if abs(mu-1.0)<1e-12:
        M=vals[mu]*8*np.sqrt(3)*np.pi; print('   m=1: M=',M,' M/|Q|^2=',M/11.7008965245596538, ' m(M-8sqrt3 pi m)=',M-8*np.sqrt(3)*np.pi)
ks=sorted(vals); print('G decreasing on sample from mu=%.2f:'%ks[0], all(vals[a]>vals[b] for a,b in zip(ks,ks[1:])))
