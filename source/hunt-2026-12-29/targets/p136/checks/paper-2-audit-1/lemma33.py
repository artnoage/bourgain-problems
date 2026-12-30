"""Test of Lemma 3.3 (construction in its proof) with exact Gram determinants."""
import itertools, math, random
from fractions import Fraction
import numpy as np
A=6*math.sqrt(5)
def sextics(L):
    S=set(); idx={}
    for t in itertools.combinations_with_replacement(range(-L,L+1),3):
        idx.setdefault((sum(t),sum(x*x for x in t)),[]).append(t)
    for v in idx.values():
        for a in v:
            for b in v:
                if a!=b:
                    k=[0]*(2*L+1)
                    for x in a: k[x+L]+=1
                    for x in b: k[x+L]-=1
                    if sum(map(abs,k))==6: S.add(tuple(k))
    return sorted(S)
random.seed(3); rng=np.random.default_rng(3)
bad=0; worst=0; mx=0; n=0
for L in range(2,8):
    S=np.array(sextics(L),float)
    if len(S)==0: print('L',L,'no sextics'); continue
    for trial in range(300):
        mode=trial%4; d=2*L+1
        if mode==0: J=rng.uniform(0,1,d)
        elif mode==1: J=rng.integers(0,3,d)/2+1e-3*rng.uniform(-1,1,d)
        elif mode==2: J=np.array([1/(1+n*n) for n in range(-L,L+1)])*(1+1e-2*rng.uniform(-1,1,d))
        else: J=rng.integers(0,2,d)*1.0+10.0**(-rng.uniform(1,6))*rng.uniform(-1,1,d)
        r0=10.0**(-rng.uniform(2,9)); rho=r0; Ji=J.copy(); V=np.zeros((0,d)); ks=[]; prod=1.
        while True:
            p=S@Ji; tol=1e-13*np.abs(J).max()*10
            c=np.where((np.abs(p)>tol)&(np.abs(p)<=12*rho))[0]
            if len(c)==0: break
            k=S[random.choice(list(c))]
            kp=k-V.T@(V@k) if len(V) else k.copy(); kp=kp-V.T@(V@kp) if len(V) else kp
            nd=np.linalg.norm(kp)
            if nd<1e-9: break      # k in V_i up to rounding: k.J^(i)=0 exactly
            ks.append([int(x) for x in k]); prod*=nd
            Ji=Ji-(kp@Ji)/nd**2*kp; V=np.vstack([V,kp/nd]); rho=rho*math.sqrt(1+144/nd**2)
        i=len(ks); n+=1; mx=max(mx,i)
        if i:
            G=np.array(ks,dtype=object); G=G.dot(G.T)
            M=[[Fraction(int(x)) for x in r] for r in G]; det=Fraction(1)
            for a in range(i):
                pv=next((r for r in range(a,i) if M[r][a]!=0),None)
                if pv is None: det=Fraction(0); break
                if pv!=a: M[a],M[pv]=M[pv],M[a]; det=-det
                det*=M[a][a]
                for r in range(a+1,i):
                    f=M[r][a]/M[a][a]
                    M[r]=[x-f*y for x,y in zip(M[r],M[a])]
            if not(det>=1 and abs(math.sqrt(float(det))/prod-1)<1e-6): bad+=1
        ok=np.linalg.norm(J-Ji)<=rho*(1+1e-9) and rho<=A**i*r0/prod*(1+1e-9) and i<=2*L+1 and np.linalg.norm(Ji)<=np.linalg.norm(J)*(1+1e-9)
        q=np.abs(S@Ji); ok=ok and bool(np.all((q<1e-11)|(q>12*rho)))
        bad+=not ok; worst=max(worst,rho/r0)
    print('L',L,'sextics',len(S),'max steps so far',mx,'max rho/rho0 %.3g'%worst,'violations',bad)
print('trials',n,'violations',bad)
