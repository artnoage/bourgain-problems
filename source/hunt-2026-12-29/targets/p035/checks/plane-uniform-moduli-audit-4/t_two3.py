"""Deterministic family for Lemma 4.1, integer coordinates (unit 2^-60): two levels and two sizes per level do occur."""
import math, numpy as np, random
U = 60; E = 6; K2log = 2                     # eps = 2^-6, K_2 = 4, c_sigma = eps/(2K_2) = 2^-9
one = 1 << U; lbl = 16; lb = 1 << (U-lbl)    # l_b = 2^-16
thr = lb << E                                # l_b/eps = 2^-10
Tp = 1 << (U-7)                              # T' = 2^-7 : < eps*1 and >= 4 l_b/eps = 2^-8
rng = random.Random(1)
P = [(0, one, 8*lb, 0)]                      # (x, T, D, type): base point o
P += [(thr + (thr*j)//10, Tp, 8*lb, 1) for j in range(-5, 6)]
P += [(thr + (thr*j)//60000, lb, 0, 2) for j in range(-300, 301)]
P += [(thr//2 + (thr*j)//60000, lb, 0, 2) for j in range(-300, 301)]
X = np.array([p[0] for p in P], dtype=np.int64); T = np.array([p[1] for p in P], dtype=np.int64)
D = np.array([p[2] for p in P], dtype=np.int64); ty = np.array([p[3] for p in P])
n = len(P); lev = np.zeros(n, int); B = np.zeros(n, bool); rem = np.ones(n, bool); S = {}; k = 0
def s_at(x, k):
    b, r = S[k]
    d = np.maximum(np.abs(X[b]-x), D[b]).min() if b.any() else 1 << 62
    t = max(int((T[r]-np.abs(X[r]-x)).max()), 0)
    return min(int(d), t)
while rem.any():
    k += 1; S[k] = (B.copy(), rem.copy())
    F = [i for i in np.flatnonzero(rem) if (int(T[i]) << E) >= s_at(int(X[i]), k)]
    lev[F] = k; rem[F] = False
    for i in F: B[i] = ty[i] == 0
print('number of levels', k, {t: sorted(set(lev[ty == t].tolist())) for t in (0, 1, 2)})
q = np.flatnonzero(ty == 2); best = (0, 0); hist = {}
for trial in range(200):
    off = {kk: rng.getrandbits(U) for kk in range(1, k+1)}
    recs = []; sh = rng.getrandbits(U)
    for i in q:
        x = int(X[i]); kk = int(lev[i]); s = s_at(x, kk) >> (E+1+K2log)
        e = max(s.bit_length()-1, 0)
        while True:
            l = 1 << e; a = ((x+off[kk])//l)*l-off[kk]
            m = min(s_at(a+(l*j)//8, kk) for j in range(9)) >> (E+1+K2log)
            if m >= l: break
            e -= 1
        # check maximality: the parent square is not admissible
        recs.append((kk, e, x))
    for x0 in recs[::3]:
        x = x0[2]; Z = {}
        for kk, e, y in recs:
            if (x+sh) >> (e+1) == (y+sh) >> (e+1): Z.setdefault(kk, set()).add(e)
        v = (len(Z), max(map(len, Z.values()))); hist[v] = hist.get(v, 0)+1
        best = (max(best[0], v[0]), max(best[1], v[1]))
    if trial == 9: print('after 10 trials', best, hist, flush=True)
    if trial >= 9 and trial % 10 == 9 and best == (2, 2): break
print('trials', trial+1, 'max (levels, sizes at one level) charged to one point s\':', best, 'histogram', hist)
