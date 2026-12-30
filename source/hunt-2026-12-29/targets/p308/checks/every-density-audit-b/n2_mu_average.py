"""Attack on Lemma 6.1 / claim (c) of Theorem 6.3: sup over X of the mean over s of |mu_s(X)| for sets F with gaps on ALL scales near c0=0.
F = [-1,1] minus gaps at the scales 2^-n, n=1..Nmax, position and side random, relative size g_n.
h is explicit (6.1). c0 = 0 is a density point iff g_n -> 0."""
import numpy as np
rng = np.random.default_rng(7)

def build(gfun, Nmax=70, seed=0, sym=False):
    r = np.random.default_rng(seed)
    gaps = []
    for n in range(1, Nmax + 1):
        for side in (-1, 1):
            g = gfun(n)
            if g <= 0: continue
            lo, hi = 2.0 ** (-n), 2.0 ** (-n + 1)
            wid = g * (hi - lo)
            pos = 0.5 if sym else r.random()
            a = lo + pos * (hi - lo - wid)
            gaps.append((side * a, side * (a + wid)) if side > 0 else (side * (a + wid), side * a))
    gaps.sort()
    A = np.array([-1.0] + [g[1] for g in gaps]); B = np.array([g[0] for g in gaps] + [1.0])
    return A, B

def h(z, A, B):
    z = np.asarray(z, dtype=complex)
    s = np.zeros(z.shape, dtype=complex)
    for a, b in zip(A, B):
        s += np.log((b - z) / (a - z))
    w = np.exp(s / 2)
    return np.pi * (w - 1) / (w + 1)

def run(gfun, name, seed=1):
    A, B = build(gfun, seed=seed)
    # h*(c0): limit at very small height
    h0 = h(np.array([1e-20j]), A, B)[0]
    print(name, ' h*(0)/pi ~', np.round(h0 / np.pi, 4))
    for m in (8, 14, 20, 26, 32, 40):          # eps = 2^-m
        eps = 2.0 ** (-m); s0 = eps ** 1.5; sig = eps ** 2
        s = rng.uniform(-s0, s0, 1500)
        N = h(s + 1j * sig, A, B).imag / np.pi
        inF = np.zeros(len(s), bool)
        ok = N >= 0.25 * h0.imag / np.pi
        best = (-1.0, 0j)
        hi = h(s + 1j * sig, A, B)
        Rs = np.concatenate([[0], np.geomspace(1e-2, 1e2, 9)]); Rs = np.unique(np.concatenate([Rs, -Rs]))
        for x in Rs:
            for y in np.geomspace(1e-4, 1e2, 13):
                X = x + 1j * y
                if abs(X - 1j) < 1e-6: continue
                mu = (X + 1j) / (X - 1j) * (h(s + sig * X, A, B) - hi) / (2j * np.pi * N)
                v = np.mean(np.abs(mu) * ok) / np.mean(ok)
                if v > best[0]: best = (v, X)
        print('   eps=2^-%d  P(N ok)=%.3f   sup_X E_s|mu| = %.4f  at X=%s' % (m, ok.mean(), best[0], np.round(best[1], 4)))

if __name__ == '__main__':
    run(lambda n: 0.0, 'no gaps')
    run(lambda n: 1.0 / (n + 2), 'g_n = 1/(n+2)')
    run(lambda n: 1.0 / np.sqrt(n + 2), 'g_n = 1/sqrt(n+2)')
    run(lambda n: 0.3, 'g_n = 0.3 (0 is NOT a density point)')
