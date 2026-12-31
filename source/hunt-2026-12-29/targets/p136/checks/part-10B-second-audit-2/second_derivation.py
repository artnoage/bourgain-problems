# Exact check of the expansion used in my second derivation of (P2), (P3) for Benjamin-Ono:
#   E(u)=<L_u^{2m+2}1,1> = sum_{d=2}^{2m+2} (-1)^d sum_{a_1+..+a_{d-1}=2m+2-d} sum_{n_1+..+n_d=0, s_j>=0} prod_j s_j^{a_j} prod_i u^(n_i),
#   s_j=n_1+..+n_j, and 0<=s_j<=(d-1) n^{(2)}, n^{(2)} = second largest of the |n_i|.
# Also: the derivative in a direction v=dG is obtained by replacing one factor.
from itertools import product
from fractions import Fraction as Fr
import random, io, contextlib, runpy, time
with contextlib.redirect_stdout(io.StringIO()):
    src = open('bo_exact.py').read().split("rng = random.Random")[0]
    ns = {}; exec(src, ns)
C, L, Lp, Pi, ip, rnd, one, dE, dx = [ns[k] for k in ('C', 'L', 'Lp', 'Pi', 'ip', 'rnd', 'one', 'dE', 'dx')]

def comps(s, k):
    if k == 1: yield (s,); return
    for a in range(s+1):
        for r in comps(s-a, k-1): yield (a,)+r
def H(s, tot):                         # sum over compositions a of tot of prod s_j^{a_j}  (complete homogeneous polynomial)
    h = [1]+[0]*tot
    for x in s:
        for t in range(1, tot+1): h[t] += x*h[t-1]
    return h[tot]
def expand(us, m, d, chk):             # us: list of d functions; one fixed order
    total = C(0); keys = [list(u) for u in us]
    def rec(i, s, partial, coef, ns_):
        nonlocal total
        if i == d:
            if s == 0:
                srt = sorted(map(abs, ns_), reverse=True)
                chk[0] = max(chk[0], max(Fr(x, (d-1)*srt[1]) for x in partial[:-1]))
                h = H(partial[:-1], 2*m+2-d)
                if h: total = total+coef*h
            return
        for n in keys[i]:
            if s+n >= 0: rec(i+1, s+n, partial+[s+n], coef*us[i][n], ns_+[n])
    rec(0, 0, [], C(1), [])
    return total*((-1)**d)
rng = random.Random(5)
for m, N in [(1, 3), (2, 2), (3, 2)]:
    t0 = time.time(); u = rnd(N, rng); G = rnd(2, rng, False); v = dx(G); chk = [Fr(0)]
    parts = [expand([u]*d, m, d, chk) for d in range(2, 2*m+3)]
    s = C(0)
    for p in parts: s = s+p
    E = ip(Lp(u, Pi(u), m), Lp(u, Pi(u), m))
    lead = sum(((u[n]*u[n].conj()).a*n**(2*m) for n in u if n > 0), Fr(0))
    # derivative
    ds = C(0)
    for d in range(2, 2*m+3):
        for j in range(d): ds = ds+expand([u]*j+[v]+[u]*(d-1-j), m, d, chk)
    e = dE(u, v, m)[0]
    print('m=%d N=%d: sum over words = E(u) exactly: %s; d=2 term = |D^m Pi u|^2: %s; derivative in direction dG: %s; max s_j/((d-1) n^(2)) = %s <= 1  [%.1fs]'
          % (m, N, s.b == 0 and s.a == E.a, parts[0].b == 0 and parts[0].a == lead, ds.b == 0 and ds.a == e, chk[0], time.time()-t0), flush=True)
