import numpy as np, warnings; warnings.filterwarnings("ignore")
exec(open('check9.py').read().split("rng=np.random")[0])
import sys
def test(T,amp,n=6000,x0=0.4,seed=0,dxfac=0.0,mu_=None):
    rng=np.random.default_rng(seed)
    t=np.linspace(0,T,n+1); h=T/n
    q=np.where(t<T/2,q0(t),2*np.pi+q0(t-T)); mid=(np.abs(t-T/2)<1)
    q[mid]=np.interp(t[mid],[T/2-1,T/2+1],[q0(np.array([T/2-1]))[0],2*np.pi+q0(np.array([-T/2+1]))[0]])
    w=np.linspace(0,1,n+1)
    q=q+amp*sum(rng.normal()/(k+1)*np.sin(np.pi*(k+1)*w) for k in range(12))
    x=x0+R0*T*w*(1+dxfac)+amp*sum(rng.normal()/(k+1)*np.sin(np.pi*(k+1)*w) for k in range(12))
    xm=(x[1:]+x[:-1])/2; qm=(q[1:]+q[:-1])/2; xd=(x[1:]-x[:-1])/h; qd=(q[1:]-q[:-1])/h
    L,yy,pp=Leg(xm,qm,xd,qd)
    A=np.sum((L+E0)*h); y=R0
    p00=np.array([p0s(v) for v in qm]); inside=(qm>=np.pi)&(qm<=3*np.pi); p00=np.where(inside,p00,0)
    quadterm=np.sum(((yy-y)**2+(pp-p00)**2)*h)/8
    lb0=y*(x[-1]-x[0])+A0+mu*(Gp(x[0],y)+Gm(x[-1],y))
    return A,lb0,quadterm
print("kappa",kap,"A0",A0)
for T in (20,40,60):
    for amp in (0,0.003,0.03):
        A,lb0,qt=test(T,amp)
        print("T",T,"amp",amp,"A-lb0 %.3e"%(A-lb0),"quad/8 %.3e"%qt, "q0(0)",q0(np.array([0.0]))[0]-np.pi)
