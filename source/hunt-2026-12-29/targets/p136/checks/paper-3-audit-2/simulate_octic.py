# Full cubic NLS on the (DC) torus omega=n1^2+theta n1 n2+theta^2 n2^2, theta=2^{1/3} (F=0, nu=3).
# Prediction of Lemma 5.1 / Prop. 6.2: the actions drift with speed eps^8 * 2 kappa_n * c * sin(Phi), where c is the exact coefficient of the
# resonant monomial in g=[1/3{{H4,chi2},chi2}+1/6{{h0,chi2},chi2}]_res.  Data with kappa.J=0 and equal moduli eps.
#  A: octic resonance of Remark 8.5, n=(0,2q,p+q,p+q), m=(q,q,p,p+2q), p=(1,0), q=(0,1).   |kappa|_1=8
#  B: hexagon n=(0,(2,1),(1,2)), m=((1,0),(0,1),(2,2)), S=0:  |kappa|_1=6, g^kappa = monomial * sum c_l |z_l|^2.
# The actions are averaged with two smooth bump windows, so that the oscillating terms of order eps^4 disappear.
import numpy as np, time
from nf_exact import *
from simulate_sextic import yoshida6
th=Fr(2**(1/3)).limit_denominator(10**9); G=[[Fr(1),th/2],[th/2,Fr(2**(2/3)).limit_denominator(10**9)]]
S=Sys(2,G,lambda x:True)
def total(n,m,modes=None):
    if modes is None: return float(S.octic(tuple(sorted(n)),tuple(sorted(m))))
    return sum(float(S.octic(tuple(sorted(n+[l])),tuple(sorted(m+[l])))) for l in modes)
cases={"A octic":([(0,0),(0,2),(1,1),(1,1)],[(0,1),(0,1),(1,0),(1,2)]),"B hexagon":([(0,0),(2,1),(1,2)],[(1,0),(0,1),(2,2)])}
def run(n,m,Phi,epss,T,dt,lam,M=32):
    modes=sorted(set(n+m)); kap={a:m.count(a)-n.count(a) for a in modes}
    k=np.fft.fftfreq(M,1.0/M); K1,K2=np.meshgrid(k,k,indexing='ij'); g=[[float(x) for x in r] for r in G]
    om=g[0][0]*K1**2+2*g[0][1]*K1*K2+g[1][1]*K2**2
    U=np.zeros((len(epss),M,M),complex); ph={a:0.0 for a in modes}; ph[n[0]]=Phi  # mode n[0] occurs once with sign +
    for i,e in enumerate(epss):
        for a in modes: U[i,a[0]%M,a[1]%M]=e*np.exp(1j*ph[a])
    ws=yoshida6(); nst=int(round(T/dt)); c=[ws[0]/2]+[(ws[i]+ws[i+1])/2 for i in range(6)]+[ws[6]/2]
    Lc=[np.exp(-1j*om*dt*x) for x in c]; Lj=np.exp(-1j*om*dt*(c[0]+c[-1])); U=U*Lc[0]
    A=[np.zeros((len(epss),M,M)) for _ in range(2)]; W=[0.0,0.0]
    bump=lambda x: np.exp(-1/(1-x*x)) if abs(x)<1 else 0.0
    for st in range(1,nst+1):
        for i in range(7):
            u=np.fft.ifft2(U,axes=(1,2))*M*M; u=u*np.exp(-1j*lam*dt*ws[i]*abs(u)**2); U=np.fft.fft2(u,axes=(1,2))/(M*M)
            if i<6: U*=Lc[i+1]
        U*=Lj; t=st*dt; w=[bump((t-T/4)/(T/4)),bump((t-3*T/4)/(T/4))]; J=abs(U)**2
        for j in range(2):
            if w[j]>0: A[j]+=w[j]*J; W[j]+=w[j]
    D=(A[1]/W[1]-A[0]/W[0])/(T/2)
    return modes,kap,[[D[i,a[0]%M,a[1]%M] for a in modes] for i in range(len(epss))]
if __name__=="__main__":
    epss=[0.03,0.04,0.05,0.07,0.1]
    for name,(n,m) in cases.items():
        c=total(n,m) if len(n)==4 else total(n,m,sorted(set(n+m)))
        for lam in (1.0,-1.0):
            t0=time.time(); modes,kap,D=run(n,m,np.pi/2,epss,800.0,0.02,lam)
            print(name,"lambda=%+d"%lam,"exact coefficient c=%.5f, prediction 2c lambda^3=%.4f; kappa="%(c,2*c*lam**3),kap)
            for e,d in zip(epss,D): print("   eps=%.2f  drift/(eps^8 kappa_n) = "%e,np.round([x/e**8/kap[a] for x,a in zip(d,modes)],3))
            print("   (%.0fs)"%(time.time()-t0),flush=True)
