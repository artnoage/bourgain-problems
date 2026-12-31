# Lemma 6.1 (product and bracket estimate for majorants), exact rational arithmetic, tested independently of the paper's proof:
# brackets are computed by plain differentiation of polynomials in (u_n, ubar_n), then converted into the frame J=I-xi.
from fractions import Fraction as F
from collections import defaultdict
from math import comb
import random
def pmul(A,B):
    R=defaultdict(F)
    for a,x in A.items():
        for b,y in B.items():
            R[tuple(i+j for i,j in zip(a,b))]+=x*y
    return {k:v for k,v in R.items() if v!=0}
def padd(A,B,c=1):
    R=defaultdict(F)
    for a,x in A.items(): R[a]+=x
    for a,x in B.items(): R[a]+=c*x
    return {k:v for k,v in R.items() if v!=0}
def pdiff(A,i):
    R={}
    for a,x in A.items():
        if a[i]>0:
            b=list(a); b[i]-=1; R[tuple(b)]=x*a[i]
    return R
# exponents: (u_0,..,u_{d-1}, w_0..w_{d-1}), w=ubar
def frame_to_u(P,xi,d):
    """P: {(k,m):coef} in J,u -> polynomial in u,w"""
    R={}
    for (k,m),c in P.items():
        T={tuple([0]*2*d):F(c)}
        for n in range(d):
            if k[n]!=0:
                e=[0]*2*d; e[n if k[n]>0 else d+n]=abs(k[n]); T=pmul(T,{tuple(e):F(1)})
            for _ in range(m[n]):
                e=[0]*2*d; e[n]=1; e[d+n]=1
                T=pmul(T,{tuple(e):F(1),tuple([0]*2*d):-xi[n]} if xi[n]!=0 else {tuple(e):F(1)})
        R=padd(R,T)
    return R
def u_to_frame(A,xi,d):
    R=defaultdict(F)
    for a,c in A.items():
        k=[a[n]-a[d+n] for n in range(d)]; m=[min(a[n],a[d+n]) for n in range(d)]
        lst={tuple([0]*d):F(c)}
        for n in range(d):
            new=defaultdict(F)
            for mm,v in lst.items():
                for j in range(m[n]+1):
                    x=v*comb(m[n],j)*xi[n]**(m[n]-j)
                    if x!=0:
                        q=list(mm); q[n]=j; new[tuple(q)]+=x
            lst=new
        for mm,v in lst.items(): R[(tuple(k),mm)]+=v
    return {k:v for k,v in R.items() if v!=0}
def bracket(A,B,d):   # without the factor -i
    R={}
    for n in range(d):
        R=padd(R,pmul(pdiff(A,n),pdiff(B,d+n))); R=padd(R,pmul(pdiff(A,d+n),pdiff(B,n)),-1)
    return R
def maj(P,q,jap,nu,til,d):
    R=defaultdict(F)
    for (k,m),c in P.items():
        t=F(1)
        if nu is not None:
            if (k[nu]==0 and m[nu]==1) or (til and k[nu]!=0): t=F(jap[nu])
        e=tuple(abs(k[n])+2*m[n] for n in range(d)); x=abs(c)*t
        for n in range(d): x*=q[n]**m[n]     # q=e^{-2 tau}
        R[e]+=x
    return dict(R)
def shift(A,zeta,d): # y=zeta+z
    R=defaultdict(F)
    for a,c in A.items():
        lst={tuple([0]*d):c}
        for n in range(d):
            new=defaultdict(F)
            for mm,v in lst.items():
                for j in range(a[n]+1):
                    x=v*comb(a[n],j)*(zeta[n]**(a[n]-j) if a[n]-j>0 else 1)
                    if x!=0:
                        s=list(mm); s[n]=j; new[tuple(s)]+=x
            lst=new
        for mm,v in lst.items(): R[mm]+=v
    return dict(R)
def lea(A,B):
    return all(v<=B.get(k,0) for k,v in A.items() if v>0)
random.seed(1); cnt=0; failz=0; faily=0; prod=0; cnt2=0
def rnd_series(d,terms,deg):
    P={}
    for _ in range(terms):
        k=tuple(random.randint(-2,2) for _ in range(d)); m=tuple(random.choice([0,0,1,1,2]) for _ in range(d))
        P[(k,m)]=F(random.choice([-3,-2,-1,1,2,3]),random.choice([1,2,3]))
    return P
for trial in range(2500):
    d=random.choice([1,1,2,2,3]); jap=[random.choice([1,2,3,7]) for _ in range(d)]
    zeta=[];xi=[];q=[]
    for n in range(d):
        if random.random()<0.7:   # inner mode: <n> xi <= zeta^2/4 , q<=1/4, extreme values preferred
            z=F(random.choice([1,2,3]),random.choice([1,2])); zeta.append(z)
            xi.append(z*z/4/jap[n]*random.choice([1,1,F(1,2),0])); q.append(random.choice([F(1,4),F(1,4),F(1,9),F(1,50)]))
        else: zeta.append(F(0)); xi.append(F(0)); q.append(F(1))
    P=rnd_series(d,random.choice([1,1,2,3]),3); Q=rnd_series(d,random.choice([1,1,2,3]),3)
    A=frame_to_u(P,xi,d); B=frame_to_u(Q,xi,d)
    br=u_to_frame(bracket(A,B,d),xi,d); pr=u_to_frame(pmul(A,B),xi,d)
    for nu in [None]+list(range(d)):
        mP=maj(P,q,jap,nu,False,d); mQ=maj(Q,q,jap,nu,True,d)
        lhs=maj(br,q,jap,nu,False,d); rhs={}
        for n in range(d): rhs=padd(rhs,{k:v/q[n] for k,v in pmul(pdiff(mP,n),pdiff(mQ,n)).items()})
        cnt+=1
        if not lea(shift(lhs,zeta,d),shift(rhs,zeta,d)): failz+=1; print('FAIL z-order',P,Q,xi,q,jap,nu)
        if not lea(lhs,rhs): faily+=1
        l2=maj(pr,q,jap,nu,False,d); r2=pmul(mP,mQ); cnt2+=1
        if not lea(shift(l2,zeta,d),shift(r2,zeta,d)): prod+=1; print('FAIL product',P,Q)
print('bracket tests',cnt,'failures in the order of z:',failz,' failures if the order were taken in y:',faily,'; product tests',cnt2,'failures',prod)
