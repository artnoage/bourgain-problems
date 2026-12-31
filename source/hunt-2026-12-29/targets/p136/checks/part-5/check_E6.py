# Section 29: exact test of the second level of the modified energy for F = 0, d = 2.
# (1) For all resonant sextuples (Omega_6 = 0) in a box the total coefficient of the monomial in {E_4,H_4} is 0.
# (2) {W + eta E_4 + eta^2 E_6, Lambda + eta H_4} = O(eta^3) as polynomials restricted to a finite index set is tested through (1)
#     and through the direct evaluation of the brackets at random points (finite set A of modes; H_4 restricted to A).
# Weights w_n: arbitrary random rationals (the algebra does not use the clusters).  G: rational with a large denominator,
# so that in the box Omega = 0 only if S = 0 (this is checked).
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, permutations, product
from collections import defaultdict
import random
random.seed(11)
G=((Fr(1),Fr(3141,10007)),(Fr(3141,10007),Fr(27183,10009)))
om=lambda n:G[0][0]*n[0]**2+2*G[0][1]*n[0]*n[1]+G[1][1]*n[1]**2
wt=defaultdict(lambda:Fr(random.randint(0,1000),random.randint(1,30)))
add=lambda a,b:(a[0]+b[0],a[1]+b[1]); sub=lambda a,b:(a[0]-b[0],a[1]-b[1])
def e4(n1,n2,m1,m2):
    if (n1==m1 and n2==m2) or (n1==m2 and n2==m1): return Fr(0)
    Om=om(n1)+om(n2)-om(m1)-om(m2); g=wt[n1]+wt[n2]-wt[m1]-wt[m2]
    assert Om!=0; return g/Om
def total(n,m):
    # sum over the 9 channels of e(V_2)-e(V_1), V_1=(c,c';d,l), V_2=(l,a;b,b')
    s=Fr(0)
    for i in range(3):
        a=n[i]; c,cc=[n[j] for j in range(3) if j!=i]
        for k in range(3):
            d=m[k]; b,bb=[m[j] for j in range(3) if j!=k]
            l=sub(add(c,cc),d); s+=e4(l,a,b,bb)-e4(c,cc,d,l)
    return s
R=3
pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]
D=defaultdict(list)
for S in cwr(pts,3):
    D[sum(p[0] for p in S),sum(p[1] for p in S)].append(S)
nres=ntriv=nnon=0; bad=0; other=0
rng=random.Random(3)
for key,L in D.items():
    E=defaultdict(list)
    for S in L: E[sum(om(p) for p in S)].append(S)
    for v,LL in E.items():
        for S in LL:
            for S2 in LL:
                T=lambda S:(sum(p[0]**2 for p in S),sum(p[0]*p[1] for p in S),sum(p[1]**2 for p in S))
                assert T(S)==T(S2),'accidental resonance'
                t=total(S,S2)
                if S==S2: ntriv+=1
                elif set(S)&set(S2): raise SystemExit('unexpected')
                else: nres+=1
                if t!=0: bad+=1
print('box |n_i| <=',R,': resonant pairs of triples: trivial',ntriv,', non-trivial',nres,'; non-zero totals:',bad)
# (2) direct evaluation on a finite set of modes, exact Gaussian rationals
class C:
    __slots__=('r','i')
    def __init__(s,r,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(s,o): return C(s.r+o.r,s.i+o.i)
    def __sub__(s,o): return C(s.r-o.r,s.i-o.i)
    def __mul__(s,o):
        if isinstance(o,C): return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
        return C(s.r*o,s.i*o)
    def conj(s): return C(s.r,-s.i)
A=[(0,0),(1,0),(0,1),(1,1),(-1,0),(0,-1),(2,1),(-1,1),(1,-1)]
Aset=set(A); lam=Fr(3,2)
v={n:C(Fr(random.randint(-5,5),4),Fr(random.randint(-5,5),3)) for n in A}
vb={n:v[n].conj() for n in A}
quads=[(n1,n2,m1,m2) for n1 in A for n2 in A for m1 in A for m2 in [sub(add(n1,n2),m1)] if m2 in Aset]
def grad4(coef):
    # P = (lam/2) sum coef(V) v v vb vb ; returns dP/dv_l, dP/dvb_l
    dv={n:C(0) for n in A}; dvb={n:C(0) for n in A}
    for q in quads:
        c=coef(*q)
        if c==0: continue
        n1,n2,m1,m2=q; c=c*lam   # factor 2 from the symmetry
        dv[n1]=dv[n1]+v[n2]*vb[m1]*vb[m2]*c
        dvb[m1]=dvb[m1]+v[n1]*v[n2]*vb[m2]*c
    return dv,dvb
gH=grad4(lambda *q:1); gE=grad4(e4)
br=C(0)
for l in A: br=br+(gE[0][l]*gH[1][l]-gE[1][l]*gH[0][l])
br=br*C(0,-1)                      # {E_4,H_4} restricted to A
# E_6 restricted in the same way (l in A): {E_6,Lambda} = -i sum Omega_6 e_6 v..., e_6 = -lam^2 Delta/Omega_6
s6=C(0); res=C(0); nn=0
six=[]
for (c,cc,d,l) in quads:
    for (l2,a,b,bb) in quads:
        if l2!=l: continue
        Dl=e4(l,a,b,bb)-e4(c,cc,d,l)
        if Dl==0: continue
        O6=om(c)+om(cc)+om(a)-om(d)-om(b)-om(bb)
        mon=v[a]*v[c]*v[cc]*vb[d]*vb[b]*vb[bb]
        if O6==0: res=res+mon*Dl
        else:
            e6=-lam*lam*Dl/O6
            s6=s6+mon*(O6*e6); nn+=1
s6=s6*C(0,-1)                      # {E_6,Lambda}
rest=res*C(0,-1)*(lam*lam)         # resonant part of {E_4,H_4}
tot=br+s6
print('{E_4,H_4}+{E_6,Lambda} - (resonant part) =',tot.r-rest.r,tot.i-rest.i,' (',nn,'terms, |{E_4,H_4}| =',float(br.r**2+br.i**2)**.5,')')
print('resonant part on this truncated set (l restricted to A, so it need not vanish) =',float(rest.r),float(rest.i))
