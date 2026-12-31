# Exact checks of the algebra in Sections 3.2, 5 and 6 (rational arithmetic; floats only where stated).
from fractions import Fraction as F
import random, math
random.seed(1)
A=(0,4,7,11); B=(1,2,9,10)
def q(t):
    d={}
    for a in A: d[t+a]=d.get(t+a,0)+1
    for b in B: d[t+b]=d.get(t+b,0)-1
    return d
def mul(v,c): return {k:c*x for k,x in v.items()}
def add(*vs):
    r={}
    for v in vs:
        for k,x in v.items(): r[k]=r.get(k,0)+x
    return r
def mom(v,k): return sum(x*n**k for n,x in v.items())
for t in (0,1,13,1000,24*77+13):
    assert [mom(q(t),k) for k in range(5)]==[0,0,0,0,720]
print("moments 0..3 = 0, 4th = 720; sums for t=0:",[(sum(a**k for a in A),sum(b**k for b in B)) for k in range(1,5)])
D=lambda c: mul(q(24*c+1),2)
Y=lambda c: mul(q(24*c+13),2)
bb=lambda c: 24*c+4
used=set()
for c in range(200):
    for S in (set(D(c)),set(Y(c)),{bb(c)}):
        assert not (S&used); used|=S
        assert all(24*c+1<=n<=24*c+24 for n in S)
print("supports disjoint; S(D_0)=",sorted(D(0))," S(Y_0)=",sorted(Y(0)))
def nxt(c):
    e=c+1; nu=0
    while e%2==0: e//=2; nu+=1
    i=(e-1)//2
    assert c+1==2**nu*(2*i+1)
    return c+2**(nu+1), nu
im={}
for c in range(4000):
    p,nu=nxt(c); assert p>c and p not in im; im[p]=c
starts=[c for c in range(1000) if c not in im]
print("cells without predecessor <1000:",starts)
# --- Lemma 6.2
def S(g,n): return sum(x for k,x in g.items() if k>=n)
for t in (1,13,49,500):
    s={n:S(q(t),n) for n in range(1,t+20)}
    assert {n-t for n in s if s[n]==-1}=={1,8,9} and {n-t for n in s if s[n]==1}=={3,4,11}
    assert all(s[n] in(-1,0,1) for n in s)
for _ in range(20):
    v={}; tot=0
    for c in random.sample(range(12),5):
        p=F(random.randint(-9,9),7); pp=F(random.randint(-9,9),5)
        v=add(v,mul(D(c),p),mul(Y(c),pp)); tot+=p*p+pp*pp
    assert sum(S(v,n)**2 for n in range(1,24*13+2))==24*tot
    g={n:F(random.randint(0,50),random.randint(1,9)) for n in range(1,120)}
    t=random.randint(1,90)
    lhs=sum(S(g,n)*S(q(t),n) for n in range(1,130))
    gg=lambda a:g.get(t+a,0)
    assert lhs==gg(4)+gg(5)+gg(6)+gg(7)-gg(1)-gg(2)-gg(9)-gg(10)
print("Lemma 6.2 (a),(b),(c): ok")
# --- E_4: product formula for the generating function against (6.21), exact power series
def series_log_from_product(g,nmax):
    # log of 1/(1-eta S1) prod (1+eta(n-S_n))/(1+eta(n-S_{n+1})), coefficients of eta^1..eta^4
    co=[F(0)]*5
    def addlog(x,sign):
        for k in range(1,5): co[k]+=sign*F((-1)**(k+1),k)*x**k
    addlog(-S(g,1),-1)
    for n in range(1,nmax+1):
        addlog(n-S(g,n),1); addlog(n-S(g,n+1),-1)
    return co
for _ in range(20):
    nm=random.randint(1,8); g={n:F(random.randint(0,40),random.randint(1,9)) for n in range(1,nm+1)}
    co=series_log_from_product(g,nm+1)
    E2=sum(n*x for n,x in g.items()); E3=sum(n*n*x for n,x in g.items())-sum(S(g,n)**2 for n in range(1,nm+1))
    assert co[1]==0 and co[2]==E2 and co[3]==-E3
    rhs=sum(n**3*x for n,x in g.items())-3*sum((n-F(1,2))*S(g,n)**2 for n in range(1,nm+1))+sum(S(g,n)**3 for n in range(1,nm+1))
    assert co[4]==rhs
print("(6.21), E_2, E_3 from the product formula: ok")
# --- change of E_4 along the chain c_j=2j with rho_j=2^{-j}; exact in p^2 because linear and cubic terms vanish
def J0(m,rho_b=0):
    J={}
    for j in range(m+2):
        r=F(1,2**j); c=2*j
        for n in list(D(c))+list(Y(c)):
            w=12 if n-24*c in (5,8,17,20) else 6
            if n in D(c) and j==m+1: continue
            J[n]=w*r
    return J
