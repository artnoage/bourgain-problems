#!/usr/bin/env python3
"""
Lemma S1 of [Q] (Bessel's inequality) for adversarial events.  Exact enumeration of small product spaces.
Phi = the event S_J(p)^c, an arbitrary subset of the product space with P(Phi) = nu3 <= nu2/2.
Bad_k = {i : P(Phi | i_k = i) > nu2}.  The proof bounds  S := sum_k P(i_k in Bad_k)  by 4 nu3/nu2^2, and for every (k,i)
P^{k,i}(some k' != k is bad) <= S.  We maximise the quotient  S nu2^2/(4 nu3)  by local search over Phi (and over nu2),
and compare with families where the overlap of the bad events is large (Phi = {at least m rare labels occur}).
Second part: the same quotient for the families with q up to 10^4 labels, by the binomial distribution (exact sums).
"""
import sys, itertools, math
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def quotient(phi, shape, P, probs):
    """best value over nu2 of S nu2^2/(4 nu3), nu3 = P(Phi), and the maximum of P^{k,i}(other label bad) nu2^2/(4 nu3)"""
    nu3 = (phi*P).sum()
    if nu3 <= 0: return 0, 0
    q = len(shape); cond = []
    for k in range(q):
        ax = tuple(a for a in range(q) if a != k)
        cond.append((phi*P).sum(axis=ax)/probs[k])
    vals = np.unique(np.concatenate(cond)); best = 0; best2 = 0
    for v in vals:
        nu2 = v*(1-1e-12)                      # P(Phi|i) > nu2 for all i with a value >= v
        if nu2 < 2*nu3 or nu2 > .5: continue
        pb = np.array([probs[k][cond[k] > nu2].sum() for k in range(q)])
        best = max(best, pb.sum()*nu2**2/(4*nu3))
        for k in range(q):                      # independence: the other labels are not influenced by i_k
            best2 = max(best2, (1-np.prod(np.delete(1-pb, k)))*nu2**2/(4*nu3))
    return best, best2


top = 0; top2 = 0
for trial in range(60):
    q = int(rng.integers(2, 6)); n = int(rng.integers(2, 4)); shape = (n+1,)*q
    probs = []
    for k in range(q):
        r = 10**rng.uniform(-3, 0, n); probs.append(np.concatenate([[.5], .5*r/r.sum()]))
    P = np.ones(shape)
    for k in range(q):
        P = P*probs[k].reshape([-1 if a == k else 1 for a in range(q)])
    assert abs(P.sum()-1) < 1e-12
    phi = (rng.random(shape) < 10**rng.uniform(-2, -.3)).astype(float)
    cur, c2 = quotient(phi, shape, P, probs)
    for step in range(1500):
        idx = tuple(rng.integers(0, n+1, q)); old = phi[idx]; phi[idx] = 1-old
        new, n2 = quotient(phi, shape, P, probs)
        if new >= cur: cur, c2 = new, n2
        else: phi[idx] = old
    top = max(top, cur); top2 = max(top2, c2)
print('random product spaces with local search: max S nu2^2/(4 nu3) = %.4f, max P^{k,i}(...) nu2^2/(4 nu3) = %.4f  (claim <= 1)' % (top, top2))

best = (0,); small = (0,)
for q in (2, 5, 10, 100, 1000, 10**4):
    for lam in 10.0**np.arange(-4, 1.6, .1):    # expected number of the rare labels which occur
        p = lam/q
        if p >= .5: continue
        lg = lambda N, m: math.lgamma(N+1)-math.lgamma(m+1)-math.lgamma(N-m+1)+m*math.log(p)+(N-m)*math.log1p(-p)
        for m in range(1, min(q, 80)+1):
            top_m = min(q, m+200)
            nu3 = sum(math.exp(lg(q, j)) for j in range(m, top_m+1))                       # P(N >= m)
            c = sum(math.exp(lg(q-1, j)) for j in range(m-1, min(q-1, top_m)+1))           # P(N >= m | one given rare label occurs)
            nu2 = min(c*(1-1e-12), .5)
            if nu3 <= 0 or nu2 < 2*nu3: continue
            v = q*p*nu2**2/(4*nu3)
            if v > best[0]: best = (v, q, lam, m, nu3, nu2)
            if 4*nu3 <= .1*nu2**2 and v > small[0]: small = (v, q, lam, m, nu3, nu2)
print('Phi = {at least m rare labels}: max quotient = %.4f at q=%d, mean number=%.3g, m=%d, nu3=%.3g, nu2=%.3g  (claim <= 1)' % best)
print('the same, only cases in which the bound 4 nu3/nu2^2 is at most 0.1: max quotient = %.4f at q=%d, mean number=%.3g, m=%d, nu3=%.3g, nu2=%.3g' % small)
