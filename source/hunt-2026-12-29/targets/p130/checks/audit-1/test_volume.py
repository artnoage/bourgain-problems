"""Uniformity in the volume: chains of N sites, F sum of local terms (global norm ~ N), G purely local (global norm ~ N).
Ratios of (2.9), (2.11) and of the l=0 estimate in Lemma 6(b) must not grow with N."""
import math, random
from series import *
import series
rng = random.Random(5)
series.PRUNE = 1e-120

def chain(N, delta=0.5, sigma=0.5, seed=0):
    rng.seed(seed)
    I = [ (1+j)**(-1.3) for j in range(N)]
    q = [2**(0.5*j) if j < 12 else 2**6 for j in range(N)]           # weights g growing along the chain
    W = Weight([x**(-S) for x in I], q)
    F, G = {}, {}
    def vec(d):
        v=[0]*N
        for k,x in d.items(): v[k]=x
        return tuple(v)
    z=(0,)*N
    for j in range(N-1):
        l=vec({j:1,j+1:-1})
        F[(l,z,z,0)] = I[j+1]*10**rng.uniform(-1,0); F[(tuple(-x for x in l),z,z,0)] = F[(l,z,z,0)]
        F[(l,vec({j:1}),vec({j+1:1}),0)] = I[j+1]*10**rng.uniform(-1,0); F[(tuple(-x for x in l),vec({j:1}),vec({j+1:1}),0)] = F[(l,vec({j:1}),vec({j+1:1}),0)]
        G[(z,vec({j:1,j+1:1}),z,0)] = I[j+1]*rng.uniform(.5,1)
        G[(z,vec({j:2}),z,0)] = I[j]*rng.uniform(.5,1)
        G[(l,vec({j+1:2}),z,0)] = I[j+1]*rng.uniform(.5,1); G[(tuple(-x for x in l),vec({j+1:2}),z,0)] = G[(l,vec({j+1:2}),z,0)]
    c1 = S/(128*CS)
    m = max(loc(F, W, k, sigma+delta, I) for k in range(N))
    F = scal(F, (c1*delta**2/m)**(1/S))
    a, b = flow(F, I, 2, qmax=2)
    r9 = max(max(comp(a[k],W,k,sigma),comp(b[k],W,k,sigma))/(16/delta*loc(F,W,k,sigma+delta,I)) for k in range(N))
    d = add(substitute(G, a, b, qmax=2, maxt=2), G, -1.0)
    C11 = 1024*CS/S
    lhs = glob(d, W, sigma)
    rhs = delta**-3*glob(F, W, sigma+delta)*max(loc(G, W, k, sigma+delta, I) for k in range(N))
    return r9, lhs/rhs, lhs/rhs/C11, glob(F,W,sigma+delta)
for N in (2,4,8,16,32,64):
    r = chain(N)
    print("N=%2d  (2.9) ratio %.4f   (2.11) lhs/(delta^-3 [F] sup<G>) = %.4f  (constant allowed %.0f)   [F]=%.3e" % (N, r[0], r[1], 1024*CS/S, r[3]), flush=True)
