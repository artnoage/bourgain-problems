"""[R] Lemma 2 (both claims), the shifted grid in the proof of Lemma 2' (exact rational arithmetic), and (4.2) of [P]."""
import random, math, numpy as np
from fractions import Fraction as Fr
rng = random.Random(5)
# --- shifted grid: G_1 has the intervals [k 2^-i + (-1)^i 2^-i/3, (k+1) 2^-i + (-1)^i 2^-i/3]
def cell(x, i, g):
    L = Fr(1, 2**i) if i >= 0 else Fr(2**(-i)); o = L/3*(-1)**(i % 2) if g else Fr(0); k = (x-o)//L; return k*L+o, (k+1)*L+o
bad = 0; nest = 0
for _ in range(20000):
    i = rng.randint(-3, 12); x = Fr(rng.getrandbits(60), 2**55)-16
    a, b = cell(x, i, 1); c, d = cell(x, i-1, 1); nest += not (c <= a and b <= d)
    ln = Fr(rng.getrandbits(50)+1, 2**50)*Fr(1, 2**rng.randint(0, 10)); a = x; b = x+ln; ok = False
    L = Fr(1)
    while L >= 6*ln: L /= 2
    while L < 3*ln: L *= 2
    j = -int(round(math.log2(L)))
    for g in (0, 1):
        u, v = cell(a, j, g); ok |= (u <= a and b <= v)
    assert 3*ln <= L < 6*ln; bad += not ok
print('shifted grid: not nested', nest, ' interval without a good I', bad)
# --- Lemma 2 for random 1-Lipschitz curves with 2^14 steps (derivative constant on the finest dyadic intervals)
G = 14; w1 = w2 = 0.0
g = np.random.default_rng(3)
for tr in range(60):
    d = np.zeros((1, 2)); s0 = g.uniform(0, 1); d[0] = s0*np.array([1, 0]); p = g.uniform(.05, 1)
    for i in range(G):
        e = g.normal(size=d.shape); e /= np.linalg.norm(e, axis=1, keepdims=True); e *= ((1-np.linalg.norm(d, axis=1))*g.uniform(0, 1, len(d))*(g.uniform(size=len(d)) < p))[:, None]
        d = np.stack([d+e, d-e], 1).reshape(-1, 2)
    A = np.concatenate([np.zeros((1, 2)), np.cumsum(d, 0)])/2**G
    for tau in (1, .5, .25, .1):
        tot = 0.0; j = 0
        while 2.0**-j > tau/4: j += 1
        for i in range(G+1):
            L = 2**(G-i); B = np.stack([A[k*L:(k+1)*L+1] for k in range(2**i)]); m = (B[:, -1]-B[:, 0])*2**i; t = np.arange(L+1)/2**G
            dev = np.linalg.norm(B-B[:, :1]-t[None, :, None]*m[:, None], axis=2).max(1); tot += (dev > tau*2.0**-i).sum()*2.0**-i
        w1 = max(w1, tot/(4*j*2**j/tau**2))
    M = [d.reshape(2**i, -1, 2).mean(1) for i in range(G+1)]
    for c in (.1, .3, .6):
        # greedy count of the largest q: longest chain with |m_i - m_{i-1}| >= c, by dynamic programming over the generations
        q = [np.zeros(1)]
        for i in range(1, G+1):
            v = np.zeros(2**i)
            for i2 in range(i):
                r = 2**(i-i2); ok = np.linalg.norm(M[i]-np.repeat(M[i2], r, 0), axis=1) >= c; v = np.maximum(v, np.where(ok, np.repeat(q[i2], r)+1, 0))
            q.append(v)
        best = np.zeros(2**G)
        for i in range(G+1): best = np.maximum(best, np.repeat(q[i], 2**(G-i)))
        w2 = max(w2, best.mean()/(4/c**2))
print('Lemma 2: max (sum of bad)/(C(tau) l) = %.4f, max (changes)/(4/c^2) = %.4f' % (w1, w2))
# --- (4.2): sigma with Lipschitz constant 1/20, random grid; frequency of dist(x, boundary) <= u l
g = np.random.default_rng(8); wr = 0
for tr in range(20):
    C = g.uniform(-1, 1, (4, 2)); H = g.uniform(0, .02, 4); sg = lambda X: (H+np.linalg.norm(X[:, None]-C[None], axis=2)/20).min(1)
    x = g.uniform(-1, 1, 2); n = 4000; off = g.uniform(0, 1, (n, 2)); s0 = sg(x[None])[0]; e0 = math.floor(math.log2(s0)); res = np.full(n, np.nan); done = np.zeros(n, bool)
    for e in (e0, e0-1, e0-2):
        l = 2.0**e; a = np.floor((x+off)/l)*l-off; pts = np.stack([a+l*np.array([i/6, j/6]) for i in range(7) for j in range(7)], 1); mn = sg(pts.reshape(-1, 2)).reshape(n, -1).min(1)
        ok = (~done) & (mn >= l); y = x-a; dist = np.minimum(np.minimum(y[:, 0], l-y[:, 0]), np.minimum(y[:, 1], l-y[:, 1])); res[ok] = dist[ok]/l; done |= ok
    assert done.all()
    for u in (.01, .03, .1): wr = max(wr, (res <= u).mean()/(8*u))
print('(4.2): max frequency / (8u) = %.3f' % wr)
