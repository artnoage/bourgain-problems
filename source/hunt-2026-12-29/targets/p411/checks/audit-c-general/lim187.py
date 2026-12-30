import numpy as np, scipy.linalg as sl
from scipy.optimize import brentq
om=(np.sqrt(5)-1)/2; phi=np.arctan(-25.)
v0=lambda x: np.cos(2*np.pi*x)+0.1*np.cos(4*np.pi*x+phi)+0.02*np.cos(6*np.pi*x+np.pi/2)
dv0=lambda x:-2*np.pi*np.sin(2*np.pi*x)-0.4*np.pi*np.sin(4*np.pi*x+phi)-0.12*np.pi*np.sin(6*np.pi*x+np.pi/2)
p,q=144,233
def LE(v,e,y,nx=24):
    x=(np.arange(nx)+0.5)/nx/q + 1j*y
    M=np.zeros((nx,2,2),complex); M[:,0,0]=1; M[:,1,1]=1; lg=np.zeros(nx)
    for n in range(q):
        t=e-v(x+n*p/q)
        a=t*M[:,0,0]-M[:,1,0]; c=t*M[:,0,1]-M[:,1,1]
        M=np.stack([np.stack([a,c],-1),np.stack([M[:,0,0],M[:,0,1]],-1)],-2)
        m=np.abs(M).max(axis=(1,2)); M/=m[:,None,None]; lg+=np.log(m)
    ev=np.abs(np.linalg.eigvals(M)).max(axis=1)
    return (lg+np.log(ev)).mean()/q
g=np.linspace(0,1,20001); i=np.argmax(v0(g)); xm=g[i]; j=np.argmin(v0(g)); xn=g[j]
xM=brentq(dv0,xm-1e-3,xm+1e-3); xN=brentq(dv0,xn-1e-3,xn+1e-3)
def zeros(s):   # x_- decreasing branch? take x_- <x_+ <x_- +1 with sigma v0'(x_sigma)>0; {v0<=s}=[x_-,x_+]
    xmn=xN if xN>xM else xN+1
    xminus=brentq(lambda x:v0(x)-s,xM,xmn); xplus=brentq(lambda x:v0(x)-s,xmn,xM+1)
    return xminus,xplus
N=6000
for lam in (20,100,500,2500):
    v=lambda x:lam*v0(x)
    ev=sl.eigh_tridiagonal(v(om*np.arange(N)),np.ones(N-1),eigvals_only=True)
    ma=0; mn=0
    for s in (-0.7,-0.3,0.1,0.55,0.9):
        xm_,xp=zeros(s); IDS=np.searchsorted(ev,lam*s)/N; mn=max(mn,abs(IDS-(xp-xm_)))
        h=2e-3; y=0.12
        el=lambda z:LE(v,lam*z,y)-2*np.pi*y
        da=-(el(s+1j*h)-el(s-1j*h))/(2*h)/(2*np.pi)
        d2=0.5*(1/dv0(xp)+1/dv0(xm_)); ma=max(ma,abs(da-d2))
        if lam==100: print('   s',s,'a\' num',da,' (x+ + x-)\'/2',d2,'IDS',IDS,'x+-x-',xp-xm_)
    # is slope 2pi between y=.06 and .12?
    print('lam',lam,'max|N-(x+-x-)|',mn,'max|a\'-..|',ma,' slope check',(LE(v,lam*0.1,0.14)-LE(v,lam*0.1,0.10))/(2*np.pi*0.04))