def E4mE2(g):
    ns=sorted(g,reverse=True); tot=F(0); s=0; nmax=max(ns)
    sn=0; sq=0; cu=0; lin=0
    for n in range(nmax,0,-1):
        sn+=g.get(n,0); sq+=(n-F(1,2))*sn*sn; cu+=sn**3; lin+=n**3*g.get(n,0)
    return lin-3*sq+cu
m=14
for ka in (F(1,3),F(1),F(50)):
    # rational directions with p^2 close to 3/4 and 6/11: use exact quadratic dependence instead
    base=J0(m)
    def E(p): # p: dict of components
        v=add(base,*[mul(D(2*j),p[('d',j)]) for j in range(m+1)],*[mul(Y(2*j),p[('y',j)]) for j in range(m+2)])
        return E4mE2(mul(v,ka))
    zero={('d',j):F(0) for j in range(m+1)}; zero.update({('y',j):F(0) for j in range(m+2)})
    v0=dict(zero); vN=dict(zero)
    for j in range(m+1): v0[('d',j)]=vN[('d',j)]=F(1,2**j)
    vN[('y',0)]=vN[('y',1)]=F(1,2)
    e0=E(zero)
    def quad(v,s): return E({k:s*x for k,x in v.items()})-e0
    assert quad(v0,F(1))==quad(v0,F(-1)) and quad(vN,F(1,2))*4==quad(vN,F(1)) and quad(vN,F(1))==quad(vN,F(-1))
    ch=F(6,11)*quad(vN,F(1))-F(3,4)*quad(v0,F(1))
    lim=-F(4320,11)*ka**2-F(14580,11)*ka**3
    print("kappa=%s: change of E_4 (m=%d) = %.6f, limit -4320/11 k^2-14580/11 k^3 = %.6f, -390 k^2 = %.6f"%(ka,m,float(ch),float(lim),float(-390*ka**2)))
# --- linear term in H_BO with omega=12 at t+4,t+7, and the diagonal form
def HBO(g):
    nmax=max(g); s=0; a=0
    for n in range(nmax,0,-1):
        s+=g.get(n,0); a+=n*n*g.get(n,0)-s*s
    return a
base=add(J0(5),{24*10+4:F(1,1000)})
for _ in range(5):
    P={('d',j):F(random.randint(-9,9),11) for j in range(6)}; P.update({('y',j):F(random.randint(-9,9),13) for j in range(7)})
    v=add(base,*[mul(D(2*j),P[('d',j)]) for j in range(6)],*[mul(Y(2*j),P[('y',j)]) for j in range(7)])
    ka=F(7,3)
    assert HBO(mul(v,ka))-HBO(mul(base,ka))==-24*ka**2*sum(x*x for x in P.values())
print("H_BO(kappa(J0+Delta(P)))-H_BO(kappa J0) = -24 kappa^2 |P|^2 exactly (also with the mode b_m): ok")
# low modes present: coupling constant
for _ in range(5):
    low={n:F(random.randint(0,9),4) for n in range(1,49)}
    nu=2; ch=[2**nu*(2*j+1)-1 for j in range(4)]
    b={}
    for j,c in enumerate(ch):
        for n in list(D(c))+list(Y(c)): b[n]=F(12 if n-24*c in(5,8,17,20) else 6,2**j)
    P=[(F(random.randint(-9,9),11),F(random.randint(-9,9),13)) for _ in ch]
    v=add(b,*[add(mul(D(c),p[0]),mul(Y(c),p[1])) for c,p in zip(ch,P)])
    ka=F(2,5)
    assert HBO(add(low,mul(v,ka)))-HBO(add(low,mul(b,ka)))==-24*ka**2*sum(p[0]**2+p[1]**2 for p in P)
print("the same with arbitrary low modes: ok")
# --- NLS
def N2(I): s=sum(I.values()); return 2*s*s-sum(x*x for x in I.values())
b={}
for j in range(5):
    for n in list(D(2*j))+list(Y(2*j)): b[n]=6*F(1,2**j)
b[24*8+4]=F(1,99)
for _ in range(5):
    P=[(F(random.randint(-9,9),11),F(random.randint(-9,9),13)) for _ in range(5)]
    v=add(b,*[add(mul(D(2*j),p[0]),mul(Y(2*j),p[1])) for j,p in enumerate(P)])
    assert N2(v)-N2(b)==-32*sum(p[0]**2+p[1]**2 for p in P)
    assert mom(v,4)-mom(b,4)==1440*sum(p[0]+p[1] for p in P)
print("NLS: quadratic part -32|P|^2, fourth moment 1440 sum P_k: ok;  1440(3/sqrt(11/6)-2/sqrt(4/3)) = %.4f"%(1440*(3/math.sqrt(11/6)-2/math.sqrt(4/3))))
