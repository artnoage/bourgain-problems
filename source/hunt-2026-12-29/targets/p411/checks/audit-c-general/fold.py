# Attempt to break Prop. 7(b),(c): v1 = v = cos(2 pi x); vt has the SAME distribution function as v but another midpoint function
# vt defined by vt(x) = cos(2 pi (x - eps*m(vt(x)))), m(s) = s (non constant).  Pair (v1,v2) = (lam v, -lam vt).
# Then all int v^q = int vt^q, so both moment conditions of Theorem 3(b) hold; the pair is not symmetric.
import numpy as np
eps=0.04
n=4096; x=np.arange(n)/n
def vt(x):
    y=np.cos(2*np.pi*x)
    for _ in range(200):
        F=y-np.cos(2*np.pi*(x-eps*y)); dF=1-2*np.pi*eps*np.sin(2*np.pi*(x-eps*y))
        y=y-F/dF
    return y
v=np.cos(2*np.pi*x); w=vt(x)
print('moments q=1..8', [float('%.2e'%(np.mean(v**q)-np.mean(w**q))) for q in range(1,9)])
f=np.fft.fft(w)/n
print('|fourier| k=1..5', np.abs(f[1:6]))
# derivative
k=np.fft.fftfreq(n,1/n)
dw=np.real(np.fft.ifft(2j*np.pi*k*np.fft.fft(w))); dv=-2*np.pi*np.sin(2*np.pi*x)
print("int v'^2, int vt'^2", np.mean(dv**2), np.mean(dw**2))
# exact moments M_j(u;omega) via banded matrix powers at sampled x
def M(ufun,om,J,X):
    N=J//2+1; idx=np.arange(-N,N+1); out=np.zeros(J+1)
    U=ufun((X[:,None]+idx[None,:]*om))
    psi=np.zeros_like(U); psi[:,N]=1; 
    for j in range(J+1):
        out[j]=np.mean(psi[:,N])
        new=U*psi; new[:,1:]+=psi[:,:-1]; new[:,:-1]+=psi[:,1:]
        psi=new
    return out
X=np.arange(256)/256
J=8
lam=1.0
D=[]
for om in np.linspace(0,0.5,26):
    a=M(lambda t: lam*np.cos(2*np.pi*t),om,J,X); b=M(lambda t: lam*vt(t),om,J,X)
    D.append(a-b)
D=np.array(D)
np.set_printoptions(precision=3,suppress=True,linewidth=150)
print('D_j(omega), j=4..8, rows omega=0,0.02,..,0.5'); print(D[:,4:])
h=1e-3
a0=M(lambda t: np.cos(2*np.pi*t),0,J,X)-M(lambda t: vt(t),0,J,X)
a1=M(lambda t: np.cos(2*np.pi*t),h,J,X)-M(lambda t: vt(t),h,J,X)
print("D_4''(0) numeric", 2*(a1[4]-a0[4])/h**2, ' formula -4(int v\'^2 - int vt\'^2) =', -4*(np.mean(dv**2)-np.mean(dw**2)))
# number of zeros of vt - E'
mx=0
for E in np.linspace(-1.05,1.05,4001):
    s=np.sign(w-E); mx=max(mx,np.sum(s!=np.roll(s,1)))
print('max number of sign changes of vt-E per period', mx)
# symmetric?  vt(tau x + c) = v(x) would need |f_k|=0 for k>=2
