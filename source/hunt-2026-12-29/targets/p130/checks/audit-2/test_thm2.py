"""
Theorem 2 of p130 v1: integrate the ORIGINAL equations of a pair
  i z_x' = v_x z_x + eps d/dzbar_x [ S^r (z_x zbar_y + c.c.) ],
derivatives of the coupling taken by automatic (complex) differentiation, and compare with (7.1) and the time bound.
"""
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1)

def rhs_factory(vx,vy,eps,r):
    # derivative of P=S^r G wrt zbar computed numerically exact by the product rule written independently:
    # P = (|x|^2+|y|^2)^r (x ybar + xbar y);  use Wirtinger finite differences as a cross check below
    def dP(x,y):
        S=abs(x)**2+abs(y)**2; G=2*(x*np.conj(y)).real
        return r*S**(r-1)*x*G+S**r*y, r*S**(r-1)*y*G+S**r*x
    def rhs(t,w):
        x=w[0]+1j*w[1]; y=w[2]+1j*w[3]
        a,b=dP(x,y)
        dx=-1j*(vx*x+eps*a); dy=-1j*(vy*y+eps*b)
        return [dx.real,dx.imag,dy.real,dy.imag]
    return rhs,dP

# Wirtinger check of dP
for r in (1,2,3):
    _,dP=rhs_factory(0,0,1,r)
    P=lambda x,y:(abs(x)**2+abs(y)**2)**r*2*(x*np.conj(y)).real
    x,y=rng.normal(size=2)+1j*rng.normal(size=2)
    h=1e-5
    W=lambda f,z:( (f(z+h)-f(z-h))/(2*h) + 1j*(f(z+1j*h)-f(z-1j*h))/(2*h) )/2
    print("Wirtinger check r=",r,abs(W(lambda s:P(s,y),x)-dP(x,y)[0]),abs(W(lambda s:P(x,s),y)-dP(x,y)[1]))

worst=1e9; viol=0; viol_time=0; mn=9
for trial in range(1500):
    r=int(rng.integers(1,4)); I=10**rng.uniform(-2,0); eps=10**rng.uniform(-2,0)
    rho=rng.uniform(.8,1.25); 
    x=np.sqrt(I*rng.uniform(.75,1.25))*np.exp(2j*np.pi*rng.uniform()); y=np.sqrt(I*rho*rng.uniform(.75,1.25))*np.exp(2j*np.pi*rng.uniform())
    S=abs(x)**2+abs(y)**2; g=eps*S**r
    h=2**rng.uniform(-3,3); D=h*2*g*rng.choice([-1,1])
    vx=D/2; vy=-D/2   # common phase removed exactly (P is gauge invariant)
    Om=np.hypot(D,2*g); T=2*np.pi/Om
    rhs,_=rhs_factory(vx,vy,eps,r)
    te=np.linspace(0,T,801)
    s=solve_ivp(rhs,(0,T),[x.real,x.imag,y.real,y.imag],t_eval=te,rtol=1e-10,atol=1e-13*np.sqrt(S))
    X=s.y[0]**2+s.y[1]**2; Y=s.y[2]**2+s.y[3]**2
    drift=np.max(abs(X+Y-S))/S; viol=max(viol,drift)
    u=(X-Y)/S
    low=2*g*abs(D)/Om**2
    q=np.max(abs(u))/low
    worst=min(worst,q)
    if 2**(-1.25)<=h<=2**1.25: mn=min(mn,np.max(abs(u)))
print("min over trials of max|u| / |nu mu| =",worst," (must be >= 1 up to discretisation)")
print("min of max|u| for |Delta|/(2g) in [2^-5/4,2^5/4]:",mn," bound 2^(5/4)/(1+2^(5/2)) =",2**1.25/(1+2**2.5))
print("largest relative drift of S over all trials:",viol)
print("time constant pi*2^(1/4-r), r=1,2,3:",[np.pi*2**(.25-r) for r in (1,2,3)])

# best possible initial data: check that |nu mu| is attained (bound is sharp)
g=1.;D=2*g
nu=D/np.hypot(D,2*g);mu=2*g/np.hypot(D,2*g)
sig=np.linspace(-1,1,20001)
print("inf over sigma of |nu s|+mu sqrt(1-s^2) type max: ",np.min(abs(nu*sig)+mu*np.sqrt(1-sig**2))," |nu mu|=",nu*mu, " (true inf =min(nu,mu))",min(nu,mu))
