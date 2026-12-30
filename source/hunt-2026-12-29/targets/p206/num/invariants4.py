"""Which sign patterns of period q have more invariants than the Parseval one?  Prints pattern, |B|, nullities (minus 1) for m<=1, m<=2, (m<=3 if small)."""
import numpy as np, itertools, sys
from invariants import search
rng = np.random.default_rng(1); q = int(sys.argv[1]); Mmax = int(sys.argv[2]); seen = set(); res = {}
for pat in itertools.product([1, -1], repeat=2*q):
    ep, em = pat[:q], pat[q:]
    if sum(a != b for a, b in zip(ep, em)) < 2: continue
    orb = []
    for sg in (1, -1):
        for sh in range(q):
            a = tuple(sg*x for x in ep[sh:]+ep[:sh]); b = tuple(sg*x for x in em[sh:]+em[:sh])
            ra = tuple(a[(-i) % q] for i in range(q)); rb = tuple(b[(-i) % q] for i in range(q))
            orb += [(a, b), (b, a), (ra, rb), (rb, ra)]
            if q % 2 == 0:                      # translation x -> x+1/2 multiplies the phases by (-1)^n
                al = lambda t: tuple(t[i]*(-1)**i for i in range(q))
                orb += [(al(a), al(b)), (al(b), al(a)), (al(ra), al(rb)), (al(rb), al(ra))]
    c = min(orb)
    if c in seen: continue
    seen.add(c); out = []
    for m in range(1, Mmax+1):
        k, ne, ns, sv = search(q, np.array(ep, float), np.array(em, float), m, rng)
        if ns < 2*ne: out.append("few samples"); break
        tol = 1e-8*sv[0]; out.append("%d (gap %.0e)" % ((sv < tol).sum()-1, sv[sv >= tol].min()/sv[0]))
        if ne > 130: break
    name = "".join("+-"[x < 0] for x in ep)+"|"+"".join("+-"[x < 0] for x in em)
    print(name, "|B|=%d" % k, " ; ".join(out), flush=True)
print(len(seen), "patterns up to symmetry")
