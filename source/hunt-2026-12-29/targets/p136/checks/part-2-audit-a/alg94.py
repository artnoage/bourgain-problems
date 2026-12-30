# Exact check of the algebra of Section 9.4 (Lemma 9.2) for N=1,2,3 on a finite set of modes.
# Elements: dict {(a,b,dens): coeff}, monomial prod v^a vbar^b / prod_{k in dens} (k.J), J_l=v_l*vbar_l; coeff in Q(i) (pair of Fractions).
# Identities are tested by exact evaluation at random rational points (v and vbar independent variables).
import itertools, random, sys
from fractions import Fraction as Fr
from math import factorial
random.seed(7)
modes=list(range(0,7)); n=len(modes)
# ---- Gaussian rationals
def cadd(x,y): return (x[0]+y[0],x[1]+y[1])
def cmul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
I=(Fr(0),Fr(1)); ONE=(Fr(1),Fr(0))
def add(A,B,s=ONE):
    R=dict(A)
    for k,c in B.items():
        d=cadd(R.get(k,(Fr(0),Fr(0))),cmul(s,c))
        if d==(0,0): R.pop(k,None)
        else: R[k]=d
    return R
def scal(A,s): return {k:cmul(c,s) for k,c in A.items()} if s!=(0,0) else {}
def bracket(G,K):
    # {G,K}=-i sum_l (G_{v_l} K_{vbar_l} - G_{vbar_l} K_{v_l})
    R={}
    def put(a,b,d,c):
        if c==(0,0): return
        k=(tuple(a),tuple(b),tuple(sorted(d))); x=cadd(R.get(k,(Fr(0),Fr(0))),c)
        if x==(0,0): R.pop(k,None)
        else: R[k]=x
    for (a,b,d),c in G.items():
        for (a2,b2,d2),c2 in K.items():
            cc=cmul(c,c2); A=[x+y for x,y in zip(a,a2)]; B=[x+y for x,y in zip(b,b2)]; D=d+d2
            # both on monomials
            for l in range(n):
                w=a[l]*b2[l]-b[l]*a2[l]
                if w:
                    A1=list(A);B1=list(B);A1[l]-=1;B1[l]-=1
                    put(A1,B1,D,cmul(cc,(Fr(0),Fr(-w))))
            # denominators of G with the monomial of K: d/dv_l (1/k.J) = -k_l vbar_l/(k.J)^2
            for k in d:
                w=sum(k[l]*(b2[l]-a2[l]) for l in range(n))   # -i*( -k_l vbar_l * b2_l/vbar_l + k_l v_l a2_l/v_l )= i k_l (b2-a2)
                if w: put(A,B,D+(k,),cmul(cc,(Fr(0),Fr(w))))
            for k in d2:
                w=sum(k[l]*(b[l]-a[l]) for l in range(n))      # -i*( a_l/v_l *(-k_l v_l) - b_l/vbar_l*(-k_l vbar_l)) = i k_l (a-b)
                if w: put(A,B,D+(k,),cmul(cc,(Fr(0),Fr(-w))))
    return R
def ev(A,v,vb):
    J=[x*y for x,y in zip(v,vb)]; s=(Fr(0),Fr(0)); cache={}
    for (a,b,d),c in A.items():
        x=Fr(1)
        for l in range(n): x*=v[l]**a[l]*vb[l]**b[l]
        for k in d:
            if k not in cache: cache[k]=sum(k[l]*J[l] for l in range(n))
            x/=cache[k]
        s=(s[0]+c[0]*x,s[1]+c[1]*x)
    return s
# ---- resonant monomials of degree 2d, all with random rational coefficients, real functions (c(n,m)=conj c(m,n))
def resonant(d,keep):
    by={}
    for t in itertools.combinations_with_replacement(range(n),d):
        by.setdefault((sum(modes[i] for i in t),sum(modes[i]**2 for i in t)),[]).append(t)
    H={}
    for l in by.values():
        for A in l:
            for B in l:
                if A>B: continue
                if A==B:
                    if random.random()<keep/3: H[(vec(A),vec(B),())]=(Fr(random.randint(-5,5),7),Fr(0))
                elif random.random()<keep:
                    c=(Fr(random.randint(-9,9),5),Fr(random.randint(-9,9),5))
                    H[(vec(A),vec(B),())]=c; H[(vec(B),vec(A),())]=(c[0],-c[1])
    return {k:c for k,c in H.items() if c!=(0,0)}
def vec(t):
    r=[0]*n
    for i in t: r[i]+=1
    return tuple(r)
def kap(key): return tuple(b-a for a,b in zip(key[0],key[1]))
def num_types(A): return (max(sum(k[0]) for k in A),max(len(k[2]) for k in A)) if A else (0,0)
lam=Fr(-3,2)
# h0 = lam*M^2 - lam/2 sum J^2
h0={}
for i in range(n):
    for j in range(n):
        a=vec((i,j)); h0[(a,a,())]=cadd(h0.get((a,a,()),(Fr(0),Fr(0))),(lam,Fr(0)))
