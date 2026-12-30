"""
Experiment I2 (evidence only).  Double resonances: tune e so that N(e) = k omega (mod 1), |k| > 2m.  Then by (11.6)/13.6 the windows W_0 and W_k are bad at the same phase.
Print the losses of the four worst disjoint windows.  Lemma 13.1: the third one is O(log M')^A;  Lemma 13.6: N(e) is pinned.
"""
import numpy as np
exec(open('expI.py').read().split("def attack")[0].replace("def L(e, n=6000, nx=64)", "def L(e, n=6000, nx=600)"))
m, Mp = 16, 200
def second(e, G=4000, full=False):
    """max over theta of the second largest loss among disjoint windows near sites 0 and k"""
    return None
def peak(e, Le, th0, w):                        # refine a local maximum of loss_{W_0} near th0
    lo, hi = th0-w, th0+w
    for _ in range(14):
        g = np.linspace(lo, hi, 41); l = (2*m+1)*Le-blocks(g, e, m); j = l.argmax(); ww = (hi-lo)/20; lo, hi = g[j]-ww, g[j]+ww
    return g[j], l[j]
print("m=%d |n|<=%d" % (m, Mp))
for k in (35, 41, 48, 57, 66, 75, 88, 101, 120, 150):
    frac = (k*p/q) % 1; i = int(round(frac*q)); e = (ev[i-1]+ev[i])/2; Le = L(e)
    G = 40000; th = np.arange(G)/G; l0 = (2*m+1)*Le-blocks(th, e, m)
    cand = [j for j in range(G) if l0[j] >= l0[j-1] and l0[j] > l0[(j+1) % G] and l0[j] > 3]
    best = None
    for j in cand:
        t, a = peak(e, Le, th[j], 1/G)
        for s in (0, k, -k):
            T = tops(t-s*om, e, m, Mp, Le)
            if best is None or T[1][0] > best[0][1][0]: best = (T, t-s*om)
    # refine e: move e so that the two peaks coincide
    T, t = best
    for it in range(6):
        es = e+np.linspace(-1, 1, 21)*10.0**(-4-it*1.2); val = []
        for ee in es:
            bb = -9
            for s in (T[0][1], T[1][1]):
                tt, a = peak(ee, Le, t+s*om, 10.0**(-3-it)); U = tops(tt-s*om, ee, m, Mp, Le)
                if U[1][0] > bb: bb = U[1][0]; keep = (U, tt-s*om)
            val.append((bb, ee, keep))
        bb, e, (T, t) = max(val, key=lambda z: z[0])
    N = (np.searchsorted(ev, e)/q) % 1
    print("k=%4d  e=%+.9f  |N(e)-k om| = %.1e   losses(sites): %s   distance of the two worst: %d" % (k, e, abs((N-k*om+.5) % 1-.5), "  ".join("%.1f(%d)" % (a, b) for a, b in T), abs(T[0][1]-T[1][1])))
