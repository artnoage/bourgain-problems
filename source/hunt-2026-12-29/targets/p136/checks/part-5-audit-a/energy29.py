# Section 29.2/29.3, exact: v supported on a finite set A in Z^d, arbitrary rational weights on Z^d, G rational "generic" (Omega=0 iff S=0 in the range), all inner indices allowed (no truncation).
# Independent evaluation: X_{H4}(v) is computed as a vector (support A+A-A), then dE_4[X_{H4}], dE_6[X_Lambda] etc. from the partial derivatives; compared with (29.2),(29.3),(29.8), {W,H4}+{E4,Lambda}=0.
from fractions import Fraction as Fr
import itertools, random, sys
from collections import defaultdict
class C:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=a; s.b=b
    def __mul__(s,o):
        if isinstance(o,C): return C(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
        return C(s.a*o,s.b*o)
    __rmul__=__mul__
    def __add__(s,o): return C(s.a+o.a,s.b+o.b)
    def conj(s): return C(s.a,-s.b)
I=C(Fr(0),Fr(1)); Z=C(Fr(0),Fr(0))
def test(d,A,G,seed,octic=False):
    rnd=random.Random(seed); lam=Fr(rnd.choice([1,-1,2]),rnd.choice([1,3]))
    w={}
    def wt(n):
        if n not in w: w[n]=Fr(rnd.randint(0,50),7)
        return w[n]
    def om(n): return sum(G[i][j]*n[i]*n[j] for i in range(d) for j in range(d))
    omc={}
    def o(n):
        if n not in omc: omc[n]=om(n)
        return omc[n]
    v={n:C(Fr(rnd.randint(-6,6),5),Fr(rnd.randint(-6,6),5)) for n in A}
    ad=lambda *a:tuple(sum(x) for x in zip(*a)); neg=lambda a:tuple(-x for x in a)
    def e(n1,n2,m1,m2):
        if (n1==m1 and n2==m2) or (n1==m2 and n2==m1): return Fr(0)
        O=o(n1)+o(n2)-o(m1)-o(m2); assert O!=0
        return (wt(n1)+wt(n2)-wt(m1)-wt(m2))/O
    # d_{bar v_n} H4 = lam sum_{n1+n2=n+m} v v bar v ; X = -i d_{bar v}
    dH=defaultdict(lambda:Z)
    for n1 in A:
        for n2 in A:
            for m in A:
                n=ad(n1,n2,neg(m)); dH[n]=dH[n]+lam*(v[n1]*v[n2]*v[m].conj())
    XH={n:(I*x)*Fr(-1) for n,x in dH.items()}
    XL={n:(I*v[n])*(-o(n)) for n in A}
    # partial derivative of E4: d_{v_n}E4 = lam sum_{n+n2=m1+m2} e v_{n2} bar v_{m1} bar v_{m2}, for all n
    dE4=defaultdict(lambda:Z)
    for n2 in A:
        for m1 in A:
            for m2 in A:
                n=ad(m1,m2,neg(n2)); c=e(n,n2,m1,m2)
                if c: dE4[n]=dE4[n]+(lam*c)*(v[n2]*v[m1].conj()*v[m2].conj())
    def dd(dv,X):   # derivative of a real function with d_{v}=dv along X
        s=Fr(0)
        for n,x in X.items():
            if n in dv: s+=2*(dv[n]*x).a
        return s
    dW={n:v[n].conj()*wt(n) for n in set(A)}
    t1=dd(dW,XH)+dd(dE4,XL)
    E4H4=dd(dE4,XH)
    # (29.2) and E6
    s292=Z; dE6=defaultdict(lambda:Z); res=0; resnt=0; tot=0; E6L=Fr(0)
    bysum=defaultdict(list)
    for t in itertools.product(A,repeat=3): bysum[ad(*t)].append(t)
    for l1 in bysum.values():
        for n in l1:
            for m in l1:
                tot+=1
                l=ad(n[0],n[1],neg(m[0]))
                D=e(l,n[2],m[1],m[2])-e(n[0],n[1],m[0],l)
                O=sum(map(o,n))-sum(map(o,m))
                mon=v[n[0]]*v[n[1]]*v[n[2]]*(v[m[0]]*v[m[1]]*v[m[2]]).conj()
                if D: s292=s292+D*mon
                if O==0:
                    res+=1; resnt+= sorted(n)!=sorted(m)
                    assert all(sum(x[i]*x[j] for x in n)==sum(x[i]*x[j] for x in m) for i in range(d) for j in range(d))
                elif D: E6L=E6L+((-lam*lam*D/O)*(mon*C(Fr(0),-O))).a   # {v,Lambda}=-i Omega v ; imaginary parts cancel (E6 real)
    r=(C(Fr(0),-lam*lam)*s292)
    assert r.b==0 and r.a==E4H4,(r.a,E4H4)
    assert t1==0 and E4H4+E6L==0
    print('d',d,'modes',len(A),'ordered sextuples',tot,'resonant',res,'non-trivial resonant',resnt,'| {W,H4}+{E4,L}=0, (29.2), (29.3) exact; {E4,H4} =',float(E4H4)); sys.stdout.flush()
def rG(d,rnd):
    g=[[Fr(0)]*d for _ in range(d)]
    for i in range(d):
        g[i][i]=Fr(rnd.randint(3*10**6,6*10**6),10**6+3)
        for j in range(i): g[i][j]=g[j][i]=Fr(rnd.randint(-10**6,10**6),10**6+3)
    return g
r=random.Random(77)
six=[(3,1),(-1,2),(-2,-3),(2,-1),(1,3),(-3,-2)]
test(2,six,rG(2,r),1); test(2,six+[(0,0),(1,0)],rG(2,r),2)
test(2,[(3,0),(0,1),(-1,0),(1,-1),(2,1),(0,-1),(1,0),(-1,1)],rG(2,r),3)
test(1,[(x,) for x in (-4,-3,-1,0,1,2,3,5)],rG(1,r),4)
test(3,[(1,1,0),(0,-1,1),(-1,0,-1),(1,0,1),(0,1,-1),(-1,-1,0),(0,0,0),(1,0,0)],rG(3,r),5)
for k in range(6):
    d=r.choice([1,2,2,3]); pts=list(itertools.product(range(-2,3) if d<3 else range(-1,2),repeat=d)) if d>1 else [(x,) for x in range(-9,10)]
    test(d,r.sample(pts,8),rG(d,r),100+k)
