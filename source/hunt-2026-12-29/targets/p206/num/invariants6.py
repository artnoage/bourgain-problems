"""Scan all sign patterns of period q: number of bidegree-(1,1) invariants versus |B|; list the complete ones (count >= |B|) and
say whether (B1), (B2) or A4 (with a twist e(ns)) explains them."""
import numpy as np, itertools, sys
from invariants import search
rng = np.random.default_rng(3); q = int(sys.argv[1]); seen = set(); stat = {}; comp = []; gap = 1.0; noise = 0.0
def explained(ep, em):
    # ratio eps-/eps+ constant up to twist: need c e(ns) with both ends constant => (B1); 2-periodic => (B2); one class mod q' after twist => A4
    n = np.arange(4*q); E = np.array([ep[i % q] for i in n], complex); M = np.array([em[i % q] for i in n], complex); out = []
    for qq in range(1, q+1):
        for t in range(0, 2):                       # eps(n+qq) = kappa eps(n), kappa = +-1
            k = (-1)**t
            if np.allclose(E[qq:], k*E[:-qq]) and np.allclose(M[qq:], k*M[:-qq]):
                diff = {i % qq for i in n if abs(E[i]-M[i]) > .5}
                if qq == 1: out.append("B1")
                elif len(diff) == 1: out.append("A4(q'=%d,kappa=%d)" % (qq, k))
                elif qq == 2 and k == 1: out.append("B2")
    return out
for pat in itertools.product([1, -1], repeat=2*q):
    ep, em = pat[:q], pat[q:]; d = sum(a != b for a, b in zip(ep, em))
    if d < 2 or ep[0] < 0: continue
    orb = []
    for sg in (1, -1):
        for sh in range(q):
            a = tuple(sg*x for x in ep[sh:]+ep[:sh]); b = tuple(sg*x for x in em[sh:]+em[:sh])
            ra = tuple(a[(-i) % q] for i in range(q)); rb = tuple(b[(-i) % q] for i in range(q)); L = [(a, b), (ra, rb)]
            if q % 2 == 0: al = lambda t: tuple(t[i]*(-1)**i for i in range(q)); L += [(al(x), al(y)) for x, y in list(L)]
            orb += L + [(y, x) for x, y in L]
    c = min(orb)
    if c in seen: continue
    seen.add(c); k, ne, ns, sv = search(q, np.array(ep, float), np.array(em, float), 1, rng)
    if ns < 2*ne: print("few samples", pat); continue
    cnt = int((sv < 1e-8*sv[0]).sum()-1); gap = min(gap, sv[sv >= 1e-8*sv[0]].min()/sv[0]); noise = max(noise, sv[sv < 1e-8*sv[0]].max()/sv[0]); stat[(k, cnt)] = stat.get((k, cnt), 0)+1
    nm = "".join("+-"[x < 0] for x in ep)+"|"+"".join("+-"[x < 0] for x in em)
    if cnt >= k: comp.append((nm, k, cnt, explained(ep, em)))
print("q =", q, "patterns:", len(seen)); print("(|B|, #invariants): count", dict(sorted(stat.items())))
for c in comp: print("complete:", *c)
print("largest singular value counted as 0: %.1e, smallest counted as non-zero: %.1e" % (noise, gap))
