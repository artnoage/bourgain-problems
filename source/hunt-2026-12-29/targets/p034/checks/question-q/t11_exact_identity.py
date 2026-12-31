# Exact test (integers only) of identity (B.3) as an identity of formal power series in s=w^{1/2}:
#   sum_{x in pi^{-1}(a), y in pi^{-1}(b)} s^{2|x|^2+2|y|^2} = sum over classes kappa in N/2N of F_kappa(x0+y0)F_kappa(x0-y0),
#   F_kappa(z)=sum_{k in kappa} s^{|z+k|^2},   N=ker(pi).
# Also: exact rational test of (B.2) with truncated series: lower bound for the left side (partial sums) against an upper bound for the right side.
import itertools, random
from collections import defaultdict
from fractions import Fraction
random.seed(3)
def red(v,mod): return tuple(a%m if m else a for a,m in zip(v,mod))
def pi(x,Y,mod): return red(tuple(sum(xi*y[j] for xi,y in zip(x,Y)) for j in range(len(mod))),mod)
def ball(m,R):
    r=int(R**.5)+1
    return [x for x in itertools.product(range(-r,r+1),repeat=m) if sum(a*a for a in x)<=R]
def same_class(u,v,N2): return tuple(a-b for a,b in zip(u,v)) in N2
cnt=0
for it in range(60):
    mod=random.choice([(0,),(2,),(4,),(6,),(2,2),(0,2),(5,),(12,),(0,0)]); m=random.choice([1,2,2,3])
    H=4
    Y=[red(tuple(random.randint(-H,H) for _ in mod),mod) for _ in range(m)]
    D=14 if m<3 else 9        # compare coefficients of s^d for d<=2*D
    x0=tuple(random.randint(-1,1) for _ in range(m)); y0=tuple(random.randint(-1,1) for _ in range(m))
    a=pi(x0,Y,mod); b=pi(y0,Y,mod)
    B=ball(m,D)
    X=[x for x in B if pi(x,Y,mod)==a]; Yy=[y for y in B if pi(y,Y,mod)==b]
    lhs=defaultdict(int)
    for x in X:
        for y in Yy:
            d=2*sum(c*c for c in x)+2*sum(c*c for c in y)
            if d<=2*D: lhs[d]+=1
    # right side: u=x0+y0+k', v=x0-y0+l', k',l' in N, k'-l' in 2N ; u,v run through pi^{-1}(a+b), pi^{-1}(a-b)
    B2=ball(m,2*D)
    p=tuple(i+j for i,j in zip(x0,y0)); mi=tuple(i-j for i,j in zip(x0,y0))
    U=[u for u in B2 if pi(tuple(i-j for i,j in zip(u,p)),Y,mod)==red((0,)*len(mod),mod)]
    V=[v for v in B2 if pi(tuple(i-j for i,j in zip(v,mi)),Y,mod)==red((0,)*len(mod),mod)]
    zero=red((0,)*len(mod),mod)
    rhs=defaultdict(int)
    for u in U:
        nu=sum(c*c for c in u)
        for v in V:
            d=nu+sum(c*c for c in v)
            if d>2*D: continue
            diff=[(ui-pi_)-(vi-mi_) for ui,pi_,vi,mi_ in zip(u,p,v,mi)]
            if any(c%2 for c in diff): continue
            half=tuple(c//2 for c in diff)
            if pi(half,Y,mod)==zero: rhs[d]+=1        # k'-l' in 2N
    lhs={d:c for d,c in lhs.items() if c}; rhs={d:c for d,c in rhs.items() if c}
    assert lhs==rhs,(mod,Y,x0,y0)
    cnt+=1
print("identity (B.3): cases",cnt,"all coefficients agree")
# (B.2) with rigorous bounds: f(chi)=sum 2^{-|x|^2}; partial sums over |x|^2<=R are lower bounds; tail <= sum_{n>R} r_m(n)2^{-n} bounded via theta-series
def theta_tail(m,R):
    # upper bound for sum_{|x|^2>R}2^{-|x|^2}: 2^{-R/2} * sum 2^{-|x|^2/2} <= 2^{-floor(R/2)} * 4^m   (sum_k 2^{-k^2/2} < 3.1 < 4)
    return Fraction(4**m,2**(R//2))
bad=0; cnt=0; tight=None
for it in range(60):
    mod=random.choice([(0,),(2,),(4,),(6,),(2,2),(0,2),(5,),(12,)]); m=random.choice([1,2]); R=120
    Y=[red(tuple(random.randint(-4,4) for _ in mod),mod) for _ in range(m)]
    f=defaultdict(Fraction)
    for x in ball(m,R): f[pi(x,Y,mod)]+=Fraction(1,2**sum(c*c for c in x))
    t=theta_tail(m,R); z=red((0,)*len(mod),mod)
    pts=[c for c in f if f[c]>Fraction(1,2**12)]
    for c in pts:
        for e in pts:
            l=f.get(red(tuple(i+j for i,j in zip(c,e)),mod),0)*f.get(red(tuple(i-j for i,j in zip(c,e)),mod),0)*f[z]**2
            lup=(f.get(red(tuple(i+j for i,j in zip(c,e)),mod),0)+t)*(f.get(red(tuple(i-j for i,j in zip(c,e)),mod),0)+t)*(f[z]+t)**2
            r=f[c]**2*f[e]**2
            assert lup>=r           # exact: violated only if (B.2) is false
            cnt+=1; q=l/r
            if c!=z and e!=z: tight=q if tight is None else min(tight,q)
print("(B.2): pairs",cnt,"no violation; smallest quotient for chi,chi' != 0:",float(tight))
