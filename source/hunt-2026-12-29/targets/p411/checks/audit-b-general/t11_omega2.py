# check: M_j(w) = int int f(2cos2pi xi+v(x)) + (w^2/12) int int f''(..) cos(2 pi xi) v''(x) + O(w^4), f=s^j
import mpmath as mp, numpy as np
rng=np.random.default_rng(4)
K=2; c={k:complex(rng.normal(),rng.normal())/k for k in range(1,K+1)}
N=64; x=np.arange(N)/N
def V(x,om=0,s=0): return sum(2*(ck*np.exp(2j*np.pi*k*(x+s*om))).real for k,ck in c.items())
def Vpp(x): return sum(2*(-(2*np.pi*k)**2*ck*np.exp(2j*np.pi*k*x)).real for k,ck in c.items())
def Mj(jmax,om):
    # <delta_0,h^j delta_0> averaged over x (trig polynomial in x of degree <=K*jmax<N -> exact)
    S=jmax//2+1; n=np.arange(-S,S+1); out=np.zeros(jmax+1)
    for x0 in x:
        h=np.diag(V(x0+n*om)).astype(np.longdouble)+np.diag(np.ones(2*S),1)+np.diag(np.ones(2*S),-1)
        u=np.zeros(2*S+1,dtype=np.longdouble); u[S]=1
        for j in range(jmax+1): out[j]+=u[S]; u=h@u
    return out/N
jm=9; e=2e-3
M0=Mj(jm,0.0); M1=Mj(jm,e); M2=Mj(jm,2*e)
d2=(16*(M1-M0)-(M2-M0))/(12*e**2)   # coefficient of w^2, error O(e^4)
xi=np.arange(64)/64; C=2*np.cos(2*np.pi*xi)[:,None]; H=C+V(x)[None,:]
for j in range(2,jm+1):
    f0=np.mean(H**j); f2=np.mean(j*(j-1)*H**(j-2)*(C/2)*Vpp(x)[None,:])/12
    print(j,'order0: %.10g %.10g   order2: %.8g %.8g'%(M0[j],f0,d2[j],f2))
