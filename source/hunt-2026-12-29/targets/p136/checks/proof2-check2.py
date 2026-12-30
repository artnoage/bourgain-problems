import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
def engine(eps):
    beta=3/eps**2; b=beta-6; a0=4*b-12; b0=b*b-12; Del=b0**2+16*a0; kap=2*eps**2*np.sqrt(a0)
    c0=beta*2*a0/np.sqrt(Del); al=np.arccos(b0/np.sqrt(Del))
    return beta,b,a0,b0,Del,kap,c0,al
for eps in (0.3,0.1,0.03):
    beta,b,a0,b0,Del,kap,c0,al=engine(eps)
    S=lambda p,q:2+6*p*p-2*(1-p*p)**1.5*np.cos(q)
    p0=lambda q:np.sqrt(brentq(lambda P:beta*P-2-6*P+2*(1-P)**1.5*np.cos(q),0,0.25)) if abs(np.cos(q)-1)>1e-15 else 0.
    P=lambda t:2*a0/(b0+np.sqrt(Del)*np.cosh(kap*t))
    # integrate Hamilton equations from q=pi, p=p0(pi)
    dpS=lambda p,q:12*p+6*p*np.sqrt(1-p*p)*np.cos(q)
    dqS=lambda p,q:2*(1-p*p)**1.5*np.sin(q)
    f=lambda t,u:[6*u[1]-eps**2*dpS(u[1],u[0]), eps**2*dqS(u[1],u[0])]
    T=3/kap
    sol=solve_ivp(f,[0,T],[np.pi,p0(np.pi)],rtol=1e-11,atol=1e-13,dense_output=True)
    err=max(abs(sol.sol(t)[1]**2-P(t)) for t in np.linspace(0,T,50))
    print("eps",eps,"max |p^2-P|:",err," P(0)",P(0),"c0",c0,"alpha",al,"kappa/eps",kap/eps)
    S0=lambda t:beta*P(t)
    # check S_0 between bounds
    ts=np.linspace(0,5/kap,20)
    print("  S0 bounds ok:",all(3*np.exp(-kap*t)<=S0(t)<=20*np.exp(-kap*t) for t in ts), " S0=S(p0,q)?",max(abs(S0(t)-S(sol.sol(t)[1],sol.sol(t)[0])) for t in np.linspace(0,T,20)))
    for nu in (0.,0.5*kap,kap,3*kap,7*kap):
        num=2*quad(lambda t:S0(t)*np.cos(nu*t),0,40/kap,limit=2000,epsabs=1e-13)[0]
        ex=c0*2*np.pi/(kap*np.sin(al))*(np.sinh(al*nu/kap)/np.sinh(np.pi*nu/kap) if nu>0 else al/np.pi)
        print("  nu/kap",nu/kap,"FT num",num,"formula",ex,"  >=3/kappa:",ex>=3/kap)
