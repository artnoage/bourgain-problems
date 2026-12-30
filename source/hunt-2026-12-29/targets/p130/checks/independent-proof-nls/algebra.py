# exact checks of the algebra in Sections 1.3 and 5 (rational arithmetic, 3 modes)
from fractions import Fraction as Fr
import random, itertools
random.seed(1)
J=3
class C:  # complex rationals
    __slots__=('a','b')
    def __init__(s,a=0,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): return C(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return C(s.a-o.a,s.b-o.b)
    def __mul__(s,o):
        if isinstance(o,(int,Fr)): return C(s.a*o,s.b*o)
        return C(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    def inv(s):
        n=s.a*s.a+s.b*s.b; return C(s.a/n,-s.b/n)
    def z(s): return s.a==0 and s.b==0
I=[Fr(1,2),Fr(1,3),Fr(1,5)]
om=[Fr(1)+Fr(1,7),Fr(4)-Fr(1,11),Fr(9)+Fr(1,13)]
# monomial = (a1..aJ,b1..bJ)
def add(P,Q,c=1):
    R=dict(P)
    for m,x in Q.items():
        y=R.get(m,C())+x*c
        if y.z(): R.pop(m,None)
        else: R[m]=y
    return R
def scal(P,c): return {m:x*c for m,x in P.items()} if not (isinstance(c,(int,Fr)) and c==0) else {}
def mul(P,Q):
    R={}
    for m,x in P.items():
        for k,y in Q.items():
            t=tuple(i+j for i,j in zip(m,k)); R[t]=R.get(t,C())+x*y
    return {m:x for m,x in R.items() if not x.z()}
def d(P,i):
    R={}
    for m,x in P.items():
        if m[i]:
            t=list(m); t[i]-=1; R[tuple(t)]=R.get(tuple(t),C())+x*m[i]
    return R
def br(G,F):  # -i sum_j (G_q F_qt - G_qt F_q)
    R={}
    for j in range(J):
        R=add(R,mul(d(G,j),d(F,J+j)))
        R=add(R,mul(d(G,J+j),d(F,j)),-1)
    return {m:x*C(0,-1) for m,x in R.items()}
def ell(m): return tuple(m[j]-m[J+j] for j in range(J))
def one(m): return {tuple(m):C(1)}
def P0(P):
    R={}
    for m,x in P.items():
        t=list(m); c=Fr(1)
        for j in range(J):
            a=min(m[j],m[J+j]); t[j]-=a; t[J+j]-=a; c*=I[j]**a
        R=add(R,{tuple(t):x*c})
    return R
def P1(P):
    R={}
    for m,x in P.items():
        t=list(m); a=[min(m[j],m[J+j]) for j in range(J)]
        for j in range(J): t[j]-=a[j]; t[J+j]-=a[j]
        for j in range(J):
            if a[j]:
                c=Fr(a[j])
                for i in range(J): c*=I[i]**(a[i]-(1 if i==j else 0))
                u=list(t); u[j]+=1; u[J+j]+=1
                R=add(R,{tuple(u):x*c}); R=add(R,{tuple(t):x*(-c*I[j])})
    return R
def P2(P): return add(add(P,P0(P),-1),P1(P),-1)
const=tuple([0]*(2*J))
def nc(P): return {m:x for m,x in P.items() if m!=const}
def rnd(deg,n):
    R={}
    ks=[k for k in itertools.product(range(deg+1),repeat=J) if sum(k)==deg]
    for _ in range(n):
        a=random.choice(ks); b=random.choice(ks)
        R=add(R,{a+b:C(random.randint(-3,3),random.randint(-3,3))})
    return R
def L0(P): return {m:x for m,x in P.items() if any(ell(m))}
def Z(P): return {m:x for m,x in P.items() if not any(ell(m))}
N={}
for j in range(J):
    m=[0]*(2*J); m[j]=1; m[J+j]=1; N[tuple(m)]=C(om[j])
G=add(rnd(2,8),rnd(3,6)); F=add(rnd(1,4),rnd(2,6))
S=nc(P2(G)); K=nc(P0(F)); K1=nc(P1(F))
assert nc(P0(br(S,F)))=={}, 'I1'
assert nc(P0(br(nc(P1(G)),K1)))=={}, 'I2'
assert nc(P0(br(S,K1)))=={} and nc(P1(br(S,K1)))=={}, 'I3'
assert nc(P1(P0(F)))=={} and nc(P0(P1(F)))=={} and nc(add(P1(P1(F)),P1(F),-1))=={}
# homological sign
k=L0(F); H={m:x*C(0,1)*C(sum(ell(m)[j]*om[j] for j in range(J))).inv() for m,x in k.items()}
assert add(br(N,H),k)=={}, 'hom'
# KAM step to second order in a counting parameter: check first order cancellation exactly
E=nc(L0(add(P0(F),P1(F)))); E0=nc(L0(P0(F))); E1=nc(L0(P1(F)))
def hom(X): return {m:x*C(0,1)*C(sum(ell(m)[j]*om[j] for j in range(J))).inv() for m,x in X.items() if any(ell(m))}
F0=hom(E0); Y=nc(add(E1,P1(br(S,F0)))); F1=hom(L0(Y)); FF=add(F0,F1)
lin=add(add(add(E,br(N,FF)),br(S,FF)),{})
# expected: Y^{(0)} + P_2{S,F}
exp=add(Z(Y),nc(P2(br(S,FF))))
assert nc(add(lin,exp,-1))=={}, 'first order'
# words: P0 of {{S,F1},F0}=0, P0{{S,F0},F1}=0, P1{{S,F1},F1}=0
assert nc(P0(br(br(S,F1),F0)))=={} and nc(P0(br(br(S,F0),F1)))=={} and nc(P1(br(br(S,F1),F1)))=={}
assert nc(P0(br(br(E1,F1),F1)))=={}
print('all algebra checks passed; sizes',len(S),len(F0),len(F1),len(lin))
