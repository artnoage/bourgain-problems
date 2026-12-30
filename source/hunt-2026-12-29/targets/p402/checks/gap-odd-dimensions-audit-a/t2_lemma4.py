"""Audit test 2: Lemma 4 of NOTE-GAP-ODD-DIMENSIONS.md, for d=2..9 and all 1<=l<d.
Claim: g=d(N,N2)>0, |e|=1, d(R_e N,N2)<=eps  =>  (i) dist(e, one of R(v1+-v2), R(u1+-u2)) <= 2 eps/g,
       (ii) |P_N e| <= g+eps or |P_{N^perp} e| <= g+eps  (the proof even gives min <= (g+eps)/sqrt 2).
Random and adversarial data (hill climbing for the worst constant).  numpy, double precision."""
import numpy as np, sys
rng = np.random.default_rng(402)
def orth(n): return np.linalg.qr(rng.normal(size=(n, n)))[0]
def P(B): return B@B.T
def refl(e): return np.eye(len(e)) - 2*np.outer(e, e)
def lines(N, N2, mode='svd'):
    d = N.shape[0]; I = np.eye(d); A = (I - P(N))@P(N2); B = (I - P(N2))@P(N)
    ua, sa, va = np.linalg.svd(A); ub, sb, vb = np.linalg.svd(B)
    u2, v2 = ua[:, 0], va[0]; u1, v1 = ub[:, 0], vb[0]
    # random choice inside the singular space, if the largest singular value is multiple
    k = np.sum(sa > sa[0]*(1 - 1e-9)); 
    if k > 1:
        c = rng.normal(size=k); c /= np.linalg.norm(c); u2, v2 = ua[:, :k]@c, c@va[:k]
        c = rng.normal(size=k); c /= np.linalg.norm(c); u1, v1 = ub[:, :k]@c, c@vb[:k]
    return sa[0], [v1 + v2, v1 - v2, u1 + u2, u1 - u2]
def dist_line(e, g):
    n = np.linalg.norm(g)
    if n < 1e-14: return 1.0
    g = g/n; return np.linalg.norm(e - g*(g@e))
def rot(d, l, N, t):
    """subspace at distance about t from N (random direction, random rank)"""
    X = rng.normal(size=(d, d)); X = X - X.T
    r = rng.integers(1, 4)
    if r == 1:                      # rank one change
        a = N@rng.normal(size=l); b = rng.normal(size=d); b -= P(N)@b; X = np.outer(b, a) - np.outer(a, b)
    X /= np.linalg.norm(X, 2)
    from scipy.linalg import expm
    return np.linalg.qr(expm(t*X)@N)[0]
def test(N, e, N2):
    eps = np.linalg.norm(P(refl(e)@N) - P(N2), 2); g, G = lines(N, N2)
    a = np.linalg.norm(N.T@e); b = np.sqrt(max(0, 1 - a*a))
    q1 = min(dist_line(e, x) for x in G)*g/eps if eps > 1e-13 else None
    q2 = min(a, b)/(g + eps)
    return q1, q2, g, eps
def unit(v): return v/np.linalg.norm(v)
def rand_e(d, N, mode):
    v = rng.normal(size=d)
    if mode == 0: return unit(v)
    p = P(N)@v; q = v - p; p = unit(p); q = unit(q)
    t = {1: 10**rng.uniform(-6, 0), 2: np.pi/2 - 10**rng.uniform(-6, 0), 3: np.pi/4 + 10**rng.uniform(-6, -.5)*rng.choice([-1, 1])}[mode]
    return np.cos(t)*p + np.sin(t)*q
worst1 = worst2 = 0; cnt = 0; hist = {}
for d in range(2, 10):
    for l in range(1, d):
        w1 = w2 = 0
        for trial in range(1500):
            N = orth(d)[:, :l]; e = rand_e(d, N, trial % 4)
            N2 = rot(d, l, refl(e)@N, 10**rng.uniform(-8, .2))
            q1, q2, g, eps = test(N, e, N2); cnt += 1
            if q1 is not None and g > 1e-9: w1 = max(w1, q1)
            w2 = max(w2, q2)
        hist[(d, l)] = (w1, w2); worst1 = max(worst1, w1); worst2 = max(worst2, w2)
print('random tests:', cnt, ' worst dist*g/eps (claim <=2): %.4f   worst min(a,b)/(g+eps) (claim <=1/sqrt2=.7071): %.6f' % (worst1, worst2))
# adversarial: hill climbing on (N,e,N2) for the ratio in (i)
from scipy.linalg import expm
def climb(d, l, iters, eps0):
    N = orth(d)[:, :l]; e = rand_e(d, N, 0); N2 = rot(d, l, refl(e)@N, eps0)
    best = test(N, e, N2)[0] or 0; step = .5
    for it in range(iters):
        X = rng.normal(size=(d, d)); X = X - X.T; Y = rng.normal(size=(d, d)); Y = Y - Y.T
        s = step*eps0 if it % 2 else step
        e1 = unit(e + s*rng.normal(size=d)*(it % 3 > 0)); N21 = np.linalg.qr(expm(step*eps0*Y)@refl(e1)@refl(e)@N2)[0]
        q1, q2, g, eps = test(N, e1, N21)
        if eps > 1e-11 and g > 1e-9 and q1 is not None and q1 > best: best, e, N2 = q1, e1, N21
        else: step = max(step*.985, 1e-4)
        if it % 200 == 199: step = .5
    q1, q2, g, eps = test(N, e, N2)
    return best, g, eps
res = []
for d, l in [(2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (7, 3), (7, 4)]:
    for eps0 in (1e-1, 1e-2, 1e-4, 1e-6):
        b = max((climb(d, l, 1200, eps0) for _ in range(4)), key=lambda t: t[0]); res.append(b[0])
        print('climb d=%d l=%d eps0=%g: worst ratio %.4f at g=%.4g eps=%.3g' % ((d, l, eps0) + b))
print('max over climbs: %.4f' % max(res))
# exact solutions: eps=0
bad = 0; mxd = 0
for trial in range(4000):
    d = rng.integers(2, 10); l = rng.integers(1, d); N = orth(d)[:, :l]; e = rand_e(d, N, trial % 4); N2 = refl(e)@N
    g, G = lines(N, N2)
    if g > 1e-5: mxd = max(mxd, min(dist_line(e, x) for x in G)*g)
print('eps=0: max dist(e,lines)*g = %.2e (double precision)' % mxd)
# rank of P_{N^perp}P_{R_eN} is <=1; multiplicity of the top singular value >=2 forces g<=eps
m = 1e9
for trial in range(4000):
    d = rng.integers(4, 10); l = rng.integers(2, d-1); Q = orth(d); N = Q[:, :l]; k = min(l, d-l); r = rng.integers(2, k+1); th = 10**rng.uniform(-4, .19)
    N2 = N.copy()
    for i in range(r): N2[:, i] = np.cos(th)*Q[:, i] + np.sin(th)*Q[:, l+i]
    g = np.sin(th) if th < np.pi/2 else 1
    # best e: try the solutions of the rank one problem and random ones
    cand = [rand_e(d, N, i % 4) for i in range(8)] + [unit(N[:, i] - N2[:, i]) for i in range(r)] + [unit(N[:, i] + N2[:, i]) for i in range(r)]
    m = min(m, min(np.linalg.norm(P(refl(e)@N) - P(N2), 2) for e in cand)/g)
print('multiplicity >=2: min eps/g found = %.4f (theory: >=1)' % m)
