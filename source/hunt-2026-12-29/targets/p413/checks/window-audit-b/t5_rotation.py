# Lemma 27.11(i): rotation number of B_s = [[1,s],[0,1]].[[1,0],[p,1]] by a continuous lift, against -+ k(s)/2 (eigenvalue counting),
# monotonicity in s, both signs of b and of s.  Evidence only.
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
om=(np.sqrt(5)-1)/2
def p(x,b): w=-2*np.sin(np.pi*om)*np.sin(2*np.pi*x+np.pi*om); return -(b*b-w*w)/(2*b)
def rot(s,b,N=60000,x0=0.137):
    # lift: shear [[1,0],[p,1]] then [[1,s],[0,1]]; each shear moves every angle by less than pi, with the sign of p resp. -s, and fixes an axis
    x=x0+np.arange(N)*om; P=p(x,b); th=0.3; tot=0.
    c,d=np.cos(th),np.sin(th)
    for n in range(N):
        c1,d1=c,d+P[n]*c
        tot+=np.arctan2(c*d1-d*c1,c*c1+d*d1)
        c2,d2=c1+s*d1,d1
        tot+=np.arctan2(c1*d2-d1*c2,c1*c2+d1*d2)
        r=np.hypot(c2,d2); c,d=c2/r,d2/r
    return tot/(2*np.pi*N)
def k(s,b,L=6000,x0=0.137):
    if s==0: return 0.
    x=x0+np.arange(1,L+1)*om
    ev=eigvalsh_tridiagonal(-2-s*p(x,b),np.ones(L-1)); return (ev>0).sum()/L
for b in (2.4,-2.4):
    smax=2*abs(b)/np.sin(np.pi*om)**2
    S=np.linspace(-0.95*smax,0.95*smax,21); prev=None; mono=True; dev=0
    out=[]
    for s in S:
        r=rot(s,b); kk=k(s,b); pred=(0.5*kk if s<0 else -0.5*kk)
        out.append((s,r,pred)); dev=max(dev,abs(r-pred))
        if prev is not None and r>prev+2e-4: mono=False
        prev=r
    print("b=%g: max |rho(B_s) -(-+k/2)| = %.1e; rho non-increasing in s: %s; values"%(b,dev,mono),["%.3f:%.4f"%(o[0],o[1]) for o in out[::4]])
