# Exact (rational) verification of the identities (1.2)-(1.7) of the audited text, for random rational data.
from fractions import Fraction as Fr
import random, itertools
random.seed(12345)
def rnd(): return Fr(random.randint(-9,9),random.randint(1,7))
def vec(d):
    while True:
        v=[rnd() for _ in range(d)]
        if any(v): return v
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def sc(c,a): return [c*x for x in a]
def matvec(A,v): return [dot(r,v) for r in A]
def matmul(A,B):
    Bt=list(zip(*B)); return [[dot(r,c) for c in Bt] for r in A]
def T(A): return [list(r) for r in zip(*A)]
def I(n): return [[Fr(int(i==j)) for j in range(n)] for i in range(n)]
def refl(v):
    n2=dot(v,v); d=len(v)
    return [[Fr(int(i==j))-2*v[i]*v[j]/n2 for j in range(d)] for i in range(d)]
def randO(d):
    A=I(d)
    for _ in range(random.randint(1,d+1)): A=matmul(A,refl(vec(d)))
    return A
def J(v): return sc(1/dot(v,v),v)
def scm(c,A): return [sc(c,r) for r in A]
class Mob:
    def __init__(s,p,q,l,O): s.p,s.q,s.l,s.O=p,q,l,O
    def __call__(s,x): return add(s.p,sc(s.l,matvec(s.O,J(sub(x,s.q)))))
    def inv(s): return Mob(s.q,s.p,s.l,T(s.O))
    def der(s,x):
        z=sub(x,s.q); return scm(s.l/dot(z,z),matmul(s.O,refl(z)))
    def cf(s,x):
        z=sub(x,s.q); return s.l/dot(z,z)
def vv(x): return x+[dot(x,x),Fr(1)]
def BB(a,b,d): return a[d]*b[d+1]+a[d+1]*b[d]-2*dot(a[:d],b[:d])
def D(x,h): return h+[2*dot(x,h),Fr(0)]
def rank(M):
    M=[r[:] for r in M]; rk=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for i in range(rk+1,len(M)):
            if M[i][c]!=0:
                f=M[i][c]/M[rk][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
# linear lifts
def lift(g,d):
    n=d+2
    def tr(b):
        A=I(n)
        for i in range(d): A[i][d+1]=b[i]; A[d][i]=2*b[i]
        A[d][d+1]=dot(b,b); return A
    def sim(l,O):
        A=[[Fr(0)]*n for _ in range(n)]
        for i in range(d):
            for j in range(d): A[i][j]=O[i][j]
        A[d][d]=l; A[d+1][d+1]=1/l; return A
    def inv():
        A=I(n); A[d][d]=A[d+1][d+1]=Fr(0); A[d][d+1]=A[d+1][d]=Fr(1); return A
    return matmul(tr(g.p),matmul(sim(g.l,g.O),matmul(inv(),tr(sc(-1,g.q)))))
def check(d,p):
    g1=Mob(vec(d),vec(d),abs(rnd())+Fr(1,5),randO(d)); g2=Mob(vec(d),vec(d),abs(rnd())+Fr(1,3),randO(d))
    e=sub(g2.p,g1.q)
    if not any(e): return 0
    # (1.2)
    lam=g1.l*g2.l/dot(e,e); O=matmul(g1.O,matmul(refl(e),g2.O)); pp=g1(g2.p); qq=g2.inv()(g1.q)
    g=Mob(pp,qq,lam,O)
    for _ in range(3):
        x=vec(d)
        try:
            assert g(x)==g1(g2(x))
        except ZeroDivisionError: pass
    a=sub(pp,g1.p); assert dot(a,a)==g1.l**2/dot(e,e)
    a=sub(qq,g2.q); assert dot(a,a)==g2.l**2/dot(e,e)
    # inverse
    x=vec(d)
    if any(sub(x,g1.q)):
        y=g1(x)
        assert g1.inv()(y)==x
    # (1.3)
    L=lift(g1,d); x=vec(d)
    if any(sub(x,g1.q)):
        assert matvec(L,vv(x))==sc(1/g1.cf(x),vv(g1(x)))
        a,b=vec(d+2),vec(d+2)
        assert BB(matvec(L,a),matvec(L,b),d)==BB(a,b,d)
        # (1.4)
        U=[vec(d) for _ in range(p)]
        if rank(U)==p:
            RHSU=[matvec(matmul(g1.O,refl(sub(x,g1.q))),u) for u in U]
            left=[matvec(L,vv(x))]+[matvec(L,D(x,u)) for u in U]
            right=[vv(g1(x))]+[D(g1(x),u) for u in RHSU]
            assert rank(left)==rank(right)==rank(left+right)==p+1
    x,y,w=vec(d),vec(d),vec(d)
    if any(sub(x,y)) and any(sub(y,w)) and any(sub(x,w)):
        # basic form identity
        assert BB(vv(x),vv(y),d)==dot(sub(x,y),sub(x,y))
        # (1.5)
        h=vec(d); e=sub(y,x); c=2*dot(h,e)/dot(e,e)
        assert D(y,matvec(refl(e),h))==sub(D(x,h),sc(c,sub(vv(y),vv(x))))
        # (1.6)
        z=vec(d); n2=dot(z,z); o=[Fr(0)]*d+[Fr(1),Fr(0)]
        assert sc(n2,vv(add(x,J(z))))==add(add(sc(n2,vv(x)),D(x,z)),o)
        # (1.7)
        u=sub(J(sub(w,x)),J(sub(y,x)))
        assert matmul(refl(sub(w,y)),refl(sub(w,x)))==matmul(refl(sub(y,x)),refl(u))
        # derivative of J, conformality
    return 1
cnt=0
for d in (1,2,3,4,6):
    for _ in range(60):
        cnt+=check(d,max(1,d//2))
print("all exact checks passed; number of random configurations:",cnt)
