"""Lemma 1 for the slowest type p=R (s-s0)^J/c0 (c0 = largest coefficient of (s-s0)^J without the constant term, so that max|b_j|=R), s0 in Lambda:
larger R by adaptive refinement (a cell is divided until the phase varies by at most 1 on it).  Evidence only.
A piece of relative size R^{-1/J} near s0 has a bounded phase, so the decay cannot be faster than R^{-delta/J};
the lemma claims only some exponent eps_F <= delta/(4J).  Cell lengths from the exact formula |I|=2r/(|den_0||den_1|) (det=1), not from differences."""
import numpy as np
from schottky import G1, G2

def ends(G, g, a):
    lo, hi = G.c[a]-G.r[a], G.c[a]+G.r[a]
    d0 = g[:, 1, 0]*lo+g[:, 1, 1]; d1 = g[:, 1, 0]*hi+g[:, 1, 1]
    return (g[:, 0, 0]*lo+g[:, 0, 1])/d0, (g[:, 0, 0]*hi+g[:, 0, 1])/d1, (hi-lo)/(abs(d0)*abs(d1))

def limit_point(G, g, a, rng):
    """a random point of Lambda in the cell (random continuation of the word)"""
    while True:
        den = g[1, 0]*G.c[a]+g[1, 1]; y = (g[0, 0]*G.c[a]+g[0, 1])/den
        if 1/den**2 < 1e-18: return y
        g = g@G.mat(a); a = rng.choice([b for b in range(G.A) if b != G.bar[a]])

def integral(G, cell, J, R, ys):
    """|mu(I_c)^{-1} int e^{ip} dmu|, the relative size of the hull of Lambda in I_c, number of cells used"""
    word, g, a, lo, hi = cell; h = hi-lo; X = np.array(G.nodes); W = np.array(G.wt); M = np.array([G.mat(b) for b in range(G.A)])
    s0 = (ys-lo)/h-0.5; c0 = np.abs(np.poly([s0]*J)[:-1]).max()
    g = g[None]; a = np.array([a]); tot = 0; mass = 0; smin, smax, n, first = 9, -9, 0, True
    while len(a):
        y0, y1, L = ends(G, g, a); t = np.maximum(abs(y0-ys), abs(y1-ys))/h
        ok = (R/c0*J*t**(J-1)*L/h <= 1) & (not first); first = False
        if ok.any():
            gg, aa = g[ok], a[ok]; x = X[aa]; den = gg[:, 1, 0, None]*x+gg[:, 1, 1, None]; y = (gg[:, 0, 0, None]*x+gg[:, 0, 1, None])/den
            w = W[aa]*np.abs(den)**(-2*G.delta)*(1+y**2)**(-G.delta); tot += (w*np.exp(1j*R/c0*((y-ys)/h)**J)).sum(); mass += w.sum()
            smin = min(smin, ((y-ys)/h).min()); smax = max(smax, ((y-ys)/h).max()); n += len(aa)
        g, a = g[~ok], a[~ok]
        if len(a):
            g2 = np.einsum('nij,njk->nik', g, M[a]); bar = np.array(G.bar)[a]
            keep = [bar != b for b in range(G.A)]
            g = np.concatenate([g2[k] for k in keep]); a = np.concatenate([np.full(k.sum(), b) for b, k in enumerate(keep)])
    return abs(tot)/mass, smax-smin, n

if __name__ == '__main__':
    for name, G in (('G1', G1), ('G2', G2)):
        rng = np.random.default_rng(5)
        cells = G.Z(0.02); cells = [cells[i] for i in rng.choice(len(cells), 12, replace=False)]
        pts = [limit_point(G, c[1], c[2], rng) for c in cells]
        for J, m in ((1, 6), (2, 7), (3, 9), (5, 12), (8, 14)):
            Rs = 10.0**np.arange(1, m+1); v = []; hull = 9; nc = 0
            for R in Rs:
                r = [integral(G, c, J, R, ys) for c, ys in zip(cells, pts)]
                v.append(max(x[0] for x in r)); hull = min(hull, min(x[1] for x in r)); nc = max(nc, max(x[2] for x in r))
            sl = np.polyfit(np.log(Rs[-5:]), np.log(v[-5:]), 1)[0]
            print('%s J=%d R=10..10^%d (max over 12 cells): ' % (name, J, m)+' '.join('%.3f' % x for x in v)
                  +' | slope over the last 5: %.3f; -delta/J=%.3f, -delta/(4J)=%.3f; smallest relative hull %.3f; cells <= %d' % (sl, -G.delta/J, -G.delta/(4*J), hull, nc), flush=True)
