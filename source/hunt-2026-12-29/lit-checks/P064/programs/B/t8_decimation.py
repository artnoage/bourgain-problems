# Numerical check of the decimation identity (5.11) for finitely supported f, general P, b powerful, g squarefree, (b,g)=1.
import numpy as np
from math import gcd, pi
rng=np.random.default_rng(11)
def e(t): return np.exp(2j*pi*t)
def Gam(P,a,q): return sum(e(((a*P(n))%q)/q) for n in range(q))/q
def integ(c, lo, hi):              # int_lo^hi e(c u) du
    return (hi-lo) if abs(c)<1e-14 else (e(c*hi)-e(c*lo))/(2j*pi*c)
def run(P,b,g,trials=6):
    worst=0
    K=np.array([sum(Gam(P,a,b)*e(-t*a/b) for a in range(b) if gcd(a,b)==1)/b for t in range(b)])
    for _ in range(trials):
        N=30; ys=np.arange(-N,N+1); f=rng.normal(size=2*N+1)+1j*rng.normal(size=2*N+1)
        fd=dict(zip(ys.tolist(),f))
        th=rng.uniform(); H=b*30; lo,hi=sorted(rng.uniform(-1/H,1/H,2)); x=int(rng.integers(-40,40))
        # left side: sum over eta_b (order b), eta_g (order g)
        L=0
        for ab in range(b):
            if gcd(ab,b)!=1: continue
            for ag in range(g):
                if gcd(ag,g)!=1: continue
                eta=ab/b+ag/g; w=Gam(P,ab,b)*Gam(P,ag,g)
                L+=w*sum(fv*e((x-y)*(th+eta))*integ(x-y,lo,hi) for y,fv in fd.items())
        # right side: sum over t of K_b(t) e(-t theta) * (5.11)
        Rr=0
        for t in range(b):
            r=(x+t)%b; y0=(x+t-r)//b; s=0
            fr={(y-r)//b:fv for y,fv in fd.items() if (y-r)%b==0}
            for ag in range(g):
                if gcd(ag,g)!=1: continue
                # zeta = b(theta+eta_g+u): int over zeta of f_r^(zeta) e(y0 zeta) e(-(t/b)(zeta-b theta-b eta_g))
                val=0
                for yy,fv in fr.items():
                    # zeta = c0 + w, w in b I ; integrand e((y0-yy)(c0+w)) e(-(t/b) w)
                    c0=b*(th+ag/g); val+=fv*e((y0-yy)*c0)*integ((y0-yy)-t/b,b*lo,b*hi)
                w1=Gam(P,ag,g)*e(-t*ag/g)
                # same factor as E_n e(eta' b^{-1}(P(n)-t)), eta'=b eta_g
                bi=pow(b,-1,g) if g>1 else 0; ap=(b*ag)%g
                w2=sum(e(((ap*bi*(P(n)-t))%g)/g) for n in range(g))/g if g>1 else 1
                assert abs(w1-w2)<1e-10
                s+=w1*val
            Rr+=K[t]*e(-t*th)*s
        worst=max(worst,abs(L-Rr)/max(1e-12,abs(L)))
    return worst
print("n^2   b=4 g=15:",run(lambda n:n*n,4,15)); print("n^2   b=8 g=7:",run(lambda n:n*n,8,7)); print("n^2   b=9 g=10:",run(lambda n:n*n,9,10))
print("n^3+n b=4 g=5:",run(lambda n:n**3+n,4,5)); print("n^3+n b=27 g=2:",run(lambda n:n**3+n,27,2)); print("2n^3+3n^2 b=16 g=3:",run(lambda n:2*n**3+3*n*n,16,3)); print("n^2 b=36 g=1:",run(lambda n:n*n,36,1)); print("n^3 b=1 g=7:",run(lambda n:n**3,1,7))
