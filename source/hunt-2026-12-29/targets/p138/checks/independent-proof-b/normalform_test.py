# N=2,3: actions in the variables v=Phi_{F_{-1}}^{-1}(u) are conserved one order better than in u ; scaling test in the amplitude.
import numpy as np, itertools
def setup(N):
    modes=np.arange(-N,N+1); L=len(modes)
    K=[]
    for a,b in itertools.combinations_with_replacement(range(L),2):
        for c in range(L):
            d=a+b-c
            if d<0 or d>=L or c>d: continue
            if {a,b}=={c,d}: continue
            f=lambda x,y: 2 if x==y else 1
            q=4/(f(a,b)*f(c,d))/2                    # coefficient of (1/2)(1/2pi)int|u|^4 (b=1)
            kn2=modes[a]**2+modes[b]**2-modes[c]**2-modes[d]**2
            K.append((a,b,c,d,q,kn2))
    return modes,K
def rhsF(u,K):
    # F=sum i q u_a u_b conj(u_c u_d)/(k.n^2) over ALL k (K contains k and -k); u' = -i dF/dubar
    g=np.zeros_like(u)
    for a,b,c,d,q,w in K:
        co=1j*q/w
        m=u[a]*u[b]
        # d/dubar of conj(u_c)conj(u_d)
        g[c]+=co*m*np.conj(u[d]); g[d]+=co*m*np.conj(u[c])
    return -1j*g
def flow(u,K,t,n=40):
    h=t/n
    for _ in range(n):
        k1=rhsF(u,K);k2=rhsF(u+h/2*k1,K);k3=rhsF(u+h/2*k2,K);k4=rhsF(u+h*k3,K);u=u+h/6*(k1+2*k2+2*k3+k4)
    return u
def nl(u,W,c2):
    z=W@u; y=np.abs(z)**2
    return -1j*(np.conj(W.T)@((y+c2*y*y)*z))/W.shape[0]
def run(N,amp,c2,T=60.0,h=0.004,seed=0):
    modes,K=setup(N); L=len(modes); M=6*N+2
    W=np.exp(2j*np.pi*np.outer(np.arange(M),modes)/M)
    rng=np.random.default_rng(seed); u=amp*(rng.normal(size=L)+1j*rng.normal(size=L))/np.sqrt(2)
    hf=np.exp(-1j*modes**2*h/2); fu=hf*hf
    I0=np.abs(u)**2; v=flow(u,K,-1.0); J0=np.abs(v)**2; dI=0;dJ=0
    for r in range(int(T/h)):
        k1=nl(u,W,c2);k2=nl(hf*(u+h/2*k1),W,c2);k3=nl(hf*u+h/2*k2,W,c2);k4=nl(fu*u+h*hf*k3,W,c2)
        u=fu*u+h/6*(fu*k1+2*hf*(k2+k3)+k4)
        if r%100==0:
            dI=max(dI,np.max(np.abs(np.abs(u)**2-I0))); v=flow(u,K,-1.0,10); dJ=max(dJ,np.max(np.abs(np.abs(v)**2-J0)))
    return dI/amp**2,dJ/amp**2
for N in (2,3):
    for c2 in (0.0,1.0):
        prev=None
        for amp in (0.2,0.1,0.05):
            a,b=run(N,amp,c2)
            s='' if prev is None else ' ratios under halving: %.2f (expect 4), %.2f (expect 16)'%(prev[0]/a,prev[1]/b)
            print('N=%d c2=%.0f amp=%.3f : max|dI|/amp^2 in u: %.3e , in v: %.3e'%(N,c2,amp,a,b)+s); prev=(a,b)
