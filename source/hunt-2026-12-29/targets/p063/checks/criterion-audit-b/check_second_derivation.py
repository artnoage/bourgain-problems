# Illustration (not proof) of the second derivation of Proposition 3 on Z/n with exact rationals or floats.
# Model: E subset of Z/n, beta: E -> Z/n, normalised measure 1/n on every variable.
import random, cmath, math
from fractions import Fraction as Fr
random.seed(7)

def overlap_identity(n):
    """m_S(z,s) = |E(S-z) n (E(S)+z-s)|, exact counting."""
    E=[y for y in range(n) if random.random()<.6]; beta={y:random.randrange(n) for y in E}
    S={t for t in range(n) if random.random()<.4}
    Eset=set(E)
    ES=lambda W:{y for y in E if beta[y] in W}
    for z in range(n):
        for s in range(n):
            a=sum(1 for y in E if (y-z+s)%n in Eset and (beta[y]+z)%n in S and beta[(y-z+s)%n] in S)
            Sz={(t-z)%n for t in S}
            b=len(ES(Sz)&{(y+z-s)%n for y in ES(S)})
            if a!=b: return False
    return True

print('overlap formula exact on Z/n:', all(overlap_identity(n) for n in (11,17,24)))

def test(n,E,beta,N,trials=6):
    import numpy as np
    freq=np.minimum(np.arange(n),n-np.arange(n))
    mult=np.minimum(freq/N,1.0)
    Q=lambda F:np.fft.ifft(np.fft.fft(F)*mult)
    E=np.array(E); b=np.array([beta[y] for y in E]); mE=len(E)/n
    x=np.arange(n)
    idxf=(x[:,None]+E[None,:]+b[None,:])%n; idxg=(x[:,None]+E[None,:])%n
    T=lambda f,g:(f[idxf]*g[idxg]).sum(1)/n
    norm=lambda F:math.sqrt((abs(F)**2).sum()/n)
    CE=np.bincount((E+b)%n,minlength=n).max()
    ip=lambda F,G:(F*np.conj(G)).sum()/n
    def D(S):   # D_N(z;S)
        ES=np.zeros(n); ES[E]=S[b]
        q=Q(ES).real
        z=np.arange(n)
        return (S[(b[None,:]+z[:,None])%n]*q[(E[None,:]-z[:,None])%n]).sum(1)/n
    worst=[0,0,0,0]
    for _ in range(trials):
        h=np.exp(2j*np.pi*np.random.rand(n))*np.random.pareto(1.5,n); g=np.exp(2j*np.pi*np.random.rand(n))*np.random.pareto(1.5,n)
        f=h/norm(h); g=g/norm(g)
        Tt=T(f,g); H=Q(Tt); QT=ip(H,Tt).real
        lev=lambda F:np.floor(np.log2(np.maximum(abs(F),1e-30))).astype(int)
        lf,lg=lev(f),lev(g)
        for j in set(lf):
            for i in set(lg):
                fj=np.where(lf==j,f,0); gi=np.where(lg==i,g,0)
                aj2=4.0**j*(lf==j).sum()/n; bi2=4.0**i*(lg==i).sum()/n
                val=abs(ip(T(fj,gi),H))
                bound1=8*math.sqrt(CE)*mE*min(2.0**(i-j)*aj2,2.0**(j-i)*bi2)
                worst[0]=max(worst[0],val/bound1)
        # identity (R) and its bound for a random set
        S=(np.random.rand(n)<np.random.rand()).astype(float)
        if S.sum()==0: continue
        TS=T(S,g); lhs=ip(Q(TS),TS).real
        rhs=0
        sup=0
        for zp in range(n):
            Dz=D(np.roll(S,-zp)); sup=max(sup,norm(Dz))
            rhs+=np.conj(g[zp])*(g[(zp+np.arange(n))%n]*Dz).sum()/n
        rhs/=n
        worst[1]=max(worst[1],abs(lhs-rhs)/max(lhs,1e-30))
        worst[2]=max(worst[2],lhs/(sup*abs(g).sum()/n*norm(g)))
    return worst
import numpy as np
np.random.seed(3)
for name,n,E,beta in [
  ('beta=0',120,range(0,60),{y:0 for y in range(120)}),
  ('beta random',120,range(0,60),{y:random.randrange(40) for y in range(120)}),
  ('squares mod 5',120,range(0,60),{y:((y//2)%5)**2%5 for y in range(120)}),
  ('slope 2',120,range(0,60),{y:y for y in range(120)})]:
    w=test(n,list(E),beta,12)
    print(f'{name:15s} max |<T(f_j,g_i),H>|/bound1 = {w[0]:.3f};  identity (R): rel. error {w[1]:.1e};  lhs/bound of (R) = {w[2]:.3f}')
