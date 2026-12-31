# Exact tests of (4.6) and (4.7).
import numpy as np
from math import gcd, ceil
from sympy import divisor_count
tau = np.zeros(1<<20, dtype=np.int32)
for d in range(1, 1<<20): tau[d::d] += 1
def Xi(R):
    a=[];q=[]
    for n in range(R, 2*R):
        for c in range(n):
            if gcd(c,n)==1: a.append(c); q.append(n)
    return np.array(a,dtype=np.int64), np.array(q,dtype=np.int64)
for R in (4,8,16,24,32,48,64):
    a,q = Xi(R); N=len(a)
    worst1 = 0; w1exact = 0
    # first bound of (4.6): number of eta' with q(eta-eta')<=A  versus the bound of the proof  sum_{v<=A} 2 tau(v)(n,v)
    from collections import Counter
    pair_order = Counter(); mult = Counter()
    reps = range(N) if N<=1000 else np.random.default_rng(0).choice(N, 600, replace=False)
    maxA = 0
    for i in reps:
        num = a[i]*q - a*q[i]; den = q*q[i]
        g = np.gcd(num, den); o = den//g
        cnt = np.bincount(o, minlength=4*R*R+1)
        cum = np.cumsum(cnt)[1:4*R*R+1]
        A = np.arange(1, 4*R*R+1)
        worst1 = max(worst1, (cum/A).max())
        # exact per-v bound 2 tau(v) (n,v)
        v = np.arange(1, 4*R*R+1); b = 2*tau[v]*np.gcd(v, q[i])
        assert (cnt[1:4*R*R+1] <= b).all()
    # second bound of (4.6): multiplicity of each difference delta
    if N<=4000:
        best2 = 0; bestclaim = 0
        # collect all differences as reduced fractions, chunkwise by hashing num/den
        keys = []
        for i in range(N):
            num = (a[i]*q - a*q[i]); den = q*q[i]
            num %= den; g = np.gcd(num, den); g[g==0]=1
            keys.append((num//g)*(1<<20) + den//g)
        K = np.concatenate(keys); K.sort()
        u,c = np.unique(K, return_counts=True)
        den = u & ((1<<20)-1); num = u >> 20
        ratio = c*den/(R*R); best2 = ratio.max()
        # bound of the proof: sum_s tau(Ds)^2 4R^2/(Ds)
        # (4.7): arcs of length 100/H_R (window counts), gamma = 1e-4 (any gamma<1e-3)
        H = ceil(R**3.001)
        x = num/den; order = np.argsort(x); x = x[order]; cc = c[order]; dd = den[order]
        out=[]
        for gam in (1e-4, 9e-4):
            sel = dd > R**(1+gam)
            xs = x[sel]; cs = np.concatenate([[0],np.cumsum(cc[sel])])
            # cyclic: append shifted copy
            L = 100/H
            hi = np.searchsorted(xs, xs+min(L,1), side='right')
            m = (cs[hi]-cs[np.arange(len(xs))]).max()
            L1 = 1/H
            hi1 = np.searchsorted(xs, xs+L1, side='right')
            m1 = (cs[hi1]-cs[np.arange(len(xs))]).max()
            out.append((int(m), m/R**(1-gam), int(m1), m1/R**(1-gam)))
        sep = np.diff(np.unique(x)).min()*16*R**4
        print(f"R={R:3d} |Xi|={N:5d}  max #(q<=A)/A={worst1:6.2f}  max mult*q/R^2={best2:6.2f}  (4.7) arcs 100/H: {out[0][0]} ({out[0][1]:.1f} R^(1-g)), arcs 1/H: {out[0][2]} ({out[0][3]:.2f} R^(1-g)); min separation*16R^4={sep:.2f}")
