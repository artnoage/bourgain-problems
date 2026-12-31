# Lemma 9.1: test of the key inequality  w_{n'} * prod_{rest} w_l^{1/2} <= 2 p^{1/2} w_n  (w=varpi) in logarithmic scale,
# with p replaced by the smallest admissible quantity max(1,<n'> if n' inner). Random monomials J^m u^(k), k in K-lattice.
import random, math
from collections import Counter
random.seed(3)
s=1e-5
def setup(lam0,theta,i):
    ell=lam0*1.01**i if i>=0 else lam0
    sig=s*(2-1/(i+1)) if i>=0 else 0
    phi=lambda x: min(0.4*x,11/30+x/30,0.55)
    lam=lambda n: lam0+(math.exp(theta*math.log(abs(n))) if n!=0 else 0)
    def inner(n): return i>=0 and lam(n)<=4.6*ell
    def logvarpi(n):
        L=lam(n)
        if i>=0: beta=L-2*(ell*phi(L/ell)+sig*min(L,5.5*ell))
        else: beta=L-0.8*lam0+math.log(2)
        lb=math.log(1+abs(n)) if n!=0 else 0.0
        c=0.5*(math.log(40)+lb+math.log(L)) if inner(n) else 0.5*math.log(11*L)
        return c-beta
    return ell,lam,inner,logvarpi
def thr(theta):
    # smallest lambda_0 (up to 1 per cent) with sum (zeta_n/R_n)^{1/2}<=1/100, by the bound (40<n>lam)^{1/4} e^{-0.09995 lam}
    if theta in T: return T[theta]
    lo=10.0
    while True:
        # logsum over dyadic-like grid in L=log|n|
        m=-1e18
        L=0.0
        while L<6/theta*math.log(1e3)/6+10/theta:
            v=1.25*L+0.25*math.log(40*(lo+math.exp(theta*L)))-0.09995*(lo+math.exp(theta*L))
            m=max(m,v); L+=0.02/theta
        if m+math.log(20/theta)<=math.log(1/100): break
        lo*=1.01
    T[theta]=lo; return lo
T={}
worst=-1e18; tot=0; info=None; w3=0
for trial in range(200000):
    theta=random.choice([0.01,0.01,0.005,0.002])
    lam0=thr(theta)*10**random.uniform(0,1.5)
    i=random.choice([-1,0,1,5,20,50,100,200])
    ell,lam,inner,lw=setup(lam0,theta,i)
    # size range: |n|^theta up to 7*ell
    maxlog=math.log(7*ell)/theta
    half=random.choice([2,2,3,3,4,5,8])
    style=random.random()
    legs=[]
    base=random.uniform(0,maxlog)
    for _ in range(2*half-1):
        if style<0.3: lg=random.uniform(0,maxlog)
        elif style<0.6: lg=max(0,base+random.uniform(-3,0))
        elif style<0.8: lg=random.choice([random.uniform(0,3),max(0,base+random.uniform(-2,0))])
        else: lg=random.uniform(0,4)
        # big integers with random leading digits
        e=int(lg/math.log(2)); n=(1<<e)+random.getrandbits(max(1,e)) if e>0 else random.randint(0,1)
        legs.append(n*random.choice([-1,1]))
    sg=[1]*half+[-1]*(half-1)
    last=sum(a*b for a,b in zip(sg,legs))     # leg with sign -1
    legs.append(last); sg.append(-1)
    if abs(last)>0 and math.log(abs(last))>maxlog*1.2: continue
    k=Counter()
    for a,b in zip(sg,legs): k[b]+=a
    S=Counter(legs)
    for n in list(k):
        if k[n]==0: continue
        rem=Counter(S); rem[n]-=1
        rem=[l for l in rem.elements()]
        np=max(rem,key=lambda l:abs(l)); rem.remove(np)
        val=lw(np)+sum(0.5*lw(l) for l in rem)-lw(n)
        p=max(1,1+abs(np)) if inner(np) else 1
        bound=math.log(2)+0.5*math.log(p)
        tot+=1
        d=val-bound
        if d>worst: worst=d; info=(theta,lam0,i,n==np,inner(n),inner(np),len(legs),val,bound)
print('thresholds for lambda_0:',T);print('checked',tot,'pairs (monomial,n); max of log(lhs)-log(2 p^{1/2}) =',worst,'(must be <=0)');print(info)
