# alternative Claim 3 (second derivation): two relations f1=f2=0, p=e1'*e2'
import mpmath as mp, random, itertools
from math import comb
mp.mp.dps=600
random.seed(5)
def monos(nv,k): return [a for a in itertools.product(range(k+1),repeat=nv) if sum(a)<=k]
def G(n,p): return sum(i//p for i in range(n))
R=lambda: mp.mpf(random.randint(-10**6,10**6))/10**6
x,y,w1,w2=[mp.mpf(random.randint(1,10**6))/10**6 for _ in range(4)]
xi=lambda s: mp.exp(s)-1+mp.sin(3*s)/5
def Psi(t1,t2,s,w): return (t1, x+t1*w1-w, t2, y+t2*w2-s)
def ev(poly,a):
    r=mp.mpf(0)
    for al,c in poly.items():
        m=c
        for ai,e in zip(a,al): m*=ai**e
        r+=m
    return r
def lin(): return {al:R() for al in monos(4,1)}
def quad(): return {al:R() for al in monos(4,2)}
def line_param(L,s,w):
    # L(Psi(t,s,w))=0 is linear in t: return t(tau)
    c0=ev(L,Psi(0,0,s,w)); c1=ev(L,Psi(1,0,s,w))-c0; c2=ev(L,Psi(0,1,s,w))-c0
    return c0,c1,c2
def sol(L,Q,s,root):
    w=xi(s); c0,c1,c2=line_param(L,s,w)
    f=lambda t1: ev(Q,Psi(t1,-(c0+c1*t1)/c2,s,w))
    v0,v1,v2=f(mp.mpf(0)),f(mp.mpf(1)),f(mp.mpf(2))
    A=(v2-2*v1+v0)/2; B=v1-v0-A; C=v0
    disc=mp.sqrt(B*B-4*A*C)
    t1=(-B+root*disc)/(2*A); return t1,-(c0+c1*t1)/c2
def basis_on_W(L,Q,k):
    # numerically choose monomials of degree<=k independent on W={L=Q=0} (generic): use exact Hilbert function count
    n=comb(k+4,4)-comb(k+3,4)-(comb(k+2,4) if k>=2 else 0)+(comb(k+1,4) if k>=3 else 0)
    # eliminate a_1 by L, and a_2^2 by Q (generic leading terms)
    A=[al for al in monos(4,k) if al[0]==0 and al[1]<2]
    assert len(A)==n,(len(A),n)
    return A
L=lin(); Q=quad()
for k in (1,2,3):
    A=basis_on_W(L,Q,k); n=len(A); p=2
    us=[mp.mpf(random.randint(1,10**6))/10**6 for _ in range(n)]; rts=[random.choice([1,-1]) for _ in range(n)]
    out=[]; rhos=[mp.mpf(10)**(-q) for q in (2,3,4,5)]
    for rho in rhos:
        M=mp.matrix(n,n)
        for i in range(n):
            s=mp.mpf('0.3')+rho*us[i]; t1,t2=sol(L,Q,s,rts[i]); a=Psi(t1,t2,s,xi(s))
            for r,al in enumerate(A):
                m=mp.mpf(1)
                for c in range(4): m*=a[c]**al[c]
                M[r,i]=m
        out.append(abs(mp.det(M)))
    sl=[float(mp.log10(out[i]/out[i+1])/mp.log10(rhos[i]/rhos[i+1])) for i in range(len(rhos)-1)]
    print("two relations (e1',e2')=(1,2): k=%d n=%d p=%d G=%d (n(n-1)/2=%d) observed %s"%(k,n,p,G(n,p),n*(n-1)//2,[round(v,3) for v in sl]))
