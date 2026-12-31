"""Direct test of Corollaries 1 and 2 for one group: X=T^kappa, sums over words with X gamma_a'(y0) in supp chi, resp. cosh d(o,go)/X in supp chi.
Reported: max and root mean square over many T in [X^{1/kappa}/2, X^{1/kappa}] of |sum|/(sum of absolute values).  Evidence only."""
import numpy as np, sys
from schottky import G1
G = G1; rng = np.random.default_rng(1)
bump = lambda u: np.where(np.abs(u) < 1, np.exp(-1/np.maximum(1e-300, 1-u*u)), 0.0)

def words_derivative(X, b, y0, lo, hi):
    """log(X gamma_a'(y0)) for all words a->b with X gamma_a'(y0) in [lo,hi]"""
    out = []; pts = np.array([y0]); der = np.array([1.0]); let = np.array([b])
    mats = [G.mat(a) for a in range(G.A)]
    while len(pts):
        P = []; D = []; L = []
        for e in range(G.A):
            ok = let != G.bar[e]; g = mats[e]; den = g[1, 0]*pts[ok]+g[1, 1]
            P.append((g[0, 0]*pts[ok]+g[0, 1])/den); D.append(der[ok]/den**2); L.append(np.full(ok.sum(), e))
        pts, der, let = map(np.concatenate, (P, D, L))
        v = X*der; out.append(np.log(v[(v >= lo) & (v <= hi)]))
        k = v > lo/50; pts, der, let = pts[k], der[k], let[k]      # descendants may only become smaller, up to a bounded factor
    return np.concatenate(out)

def words_cosh(X, o, lo, hi):
    out = []; mats = [G.mat(a) for a in range(G.A)]
    pts = np.array([o]); let = np.array([-1])
    while len(pts):
        P = []; L = []
        for e in range(G.A):
            ok = let != G.bar[e]; g = mats[e]; P.append((g[0, 0]*pts[ok]+g[0, 1])/(g[1, 0]*pts[ok]+g[1, 1])); L.append(np.full(ok.sum(), e))
        pts, let = map(np.concatenate, (P, L))
        ch = 1+np.abs(pts-o)**2/(2*pts.imag*o.imag); v = ch/X
        out.append(np.log(v[(v >= lo) & (v <= hi)]))
        k = v < hi*50; pts, let = pts[k], let[k]
    return np.concatenate(out)

def report(name, ka, Xs, fun):
    print(name, 'kappa=%g' % ka)
    R = []
    for X in Xs:
        U = fun(X); w = bump((U-np.log(2.0))/np.log(2.0)); T1 = X**(1/ka)
        Ts = T1*(0.5+0.5*rng.random(4000)); sm = np.empty(4000); sh = np.empty(4000)
        for i, T in enumerate(Ts):
            ph = np.exp(1j*T*U); sm[i] = abs((w*ph).sum())/w.sum(); sh[i] = abs(ph.sum())/len(U)
        R.append((X, sm.max(), np.sqrt((sm**2).mean()), sh.max()))
        print('  X=%.0e T~%.0e words=%d  words/X^delta=%.2f | smooth: max %.4f rms %.4f | sharp: max %.4f | N^-1/2=%.4f, (log T/N)^1/2=%.3f' % (X, T1, len(U), len(U)/X**G.delta, sm.max(), np.sqrt((sm**2).mean()), sh.max(), len(U)**-0.5, np.sqrt(np.log(T1)/len(U))), flush=True)
    R = np.array(R); print('  slope of log(max) in log T: %.3f' % (np.polyfit(np.log(R[:, 0])/ka, np.log(R[:, 1]), 1)[0]))
b, y0 = 2, 1.2
report('Corollary 1', 1.0, [1e2, 1e3, 1e4, 1e5, 1e6], lambda X: words_derivative(X, b, y0, 1.0, 4.0))
report('Corollary 1', 0.5, [1e2, 1e3, 1e4, 1e5, 1e6], lambda X: words_derivative(X, b, y0, 1.0, 4.0))
report('Corollary 1', 0.4, [1e2, 1e3, 1e4, 1e5], lambda X: words_derivative(X, b, y0, 1.0, 4.0))
report('Corollary 2', 0.75, [1e2, 1e3, 1e4, 1e5, 1e6], lambda X: words_cosh(X, 0.1+2.0j, 1.0, 4.0))
report('Corollary 2', 0.55, [1e2, 1e3, 1e4, 1e5, 1e6], lambda X: words_cosh(X, 0.1+2.0j, 1.0, 4.0))
