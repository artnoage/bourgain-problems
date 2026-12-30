# Independent exact test of Section 5: (5.2), (5.4), (5.5), tent maps (5.14), (5.16), (D1)-(D4); exact rational arithmetic.
# Needs K0.pkl, which is written by my_finite_facts.py.
import pickle, random
from fractions import Fraction as F
K0=pickle.load(open('K0.pkl','rb'))
al={24:-1,25:2,27:-2,28:1}; be={4:-1,5:2,7:-2,8:1}; ga={37:-1,38:2,40:-2,41:1}; ze={14:1,15:-2,17:2,18:-1}
L1={2:-1,8:1,14:1,24:-1,38:-1,42:1}; L2={35:1,37:-1,68:-1,76:1,81:1,87:-1}; L3={0:1,14:-1,15:-1,36:1,59:1,66:-1}
S0={0:1,3:-1,20:-1,29:1,33:1,39:-1}; S1={24:1,27:-1,28:-1,33:1,37:1,39:-1}
kA={20:1,21:-2,23:2,24:-1}; kB={8:1,9:-2,11:2,12:-1}; kP={4:-1,9:1,11:1,21:-1,23:-1,28:1}; kM={4:1,9:-2,19:2,24:-1}
weak=(9,11,19,21,23); switch=(33,39)
def tr(d,s): return {n+s:x for n,x in d.items()}
def permanent(m):
    out=[tr(k,44*j) for j in range(m) for k in K0]+[tr(L1,44*j) for j in range(m+1)]
    out+=[tr(L2,44*(j-1)) for j in range(1,m+1)]+[tr(L3,44*(j-1)) for j in range(1,m+1)]+[tr(S0,44*m),tr(S1,44*m)]
    # remove duplicates
    seen=set(); res=[]
    for d in out:
        t=tuple(sorted(d.items())); tm=tuple(sorted((n,-x) for n,x in d.items()))
        if t in seen or tm in seen: continue
        seen.add(t); res.append(d)
    return res
def vzy(m,z,y):
    y=list(y)+[0]; v={}
    for j in range(m+1):
        co=(y[j+1]-y[j], y[j+1]+y[j]-F(z,2**j), y[j+1], F(z,2**j))
        for c,p in zip(co,(al,be,ga,ze)):
            for n,x in p.items(): v[n+44*j]=v.get(n+44*j,0)+c*x
    return v
def ip(k,v): return sum(x*v.get(n,0) for n,x in k.items())
random.seed(3)
for m in range(1,9):
    P=permanent(m); N=2**(m-1)
    # (5.4) for random (z,y)
    for _ in range(3):
        z=random.randint(-9,9); y=[F(random.randint(-20,20),random.randint(1,9)) for _ in range(m+1)]
        v=vzy(m,z,y); assert all(ip(k,v)==0 for k in P)
        yy=y+[0]
        for j in range(m+1):
            a=yy[j+1]-yy[j]; b=yy[j+1]+yy[j]-F(z,2**j)
            assert (ip(tr(kA,44*j),v),ip(tr(kB,44*j),v),ip(tr(kP,44*j),v),ip(tr(kM,44*j),v))==(a,b,a+b,a-b)
        assert sum(x*x for x in v.values())==10*sum((yy[j+1]-yy[j])**2+(yy[j+1]+yy[j]-F(z,2**j))**2+yy[j+1]**2+F(z,2**j)**2 for j in range(m+1))
    prev=None; mx=0; nmin=1e9; nmax=0
    for i in range(N+1):
        t=[F(i,2**m)]
        for j in range(m+1):
            assert 0<=t[j]<=F(1,2**j); t.append(min(t[j],F(1,2**j)-t[j]))
        assert t[m+1]==0 and (t[m]*2**m).denominator==1
        v=vzy(m,1,t[:m+1])
        assert all((x*2**m).denominator==1 for x in v.values())
        n2=sum(x*x for x in v.values()); assert 10<=n2<=30; nmin=min(nmin,n2); nmax=max(nmax,n2)
        assert all(ip(k,v)==0 for k in P)
        for j in range(m+1):
            f=abs(F(1,2**j)-2*t[j]); q=[ip(tr(k,44*j),v) for k in (kA,kB,kP,kM)]
            circ=0 if t[j]<=F(1,2**(j+1)) else 1
            assert q[circ]==0 and all(abs(q[r])==f for r in (1-circ,2,3))
            assert all(abs(v.get(44*j+n,0))<=2*F(1,2**j) for n in range(44)) and all(v.get(44*j+n,0)==0 for n in weak+switch)
            assert all(abs(v.get(n,0))<=f for k in (kA,kB,kP,kM) for n in tr(k,44*j))
        assert v.get(38,0)==F(i,N)
        if prev is not None:
            d2=sum((v.get(n,0)-prev.get(n,0))**2 for n in set(v)|set(prev)); mx=max(mx,d2*4**m/(m+1))
        prev=v
    print("m=%d  permanent %d  ok; |v_i|^2 in [%.3f,%.3f]; max |v_i-v_{i-1}|^2 4^m/(m+1) = %.3f"%(m,len(P),nmin,nmax,mx))
