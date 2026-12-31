# exact tests of Lemma 5.1 and Lemma 5.3 (order << coefficientwise in z) on random series, small N
import random, itertools
from fractions import Fraction as F
from collections import defaultdict
from math import comb
random.seed(1)

class Frame:
    # modes: list of n ; inner: set ; xi[n]; zeta[n]; q[n]=e^{-2 tau_n}
    def __init__(s, modes, inner, xi, zeta, q):
        s.modes=modes; s.inner=inner; s.xi=xi; s.zeta=zeta; s.q=q
        s.idx={n:j for j,n in enumerate(modes)}
def br(n): return 1+abs(n)

def mul_mode(fr,n,a,b):
    # a=(kap,m), b=(kap',m'); returns list of ((k,m),coef) of product
    (k,m),(k2,m2)=a,b
    c=(abs(k)+abs(k2)-abs(k+k2))//2
    xi=fr.xi[n] if n in fr.inner else 0
    out=[]
    for j in range(c+1):
        co=comb(c,j)*(F(xi)**(c-j) if c-j>0 else F(1))
        if co!=0: out.append(((k+k2,m+m2+j),co))
    return out
def br_mode(fr,n,a,b):
    # {v,v'}/i as list
    (k,m),(k2,m2)=a,b
    res=defaultdict(F)
    t=m*k2-m2*k
    if t!=0:
        for (kk,mm),co in mul_mode(fr,n,(k,m+m2-1),(k2,0)):
            res[(kk,mm)]+=t*co
    if k*k2<0:
        # {u^(k),u^(k')} : u^a ubar^b with a=k>0,b=-k2: -i a b I^{c-1} u^(k+k2)
        c=min(abs(k),abs(k2))
        sg=-1 if k>0 else 1
        ab=abs(k*k2)
        xi=fr.xi[n] if n in fr.inner else 0
        for j in range(c):
            co=comb(c-1,j)*(F(xi)**(c-1-j) if c-1-j>0 else F(1))
            if co!=0: res[(k+k2,m+m2+j)]+=sg*ab*co
    return [(kk,v) for kk,v in res.items() if v!=0]

def product(fr,P,Q):
    R=defaultdict(F)
    for (k,m),c in P.items():
        for (k2,m2),c2 in Q.items():
            lists=[mul_mode(fr,n,(k[j],m[j]),(k2[j],m2[j])) for j,n in enumerate(fr.modes)]
            for combo in itertools.product(*lists):
                co=c*c2
                for x in combo: co*=x[1]
                R[(tuple(x[0][0] for x in combo),tuple(x[0][1] for x in combo))]+=co
    return {a:b for a,b in R.items() if b!=0}
def bracket(fr,P,Q):
    R=defaultdict(F)
    for (k,m),c in P.items():
        for (k2,m2),c2 in Q.items():
            pr=[mul_mode(fr,n,(k[j],m[j]),(k2[j],m2[j])) for j,n in enumerate(fr.modes)]
            for j0,n0 in enumerate(fr.modes):
                b=br_mode(fr,n0,(k[j0],m[j0]),(k2[j0],m2[j0]))
                if not b: continue
                lists=pr[:j0]+[b]+pr[j0+1:]
                for combo in itertools.product(*lists):
                    co=c*c2
                    for x in combo: co*=x[1]
                    R[(tuple(x[0][0] for x in combo),tuple(x[0][1] for x in combo))]+=co
    return {a:b for a,b in R.items() if b!=0}

# polynomials in y as dict exponent tuple->coef
def maj(fr,P,nu=None,tilde=False):
    A=defaultdict(F)
    for (k,m),c in P.items():
        w=1
        if nu is not None:
            j=fr.idx[nu]
            if (k[j],m[j])==(0,1) or (tilde and k[j]!=0): w=br(nu)
        co=abs(c)*w
        for j,n in enumerate(fr.modes):
            if n in fr.inner: co*=fr.q[n]**m[j]
        A[tuple(abs(k[j])+2*m[j] for j in range(len(k)))]+=co
    return dict(A)
def pmul(A,B):
    R=defaultdict(F)
    for a,c in A.items():
        for b,d in B.items():
            R[tuple(x+y for x,y in zip(a,b))]+=c*d
    return dict(R)
