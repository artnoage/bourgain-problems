"""Step 5 (gamma) and the remark after it ((w) with c=1/8), for small groups and h=0 (there the norm is >= 1/4 already for few primes);
the block length m is a free parameter here (the remark needs 2^{m-1} >= 2^12 k^4)."""
import numpy as np
from math import prod, pi, gcd, ceil, log2
from exact_example import mass_pi, count, norm_diff
from itertools import product as iprod
def fej(M,t):
    s=np.sin(t/2); small=np.abs(s)<1e-14
    r=np.where(small,float(M),(np.sin(M*t/2)/np.where(small,1,s))**2/M); return r
def V(s,t): return np.zeros_like(t) if s<0 else 2*fej(2**(s+1),t)-fej(2**s,t)
def kappa_masses(P,h):
    N=prod(P); m1,m2=mass_pi(h,P),mass_pi(h+1,P)
    out=np.zeros(N)
    for x in range(N):                       # e^{2 pi i x/N}; component in T_{P_a} is 1 iff P_a | x
        A=tuple(a for a in range(len(P)) if x%P[a]==0)
        out[x]=float(m1[A]-m2[A])
    return N,out
def quad(fun,a,b,n):                         # composite Gauss
    x,w=np.polynomial.legendre.leggauss(16)
    e=np.linspace(a,b,n+1); mid=(e[1:]+e[:-1])/2; hl=(e[1:]-e[:-1])/2
    t=(mid[:,None]+hl[:,None]*x[None,:]); return (fun(t.ravel()).reshape(t.shape)*w[None,:]*hl[:,None]).sum()
for P,k in [((3,5),1),((2,3,5),1),((3,5,7),1),((3,5),2)]:
    N_L,ka=kappa_masses(P,0); nk=np.abs(ka).sum()
    s1=ceil(log2(N_L)); m=1+ceil(log2(2**12*k**4)); s2=s1+m-1
    N=2**(s1+6)*k*k; r=1/(k*N); rho=k/N
    y=2*pi*np.arange(N_L)/N_L
    wrap=lambda t: np.mod(t+pi,2*pi)-pi
    dens=lambda t: sum(ka[x]*(V(s2,wrap(t-y[x]))-V(s1-1,wrap(t-y[x]))) for x in range(N_L))
    first=0; second=0
    nq=int(max(8,2*r*2**(s2+1)))
    for x in range(N_L):
        first+=abs(quad(dens,y[x]-r,y[x]+r,nq))/(2*pi)
        if rho>r:
            nq2=int((rho-r)*2**(s2+1)/2)+20
            second+=(quad(lambda t: np.abs(dens(t)),y[x]+r,y[x]+rho,nq2)+quad(lambda t: np.abs(dens(t)),y[x]-rho,y[x]-r,nq2))/(2*pi)
    print(P,"k",k,"s1,s2",s1,s2,"||kappa||=%.4f first sum %.4f >= ||kappa||*13/16=%.4f ; second sum %.5f <= ||kappa||/(8k)=%.5f"%(nk,first,nk*13/16,second,nk/(8*k)),flush=True)
    assert first>=nk*(1-3/(16*k)) and second<=nk/(8*k)
# Step 5: gamma
for P in [(3,5),(2,3,5),(3,5,7)]:
    N_L,ka=kappa_masses(P,0)
    G=2**14; t=2*pi*np.arange(G)/G; xs=2*pi*np.arange(N_L)/N_L
    # Psi: piecewise linear through sign(kappa) at conj(x)
    Psi=np.interp(t,np.append(xs,2*pi),np.append(np.sign(ka[(-np.arange(N_L))%N_L]),np.sign(ka[0])))
    ph=np.fft.fft(Psi)/G; r=np.fft.fftfreq(G,1/G).astype(int)
    for M in range(2,4000):
        Fc=np.maximum(0,1-np.abs(r)/M); FFP=np.real(np.fft.ifft(ph*Fc*Fc)*G)
        if np.abs(FFP-Psi).max()<=0.5: break
    R=M-1; Phi=np.real(np.fft.ifft(ph*Fc)*G)
    khat=np.array([(ka*np.exp(-2j*pi*np.arange(N_L)*q/N_L)).sum() for q in range(N_L)])
    gam=(Fc*ph[(-r)%G]*khat[(-r)%N_L]).sum()   # sum_r F^(r) Phi^(-r) kappa^(-r), Phi^=F^ Psi^
    gam=(Fc*Fc*ph[(-r)%G]*khat[(-r)%N_L]).sum()
    alt=sum(ka[x]*np.interp((2*pi-xs[x])%(2*pi),np.append(t,2*pi),np.append(FFP,FFP[0])) for x in range(N_L))
    print(P,"R=",R,"gamma=%.5f (second formula %.5f) >= ||kappa||/2=%.5f, |Phi|<=%.4f"%(gam.real,alt,np.abs(ka).sum()/2,np.abs(Phi).max()))
    assert gam.real>=np.abs(ka).sum()/2-1e-9
