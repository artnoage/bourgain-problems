# Exact test of Proposition 1(i) on complex branches at real critical points (rational arithmetic).
# v = cos u + a cos w (u=2 pi x, w=2 pi y).  Branch of {v=e} at a critical point, power series in w, then the rank over Q of
# the coefficient matrix of the monomials w^i U^j, i+j<=d. Full rank <=> no polynomial relation of degree <=d on the branch.
from fractions import Fraction as F
import sympy as sp, sys
def mul(a,b,n):
    c=[F(0)]*n
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if i+j>=n: break
                c[i+j]+=x*y
    return c
def rank_mod(rows,p=(1<<61)-1):
    M=[[ (x.numerator*pow(x.denominator,-1,p))%p for x in r] for r in rows]; rk=0; nc=len(M[0])
    for c in range(nc):
        piv=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],-1,p); M[rk]=[x*inv%p for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
def fact(n):
    r=1
    for i in range(2,n+1): r*=i
    return r
def solve_even(rhs,c1,n,sign):
    # solve  sum_{k>=1} sign^k... : g(U)=rhs(w), g(U)=cosh U-1 (sign=+1) or 1-cos U (sign=-1): U = c1 w+..., Newton on series
    U=[F(0)]*n; U[1]=c1
    # determine coefficients successively
    def g(U):
        s=[F(0)]*n; U2=mul(U,U,n); pw=[F(1)]+[F(0)]*(n-1); k=1
        while 2*k<n+2:
            pw=mul(pw,U2,n); co=F(1,fact(2*k)); 
            if sign<0 and k%2==0: co=-co
            s=[x+co*y for x,y in zip(s,pw)]; k+=1
        return s
    for m in range(2,n-1):
        s=g(U); r=rhs[m+1]-s[m+1]   # coefficient of w^{m+1}: linear term c1*U_m
        U[m]+=r/c1
    s=g(U)
    assert all(s[i]==rhs[i] for i in range(n-1)),"series"
    return U[:n-1]
def cosser(n): return [F(0) if i%2 else F((-1)**(i//2),fact(i)) for i in range(n)]
n=46
def test(name,U,dmax=5):
    out=[]
    for d in range(1,dmax+1):
        rows=[]; m=len(U)
        P=[[F(1)]+[F(0)]*(m-1)]
        for j in range(d): P.append(mul(P[-1],U,m))
        for i in range(d+1):
            for j in range(d+1-i):
                rows.append(([F(0)]*i+P[j])[:m])
        out.append((d,rank_mod(rows),len(rows)))
    print(name," (degree, rank, number of monomials):",out)
c=cosser(n)
# maximum of cos u + a cos w at (0,0), e=1+a, u=iU: cosh U -1 = a(1-cos w)
for a,r in ((F(1,4),F(1,2)),(F(1),F(1)),(F(4),F(2)),(F(9,16),F(3,4))):
    rhs=[-a*x for x in c]; rhs[0]+=a
    test(f"max, a={a}, branch u=iU, U={r}w+...",solve_even(rhs,r,n,+1))
# saddle: (0, pi): cos u - a cos w' , e=1-a : 1-cos u = a(1-cos w')... real branches u=+-sqrt(a) w'
for a,r in ((F(1,4),F(1,2)),(F(1),F(1)),(F(4),F(2))):
    rhs=[-a*x for x in c]; rhs[0]+=a
    test(f"saddle, a={a}, branch u={r}w+...",solve_even(rhs,r,n,-1))