def pder(A,j):
    R=defaultdict(F)
    for a,c in A.items():
        if a[j]>0:
            b=list(a); b[j]-=1; R[tuple(b)]+=c*a[j]
    return dict(R)
def padd(A,B,s=1):
    R=defaultdict(F)
    for a,c in A.items(): R[a]+=c
    for a,c in B.items(): R[a]+=s*c
    return dict(R)
def shift(fr,A):
    # y=zeta+z for inner
    R={a:c for a,c in A.items()}
    for j,n in enumerate(fr.modes):
        if n not in fr.inner: continue
        S=defaultdict(F)
        for a,c in R.items():
            for t in range(a[j]+1):
                b=list(a); b[j]=t
                S[tuple(b)]+=c*comb(a[j],t)*fr.zeta[n]**(a[j]-t)
        R=dict(S)
    return R
def leq(fr,A,B):
    D=shift(fr,padd(B,A,-1))
    return all(c>=0 for c in D.values())

def rnd_frame(modes,inner):
    zeta={n:F(random.randint(1,40),random.randint(1,40)) for n in modes}
    xi={n:zeta[n]**2/(4*br(n))*F(random.randint(0,8),8) for n in modes}
    q={n:F(random.randint(1,8),32) for n in modes}
    return Frame(modes,set(inner),xi,zeta,q)
def Kset(modes,maxk):
    out=[]
    for k in itertools.product(range(-3,4),repeat=len(modes)):
        if sum(k)==0 and sum(a*b for a,b in zip(k,modes))==0 and 0<=sum(map(abs,k))<=maxk: out.append(k)
    return out
def rnd_series(modes,ks,nterms,maxm):
    P={}
    for _ in range(nterms):
        k=random.choice(ks); m=[0]*len(modes)
        for _ in range(random.randint(0,maxm)): m[random.randrange(len(modes))]+=1
        P[(k,tuple(m))]=F(random.choice([-1,1])*random.randint(1,9),random.randint(1,9))
    return P

if __name__=='__main__':
    cnt=0
    for modes,maxk in (([-1,0,1],8),([-2,-1,0,1,2],6)):
        ks=Kset(modes,maxk)
        for trial in range(120 if len(modes)==3 else 60):
            inner=[n for n in modes if random.random()<0.6]
            fr=rnd_frame(modes,inner)
            P=rnd_series(modes,ks,3,3); Q=rnd_series(modes,ks,3,3)
            PQ=product(fr,P,Q); B=bracket(fr,P,Q)
            for nu in [None]+modes:
                AP=maj(fr,P,nu); AQ=maj(fr,Q,nu,True) if nu is not None else maj(fr,Q)
                assert leq(fr,maj(fr,PQ,nu),pmul(AP,AQ)), ('prod',modes,nu)
                R={}
                for j,n in enumerate(modes):
                    e2t=1/fr.q[n] if n in fr.inner else 1
                    T=pmul(pder(AP,j),pder(AQ,j))
                    R=padd(R,{a:c*e2t for a,c in T.items()})
                assert leq(fr,maj(fr,B,nu),R), ('bracket',modes,nu)
                cnt+=1
    print('Lemma 5.1: all',cnt,'random tests passed (coefficientwise in z, exact)')
    # necessity of tilde weight: count how often the bracket estimate with t instead of tilde t fails
    fail=0; tot=0
    modes=[-2,-1,0,1,2]; ks=Kset(modes,4)
    for trial in range(200):
        inner=[n for n in modes if random.random()<0.6]
        fr=rnd_frame(modes,inner)
        k=random.choice([k for k in ks if any(k)])
        P={(k,(0,)*5):F(1)}; Q={(tuple(-a for a in k),(0,)*5):F(1)}
        B=bracket(fr,P,Q)
        for nu in modes:
            AP=maj(fr,P,nu); AQ=maj(fr,Q,nu)
            R={}
            for j,n in enumerate(modes):
                e2t=1/fr.q[n] if n in fr.inner else 1
                T=pmul(pder(AP,j),pder(AQ,j)); R=padd(R,{a:c*e2t for a,c in T.items()})
            tot+=1; fail+= not leq(fr,maj(fr,B,nu),R)
    print('without tilde weight the bracket estimate fails in',fail,'of',tot,'cases (expected >0)')
