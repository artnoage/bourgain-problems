# Exact check of Lemma 31.1 (Part 5): the sum over pairs of triples against the iterated brackets
#   (1/3){{H4,chi},chi} + (1/6){{Z4,chi},chi},
# where the brackets are computed by the independent program p5_order8.py (folder second-agent; no list of chains is used there).
# Octets: all pairs of multisets of four points in a box with the same first and second moments and without common point
# (a random sample of them); G rational, such that no non-trivial quadruple which occurs is resonant.
import sys,random
sys.path.insert(0,'second-agent')
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from collections import defaultdict,Counter
from math import factorial
sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import p5_order8 as B8
random.seed(5)
def formula(G,n,m,lam):
    d=len(G)
    ip=lambda u,v: sum(G[a][b]*u[a]*v[b] for a in range(d) for b in range(d))
    sub=lambda u,v: tuple(x-y for x,y in zip(u,v))
    fac=[(0,x) for x in n]+[(1,x) for x in m]
    tr=[]
    for c in combinations(range(8),3):
        kinds=[fac[i][0] for i in c]
        if len(set(kinds))==1: continue
        k3=1 if kinds.count(1)==1 else 0
        y=[fac[i][1] for i in c if fac[i][0]==k3][0]; x=[fac[i][1] for i in c if fac[i][0]!=k3]
        D=ip(sub(x[0],y),sub(x[1],y))
        if D==0: return None
        tr.append((set(c),D))
    s=sum(1/(D*E) for (a,D),(b,E) in combinations(tr,2) if not a&b)
    nu=1
    for c in list(Counter(n).values())+list(Counter(m).values()): nu*=factorial(c)
    return 2*lam**3/nu*s,nu
tot=0; bad=0; zeros=0; nus=Counter()
for d,box,cnt in ((1,12,25),(2,3,45),(3,2,25)):
    pts=list(product(range(box+1),repeat=d)) if d<3 else list(product(range(box+1),repeat=3))
    cls=defaultdict(list)
    for q in combinations_with_replacement(pts,4):
        key=tuple(sum(x[a] for x in q) for a in range(d))+tuple(sum(x[a]*x[b] for x in q) for a in range(d) for b in range(a,d))
        cls[key].append(q)
    oct_=[(q,r) for c in cls.values() for q,r in combinations(c,2) if not set(q)&set(r)]
    done=0; z=0
    while done<cnt:
        n,m=random.choice(oct_)
        while True:
            A=[[F(random.randint(-9,9),random.randint(1,7)) for _ in range(d)] for _ in range(d)]
            G=[[sum(A[k][i]*A[k][j] for k in range(d))+(1 if i==j else 0) for j in range(d)] for i in range(d)]
            r=formula(G,n,m,F(3,2))
            if r is not None: break
        try: om,Om,H4,h0,chi,h1,P,Q=B8.setup(G,F(3,2)); P(n,m); Q(n,m)
        except ZeroDivisionError: continue
        a,b=P(n,m),Q(n,m)
        # monomial coefficient = symmetric coefficient times the number of different ordered octets
        cp=(a*F(1,3)+b*F(1,6))*(B8.orders(n)*B8.orders(m))
        good=(cp.b==0 and cp.a==r[0]); done+=1; tot+=1; bad+=not good; z+=(r[0]==0); nus[r[1]]+=1
    print(f'd={d}: {len(oct_)} octets in the box, {done} random tests, coefficient 0 in {z} of them')
print('tests:',tot,' wrong:',bad,' values of nu:',dict(sorted(nus.items())))
