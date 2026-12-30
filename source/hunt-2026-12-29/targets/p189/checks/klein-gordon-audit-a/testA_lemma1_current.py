# Test A: (i) identity (1.3) and (4.1), sum e_x = H, conservation, in exact rational arithmetic, D=1,2,3, random polynomials G
#         (ii) Lemma 1: worst case of the quadratic form for slowly varying weights (floating point, eigenvalues)
#         (iii) Lemma 1 with G negative, random and optimised data
import random, itertools, math
from fractions import Fraction as Fr
import numpy as np
random.seed(1); np.random.seed(1)

def nb(D):
    out=[]
    for i in range(D):
        for s in (1,-1):
            e=[0]*D; e[i]=s; out.append(tuple(e))
    return out
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def rnd(): return Fr(random.randint(-20,20),random.randint(1,9))

def exact_test(D,P,nmon):
    Nb=nb(D); Nset=[tuple([0]*D)]+Nb
    # polynomial G: list of (coef, exponents dict index->power)
    G=[]
    for _ in range(nmon):
        deg=random.randint(3,P)
        ex=[0]*len(Nset)
        for _ in range(deg): ex[random.randrange(len(Nset))]+=1
        G.append((rnd(),tuple(ex)))
    supp=list(itertools.product(range(-1,2),repeat=D))
    big=list(itertools.product(range(-5,6),repeat=D)) if D<3 else list(itertools.product(range(-4,5),repeat=D))
    q={x:rnd() for x in supp}; p={x:rnd() for x in supp}
    Q=lambda x:q.get(x,Fr(0)); Pm=lambda x:p.get(x,Fr(0))
    V={x:rnd() for x in big}; eps=random.choice([1,-1,Fr(3,7),Fr(-5,2)])
    F={x:rnd() for x in big}
    def Gx(x):
        s=Fr(0)
        for c,ex in G:
            t=c
            for y,k in zip(Nset,ex):
                if k: t*=Q(add(x,y))**k
            s+=t
        return s
    def dG(x,iy):   # derivative of G_x w.r.t. q_{x+Nset[iy]}
        s=Fr(0)
        for c,ex in G:
            if ex[iy]==0: continue
            t=c*ex[iy]
            for j,(y,k) in enumerate(zip(Nset,ex)):
                kk=k-(1 if j==iy else 0)
                if kk: t*=Q(add(x,y))**kk
            s+=t
        return s
    idx={y:i for i,y in enumerate(Nset)}
    neg=lambda y: tuple(-t for t in y)
    def dcalG(x):  # d/dq_x of sum_w G_w
        return sum((dG(add(x,neg(y)),idx[y]) for y in Nset),Fr(0))
    inner=[x for x in big if all(abs(t)<=(3 if D<3 else 2) for t in x)]
    qdot=Pm
    def pdot(x):
        return -(eps*sum((Q(add(x,y)) for y in Nb),Fr(0))+V[x]*Q(x))-dcalG(x)
    lhs=Fr(0); tot=Fr(0); sume=Fr(0)
    for x in inner:
        S=sum((Q(add(x,y)) for y in Nb),Fr(0)); Sp=sum((Pm(add(x,y)) for y in Nb),Fr(0))
        ed=Pm(x)*pdot(x)+V[x]*Q(x)*Pm(x)+Fr(eps)/2*(Pm(x)*S+Q(x)*Sp)+sum((dG(x,i)*Pm(add(x,y)) for y,i in idx.items()),Fr(0))
        lhs+=F[x]*ed; tot+=ed
    rhs=Fr(0)
    for x in inner:
        for y in Nb:
            z=add(x,y)
            if z in F: rhs+=(F[x]-F[z])*(Fr(eps)/2*Q(x)*Pm(z)+dG(x,idx[y])*Pm(z))
    # (4.1): sum over bonds {x,b} of (F_b-F_x) j_{x->b}
    def j(x,b):
        yxb=tuple(s-t for s,t in zip(x,b)); ybx=neg(yxb)
        return Fr(eps)/2*(Q(b)*Pm(x)-Q(x)*Pm(b))+Pm(x)*dG(b,idx[yxb])-Pm(b)*dG(x,idx[ybx])
    bonds=Fr(0)
    for x in inner:
        for i in range(D):
            e=[0]*D; e[i]=1; b=add(x,tuple(e))
            if b in F: bonds+=(F[b]-F[x])*j(x,b)
    return lhs==rhs, lhs==bonds, tot==0, lhs

ok=True
for D,P,nm,rep in ((1,3,4,20),(1,6,6,20),(2,3,5,10),(2,5,6,10),(3,4,5,4)):
    for _ in range(rep):
        a,b,c,val=exact_test(D,P,nm)
        ok&=a and b and c
print("identity (1.3), (4.1), conservation of sum e_x, exact rational arithmetic:",ok)

# (ii) worst case for the quadratic form. D=1 chain with Dirichlet ends (data supported there), D=2 box.
def quad_min(D,c0,Wfun,n,eps=1.0):
    pts=list(itertools.product(range(n),repeat=D)); ind={x:i for i,x in enumerate(pts)}
    W=np.array([Wfun(x) for x in pts]); A=np.zeros((len(pts),)*2)
    for x in pts:
        i=ind[x]; A[i,i]+=W[i]*0.5*(2*D+c0)
        for y in nb(D):
            z=add(x,y)
            if z in ind:
                k=ind[z]; A[i,k]+=0.25*eps*W[i]; A[k,i]+=0.25*eps*W[i]
    s=1/np.sqrt(W); return np.linalg.eigvalsh(A*s[:,None]*s[None,:])[0]
for D,n in ((1,200),(2,18)):
    for c0 in (0.01,0.5,3.0,40.0):
        eta0=c0/(8*D+2*c0); claim=c0/2-D*eta0
        mins=[]
        lg=math.log(1/(1-eta0)) # |W_x-W_y|<=eta0 W_y for both orders => ratio in [1-eta0,1+eta0] and [1/(1+eta0),1/(1-eta0)] => ratio<=1+eta0
        r=1+eta0
        fams={'exp':lambda x:r**(sum(x)), 'tent':lambda x:r**(-sum(abs(t-n//2) for t in x)),'zigzag':lambda x:r**(sum(x)%2),'anti':lambda x:r**(sum(abs(t-n//2) for t in x))}
        for k,f in fams.items(): mins.append((quad_min(D,c0,f,n),k))
        rng=np.random.default_rng(3)
        for t in range(6):
            if D==1:
                w=np.cumsum(rng.uniform(-1,1,n)*math.log(r)); mins.append((quad_min(1,c0,lambda x:math.exp(w[x[0]]),n),'rand'))
        m=min(mins); print("D=%d c0=%g: smallest value of quadratic form/sum W q^2 = %.6f (%s) >= claimed c0/2-D eta0 = %.6f : %s"%(D,c0,m[0],m[1],claim,m[0]>=claim-1e-12))
