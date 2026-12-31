# Consistency test of Theorem 21 for BO: actions gamma_n from the Lax matrix, perturbation eps d_x f(x,u) (local, x-dependent),
# initial values with omega_1 = 1-2 sum gamma_l = 0 (exact resonance), time up to T0/eps, T0=2.
import numpy as np, sys
from numpy.fft import fft,ifft
eps=float(sys.argv[1]); T0=2.0; N=96; K=31; dt=0.001
k=np.fft.fftfreq(N,1/N); mask=(np.abs(k)<=K); x=2*np.pi*np.arange(N)/N
lin=1j*np.sign(k)*k**2
def gam(U,M=48):
    out=[]
    for u in np.atleast_2d(U):
        A=np.zeros((M+1,M+1),complex)
        h=fft(u)/N
        for i in range(M+1):
            for j in range(M+1):
                d=i-j
                if abs(d)<=K: A[i,j]=-h[d]
        A+=np.diag(np.arange(M+1.0)); la=np.linalg.eigvalsh(A)
        out.append(np.diff(la)[:12]-1)
    return np.array(out)
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1); U=[]
for b in range(8):
    v=np.cos(x+rng.uniform(0,6.28))+sum(0.4/m**2*rng.normal()*np.cos(m*x+rng.uniform(0,6.28)) for m in range(2,6))
    lo,hi=0,3
    for _ in range(45):
        a=(lo+hi)/2
        if gam(a*v).sum()<0.5: lo=a
        else: hi=a
    U.append(lo*v)
U=np.array(U); g0=gam(U)
def f(u): return np.cos(x)*(1+0.5*u)+0.5*np.sin(2*x+1)*u**2+0.3*np.sin(u)
E=np.exp(lin*dt/2); E2=E*E
def NL(Vh,e):
    u=ifft(Vh).real
    return 1j*k*mask*fft(-u*u+e*f(u))
def run(e,T):
    Vh=fft(U)*mask; n=int(round(T/dt)); step=max(1,n//200); mx=0; h3=0
    w=np.arange(1,13)
    for i in range(1,n+1):
        a=NL(Vh,e); b=NL(E*(Vh+dt/2*a),e); c=NL(E*Vh+dt/2*b,e); d=NL(E2*Vh+dt*E*c,e)
        Vh=E2*Vh+dt/6*(E2*a+2*E*(b+c)+d)
        if i%step==0:
            u=ifft(Vh).real; g=gam(u); mx=max(mx,np.max(np.sum(w*np.abs(g-g0),axis=1)))
            h3=max(h3,np.max(np.sqrt(np.mean(np.abs(ifft((1j*k)**3*Vh))**2,axis=1))))
    return mx,h3
if eps==0: print('eps=0, T=25: max change of the actions (numerical error):',run(0.0,25.0))
else:
    m,h=run(eps,T0/eps); print('eps=%.4f  T=%.0f  max sum n|dgamma_n| = %.4f   /sqrt(eps) = %.3f   max||u||_3 = %.2f'%(eps,T0/eps,m,m/np.sqrt(eps),h))
