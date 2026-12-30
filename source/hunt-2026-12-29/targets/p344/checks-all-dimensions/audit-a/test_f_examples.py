"""
Item (f): examples for Theorem 1, n=4, p close to 3 (exponential sums on T^3 x T).
R_p(Lambda,a) = int |sum a_k e(k.x+|k|^2 t)|^p / (sum|a_k|^2)^{p/2}
"""
import numpy as np, time, sys
rng = np.random.default_rng(1)
ps = [2.5, 2.9, 3.0, 3.2, 10/3, 3.5]

def slices(Lam, a, ts, nx):
    """|f(x,t)| on an x-grid, for t in ts; Lam integer array (1D)"""
    out = np.zeros((len(ts), nx), complex)
    np.add.at(out.T, Lam % nx, (a[None, :] * np.exp(2j * np.pi * np.outer(ts, Lam.astype(float) ** 2 % 1e18))).T)
    return np.abs(np.fft.ifft(out, axis=1) * nx)

def gvals(Lam, a, ps, nt=None, nx=None, mc=None, chunk=4096):
    """g_p(t)=int |f(x,t)|^p dx for t on a grid (or random sample)"""
    N = Lam.max() - Lam.min() + 1
    nx = nx or int(2 ** np.ceil(np.log2(4 * N)))
    if mc is None:
        nt = nt or int(4 * N * N)
        ts = (np.arange(nt) + 0.5) / nt
    else:
        ts = rng.random(mc)
    res = np.zeros((len(ps), len(ts)))
    for i in range(0, len(ts), chunk):
        A = slices(Lam - Lam.min(), a, ts[i:i + chunk], nx)
        for j, p in enumerate(ps):
            res[j, i:i + chunk] = np.mean(A ** p, axis=1)
    return res

def report(name, Lam, a=None, mc=None):
    a = np.ones(len(Lam)) if a is None else a
    g = gvals(Lam, a, ps, mc=mc); s = np.sum(np.abs(a) ** 2)
    r3 = [np.mean(g[j] ** 3) / s ** (1.5 * p) for j, p in enumerate(ps)]
    r2 = [np.mean(g[j] ** 2) / s ** (1.0 * p) for j, p in enumerate(ps)]
    r1 = [np.mean(g[j]) / s ** (0.5 * p) for j, p in enumerate(ps)]
    print('%-34s |L|=%4d  cube(n=4): %s | plane(n=3): %s | line(n=2): %s' % (name, len(Lam),
          ' '.join('%7.3f' % x for x in r3), ' '.join('%6.3f' % x for x in r2), ' '.join('%6.3f' % x for x in r1)), flush=True)

if __name__ == '__main__':
    print('p =', ['%.3f' % p for p in ps])
    print('--- intervals [N] (full lattice [N]^3, plane [N]^2, progression [N])')
    for N in (4, 8, 16, 32, 64, 128, 256):
        report('interval N=%d' % N, np.arange(N))
    print('--- squares, cubes')
    for M in (8, 16, 32, 64):
        report('squares', np.arange(1, M + 1) ** 2, mc=20000)
    print('--- lacunary')
    for M in (6, 9, 12):
        report('2^j', 2 ** np.arange(M), mc=20000)
    print('--- Cantor sets')
    for base, digits in ((3, (0, 1)), (3, (0, 2)), (4, (0, 1)), (5, (0, 1, 2)), (8, (0, 1, 2, 3)), (16, tuple(range(8)))):
        S = np.array([0]); J = 0
        while len(S) * len(digits) <= 300 and base ** (J + 1) <= 6000:
            S = (S[:, None] + base ** J * np.array(digits)[None]).ravel(); J += 1
            if J >= 2: report('Cantor base %d digits %d depth %d' % (base, len(digits), J), np.sort(S), mc=20000)
    print('--- random subsets of [256]')
    for M in (16, 64, 128):
        report('random subset', np.sort(rng.choice(256, M, replace=False)), mc=20000)
