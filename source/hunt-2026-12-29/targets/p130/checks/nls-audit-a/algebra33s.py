# Exact (rational) test of the algebra of Section 3: {N,F}=-P_RS, (3.8), (3.10), Lemma 3.1(c), reality, symplecticity.
from fractions import Fraction as Fr
import itertools, random, math
random.seed(5)
N=3; DEG=6                       # modes 1..N, everything truncated at total degree DEG
# Gaussian rationals as pairs
def cadd(a,b): return (a[0]+b[0],a[1]+b[1])
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cscal(s,a): return (s*a[0],s*a[1])
ZERO=(Fr(0),Fr(0))
def add(F,G,s=Fr(1)):
    H=dict(F)
    for k,c in G.items():
        x=cadd(H.get(k,ZERO),cscal(s,c))
        if x==ZERO: H.pop(k,None)
        else: H[k]=x
    return H
def scal(c,F): return {k:cmul(c,v) for k,v in F.items()}
def deg(k): return sum(k[0])+sum(k[1])
def bracket(G,F):   # {G,F} = -i sum (d_q G d_qb F - d_qb G d_q F)
    H={}
    for (a,b),c in G.items():
        for (a2,b2),c2 in F.items():
            if deg((a,b))+deg((a2,b2))-2>DEG: continue
            m=ZERO
            for j in range(N):
                w=a[j]*b2[j]-b[j]*a2[j]
                if w==0: continue
                al=tuple(a[i]+a2[i]-(i==j) for i in range(N)); be=tuple(b[i]+b2[i]-(i==j) for i in range(N))
                if min(al)<0 or min(be)<0: continue
                x=cmul((Fr(0),Fr(-w)),cmul(c,c2)); k=(al,be)
                y=cadd(H.get(k,ZERO),x)
                if y==ZERO: H.pop(k,None)
                else: H[k]=y
    return H
def lie(G,F,start=0):   # sum_{n>=start} ad_F^n G / n!, ad_F G={G,F}
    T=dict(G); S=dict(G) if start==0 else {}; n=0
    while T:
        n+=1; T=scal((Fr(1,n),Fr(0)),bracket(T,F)); 
        if n>=start: S=add(S,T)
        if n>12: break
    return S
def e(j): return tuple(int(i==j) for i in range(N))
lam=[Fr(j*j)+Fr(random.randint(-100,100),1000) for j in range(1,N+1)]
Nq={(e(j),e(j)):(lam[j],Fr(0)) for j in range(N)}
def n1(k): return max(i+1 for i in range(N) if k[0][i]+k[1][i]>0)
def diag(k): n=n1(k)-1; return k[0][n]>=1 and k[1][n]>=1
def D(k): return sum((k[0][i]-k[1][i])*lam[i] for i in range(N))
def Pi(k): return math.prod((i+1)**(k[0][i]+k[1][i]) for i in range(N))
def E(k): return Fr(n1(k)**2,Pi(k))
def inR(k): return (not diag(k)) and n1(k)>=2 and abs(D(k))>=1 and E(k)>Fr(1,2)
# random real P with cubic and quartic monomials
P={}
def mons(d):
    for c in itertools.combinations_with_replacement(range(2*N),d):
        a=[0]*N;b=[0]*N
        for x in c:
            if x<N:a[x]+=1
            else:b[x-N]+=1
        yield (tuple(a),tuple(b))
for d in (3,4):
    for k in mons(d):
        if random.random()<0.12:
            c=(Fr(random.randint(-9,9),10),Fr(random.randint(-9,9),10)); kb=(k[1],k[0])
            if k==kb: c=(c[0],Fr(0))
            if c==ZERO: continue
            P[k]=c; P[kb]=(c[0],-c[1])
def isreal(F): return all(F.get((k[1],k[0]),ZERO)==(c[0],-c[1]) for k,c in F.items())
print("monomials in P:",len(P),"real:",isreal(P))
shells=[[2],[3]]
Pj=dict(P); Deltas=[]; Fs=[]
for S in shells:
    Q={k:c for k,c in Pj.items() if inR(k) and n1(k) in S}
    F={k:cmul((Fr(0),1/D(k)),c) for k,c in Q.items()}
    assert isreal(F)
    nb=bracket(Nq,F); assert add(nb,Q)=={}, "NF"
    # direct Lie series of N+P
    direct=lie(add(Nq,Pj),F); direct=add(direct,Nq,Fr(-1))
    # formula (3.8)
    Del={}; n=1; T1=dict(Pj); T2=dict(Q)
    for n in range(1,12):
        T1=scal((Fr(1,n),Fr(0)),bracket(T1,F)); T2=scal((Fr(1,n),Fr(0)),bracket(T2,F))
        Del=add(Del,add(T1,T2,Fr(-1,n+1)))
        if not T1 and not T2: break
    new=add(add(Pj,Q,Fr(-1)),Del)
    new={k:c for k,c in new.items() if deg(k)<=DEG}; direct={k:c for k,c in direct.items() if deg(k)<=DEG}
    print("shell",S,"|F|=",len(F),"identity (3.8) exact:",new==direct,"real:",isreal(new),"terms:",len(new))
    # Lemma 3.1(c): high monomials keep n1, top exponents
    X=max(S)+1
    hi={k:c for k,c in Pj.items() if n1(k)>=X}
    ok=True
    for k in hi:
        for kk in lie({k:hi[k]},F,1):
            nn=n1(k)-1
            ok&= n1(kk)==n1(k) and kk[0][nn]==k[0][nn] and kk[1][nn]==k[1][nn]
    lo={k:c for k,c in Pj.items() if n1(k)<X}
    ok&=all(n1(kk)<X for kk in lie(lo,F,1))
    print("   Lemma 3.1(c):",ok)
    Deltas.append(Del); Fs.append(F); Pj=new
# (3.10)
ok=True
allk=set(P)|set(Pj)
for D_ in Deltas: allk|=set(D_)
for k in allk:
    if deg(k)>DEG: continue
    j=n1(k)-2
    v=ZERO
    if not inR(k):
        v=cadd(v,P.get(k,ZERO))
        for i in range(0,max(j,0)): v=cadd(v,Deltas[i].get(k,ZERO))
    for i in range(max(j,0),len(shells)): v=cadd(v,Deltas[i].get(k,ZERO))
    ok&= v==Pj.get(k,ZERO)
print("(3.10) exact:",ok)
# symplecticity of Xi=phi_1 o phi_2 o phi_3 : components q_j o Xi = lie(lie(lie(q_j,F1),F2),F3)
comp=[]
for bar in (0,1):
    for j in range(N):
        G={(e(j),tuple([0]*N)):(Fr(1),Fr(0))} if bar==0 else {(tuple([0]*N),e(j)):(Fr(1),Fr(0))}
        for F in Fs: G=lie(G,F)
        comp.append(G)
ok=True
for a in range(2*N):
    for b in range(a+1,2*N):
        B=bracket(comp[a],comp[b]); z=(tuple([0]*N),)*2
        exp={z:(Fr(0),Fr(-1))} if b==a+N else {}
        B={k:c for k,c in B.items() if deg(k)<=DEG-2}
        ok&= B==exp
print("Xi symplectic up to degree",DEG-2,":",ok)
