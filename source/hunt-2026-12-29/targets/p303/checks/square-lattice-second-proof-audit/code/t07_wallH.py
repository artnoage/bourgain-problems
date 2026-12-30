"""Lemma 2.1(b) and R0/3.3 at the walls H.  Haar coins are moved along random geodesics (geohp.shoot, 256 bits) until a pair p, 1/conj p meets on the
circle.  At the meeting point w_0: type of the phase that contains w_0 (own library auditlib, number of ovals and letters), distance to the next letter,
and per(v), per(r) of delta_0 there.  Expected: type N or G, w_0 in the interior of the phase, g_2^3/Disc -> infinity (type I_2).
usage: t07_wallH.py seed nevents"""
import sys, random, numpy as np
from collections import Counter
from flint import ctx, acb, arb
import geohp as G, auditlib as A
seed, ne = int(sys.argv[1]), int(sys.argv[2])
ctx.prec = 256
rng = random.Random(5000011*seed+17)
cnt, byr, dmin, rmin, n = Counter(), Counter(), 9.0, 1e99, 0
while n < ne:
    P = G.Pt(G.haar(rng))
    if P.r == 16: continue
    e = G.shoot(P, H := G.herm(rng))
    if e[0] != "pair": continue
    Q = G.Pt(G.midmat(P.C*G.expi(H, e[1])))
    g, i, j, gab = G.relgap(Q.z)
    assert sorted(Q.kind[i]+Q.kind[j]) == ["i", "o"]
    th = float(((Q.z[i]+Q.z[j])/2).arg().mid()) % (2*np.pi)
    C = np.array([[complex(float(Q.C[a, b].real.mid()), float(Q.C[a, b].imag.mid())) for b in range(4)] for a in range(4)])
    K = A.Coin(C)
    # real levels from the high precision data, types from the ovals at a point of the phase away from w_0
    L = sorted((float(Q.z[k].arg().mid()) % (2*np.pi), Q.kind[k]) for k in range(16) if Q.kind[k] in "se")
    m = len(L); t = th if th > L[0][0] else th+2*np.pi
    k = max(a for a in range(m) if L[a][0] < t)
    a0, l0 = L[k]; a1, l1 = L[(k+1) % m]
    if k == m-1: a1 += 2*np.pi
    x = (a0+t)/2 if t-a0 > a1-t else (a1+t)/2
    R, V, gg = A.circ(K.q, [x])
    ty = "O" if gg[0] == 2 else "N" if l0 == l1 == "s" else "G" if l0 == l1 == "e" else "D"
    d = min(t-a0, a1-t)
    cnt[ty] += 1; byr[(P.r, ty)] += 1; dmin = min(dmin, d); rmin = min(rmin, e[3]); n += 1
    print(n, "r", P.r, "phase", ty, "distance to the next letter %.2e" % d, "relative gap of the pair %.1e" % e[2], "ratio %.1e" % e[3], flush=True)
print("SUM seed", seed, "events", n, dict(cnt), {str(k): v for k, v in sorted(byr.items())}, "smallest distance to a letter %.2e" % dmin, "smallest ratio %.1e" % rmin)
