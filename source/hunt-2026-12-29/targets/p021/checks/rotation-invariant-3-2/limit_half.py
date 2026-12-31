# The norm of pi_h - pi_{h+1} for the first d primes: exact, by the values on the subsets (d <= 18), and the limit 1/2 for d -> infinity (law of large numbers).
import numpy as np
from numpy.polynomial.laguerre import laggauss
def primes(k):
    out=[]; n=2
    while len(out)<k:
        if all(n%p for p in out): out.append(n)
        n+=1
    return out
def norm(P,h,nq=4000):
    # pi_h = int 2^{-h} e^{-2^{-h} t} p_t dt ; substitution y = exp(-t), t in (0,inf); quadrature in v = exp(-2^{-h-1} t)
    v,w = np.polynomial.legendre.leggauss(nq); v=(v+1)/2; w=w/2            # v uniform: 2^{-h-1}e^{-2^{-h-1}t}dt = dv
    with np.errstate(under='ignore'): e = v**(2.0**(h+1))                    # e^{-t}
    g = 2*v-1                                                               # pi_h - pi_{h+1} = int (2v-1) p_{t(v)} dv
    tot = 0.0; d=len(P)
    a = [e+(1-e)/p for p in P]; b=[(1-e)*(p-1)/p for p in P]                # mass of {component = 1}, {component != 1}
    def rec(i,cur):
        nonlocal tot
        if i==d: tot+=abs((w*g*cur).sum()); return
        rec(i+1,cur*a[i]); rec(i+1,cur*b[i])
    rec(0,np.ones(nq)); return tot
for d in (2,4,8,12,14):
    P=primes(d); print("first %2d primes:"%d, " ".join("h=%d: %.4f"%(h,norm(P,h)) for h in (-2,-1,0,1,2)))
P=primes(200)[-14:]; print("14 primes from %d on:"%P[0], " ".join("h=%d: %.4f"%(h,norm(P,h)) for h in (-2,-1,0,1,2)))
