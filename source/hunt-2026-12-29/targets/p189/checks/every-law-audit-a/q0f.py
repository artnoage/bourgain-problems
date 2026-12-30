# q_0 for Bernoulli {0,s} when J,U_s generate a discrete group: Z_2*Z_3 (s=1), Z_2*Z (s>=2).  q_0 = the largest z for which
# X - zJ is not invertible, X=|M|^2=A+(B/2)(Jt+t^-1 J), A=(1-p)^2+p^2, B=2p(1-p).  Linear pencil of size 3, operator valued free convolution.
import numpy as np
from numpy.linalg import inv
def setup(z,p):
    A=(1-p)**2+p**2; c=np.sqrt(p*(1-p))
    b=np.array([[A,0,0],[0,0,-1.],[0,-1.,0]]); x=np.array([[-z,c,0],[c,0,0],[0,0,0.]]); y=np.zeros((3,3)); y[2,0]=c
    return b,x,y
def G1(w,x): return .5*(inv(w-x)+inv(w+x))
_o={}
def G2(w,y,m):
    # average over the Haar measure of the cyclic group of order m (m=3) resp. of the circle (m large, trapezoidal rule)
    if m not in _o: _o[m]=np.exp(2j*np.pi*(np.arange(m)+.5*(m>3))/m)[:,None,None]
    o=_o[m]; return inv(w-y*o-y.T*np.conj(o)).mean(0)
def solve_eps(z,p,m,eps,w=None,it=200000):
    b,x,y=setup(z,p); W=1j*eps*np.eye(3)-b
    if w is None: w=W+1j*np.eye(3)
    for i in range(it):
        w2=W+inv(G1(w,x))-w; wn=W+inv(G2(w2,y,m))-w2
        d=np.abs(wn-w).max(); w=.5*(w+wn)
        if d<1e-13: break
    return w,G1(w,x)
def gap(z,p,m,eps=1e-7):
    w,G=solve_eps(z,p,m,eps); return -np.trace(G).imag
def F(w,z,p,m):
    b,x,y=setup(z,p); W=-b
    w2=W+inv(G1(w,x))-w; return w-(W+inv(G2(w2,y,m))-w2)
idx=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def tov(M): return np.array([M[i].real for i in idx])
def tom(v):
    M=np.zeros((3,3)); 
    for a,(i,j) in zip(v,idx): M[i,j]=M[j,i]=a
    return M
def newton(v,z,p,m):
    for _ in range(60):
        f=tov(F(tom(v),z,p,m)); Jm=np.empty((6,6))
        for k in range(6):
            h=1e-6; e=np.zeros(6); e[k]=h; Jm[:,k]=(tov(F(tom(v+e),z,p,m))-tov(F(tom(v-e),z,p,m)))/(2*h)
        dv=np.linalg.solve(Jm,f); v=v-dv
        if np.abs(dv).max()<1e-12: break
    return v,np.abs(f).max(),np.linalg.det(Jm)
def edge(p,m):
    # bisection on "density at 0 vanishes" (eps -> 0)
    lo,hi=0.9,1.0
    for _ in range(17):
        z=.5*(lo+hi); g=gap(z,p,m,1e-6); g2=gap(z,p,m,1e-7)
        # outside of the spectrum the imaginary part is proportional to eps
        if g2<.3*g: hi=z
        else: lo=z
    return lo,hi
if __name__=="__main__":
    for name,m in (("Z_2*Z_3 (s=1) ",3),("Z_2*Z   (s>=2)",32)):
        for p in (.5,.1):
            print(name,"p=%g"%p,"q_0 in [%.6f,%.6f]"%edge(p,m),flush=True)
