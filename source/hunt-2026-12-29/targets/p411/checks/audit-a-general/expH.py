"""
Experiment H (evidence only).  How flat can  S(x) = E1(x) + E2(s x + c)  be, s = +-1 ?   E_i(x) = energy of the eigenvector of h_{v_i}(x) whose label (11.6) has k = 0.
(LD) fails at an energy E exactly when |S - E| is tiny on a set of x of fixed measure.   We print   max_{c,E} |{x : |S(x)-E| < d}|   for d -> 0.
Expected: AMO=AMO: s=+1,c=1/2,E=0 flat (excluded in Theorem 1).  v odd: s=-1,c=0,E=0 flat (consistent with Theorem 3(b): 3rd moment 0).
v = 2 lam(cos+eps cos2): third moment != 0, Theorem 3(b) says EE = empty, so no flat pair.
"""
import numpy as np
tp = 2*np.pi; F = [1, 1]
while F[-1] < 700: F.append(F[-1]+F[-2])
q, p = 377, 233; nth = 8
def curve(v):
    data = []
    for j in range(nth):
        th = (j+.5)/nth/q; n = np.arange(q); H = np.diag(v(th+n*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1
        e, psi = np.linalg.eigh(H); data.append((th, e, abs(psi).argmax(0)))
    G = nth*q; val = np.full(G, np.nan); mult = np.zeros(G, int)
    for th, e, c in data:                      # grid x = (i+.5)/(nth q);  site n at phase th <-> x = th + n p/q mod 1
        i = np.round(((th+c*p/q) % 1)*G-.5).astype(int) % G
        for a, b in zip(i, e): mult[a] += 1; val[a] = b
    # sites that are the maximum of 0 or 2 eigenvectors (small gaps, k != 0): fill by neighbours
    bad = np.where(mult != 1)[0]; good = np.where(mult == 1)[0]
    val[bad] = np.interp(bad, good, val[good], period=G); return val, len(bad)/G
def flat(A, B, ds):
    G = len(A); out = []
    for s in (1, -1):
        BB = B if s == 1 else B[::-1]              # x -> -x maps the grid to itself
        best = [(0, 0, 0)]*len(ds)
        for c in range(0, G):
            S = np.sort(A+np.roll(BB, -c))
            for k, d in enumerate(ds):
                cnt = np.searchsorted(S, S+2*d, 'right')-np.arange(G); m = cnt.max()
                if m > best[k][0]: best[k] = (m, c, S[cnt.argmax()]+d)
        out.append((s, [(m/G, c/G, E) for m, c, E in best]))
    return out
ds = [.1, .03, .01, .003, .001]
cases = {
 "AMO lam=2, twice":            (lambda x: 4*np.cos(tp*x),)*2,
 "odd: 4(sin+.15 sin2), twice": (lambda x: 4*(np.sin(tp*x)+.15*np.sin(2*tp*x)),)*2,
 "4(cos+.02 cos2), twice":      (lambda x: 4*(np.cos(tp*x)+.02*np.cos(2*tp*x)),)*2,
 "4(cos+.15 cos2), twice":      (lambda x: 4*(np.cos(tp*x)+.15*np.cos(2*tp*x)),)*2,
 "4cos and 4.4cos":             (lambda x: 4*np.cos(tp*x), lambda x: 4.4*np.cos(tp*x)),
 "4(cos+.15cos(2.+.9)), twice": (lambda x: 4*(np.cos(tp*x)+.15*np.cos(2*tp*x+.9)),)*2}
for nm, (v1, v2) in cases.items():
    A, b1 = curve(v1); B, b2 = curve(v2)
    print("%-30s (filled %.1f%%)" % (nm, 100*b1))
    for s, r in flat(A, B, ds): print("    s=%+d  " % s+"  ".join("d=%g: %.3f (c=%.3f,E=%+.3f)" % (d, m, c, E) for d, (m, c, E) in zip(ds, r)))
