# High-precision test of the exponents behind Claim 2 (one relation) and of the alternative Claim 3 (two relations):
# a_j = Psi(t_j, s_j, xi(s_j)), s_j in [s0, s0+rho], t_j on {f1=0} (resp. {f1=f2=0}).
import mpmath as mp, random, itertools
from math import comb
mp.mp.dps=700
random.seed(11)
def monos(nv,k):
    return [a for a in itertools.product(range(k+1),repeat=nv) if sum(a)<=k]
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
def randpoly(e): return {al:R() for al in monos(4,e)}
def solve_t2(poly,e,t1,s):
    # polynomial in t2 of degree<=e : interpolate
    pts=[mp.mpf(i) for i in range(e+1)]
    vals=[ev(poly,Psi(t1,p,s,xi(s))) for p in pts]
    M=mp.matrix(e+1,e+1)
    for i,p in enumerate(pts):
        for k in range(e+1): M[i,k]=p**k
    c=mp.lu_solve(M,mp.matrix(vals))
    rts=mp.polyroots([c[k] for k in range(e,-1,-1)],maxsteps=500,extraprec=1500) if e>1 else [-c[0]/c[1]]
    rts=sorted(rts,key=lambda z:(round(float(mp.re(z)),8),round(float(mp.im(z)),8)))
    return rts[0]
def basis_monos(poly,e,k):
    # monomials of degree<=k forming a basis modulo poly: remove multiples of leading monomial (graded lex)
    lead=max((al for al in poly if sum(al)==e),key=lambda al:al)
    return [al for al in monos(4,k) if not all(a>=b for a,b in zip(al,lead))]
def slope(poly,e,k,rhos):
    A=basis_monos(poly,e,k); n=len(A); p=comb(k+2,2)-comb(k-e+2,2)
    assert n==comb(k+4,4)-comb(k-e+4,4)
    us=[mp.mpf(random.randint(1,10**6))/10**6 for _ in range(n)]
    t1s=[mp.mpf(random.randint(1,10**6))/10**6 for _ in range(n)]
    out=[]
    for rho in rhos:
        M=mp.matrix(n,n)
        for i in range(n):
            s=mp.mpf('0.3')+rho*us[i]
            t2=solve_t2(poly,e,t1s[i],s)
            a=Psi(t1s[i],t2,s,xi(s))
            pw=[[ai**q for q in range(k+1)] for ai in a]
            for r,al in enumerate(A):
                m=mp.mpf(1)
                for c in range(4): m*=pw[c][al[c]]
                M[r,i]=m
        out.append(abs(mp.det(M)))
    sl=[float(mp.log10(out[i]/out[i+1])/mp.log10(rhos[i]/rhos[i+1])) for i in range(len(rhos)-1)]
    return n,p,G(n,p),sl
rhos=[mp.mpf(10)**(-q) for q in (2,3,4,5)]
for e,k in [(1,1),(1,2),(2,2),(1,3),(2,3)]:
    poly=randpoly(e)
    n,p,g,sl=slope(poly,e,k,rhos)
    print("one relation: e1=%d d2=%d n2=%d p2=%d  G=%d observed exponents %s"%(e,k,n,p,g,[round(v,3) for v in sl]))
