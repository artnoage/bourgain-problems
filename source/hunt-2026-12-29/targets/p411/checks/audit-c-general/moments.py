# exact test of the moment formula and of its second derivative at omega=0
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict
import random
# complex rational numbers as pairs
def cadd(a,b): return (a[0]+b[0],a[1]+b[1])
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
# Laurent polynomials in z (x-variable) and q (omega variable): dict (k,m)->coef  ; coef of z^k q^m
def pmul(A,B):
    C=defaultdict(lambda:(Fr(0),Fr(0)))
    for (k,m),a in A.items():
        for (l,n),b in B.items():
            C[(k+l,m+n)]=cadd(C[(k+l,m+n)],cmul(a,b))
    return {key:c for key,c in C.items() if c!=(0,0)}
def padd(A,B):
    C=dict(A)
    for key,b in B.items():
        C[key]=cadd(C.get(key,(Fr(0),Fr(0))),b)
    return {key:c for key,c in C.items() if c!=(0,0)}
def shift(u,s):   # u(x+s omega)
    return {(k,k*s):c for k,c in u.items()}
def moment_transfer(u,j):
    # M_j = constant term in z of <d0,h^j d0>, by powers of the operator applied to delta_0
    vec={0:{(0,0):(Fr(1),Fr(0))}}
    for _ in range(j):
        new={}
        for n,p in vec.items():
            for t in (-1,1):
                new[n+t]=padd(new.get(n+t,{}),p)
            new[n]=padd(new.get(n,{}),pmul(p,shift(u,n)))
        vec=new
    p=vec.get(0,{})
    out=defaultdict(lambda:(Fr(0),Fr(0)))
    for (k,m),c in p.items():
        if k==0: out[m]=cadd(out[m],c)
    return {m:c for m,c in out.items() if c!=(0,0)}
def K_and_N(j):
    N=defaultdict(int); K=defaultdict(Fr)
    for st in product((-1,0,1),repeat=j):
        if sum(st)!=0: continue
        pos=0; s=[]
        for t in st:
            if t==0: s.append(pos)
            pos+=t
        q=len(s); N[q]+=1
        K[q]+=Fr(1,2)*sum((a-b)**2 for a in s for b in s)
    return N,K
def upow(u,q):
    r={0:(Fr(1),Fr(0))}
    for _ in range(q):
        n=defaultdict(lambda:(Fr(0),Fr(0)))
        for a,ca in r.items():
            for b,cb in u.items(): n[a+b]=cadd(n[a+b],cmul(ca,cb))
        r=dict(n)
    return r
def fmul(a,b):
    n=defaultdict(lambda:(Fr(0),Fr(0)))
    for i,ci in a.items():
        for k,ck in b.items(): n[i+k]=cadd(n[i+k],cmul(ci,ck))
    return dict(n)
random.seed(1)
for trial in range(4):
    deg=random.choice([1,2,3])
    u={0:(Fr(random.randint(-3,3),2),Fr(0))}
    for k in range(1,deg+1):
        a=(Fr(random.randint(-5,5),3),Fr(random.randint(-5,5),4)); u[k]=a; u[-k]=(a[0],-a[1])
    # derivative/(2 pi i): coefficients k u_k ; u'^2 = -(2pi)^2 (D u)^2
    Du={k:(k*c[0],k*c[1]) for k,c in u.items()}
    Du2=fmul(Du,Du)
    ok=True
    for j in range(0,9 if deg<3 else 8):
        M=moment_transfer(u,j)
        N,K=K_and_N(j)
        # value at omega=0
        v0=(sum((c[0] for c in M.values()),Fr(0)),sum((c[1] for c in M.values()),Fr(0)))
        r0=(Fr(0),Fr(0))
        for q,n in N.items():
            c=upow(u,q).get(0,(Fr(0),Fr(0))); r0=cadd(r0,(n*c[0],n*c[1]))
        # second derivative /( (2 pi)^2 ):  sum -(m^2) c
        d2=(sum((-m*m*c[0] for m,c in M.items()),Fr(0)),sum((-m*m*c[1] for m,c in M.items()),Fr(0)))
        # formula: -sum K_{jq} int u'^2 u^{q-2} ; u'^2 = -(2pi)^2 Du2 -> + (2pi)^2 K int Du2 u^{q-2}
        r2=(Fr(0),Fr(0))
        for q,k in K.items():
            if q>=2 and k!=0:
                c=fmul(Du2,upow(u,q-2)).get(0,(Fr(0),Fr(0))); r2=cadd(r2,(k*c[0],k*c[1]))
        ok&=(v0==r0) and (d2==r2)
        if j>=4: assert K[j-2]>0
        assert all(k==0 for q,k in K.items() if q>j-2)
        assert all(k>=0 for k in K.values())
    print('trial',trial,'deg',deg,'all identities exact:',ok)
for j in range(2,9):
    N,K=K_and_N(j); print(j,'N',dict(N),'K',{q:int(k) if k==int(k) else k for q,k in K.items() if k})
