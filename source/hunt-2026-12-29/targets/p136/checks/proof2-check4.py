# remainder H(grad Phi)-E on [pi,2pi): must be <= C mu^2 eps^{-4} (1-cos q)
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from check2 import engine
import warnings; warnings.filterwarnings("ignore")
R0=0.9
g=lambda y:1+0.3*np.sin(y); dg=lambda y:0.3*np.cos(y)
U=lambda y,x:-g(y)*(np.cos(2*x)+0.5*np.cos(5*x)); Ux=lambda y,x:g(y)*(2*np.sin(2*x)+2.5*np.sin(5*x))
Sf=lambda p,q:2+6*p*p-2*(1-p*p)**1.5*np.cos(q)
for eps in (0.2,0.1,0.05):
    beta,b,a0,b0,Del,kap,c0,al=engine(eps)
    P=lambda t:2*a0/(b0+np.sqrt(Del)*np.cosh(kap*t)); S0=lambda t:beta*P(t)
    # q(t): cos q = (2-b P)/(2(1-P)^{1.5})
    qof=lambda t:2*np.pi-np.arccos(np.clip((2-b*P(t))/(2*(1-P(t))**1.5),-1,1))
    mu=eps**5
    worst=0
    for tau in np.linspace(0,12/kap,13):
        q=qof(tau); p=np.sqrt(P(tau)); s0=S0(tau)
        v=6*p-eps**2*(12*p+6*p*np.sqrt(1-p*p)*np.cos(q))
        for x in np.linspace(0,2*np.pi,9)[:-1]:
            Sx=-quad(lambda t:Ux(R0,x+R0*t)*S0(tau+t),0,30/kap,limit=1000,epsabs=1e-14,epsrel=1e-10)[0]
            Sq=(U(R0,x)*s0-R0*Sx)/v
            Hh=0.5*(R0+mu*Sx)**2+3*(p+mu*Sq)**2-(eps**2+mu*U(R0+mu*Sx,x))*Sf(p+mu*Sq,q)-0.5*R0**2
            worst=max(worst,Hh/(mu**2*eps**-4*(1-np.cos(q))))
    print("eps",eps,"max of (H(grad Phi)-E)/(mu^2 eps^-4 (1-cos q)) =",worst)