for i in range(n):
    a=vec((i,i)); h0[(a,a,())]=cadd(h0[(a,a,())],(-lam/2,Fr(0)))
N=int(sys.argv[1]); 
h={0:h0,1:resonant(3,1.0)}
if N>=2: h[2]=resonant(4,0.12)
if N>=3: h[3]=resonant(5,0.02)
print("monomials in h_j:",{j:len(x) for j,x in h.items()})
R6=sorted({kap(k) for k in h[1] if any(kap(k))}); print("harmonics of h_1:",len(R6))
# J*: orthogonal to some of the harmonics of h_1, not to all
import sympy as sp
# choose J* orthogonal to the first harmonic and its negative, otherwise random
k0=R6[0]
Js=[Fr(random.randint(1,30),11) for _ in range(n)]
c=sum(x*y for x,y in zip(k0,Js))/sum(x*x for x in k0); Js=[y-c*x for x,y in zip(k0,Js)]
dot=lambda k,J: sum(x*y for x,y in zip(k,J))
print("harmonics of h_1 with kappa.J*=0:",sum(dot(k,Js)==0 for k in R6),"of",len(R6))
Q={}
for l in range(n):
    e=vec((l,)); Q[(e,e,())]=(Js[l],Fr(0))
def split(G):
    Y={k:c for k,c in G.items() if dot(kap(k),Js)==0}
    X={}
    for k,c in G.items():
        kk=kap(k)
        if dot(kk,Js)!=0: X[(k[0],k[1],tuple(sorted(k[2]+(kk,))))]=cmul(c,(Fr(0),1/lam))   # i/(lam k.J) G_k
    return Y,X
def ptest(A,name,cnt=2):
    ok=True
    for _ in range(cnt):
        v=[Fr(random.randint(1,40),random.randint(3,17)) for _ in range(n)]; vb=[Fr(random.randint(-40,40),random.randint(3,17)) for _ in range(n)]
        if ev(A,v,vb)!=(0,0): ok=False
    print("  ",name,"vanishes" if ok else "does NOT vanish"); return ok
# normal form
G={i:h[i] for i in range(1,N+1)}; chi={}; Y={}
for j in range(1,N+1):
    Y[j],chi[j]=split(G[j])
    ptest(add(bracket(h0,chi[j]),add(Y[j],G[j],(Fr(-1),Fr(0))),(Fr(-1),Fr(0))),f"{{h0,chi_{j}}}-(Y_{j}-G_{j})")
    ptest(bracket(Y[j],Q),f"{{Y_{j},Q}}")
    new={i:dict(G[i]) for i in G}
    new[j]=dict(Y[j])
    for i in range(1,N+1):          # sum_{l>=1} 1/l! ad^l G_i
        T=G[i]; l=1
        while i+l*j<=N:
            T=bracket(T,chi[j]); new[i+l*j]=add(new[i+l*j],T,(Fr(1,factorial(l)),Fr(0))); l+=1
    T=add(Y[j],G[j],(Fr(-1),Fr(0))); l=2
    while l*j<=N:                   # sum_{l>=2} 1/l! ad^{l-1}(Y_j-G_j)
        T=bracket(T,chi[j]); new[l*j]=add(new[l*j],T,(Fr(1,factorial(l)),Fr(0))); l+=1
    G=new
    print("  after step",j,"classes (d,q) of G_i:",{i:num_types(G[i]) for i in G},"allowed (3i,2i-2):",{i:(3*i,2*i-2) for i in G},"terms",{i:len(G[i]) for i in G})
print("classes of chi_j:",{j:num_types(chi[j]) for j in chi},"allowed (3j,2j-1)")
# Q~ = truncation of T^{-1}Q, T^{-1}=e^{-ad_1} e^{-ad_2}...e^{-ad_N}
S={0:Q}
for j in range(N,0,-1):
    new={i:dict(S[i]) for i in S}
    for i in list(S):
        T=S[i]; l=1
        while i+l*j<=N:
            T=bracket(T,chi[j]); new[i+l*j]=add(new.get(i+l*j,{}),T,(Fr((-1)**l,factorial(l)),Fr(0))); l+=1
    S=new
print("classes of Q_j:",{j:num_types(S[j]) for j in S if j},"allowed (3j,2j-1); terms",{j:len(S[j]) for j in S})
for i in range(0,N+1):
    A={}
    for j in range(0,i+1):
        if j in S: A=add(A,bracket(S[j],h[i-j]))
    ptest(A,f"order eta^{i} of {{Q~,h}}")
A={}
for j in range(1,N+1):
    A=add(A,bracket(S[j],h[N+1-j])) if (N+1-j) in h else A
ptest(A,f"order eta^{N+1} of {{Q~,h}} (without h_{N+1})")
