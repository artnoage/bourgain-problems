# Lemma 6 tested on random curves (also with q leaving [pi,3pi]) : A(g) - [ y.dx + A0 + mu(G+ + G-) + (1/8) int |z-zeta|^2 ] should be >= -C mu^2 eps^-5
import numpy as np, warnings; warnings.filterwarnings("ignore")
from scipy.integrate import quad
from scipy.optimize import brentq
from check2 import engine
eps=0.15; mu=2e-4; R0=0.9
beta,b,a0,b0,Del,kap,c0,al=engine(eps)
g=lambda y:1+0.3*np.sin(y); dg=lambda y:0.3*np.cos(y); ddg=lambda y:-0.3*np.sin(y)
u0=lambda x:-(np.cos(2*x)+0.5*np.cos(5*x)); u1=lambda x:2*np.sin(2*x)+2.5*np.sin(5*x)
U=lambda y,x:g(y)*u0(x); Ux=lambda y,x:g(y)*u1(x)
def chi(p):
    s=np.clip((np.abs(p)-0.25)/0.25,0,1); f=lambda r:np.where(r>0,np.exp(-1/np.maximum(r,1e-12)),0); return f(1-s)/(f(1-s)+f(s))
S=lambda p,q:2*(1-np.cos(q))+chi(p)*(6*p*p+2*(1-(1-np.minimum(p*p,0.99))**1.5)*np.cos(q))
def Hh(y,p,x,q): return 0.5*y*y+3*p*p-(eps**2+mu*U(y,x))*S(p,q)
def Leg(x,q,xd,qd):
    # maximise y xd + p qd - H by fixed point / Newton with numerical derivative
    y=xd.copy(); p=qd/6
    h=1e-5
    for _ in range(60):
        Hy=(Hh(y+h,p,x,q)-Hh(y-h,p,x,q))/(2*h); Hp=(Hh(y,p+h,x,q)-Hh(y,p-h,x,q))/(2*h)
        y=y+(xd-Hy); p=p+(qd-Hp)/6
    return y*xd+p*qd-Hh(y,p,x,q),y,p
P=lambda t:2*a0/(b0+np.sqrt(Del)*np.cosh(kap*t)); S0t=lambda t:beta*P(t)
p0s=lambda q:np.sqrt(brentq(lambda PP:beta*PP-2-6*PP+2*(1-PP)**1.5*np.cos(q),0,0.25)) if abs(np.cos(q)-1)>1e-14 else 0.
A0=2*quad(p0s,1e-9,np.pi,epsabs=1e-11,limit=400)[0]
Gp=lambda x,y:quad(lambda t:U(y,x+y*t)*S0t(t),0,40/kap,limit=4000,epsabs=1e-11)[0]
Gm=lambda x,y:quad(lambda t:U(y,x+y*t)*S0t(t),-40/kap,0,limit=4000,epsabs=1e-11)[0]
def q0(t): 
    a=np.arccos(np.clip((2-b*P(t))/(2*(1-P(t))**1.5),-1,1)); return np.where(t<=0,a,2*np.pi-a)
E0=0.5*R0**2
rng=np.random.default_rng(0)
worst=1e9
for trial in range(300):
    T=rng.uniform(12,60); n=6000; t=np.linspace(0,T,n+1); h=T/n
    amp=10**rng.uniform(-3,0.6)
    base=np.where(t<T/2,q0(t),2*np.pi+q0(t-T))
    w=np.linspace(0,1,n+1)
    # smooth base in the middle
    q=base.copy(); mid=(np.abs(t-T/2)<1); q[mid]=np.interp(t[mid],[T/2-1,T/2+1],[q0(np.array([T/2-1]))[0],2*np.pi+q0(np.array([-T/2+1]))[0]])
    pert=sum(rng.normal()/(k+1)*np.sin(np.pi*(k+1)*w) for k in range(12)); q=q+amp*pert
    x0=rng.uniform(0,6); dx=R0*T*(1+0.3*amp*rng.normal())
    x=x0+dx*w+amp*sum(rng.normal()/(k+1)*np.sin(np.pi*(k+1)*w) for k in range(12))
    xm=(x[1:]+x[:-1])/2; qm=(q[1:]+q[:-1])/2; xd=(x[1:]-x[:-1])/h; qd=(q[1:]-q[:-1])/h
    L,yy,pp=Leg(xm,qm,xd,qd)
    A=np.sum((L+E0)*h)
    for y in (R0,-R0):
        inside=(qm>=np.pi)&(qm<=3*np.pi)
        pz=np.where(inside,np.sqrt(np.maximum(0,eps**2*2*(1-np.cos(qm))/3)),0)
        quadterm=np.sum(((yy-y)**2+(pp-pz)**2)*h)/8
        lb=y*(x[-1]-x[0])+A0+mu*(Gp(x[0],y)+Gm(x[-1],y))+quadterm
        d=A-lb
        if d<worst: worst=d; info=(trial,amp,T,y,q.min(),q.max())
print("minimal A - LB over random curves:",worst," allowed -C mu^2 eps^-5 = -C*",mu**2*eps**-5, info)
