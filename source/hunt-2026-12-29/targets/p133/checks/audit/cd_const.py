"""c_d, c'_d of Theorem 1 from the radial ground state U on R^{d-1}, -Lap U + 1.5 U = U^p, p=1+4/d.
Own method: d=2 closed form; for n=d-1>=2 even-Chebyshev/finite domain collocation + Newton from continuation (shooting start)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def ground(n,p,w=1.5,Rmax=22.0):
    def rhs(r,y): 
        u,v=y; return [v, w*u-np.sign(u)*abs(u)**p-(n-1)*v/r]
    def shoot(b,full=False):
        r0=1e-6
        c=(w*b-b**p)/n
        ev1=lambda r,y:y[0]; ev1.terminal=True
        ev2=lambda r,y:y[1]; ev2.terminal=True; ev2.direction=1
        sol=solve_ivp(rhs,[r0,Rmax],[b+c*r0**2/2,c*r0],method='DOP853',rtol=1e-13,atol=1e-15,events=[ev1,ev2],dense_output=full)
        return sol
    # bisection: too large b -> crosses zero ; too small -> turns up
    lo=w**(1/(p-1))*1.0001; hi=lo*1.5
    def cls(b):
        s=shoot(b)
        if len(s.t_events[0])>0: return 1
        return -1
    while cls(hi)<0: hi*=1.5
    for _ in range(200):
        mid=0.5*(lo+hi)
        if mid==lo or mid==hi: break
        if cls(mid)>0: hi=mid
        else: lo=mid
    return lo,hi,shoot(lo,True)
from math import gamma,pi
def integrals(n,p):
    lo,hi,s=ground(n,p)
    # integrate to the point where the numerical solution is reliable, add exponential tail (negligible)
    rend=s.t[-1]
    # reliable until u ~ 1e-7 b
    r=np.linspace(1e-6,rend,400001); u,v=s.sol(r)
    k=np.argmin(u); 
    # cut where u<1e-6*u0
    c=np.where(u<3e-7*u[0])[0]; K=c[0] if len(c) else k
    r=r[:K];u=u[:K];v=v[:K]
    om=2*pi**(n/2)/gamma(n/2)
    from scipy.integrate import simpson
    b=om*simpson(u**2*r**(n-1),x=r); a=om/n*simpson(u**2*r**(n+1),x=r); e=om/n*simpson(v**2*r**(n+1),x=r)
    # tail of b: u^2 decays with rate 2 sqrt(1.5)
    return lo,a,b,e
if __name__=="__main__":
  for d in range(2,9):
      n=d-1;p=1+4/d
      if n==1:
          b=2*np.sqrt(6);a=3*(2/3)**1.5*pi**2/6; e=4.5*(2/3)**1.5*(pi**2/6-(pi**2/9-2/3)); u0=np.sqrt(3)
      else: u0,a,b,e=integrals(n,p)
      Sig=(d+5)/24*a-d/24*b+e/12
      Sig2=(2*(d+2)*(d+7)*a-d*(d+4)*b)/(24*(2*d+5))
      c=2*np.sqrt(2)*pi
      print(f"d={d}: U(0)={u0:.8f} a={a:.7f} b={b:.7f} e={e:.7f}  c_d={c*b:.6f}  c_d'={c*Sig:.6f} (e eliminated: {c*Sig2:.6f})  c'/c={Sig/b:.6f} >=1/12={1/12:.6f}, (5d+14)/(24(2d+5))={(5*d+14)/(24*(2*d+5)):.6f}  a/b={a/b:.4f}, e/((d-1)b/4)={4*e/((d-1)*b):.4f}")
