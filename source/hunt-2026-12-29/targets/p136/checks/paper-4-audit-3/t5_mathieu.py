# Independent numerical check (floating point, no proof) of (W3), (W4) and of the signs in the exact formula for J_2:
# u = 2 e cos(2 pi x), eigenvalues/discriminant by mpmath ODE-free Hill method: v = arccosh(|D|/2) on the gaps, D = trace of the monodromy matrix.
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
pi=np.pi
def run(e):
    u=lambda x:2*e*np.cos(2*pi*x)
    def D(l):
        f=lambda x,y:[y[1],(u(x)-l)*y[0],y[3],(u(x)-l)*y[2]]
        s=solve_ivp(f,(0,1),[1,0,0,1],method='DOP853',rtol=1e-13,atol=1e-14)
        return s.y[0,-1]+s.y[3,-1]
    N=3; ints=[]
    for n in range(1,N+1):
        s=(-1)**n; c=(pi*n)**2; w=max(4*e/ (1 if n==1 else 1),1e-3)
        r=minimize_scalar(lambda l:-s*D(l),bounds=(c-w,c+w),method='bounded',options={'xatol':1e-10})
        lm=r.x; top=s*D(lm)-2
        if top<1e-11: ints.append((n,0,0,0)); continue
        g=lambda l:s*D(l)-2
        a=brentq(g,lm-w,lm,xtol=1e-13); b=brentq(g,lm,lm+w,xtol=1e-13)
        th=np.polynomial.legendre.leggauss(24)
        t=(th[0]+1)*pi/2; wt=th[1]*pi/2
        ls=(a+b)/2-(b-a)/2*np.cos(t); v=np.array([np.arccosh(max(1.0,s*D(l)/2)) for l in ls])
        j=(b-a)/2*np.sin(t)*wt
        ints.append((n,(v*j).sum(),(v**3*j).sum(),(v**5*j).sum()))
    I={n:2/pi*a for n,a,_,_ in ints}
    L2=2*e*e                      # int u^2
    H=0.5*(2*pi)**2*L2            # int u_x^2/2 + u^3 ; int cos^3 = 0
    J=0.5*(2*pi)**4*L2+5*0+2.5*(2*e)**4*3/8   # int (u_xx^2/2 + 5 u u_x^2 + 5/2 u^4), int u u_x^2 = 0
    print("e=",e," actions:",{n:float("%.6g"%x) for n,x in I.items()})
    print("  int u^2       :",L2," sum 4 pi n I_n =",sum(4*pi*n*x for n,x in I.items()))
    HW=sum((2*pi*n)**3*I[n]-16*n*c for n,_,c,_ in ints)
    print("  H             :",H," (W4) =",HW)
    JJ=sum((2*pi*n)**5*I[n]-640/3*pi**2*n**3*c+64*n*d for n,_,c,d in ints)+2.5*L2**2
    print("  J_2           :",J," exact formula =",JJ," with the opposite signs of the v^3, v^5 terms:",sum((2*pi*n)**5*I[n]+640/3*pi**2*n**3*c-64*n*d for n,_,c,d in ints)+2.5*L2**2)
for e in (0.5,1.0,2.0): run(e)
