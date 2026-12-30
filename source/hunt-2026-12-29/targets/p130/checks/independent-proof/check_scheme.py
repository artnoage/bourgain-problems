# Exact check (mod a prime p = 1 mod 4) of the formal KAM scheme with counterterm variables u_j on a 3-site chain.
import random, itertools, sys
from collections import defaultdict
p = 998244353
I = pow(3,(p-1)//4,p)
assert I*I%p==p-1
inv = lambda a: pow(a%p,p-2,p)
random.seed(5)
S = 3
NMAX = 3      # orders in eps kept: 0..NMAX
DMAX = 5      # degree in (y,u) kept
om = [random.randrange(1,p) for _ in range(S)]
a  = [random.randrange(1,p) for _ in range(S)]
a2 = [x*x%p for x in a]; ia2=[inv(x) for x in a2]
def binom_half(m2,n):
    # coefficient of y^n in (1+y)^{m2/2}
    r=1
    for i in range(n):
        r = r*((m2*inv(2)-i)%p)%p*inv(i+1)%p
    return r
Z=(0,)*S
# function: dict (m,q,k)->coef ; series: list of dicts by order
def add(f,g,c=1):
    for key,v in g.items():
        w=(f.get(key,0)+c*v)%p
        if w: f[key]=w
        elif key in f: del f[key]
def deg(key): return sum(key[0])+sum(key[1])
def clean(f):   # modulo functions of u only
    return {key:v for key,v in f.items() if not(sum(key[0])==0 and all(x==0 for x in key[2]))}
def e(j): return tuple(1 if i==j else 0 for i in range(S))
def tadd(s,t): return tuple(x+y for x,y in zip(s,t))
def tsub(s,t): return tuple(x-y for x,y in zip(s,t))
def mul(f,g):
    r=defaultdict(int)
    for (m,q,k),v in f.items():
        for (m2,q2,k2),v2 in g.items():
            if sum(m)+sum(q)+sum(m2)+sum(q2)>DMAX: continue
            r[(tadd(m,m2),tadd(q,q2),tadd(k,k2))]+=v*v2
    return {k:v%p for k,v in r.items() if v%p}
def bracket(f,g):
    # {f,g}=sum a_j^-2 (f_th g_y - f_y g_th)
    r=defaultdict(int)
    for (m,q,k),v in f.items():
        for (m2,q2,k2),v2 in g.items():
            if sum(m)+sum(q)+sum(m2)+sum(q2)-1>DMAX: continue
            for j in range(S):
                c=0
                if k[j] and m2[j]: c+= I*k[j]*m2[j]
                if m[j] and k2[j]: c-= I*k2[j]*m[j]
                if c%p==0: continue
                mm=tsub(tadd(m,m2),e(j))
                r[(mm,tadd(q,q2),tadd(k,k2))]+= v*v2%p*c%p*ia2[j]
    return {k:v%p for k,v in r.items() if v%p}
def DE(E,f):
    # sum a_j^-2 (d_{y_j}E)(d_{u_j} f), E average & linear in y
    r=defaultdict(int)
    for (m,q,k),v in E.items():
        assert sum(m)==1 and k==Z
        j=m.index(1)
        for (m2,q2,k2),v2 in f.items():
            if q2[j]==0: continue
            if sum(m2)+sum(q2)-1+sum(q)>DMAX: continue
            r[(m2,tadd(tsub(q2,e(j)),q),k2)]+= v*v2%p*q2[j]*ia2[j]
    return {k:v%p for k,v in r.items() if v%p}
def szero(): return [dict() for _ in range(NMAX+1)]
def sadd(A,B,c=1):
    for n in range(NMAX+1): add(A[n],B[n],c)
def sbr(A,B):
    R=szero()
    for n in range(NMAX+1):
        for l in range(NMAX+1-n):
            if A[n] and B[l]: add(R[n+l],bracket(A[n],B[l]))
    return R
def sDE(E,A):
    R=szero()
    for n in range(NMAX+1):
        for l in range(NMAX+1-n):
            if E[n] and A[l]: add(R[n+l],DE(E[n],A[l]))
    return R
def smul(A,B):
    R=szero()
    for n in range(NMAX+1):
        for l in range(NMAX+1-n):
            if A[n] and B[l]: add(R[n+l],mul(A[n],B[l]))
    return R
def sel(A,f):   # filter keys
    return [{k:v for k,v in d.items() if f(k)} for d in A]
def rng(A,lo,hi): return [ (dict(A[n]) if lo<=n<hi else {}) for n in range(NMAX+1)]
def kom(k): return sum(x*y for x,y in zip(k,om))%p
def Linv(A):
    R=szero()
    for n in range(NMAX+1):
        for (m,q,k),v in A[n].items():
            if k!=Z: R[n][(m,q,k)] = v*inv(I*kom(k))%p
    return R
def scl(A): return [clean(d) for d in A]
def mono(al,be,c):
    # c z^al zbar^be in coordinates
    f={(Z,Z,tuple(b-x for x,b in zip(al,be))):c%p}
    for j in range(S):
        s=al[j]+be[j]
        if s==0: continue
        g={}
        for n in range(DMAX+1):
            v=binom_half(s,n)*pow(a[j],s,p)%p
            if v: g[(tuple(n if i==j else 0 for i in range(S)),Z,Z)]=v
        f=mul(f,g)
    return f
def V(*pairs):
    al=[0]*S
    for j,c in pairs: al[j]+=c
    return tuple(al)
# perturbation: list of (al,be,c) with quartic (non gauge invariant too) + one sextic term
terms=[]
for x in range(S-1):
    c=[random.randrange(1,p) for _ in range(6)]
    terms += [(V((x,2)),V((x+1,2)),c[0]),(V((x+1,2)),V((x,2)),c[0])]
    terms += [(V((x,3),(x+1,1)),Z,c[1]),(Z,V((x,3),(x+1,1)),c[1])]
    terms += [(V((x,1),(x+1,1)),V((x,1),(x+1,1)),c[2])]
    terms += [(V((x,2)),V((x,1),(x+1,1)),c[3]),(V((x,1),(x+1,1)),V((x,2)),c[3])]
    terms += [(V((x,3)),V((x,3)),c[4])]
    terms += [(V((x,2),(x+1,1)),V((x+1,2)),c[5]),(V((x+1,2)),V((x,2),(x+1,1)),c[5])]
P=szero()
for al,be,c in terms: add(P[1],mono(al,be,c))
N=szero(); Q=szero()
for j in range(S):
    N[0][(e(j),Z,Z)]=om[j]*a2[j]%p
    Q[0][(e(j),e(j),Z)]=a2[j]
H=szero(); sadd(H,N); sadd(H,Q); sadd(H,scl(P))
def expX(F,E,A):
    R=[dict(d) for d in A]; T=[dict(d) for d in A]; n=0
    while True:
        n+=1
        T2=sbr(T,F); sadd(T2,sDE(E,T),-1)
        T=[{k:v*inv(n)%p for k,v in d.items()} for d in T2]
        if all(len(d)==0 for d in T): break
        sadd(R,T)
    return R
isuy=lambda k: sum(k[0])==1 and sum(k[1])==1 and k[2]==Z
isy=lambda k: sum(k[0])==1 and sum(k[1])==0 and k[2]==Z
z=[]; zb=[]; uu=[]
for j in range(S):
    A=szero(); A[0]=mono(e(j),Z,1); z.append(A)
    A=szero(); A[0]=mono(Z,e(j),1); zb.append(A)
    A=szero(); A[0]={(Z,e(j),Z):1}; uu.append(A)
nu=0
while 2**nu<=NMAX:
    lo,hi=2**nu,2**(nu+1)
    HP=[dict(d) for d in H]; sadd(HP,N,-1); sadd(HP,Q,-1)
    Pn=sel(HP,lambda k:deg(k)<=1); G=sel(HP,lambda k:deg(k)>=2)
    assert all(len(Pn[n])==0 for n in range(min(lo,NMAX+1))), "P order"
    assert all(len(sel(G,isuy)[n])==0 for n in range(min(lo,NMAX+1))), "Guy order"
    QG=[dict(d) for d in G]; sadd(QG,Q)
    F0=Linv(rng(sel(Pn,lambda k:deg(k)==0),lo,hi))
    E1s=sel(Pn,lambda k:deg(k)==1); sadd(E1s,sel(sbr(QG,F0),lambda k:deg(k)==1)); E1s=rng(E1s,lo,hi)
    E1=sel(E1s,isy)
    R=[dict(d) for d in E1s]; sadd(R,sel(sDE(E1,G),lambda k:deg(k)==1),-1)
    F1=Linv(rng(R,lo,hi))
    F=[dict(d) for d in F0]; sadd(F,F1)
    E2=[dict(d) for d in G]; sadd(E2,sbr(QG,F)); sadd(E2,sDE(E1,G),-1)
    E2=rng(sel(E2,isuy),lo,hi)
    E=[dict(d) for d in E1]; sadd(E,E2)
    H=[clean(d) for d in expX(F,E,H)]
    z=[expX(F,E,A) for A in z]; zb=[expX(F,E,A) for A in zb]; uu=[expX(F,E,A) for A in uu]
    nu+=1
    print("step",nu,"sizes",[len(d) for d in H],flush=True)
HP=[dict(d) for d in H]; sadd(HP,N,-1); sadd(HP,Q,-1)
low=[{k:v for k,v in HP[n].items() if deg(k)<=1} for n in range(NMAX+1)]
print("remaining degree<=1 terms by order:",[len(d) for d in low])
at0=lambda A:[{k:v for k,v in d.items() if deg(k)==0} for d in A]
K=[at0(A) for A in z]; Kb=[at0(A) for A in zb]; U=[at0(A) for A in uu]
print("U_j orders:",[[len(d) for d in A] for A in U])
# equation: om.d_th K_j = -i (om_j+U_j) K_j - i eps dP/dzbar_j (K,Kb)
def spow(A,n):
    R=szero(); R[0]={(Z,Z,Z):1}
    for _ in range(n): R=smul(R,A)
    return R
ok=True
for j in range(S):
    L=[{k:v*I%p*kom(k[2])%p for k,v in d.items()} for d in K[j]]
    Rr=szero(); sadd(Rr,smul(U[j],K[j]),-I); sadd(Rr,K[j],-I*om[j]%p)
    X=szero()
    for al,be,c in terms:
        if be[j]==0: continue
        T=szero(); T[0]={(Z,Z,Z):c*be[j]%p}
        for l in range(S):
            T=smul(T,spow(K[l],al[l])); T=smul(T,spow(Kb[l],be[l]-(1 if l==j else 0)))
        sadd(X,T)
    Xs=szero()
    for n in range(NMAX): Xs[n+1]=X[n]
    sadd(Rr,Xs,-I)
    sadd(L,Rr,-1)
    L=[{k:v for k,v in d.items() if v%p} for d in L]
    print("site",j,"residual terms by order",[len(d) for d in L],"; #terms of K_j by order",[len(d) for d in K[j]])
