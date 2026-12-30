# numerical test of the two sided action estimate: value function between sections q=pi and q=3pi, x in R^1, energy E=R0^2/2, free time
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from check2 import engine
eps=0.3
beta,b,a0,b0,Del,kap,c0,al=engine(eps)
R0=0.9
S=lambda p,q:2+6*p*p-2*(1-p*p)**1.5*np.cos(q)
dpS=lambda p,q:12*p+6*p*np.sqrt(1-p*p)*np.cos(q)
dqS=lambda p,q:2*(1-p*p)**1.5*np.sin(q)
# U depends on x and on y (weak dependence)
g=lambda y:1+0.3*np.sin(y); dg=lambda y:0.3*np.cos(y)
U=lambda y,x:-g(y)*(np.cos(2*x)+0.5*np.cos(5*x)); Ux=lambda y,x:g(y)*(2*np.sin(2*x)+2.5*np.sin(5*x)); Uy=lambda y,x:-dg(y)*(np.cos(2*x)+0.5*np.cos(5*x))
P=lambda t:2*a0/(b0+np.sqrt(Del)*np.cosh(kap*t)); S0=lambda t:beta*P(t)
Gp=lambda x:quad(lambda t:U(R0,x+R0*t)*S0(t),0,40/kap,limit=4000,epsabs=1e-12,epsrel=1e-12)[0]
Gm=lambda x:quad(lambda t:U(R0,x+R0*t)*S0(t),-40/kap,0,limit=4000,epsabs=1e-12,epsrel=1e-12)[0]
p0=lambda q:np.sqrt(max(brentq(lambda PP:beta*PP-2-6*PP+2*(1-PP)**1.5*np.cos(q),0,0.25),0))
A0=2*quad(lambda t:p0_t(t)*qdot(t),0,1)[0] if False else None
# A0 = int_0^{2pi} p0 dq
qs=lambda q:p0(q)
A0=2*quad(qs,1e-9,np.pi,epsabs=1e-12,epsrel=1e-12,limit=500)[0]
def H(y,p,x,q,mu): return 0.5*y*y+3*p*p-(eps**2+mu*U(y,x))*S(p,q)
E=0.5*R0**2
def shoot(x0,y0,mu):
    # p from energy
    pp=brentq(lambda p:H(y0,p,x0,np.pi,mu)-E,1e-6,0.6)
    def f(t,u):
        x,q,y,p,A=u
        W=eps**2+mu*U(y,x)
        xd=y-mu*Uy(y,x)*S(p,q); qd=6*p-W*dpS(p,q)
        yd=mu*Ux(y,x)*S(p,q); pd=W*dqS(p,q)
        return [xd,qd,yd,pd,y*xd+p*qd]   # L+E = y x' + p q' on energy level E
    ev=lambda t,u:u[1]-3*np.pi
    ev.terminal=True; ev.direction=1
    ev2=lambda t,u:u[1]-np.pi+1e-3
    ev2.terminal=True; ev2.direction=-1
    s=solve_ivp(f,[0,400],[x0,np.pi,y0,pp,0.],rtol=1e-12,atol=1e-14,events=[ev,ev2],method='DOP853')
    if len(s.t_events[0])==0: return None
    return s.t[-1],s.y[0,-1],s.y[4,-1],s.y[2,-1]
for (x0,mu) in ((0.4,4e-3),(0.4,2e-3),(0.4,1e-3),(1.3,2e-3),(1.3,1e-3)):
    # vary y0 : find family with long time; scan
    # the pendulum gets through iff its energy after first half loop is slightly positive -> find threshold by bisection
    lo=R0-0.05; hi=R0+0.05   # lo passes (more pendulum energy), hi fails
    assert shoot(x0,lo,mu) is not None and shoot(x0,hi,mu) is None
    for _ in range(60):
        mid=0.5*(lo+hi)
        if shoot(x0,mid,mu) is None: hi=mid
        else: lo=mid
    # choose passing orbits near threshold with increasing T
    for d in (1e-9,1e-11,1e-13):
        r=shoot(x0,lo-d,mu)
        if r is None: continue
        T,x1,A,y1=r
        pred=R0*abs(x1-x0)+A0+mu*(Gp(x0)+Gm(x1))
        print("x0",x0,"mu",mu,"T %.2f"%T,"x1-x0 %.3f"%(x1-x0),"action-(R0|dx|+A0)=%.3e"%(A-R0*abs(x1-x0)-A0),"mu*(G+ + G-)=%.3e"%(mu*(Gp(x0)+Gm(x1))),"defect %.3e"%(A-pred),"defect/mu^2 %.2f"%((A-pred)/mu**2))
