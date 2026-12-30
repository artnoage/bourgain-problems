# Section 8 conventions: {N0,F}_I=-Y for F=Y/(i l.omega), ad_F G={G,F}_I, (N0+eps P) o phi_F^1 = N0+eps Z+O(eps^2)
import numpy as np
from scipy.integrate import solve_ivp
I=np.array([0.3,0.7]); om=np.array([1.37,-0.52])
terms=[ # (l,m,coef) real parts: coef*cos(l.th)*y^m
 ((1,-1),(0,0),0.8),((1,1),(1,0),0.5),((2,-1),(0,2),0.3),((0,0),(1,1),0.9),((0,1),(1,1),-0.4)]
def P(th,y): return sum(c*np.cos(l[0]*th[0]+l[1]*th[1])*y[0]**m[0]*y[1]**m[1] for l,m,c in terms)
def Z(th,y): return sum(c*y[0]**m[0]*y[1]**m[1] for l,m,c in terms if l==(0,0))
def F(th,y,e): # Y/(i l.om): cos -> sin/(l.om)
    return e*sum(c*np.sin(l[0]*th[0]+l[1]*th[1])/(l[0]*om[0]+l[1]*om[1])*y[0]**m[0]*y[1]**m[1] for l,m,c in terms if l!=(0,0))
def grad(f,x,h=1e-6): return np.array([(f(x+h*e)-f(x-h*e))/(2*h) for e in np.eye(4)])
x0=np.array([0.4,1.9,0.35,-0.6]); prev=None
for e in (1e-2,5e-3,2.5e-3):
    def rhs(t,x):
        g=grad(lambda z:F(z[:2],z[2:],e),x); return np.concatenate([g[2:]/I,-g[:2]/I])
    x1=solve_ivp(rhs,(0,1),x0,rtol=1e-12,atol=1e-14).y[:,-1]
    N=lambda x:(om*I)@x[2:]
    r=abs(N(x1)+e*P(x1[:2],x1[2:])-N(x0)-e*Z(x0[:2],x0[2:]))
    print("eps",e,"residual",r,"ratio",prev/r if prev else ""); prev=r
