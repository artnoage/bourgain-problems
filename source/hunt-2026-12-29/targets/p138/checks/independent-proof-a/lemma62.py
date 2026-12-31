# Numerical test of Lemma 6.2 (re-expansion of d_{I_l} f, f a function in the frame (i',xi'), in the frame (i,xi)); e^{-2.08 l_i} is
# replaced by max_n Xh_n^{(i)} (this is what the proof uses).
import random, itertools
import numpy as np
from math import comb
from collections import defaultdict
rng = random.Random(8); nrng = np.random.default_rng(3)
def br(n): return 1+abs(n)
worst = 0; worst_l = 0; cnt = 0
for trial in range(3000):
    d = rng.choice([1, 2, 3]); modes = rng.sample([0, 1, -1, 3, 10, -50, 1000], d)
    typ = [rng.choice(['ii', 'oi', 'oo']) for _ in range(d)]          # (i', i)
    Xh0 = np.array([10.0**(-rng.uniform(0, 6)) for _ in range(d)])      # Xh^{(i')}
    rho = np.array([rng.choice([.1, .05, .01]) for _ in range(d)])
    Xh1 = Xh0*rho**2                                                    # Xh^{(i)}; (Xh1/Xh0)^{1/2} <= 0.1
    # zeta_n/R_n^{(i')} =: q_n, sum q_n <= 1/100
    q = nrng.dirichlet([1]*d)*0.01
    X0 = np.zeros(d)
    for n in range(d):
        if typ[n] == 'oi': X0[n] = rng.choice([0, .3, 1])*(q[n]**2*Xh0[n])/(4*br(modes[n]))   # <n> xi_n <= zeta_n^2/4, Xh0 = R^2
    f = {}
    for _ in range(rng.randint(1, 4)):
        m = tuple(rng.choice([0, 1, 1, 2, 3, 6]) for _ in range(d))
        if sum(m) == 0: continue
        c = rng.random()*rng.choice([1, -1])/np.prod(Xh0**np.array(m))
        if rng.random() < .5:
            for a, n in zip(m, modes):
                if a == 1: c /= br(n)
        f[m] = c
    if not f: continue
    S = np.vstack([nrng.dirichlet([.5]*d, 800), np.eye(d)])*0.75
    P = S**2*Xh0
    def hat(nu, P):
        r = 0
        for m, v in f.items(): r = r+abs(v)*(br(modes[nu]) if m[nu] == 1 else 1)*np.prod(P**np.array(m), axis=1)
        return r
    eps = max(hat(nu, P).max() for nu in range(d))
    # new expansion of d_l f
    y = np.vstack([nrng.dirichlet([.5]*d, 300), np.eye(d)])            # y_n/R_n^{(i)}, sum = 1
    y = np.maximum(y, 1e-12)
    for l in range(d):
        new = defaultdict(float)
        for m, v in f.items():
            if m[l] == 0: continue
            mm = list(m); mm[l] -= 1; w0 = v*m[l]
            for j in itertools.product(*[range(a+1) for a in mm]):
                w = w0
                for n in range(d): w *= comb(mm[n], j[n])*(X0[n]**(mm[n]-j[n]) if mm[n]-j[n] else 1.0)
                new[j] += w
        for nu in [None]+[n for n in range(d) if n != l]+['l']:
            val = np.zeros(len(y))
            nn = l if nu == 'l' else nu
            for j, w in new.items():
                wt = br(modes[nn]) if nn is not None and j[nn] == 1 else 1
                mon = np.prod((Xh1*y**2)**np.array(j), axis=1)          # X_n = e^{-2tau} y_n^2 = Xh1 (y/R)^2
                # D_i = sum R_n d/dy_n = sum d/d(y_n/R_n)
                val += abs(w)*wt*mon*sum(2*j[n]/y[:, n] for n in range(d))
            bound = 2**10*Xh1.max()*eps*max(1/(Xh0[l]*Xh0[n]) for n in range(d))
            r = val.max()/bound
            if nu == 'l': worst_l = max(worst_l, r)
            else: worst = max(worst, r)
    cnt += 1
print("Lemma 6.2: cases", cnt, " max quotient for nu != l and without weight:", worst, " ; for the excluded weight nu = l:", worst_l)
