# exact test of Lemma 5.3 (change of frame) and check of the bracket implementation against the definition
import random, cmath
from fractions import Fraction as F
from collections import defaultdict
from math import comb
import itertools
from series import *
random.seed(2)
def reexpand(frA,frB,P):
    # frame A inner subset of frame B inner, same xi on inner of A
    R=defaultdict(F)
    for (k,m),c in P.items():
        lists=[]
        for j,n in enumerate(frA.modes):
            if n in frB.inner and n not in frA.inner:
                lists.append([(t,comb(m[j],t)*(frB.xi[n]**(m[j]-t) if m[j]-t>0 else F(1))) for t in range(m[j]+1)])
            else: lists.append([(m[j],F(1))])
        for combo in itertools.product(*lists):
            co=c
            for x in combo: co*=x[1]
            R[(k,tuple(x[0] for x in combo))]+=co
    return {a:b for a,b in R.items() if b!=0}
cnt=0
for modes,maxk in (([-1,0,1],8),([-2,-1,0,1,2],6)):
    ks=Kset(modes,maxk)
    for trial in range(300):
        innerA=[n for n in modes if random.random()<0.4]
        innerB=[n for n in modes if n in innerA or random.random()<0.6]
        frB=rnd_frame(modes,innerB)
        # tau nondecreasing => q nonincreasing from A to B
        qA={n:min(F(1,4),frB.q[n]*F(random.randint(4,8),4)) for n in modes}
        frA=Frame(modes,set(innerA),frB.xi,frB.zeta,qA)
        P=rnd_series(modes,ks,4,4)
        PB=reexpand(frA,frB,P)
        for nu in [None]+modes:
            assert leq(frB,maj(frB,PB,nu),maj(frA,P,nu)), ('5.3',modes,nu)
            cnt+=1
print('Lemma 5.3: ',cnt,'random tests passed (exact, coefficientwise in z of the new frame)')

# check bracket() against the definition {G,F}=-i sum(G_u F_ubar - G_ubar F_u) by numerical differentiation of polynomials in (u,ubar)
def evalP(fr,P,u,ub):
    s=0
    for (k,m),c in P.items():
        t=complex(c)
        for j,n in enumerate(fr.modes):
            I=u[j]*ub[j]; J=I-(complex(fr.xi[n]) if n in fr.inner else 0)
            t*=J**m[j]*(u[j]**k[j] if k[j]>=0 else ub[j]**(-k[j]))
        s+=t
    return s
def dP(fr,P,u,ub,j,bar):
    h=1e-5
    if bar:
        a=list(ub); b=list(ub); a[j]+=h; b[j]-=h
        return (evalP(fr,P,u,a)-evalP(fr,P,u,b))/(2*h)
    a=list(u); b=list(u); a[j]+=h; b[j]-=h
    return (evalP(fr,P,a,ub)-evalP(fr,P,b,ub))/(2*h)
worst=0
for modes,maxk in (([-1,0,1],8),([-2,-1,0,1,2],6)):
    ks=Kset(modes,maxk)
    for trial in range(40):
        fr=rnd_frame(modes,[n for n in modes if random.random()<0.6])
        P=rnd_series(modes,ks,3,2); Q=rnd_series(modes,ks,3,2)
        u=[complex(random.uniform(-.7,.7),random.uniform(-.7,.7)) for _ in modes]; ub=[z.conjugate() for z in u]
        ex=0
        for j in range(len(modes)):
            ex+=-1j*(dP(fr,P,u,ub,j,False)*dP(fr,Q,u,ub,j,True)-dP(fr,P,u,ub,j,True)*dP(fr,Q,u,ub,j,False))
        num=1j*evalP(fr,bracket(fr,P,Q),u,ub)
        worst=max(worst,abs(ex-num)/(1e-9+abs(ex)+abs(num)+1e-3))
print('bracket formula of Lemma 5.1/D2 against the definition: max rel. error',worst)
