# Independent check of the finite facts (own code): exact integer / rational arithmetic
from itertools import combinations_with_replacement as cwr
from collections import defaultdict
from fractions import Fraction as Fr
import sys
D=44; N=88
pat={'a':{24:-1,25:2,27:-2,28:1},'b':{4:-1,5:2,7:-2,8:1},'g':{37:-1,38:2,40:-2,41:1},'z':{14:1,15:-2,17:2,18:-1}}
weak={9,11,19,21,23}; sw={33,39}
def cls(n):
    r=n%D; c=n//D
    return ('w' if r in weak else 's' if r in sw else 'r',c)
def res(d): return sum(d.values())==0 and sum(n*x for n,x in d.items())==0 and sum(n*n*x for n,x in d.items())==0
def neut(d):
    s=defaultdict(int)
    for n,x in d.items(): s[cls(n)]+=x
    return all(v==0 for v in s.values())
def dot(d,e,sh=0): return sum(x*e.get(n-sh,0) for n,x in d.items())
L1={2:-1,8:1,14:1,24:-1,38:-1,42:1}; L2={35:1,37:-1,68:-1,76:1,81:1,87:-1}; L3={0:1,14:-1,15:-1,36:1,59:1,66:-1}
S0={0:1,3:-1,20:-1,29:1,33:1,39:-1}; S1={24:1,27:-1,28:-1,33:1,37:1,39:-1}
KA={20:1,21:-2,23:2,24:-1}; KB={8:1,9:-2,11:2,12:-1}; KP={4:-1,9:1,11:1,21:-1,23:-1,28:1}; KM={4:1,9:-2,19:2,24:-1}
tab={'L1':(L1,(1,1,-2,1,0,0,0,0)),'L2':(L2,(0,0,1,0,1,0,-1,0)),'L3':(L3,(0,0,0,1,0,0,0,-2)),'S0':(S0,(0,)*8),'S1':(S1,(0,0,-1,0,0,0,0,0)),
 'kA':(KA,(1,0,0,0,0,0,0,0)),'kB':(KB,(0,1,0,0,0,0,0,0)),'kP':(KP,(1,1,0,0,0,0,0,0)),'kM':(KM,(1,-1,0,0,0,0,0,0))}
for nm,(k,pr) in tab.items():
    p=tuple(dot(k,pat[q],sh) for sh in (0,D) for q in 'abgz')
    assert res(k) and neut(k) and sum(map(abs,k.values()))==6 and p==pr,(nm,p)
print("Table 2 (nine sextics): ok")
for q in pat: assert res(pat[q]) and sum(x*x for x in pat[q].values())==10 and sum(x for n,x in pat[q].items() if n%2)==0 and all(cls(n)[0]=='r' for n in pat[q])
print("(C1) ok; supports disjoint:",len(set().union(*[set(pat[q]) for q in pat]))==16)
# all sextics on [0,88)
tr=defaultdict(list)
for a in cwr(range(N),3): tr[(sum(a),sum(x*x for x in a))].append(a)
S=[]
for l in tr.values():
    for i in range(len(l)):
        for j in range(i):
            if set(l[i]).isdisjoint(l[j]):
                d=defaultdict(int)
                for x in l[i]: d[x]+=1
                for x in l[j]: d[x]-=1
                S.append(dict(d))
print("sextics up to sign:",len(S))
assert all(sum(x for n,x in d.items() if n%2)==0 and sum(x*x for x in d.values())<=10 for d in S)
K0=[d for d in S if neut(d) and all(cls(n)[0]!='s' for n in d) and sum(abs(x) for n,x in d.items() if cls(n)[0]=='w')<=2 and all(dot(d,pat[q],sh)==0 for sh in (0,D) for q in 'abgz')]
print("K0 up to sign:",len(K0))
cols=[n for n in range(N) if cls(n)[0]!='s']; ix={n:i for i,n in enumerate(cols)}
def rank(rows,p):
    rows=[r[:] for r in rows]; rk=0
    for c in range(len(rows[0])):
        pv=None
        for i in range(rk,len(rows)):
            if rows[i][c]%p: pv=i;break
        if pv is None: continue
        rows[rk],rows[pv]=rows[pv],rows[rk]
        iv=pow(rows[rk][c],-1,p); R=[x*iv%p for x in rows[rk]]; rows[rk]=R
        for i in range(rk+1,len(rows)):
            f=rows[i][c]%p
            if f: rows[i]=[(x-f*y)%p for x,y in zip(rows[i],R)]
        rk+=1
    return rk
