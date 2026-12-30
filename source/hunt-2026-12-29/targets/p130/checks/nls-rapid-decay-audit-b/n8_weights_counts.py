# N8/N9/N10: quotients of weights in 6.3, numbers of classes, the family estimates of Lemma 4, theta=2 and theta>2 examples.
import math, random
from fractions import Fraction
from itertools import combinations_with_replacement, product
random.seed(5)
s=1e-3; c2=1/2000.; ell=4*math.log(2)/(15*s*c2)
def inv(Uh,val):
    lo,hi=0.0,1.0
    while Uh(hi)<val: hi*=2
    for _ in range(200):
        mid=(lo+hi)/2
        if Uh(mid)<val: lo=mid
        else: hi=mid
    return hi
Ups=[('a sqrt',lambda y:0.7*math.sqrt(y)),('linear',lambda y:0.3*y),('log',lambda y:3*math.log(1+math.sqrt(y))),('zero',lambda y:0.0),('min',lambda y:min(y,9.0))]
bad=0; mxq=-1e9
for nm,U in Ups:
    Uh=lambda x:U(x*x)+math.log(1+x)
    for trial in range(4000):
        m0=random.choice((2000,4000,10000)); n=random.choice((0,1,2)); m=lambda i:(m0*4**i if i>=0 else m0/4)
        J=lambda i:inv(Uh,c2*m(i))
        Jm,Jn=J(n-1),J(n)
        S=lambda j,i:ell*max(Uh(j)-c2*m(i-1),0.0)
        d=lambda j:S(j,n)-S(j,n+1)
        dbar=math.log(2)/(5*s)*m(n)
        q=random.randint(1,7)
        js=[max(1,int(random.choice((Jm,Jn,3*Jn,10))*random.uniform(0.2,2))) for _ in range(q)]
        l={};mm={}
        for j in js:
            t=random.choice(('p','m','y'))
            if t=='y': mm[j]=mm.get(j,0)+1
            else: l[j]=l.get(j,0)+(1 if t=='p' else -1)
        dj={j:abs(l.get(j,0))+2*mm.get(j,0) for j in set(l)|set(mm)}
        sup=[j for j in dj if dj[j]>0]
        if not sup: continue
        k=random.choice(sup); a=sum(dj[j] for j in sup if j>Jn)
        logq=2*s*d(k)-s*sum(dj[j]*d(j) for j in sup)       # log of the quotient without the energy factor
        lz=all(v==0 for v in l.values())
        assert -1e-9<=d(k)<=dbar*(1+1e-12)
        bound=m(n)/5*math.log(2)
        if lz: bound=0.0
        if a>=3: bound=min(bound,-(a-2)*m(n)/5*math.log(2))
        if logq>bound+1e-6*(1+abs(bound)): bad+=1
        # monotonicity (45)
        i,j=sorted((random.randint(1,400),random.randint(1,400)))
        diff=S(j,n)-S(i,n)
        assert -1e-9<=diff<=ell*(U(j*j)-U(i*i))+ell*math.log(j/i)+1e-6
print('violations of the three bounds for the quotient of weights:',bad)
# N9: classes of level n+1 inside one class of level n. small model: modes 1..N, J_n=J, J_{n+1}=J1
def classes(N,J,J1,amax):
    from collections import defaultdict
    res={}
    for a in range(1,amax+1):
        cnt=defaultdict(set)
        for js in combinations_with_replacement(range(J+1,N+1),a):
            for eps in product((-1,1),repeat=a):
                l={}
                for x,e in zip(js,eps): l[x]=l.get(x,0)+e
                # d_j = a means |l_j|+2m_j: the pairs which cancel count as y_j
                key=(sum(l.values()),sum(x*x*v for x,v in l.items()))
                low=tuple(sorted((x,v) for x,v in l.items() if x<=J1 and v))
                hi=(sum(v for x,v in l.items() if x>J1),sum(x*x*v for x,v in l.items() if x>J1))
                cnt[key].add((low,hi))
        res[a]=max(len(v) for v in cnt.values())
    return res
for (N,J,J1) in ((60,2,20),(40,3,30),(80,1,12)):
    r=classes(N,J,J1,3)
    print('N,J_n,J_{n+1}=',N,J,J1,'max number of classes for a=1,2,3:',r,' bounds:',J1+1,J1+1,(3*J1)**3)
# families of Lemma 4
def fam(N,J0,q,trials=400):
    wc=0;ws=Fraction(0)
    for _ in range(trials):
        rest=sorted([random.randint(1,12) for _ in range(q-2)],reverse=True); eps=[random.choice((-1,1)) for _ in range(q)]
        e=random.randint(-60,60); K=e-sum(a*b*b for a,b in zip(eps[2:],rest))
        els=[]
        for n1 in range(rest[0],N+1):
            t=eps[1]*(K-eps[0]*n1*n1)
            if t<=0: continue
            n2=math.isqrt(t)
            if n2*n2==t and rest[0]<=n2<=n1: els.append((n1,n2))
        cl=set()
        for n1,n2 in els:
            l={}
            for x,a in zip([n1,n2]+rest,eps): l[x]=l.get(x,0)+a
            cl.add((tuple(sorted((x,v) for x,v in l.items() if x<=J0 and v)),sum(v for x,v in l.items() if x>J0),sum(x*x*v for x,v in l.items() if x>J0)))
        wc=max(wc,len(cl))
        for k in set([n for p in els for n in p]+rest):
            S=sum(Fraction(k*k,n1*n1) for n1,n2 in els if k in (n1,n2) or k in rest)
            ws=max(ws,S/(4*rest[0]))
    return wc,float(ws)
for J0 in (1,2,5,9):
    print('J_0=',J0,'max classes in a family, max of sum/(4 n_3):',fam(3000,J0,4),fam(3000,J0,6),' bound J_0+1 =',J0+1)
# N10
print('theta=2: k^2=a^2+b^2-c^2, exponent of (I_a I_b I_c/I_k)^{1/2}/(-r): a^2+b^2+c^2-k^2 = 2c^2: check',all(a*a+b*b+c*c-(a*a+b*b-c*c)==2*c*c for a,b,c in ((5,5,1),(7,4,1),(29,29,1))))
sol=[]
for c in range(1,6):
    f=[(k,a,b) for a in range(2,400) for b in range(max(2,c+1),a+1) for k in [math.isqrt(a*a+b*b-c*c)] if k*k==a*a+b*b-c*c and k not in (a,b)]
    sol.append((c,len(f),max(min(x[1],x[2]) for x in f)))
print('number of nontrivial solutions with a,b<400 and the largest min(a,b):',sol)
for th in (1.9,2.0,2.1,3.0):
    print('theta',th,'h(a)+h(b)+h(c)-h(k) for k^2+1=2a^2:',[round(2*a**th+1-k**th,3) for k,a in ((7,5),(41,29),(239,169),(1393,985))])
