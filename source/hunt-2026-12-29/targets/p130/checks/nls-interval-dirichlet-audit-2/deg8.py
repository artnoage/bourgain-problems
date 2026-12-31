# Question (g): degree 8 (and 10) terms in the frequency of a high mode h, exact rational arithmetic.
import sys, itertools, time
from fractions import Fraction as Fr
import step0
from step0 import P0,diag,setf
def poly_solve(M,rhs):
    n=len(rhs); A=[r[:]+[b] for r,b in zip(M,rhs)]
    for i in range(n):
        p=next((r for r in range(i,n) if A[r][i]!=0),None)
        if p is None: return None
        A[i],A[p]=A[p],A[i]
        iv=1/A[i][i]; A[i]=[x*iv for x in A[i]]
        for r in range(n):
            if r!=i and A[r][i]!=0:
                f=A[r][i]; A[r]=[x-f*y for x,y in zip(A[r],A[i])]
    return [A[i][n] for i in range(n)]
def expansion(g,H0,K=8):
    """asymptotic coefficients c_0..c_K of g(h)=sum c_k h^-k by exact Laurent fit in extended precision"""
    from mpmath import mp,mpf,matrix,lu_solve
    mp.dps=60
    N=K+9; hs=[H0*(i+1) for i in range(N)]
    A=matrix(N,N); b=matrix(N,1)
    for i,h in enumerate(hs):
        x=g(h); b[i]=mpf(x.numerator)/x.denominator
        for k in range(N): A[i,k]=mpf(H0)**k/mpf(h)**k
    s=lu_solve(A,b)
    return [s[k]*mpf(H0)**k for k in range(K+1)]
quads=[(a,3*a+5,a+3,3*a+4) for a in (13,20,40,80,160,320)]+[(a,2*a+3,a+2,2*a+2) for a in () ]
# more long quadruples: c-a small compared to a
def longq(a,maxb=6):
    out=[]
    for c in range(a+1,a+6):
        # b^2-d^2=c^2-a^2 = (b-d)(b+d)
        m=c*c-a*a
        for u in range(1,int(m**.5)+1):
            if m%u==0 and (m//u-u)%2==0:
                b=(m//u+u)//2; d=(m//u-u)//2
                if a<c<=d<b: out.append((a,b,c,d))
    return out
def ratio(low,q):
    a,b,c,d=q
    f=lambda j:P0(diag(*low,j))+P0(diag(*low,-j))
    kz=Fr(1,a*a)+Fr(1,b*b)-Fr(1,c*c)-Fr(1,d*d)
    return (f(a)+f(b)-f(c)-f(d))/kz
for f1,f2 in ((1,0),(0,1),(1,1)):
    setf(f1,f2); step0.coefB.cache_clear(); step0.coefP.cache_clear()
    print("==== f'(0)=",f1," f''(0)/2=",f2)
    lows=[(1,1,1),(1,1,2),(1,2,2),(-1,1,1),(-1,1,2),(1,2,3),(-1,2,3),(-2,1,4),(1,3,4),(-3,-3,2),(-4,1,3)]
    for low in lows:
        g=lambda h:P0(diag(*low,h))
        ep=expansion(g,97); em=expansion(lambda h:g(-h),97)
        ok0=abs(ep[0])<1e-20 and abs(em[0])<1e-20
        same=all(abs(ep[k]-(-1)**k*em[k])<1e-12*max(1,abs(ep[k])) for k in range(0,7))
        r=[]
        for a in (30,60,120,240,480):
            for q in longq(a)[:3]+[(a,3*a+5,a+3,3*a+4)]:
                r.append(float(ratio(low,q)))
        print("low",low,"c_1..c_4(h>0):",[f"{float(x):+.6f}" for x in ep[1:5]],"c_0=0:",ok0," same c_k for +-h:",same," 2c_2=%.6f"%(2*float(ep[2])),"ratio min/max over long quadruples: %.6f %.6f"%(min(r),max(r)))