M=[[d.get(n,0) for n in cols] for d in K0]
for p in (2147483629,2147483647,1000000007): print("rank mod",p,":",rank(M,p))
ker=[]
for sh in (0,D):
    for q in 'abgz': ker.append([pat[q].get(n-sh,0) for n in cols])
for c in (0,1):
    for t in 'rw': ker.append([1 if cls(n)==(t,c) else 0 for n in cols])
ker+= [[n%2 for n in cols],[n for n in cols],[n*n for n in cols]]
assert all(sum(a*b for a,b in zip(r,k))==0 for r in M for k in ker)
print("15 kernel functions orthogonal to K0, rank of the 15:",rank(ker,2147483647))
# (C2)
one=[n for n in range(D) if cls(n)[0]!='s']
nine=[[1 if cls(n)[0]=='r' else 0 for n in one],[1 if cls(n)[0]=='w' else 0 for n in one],[n%2 for n in one],one,[n*n for n in one]]+[[pat[q].get(n,0) for n in one] for q in 'abgz']
print("(C2) rank of the nine functions:",rank(nine,2147483647))
# tents/locks not in +-K0 and pairwise different; max number of active harmonics per mode
keyset={tuple(sorted(d.items())) for d in K0}|{tuple(sorted((n,-x) for n,x in d.items())) for d in K0}
print("special vectors in +-K0 :",[nm for nm,(k,_) in tab.items() if tuple(sorted(k.items())) in keyset])
def trans(k,s): return tuple(sorted((n+s,x) for n,x in k.items()))
print("special vectors that are in +-(translate of K0 by +-44):",[nm for nm,(k,_) in tab.items() if any(trans(k,s) in keyset for s in (-44,44))])
# exact check of (D1)-(D4), (5.16) for all i, small m
def vvec(m,z,y):
    v={}
    for j in range(m+1):
        a=y[j+1]-y[j]; b=y[j+1]+y[j]-Fr(z)/2**j
        for co,q in ((a,'a'),(b,'b'),(y[j+1],'g'),(Fr(z)/2**j,'z')):
            for n,x in pat[q].items(): v[n+D*j]=v.get(n+D*j,0)+co*x
    return v
for m in range(1,11):
    NN=2**(m-1); prev=None
    for i in range(NN+1):
        t=[Fr(i,2**m)]
        for j in range(m+1): t.append(min(t[j],Fr(1,2**j)-t[j]))
        assert t[m+1]==0 and all(0<=t[j]<=Fr(1,2**j) for j in range(m+1))
        v=vvec(m,1,t[:m+1]+[Fr(0)])
        n2=sum(x*x for x in v.values()); assert 10<=n2<=30
        assert all((x*2**m).denominator==1 for x in v.values())
        assert v[38]==Fr(i,NN)
        for j in range(m+1):
            f=abs(Fr(1,2**j)-2*t[j])
            pr={nm:sum(x*v.get(n+D*j,0) for n,x in k.items()) for nm,k in (('A',KA),('B',KB),('P',KP),('M',KM))}
            circ,bul=('A','B') if t[j]<=Fr(1,2**(j+1)) else ('B','A')
            assert pr[circ]==0 and abs(pr[bul])==abs(pr['P'])==abs(pr['M'])==f
            for k in (KA,KB,KP,KM):
                for n in k: assert abs(v.get(n+D*j,0))<=f
                for n in k:
                    if n in weak: assert v.get(n+D*j,0)==0
            for r in range(D): assert abs(v.get(r+D*j,0))<=Fr(2,2**j)
            assert sum(x*v.get(n+D*j,0) for n,x in L1.items())==0
            if j>=1:
                assert sum(x*v.get(n+D*(j-1),0) for n,x in L2.items())==0
                assert sum(x*v.get(n+D*(j-1),0) for n,x in L3.items())==0
        assert sum(x*v.get(n+D*m,0) for n,x in S1.items())==0 and sum(x*v.get(n+D*m,0) for n,x in S0.items())==0
        if prev is not None:
            d2=sum((v.get(n,0)-prev.get(n,0))**2 for n in set(v)|set(prev)); assert d2<=90*(m+1)*Fr(1,4**m)
        prev=v
    print("m=%2d: (D1)-(D4),(5.4),(5.16) exact for all i=0..%d ok"%(m,NN))
