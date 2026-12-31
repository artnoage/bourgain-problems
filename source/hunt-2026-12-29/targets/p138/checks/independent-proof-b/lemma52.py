# numerical test of Lemma 5.2 (bracket and Lie series) for N=1, random frames and random series
import random, itertools, math
from fractions import Fraction as F
from collections import defaultdict
from series import *
random.seed(11)
modes=[-1,0,1]; ks=Kset(modes,8)
def Dnorm(fr,R,A,delta,tries=1200):
    # sup over Y^delta of D[A] (A majorant polynomial in y); random search on the simplex sum y/R = 1-delta, y>=zeta inner
    L=len(R); best=0.0
    terms=[(a,float(c)) for a,c in A.items() if any(a)]
    def val(y):
        s=0.0
        for a,c in terms:
            p=c; d=0.0
            for j in range(L):
                if a[j]: p*=y[j]**a[j]; d+=a[j]*R[j]/y[j]
            s+=p*d
        return s
    lo=[float(fr.zeta[n])/R[j] if n in fr.inner else 1e-9 for j,n in enumerate(fr.modes)]
    free=1-delta-sum(lo)
    assert free>0
    cand=None
    for t in range(tries):
        if t<tries//2 or cand is None:
            w=[random.expovariate(1)**random.choice([1,1,3]) for _ in range(L)]; s=sum(w); w=[x/s for x in w]
        else:
            w=[max(0,x+random.gauss(0,.05)) for x in cand]; s=sum(w); w=[x/s for x in w]
        y=[(lo[j]+free*w[j])*R[j] for j in range(L)]
        v=val(y)
        if v>best: best=v; cand=w
    return best
def scale(P,c): return {a:b*c for a,b in P.items()}
worstb=0; worstl=0; n=0
for trial in range(60):
    inner=[m for m in modes if random.random()<0.6]
    R=[random.uniform(0.3,1.5) for _ in modes]
    zeta={m:F(random.uniform(0.001,0.03)*R[j]).limit_denominator(10**6) for j,m in enumerate(modes)}
    xi={m:zeta[m]**2/(4*br(m))*F(random.randint(0,8),8) for m in modes}
    q={m:F(random.randint(1,8),32) for m in modes}
    fr=Frame(modes,set(inner),xi,zeta,q)
    G=rnd_series(modes,ks,3,2); G={a:b for a,b in G.items() if any(a[0]) or any(a[1])}
    Fk=[k for k in ks if any(k)]
    Fs=rnd_series(modes,Fk,3,1)
    delta=0.25; dp=0.1
    cmax=max((1/float(q[m]) if m in fr.inner else 1)/R[j]**2 for j,m in enumerate(modes))
    nF=max(Dnorm(fr,R,maj(fr,Fs,nu,True),dp) for nu in modes)
    nG=max(Dnorm(fr,R,maj(fr,G,nu),dp) for nu in modes)
    if nG==0 or nF==0: continue
    lam=F(delta/4/(cmax*nF)*0.99).limit_denominator(10**9)   # chi = delta/4 (extreme case)
    Fs=scale(Fs,lam); chi=cmax*nF*float(lam)
    # bracket() returns {G,F}/i ; magnitudes are the same
    cur=G; tot=dict(G); fact=1
    acc=[defaultdict(float) for _ in modes]
    B=bracket(fr,G,Fs)
    nB=max(Dnorm(fr,R,maj(fr,B,nu),dp+delta) for nu in modes)
    worstb=max(worstb,nB/(2*chi/delta*nG))
    # Lie series: majorant of sum |t|^r/r! ad^r G, t=1, r<=4 (upper estimate with absolute values)
    A={nu:maj(fr,G,nu) for nu in modes}
    for r in range(1,5):
        cur=bracket(fr,cur,Fs); fact*=r
        for nu in modes: A[nu]=padd(A[nu],{a:c/fact for a,c in maj(fr,cur,nu).items()})
    nL=max(Dnorm(fr,R,A[nu],dp+delta) for nu in modes)
    worstl=max(worstl,nL/((1+4*chi/delta)*nG)); n+=1
print('Lemma 5.2,',n,'random cases with chi=delta/4: max ratio bracket/(2chi/delta) =',round(worstb,4),'; max ratio Lie/(1+4chi/delta) =',round(worstl,4),'(both must be <=1)')
