"""Stress test of Lemma 6.1 and of claim (c) in the proof of Theorem 6.3 with a COMB: near c0 the set F is the line minus gaps (kP, kP+gP), k in Z.
The transform (6.1) is explicit: G_1(z) = (1/2)( i pi - log( sin(pi(zeta-g))/sin(pi zeta) ) ), zeta = z/P  (the product over all gaps; its argument is the angle
under which the gaps are seen from z, so it is in (0,pi) and the principal logarithm is the right branch).  sigma = 1.
The relative size of the gaps is g at the scales >= P.  Everything is periodic in x, so the mean over s in a window >> P is the mean over one period.
 M(g)      = mean over x of sup_{y>0} |h(x+iy) - i pi|    (adversarial height y(s), as Lemma 6.1 allows; by scaling it does not depend on P)
 mu*(g,P)  = sup over X of the mean over x of |mu_x(X)|    (P from 1e-2 sigma to 1e4 sigma)
 mu**(g,P) = sup over rho of the mean over x of sup_{y>0} |mu_x(rho+iy)|   (height of X adversarial for each s)
The theorem needs: all three tend to 0 for g -> 0, uniformly in P / sigma."""
import numpy as np

def h(zeta, g):
    """zeta = z/P in the upper half plane"""
    y = zeta.imag
    # sin(pi(zeta-g))/sin(pi zeta) = e^{i pi g} (1-q e^{-2 pi i g})/(1-q),  q = e^{2 pi i zeta}
    q = np.exp(2j * np.pi * zeta)
    num = -np.expm1(2j * np.pi * (zeta - g)); den = -np.expm1(2j * np.pi * zeta)
    ratio = np.exp(1j * np.pi * g) * num / den
    lg = np.log(np.abs(ratio)) + 1j * np.mod(np.angle(ratio), 2 * np.pi)
    G = 0.5 * (1j * np.pi - lg)
    w = np.exp(G)
    return np.pi * (w - 1) / (w + 1)

def grid(g, n=1500):
    """points and weights in one period [0,1), geometric refinement at both ends of the gap (0,g)"""
    t = np.concatenate([[0], np.geomspace(1e-9, 1, n)])
    pts = np.concatenate([t * g / 2, g - t * g / 2, g + t * (1 - g) / 2, 1 - t * (1 - g) / 2])
    pts = np.unique(np.clip(pts, 0, 1)); mid = 0.5 * (pts[1:] + pts[:-1]); return mid, np.diff(pts)

ys = np.concatenate([np.geomspace(1e-10, 1e3, 160)])
print('   g        M(g)      M/(g log(e/g))   M/sqrt(g)   sup_P mu*   at P/sigma, X            sup_P mu**   (5/(pi c_N)) M   min N')
for k in range(1, 15):
    g = 2.0 ** -k
    x, dx = grid(g)
    best = np.zeros(len(x))
    for y in ys: best = np.maximum(best, np.abs(h(x + 1j * y, g) - 1j * np.pi))
    M = np.sum(best * dx)
    mus = (-1, None); mus2 = -1; Nmin = 9
    for P in 10.0 ** np.arange(-2, 4.5, 0.5):
        hi = h(x + 1j / P, g); N = hi.imag / np.pi
        ok = N >= 0.25; Nmin = min(Nmin, (N * 1).min())
        pok = np.sum(dx[ok])
        for rho in np.unique(np.concatenate([[0], np.geomspace(1e-2, 1e4, 13), -np.geomspace(1e-2, 1e4, 13)])):
            sup = np.zeros(len(x))
            for y in np.geomspace(1e-7, 1e4, 34):
                X = rho + 1j * y
                if abs(X - 1j) < 1e-9: continue
                mu = np.abs((X + 1j) / (X - 1j) * (h(x + X / P, g) - hi) / (2 * np.pi * N)) * ok
                v = np.sum(mu * dx) / pok
                if v > mus[0]: mus = (v, P, X)
                sup = np.maximum(sup, mu)
            mus2 = max(mus2, np.sum(sup * dx) / pok)
    print('2^-%-3d  %.3e   %.3f            %.3f      %.3e   %8.2g  %-22s  %.3e    %.3e      %.3f'
          % (k, M, M / (g * np.log(np.e / g)), M / np.sqrt(g), mus[0], mus[1], '%.2g+%.2gi' % (mus[2].real, mus[2].imag), mus2, 5 / (np.pi * .25) * M, Nmin), flush=True)
