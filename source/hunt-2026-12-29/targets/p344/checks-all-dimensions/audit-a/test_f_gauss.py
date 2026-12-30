"""
Item (f): the near-maximisers found by the ascent are gaussian-like.  Gaussian weights have product structure, so large N is cheap:
   R = int ( int |sum_k g(k) e(kx+k^2 t)|^p dx )^d dt / (sum g^2)^{dp/2},   g(k)=exp(-k^2/(2 sigma^2)),   d = n-1.
"""
import numpy as np, scipy.fft as sf
def R(sigma, ds_ps):
    K = int(np.ceil(5 * sigma)); k = np.arange(-K, K + 1); g = np.exp(-k ** 2 / (2 * sigma ** 2)); g2 = np.sum(g ** 2)
    nx = sf.next_fast_len(int(3.2 * K) + 8); kc = int(np.ceil(3.3 * sigma))
    nt = 2 * (4 * kc ** 2) + 1                     # int over [0,1); symmetric t -> -t gives the half range
    ps = sorted({p for d, p in ds_ps}); A = {p: [] for p in ps}; half = nt // 2 + 1
    for i in range(0, half, 2048):
        t = np.arange(i, min(half, i + 2048)) / nt
        c = np.zeros((len(t), nx), complex); c[:, k % nx] = g * np.exp(2j * np.pi * ((np.outer(np.arange(i, min(half, i + 2048)), k ** 2) % nt) / nt))
        m = np.abs(sf.ifft(c, axis=1, workers=4) * nx)
        for p in ps: A[p].append(np.mean(m ** p, axis=1))
    w = np.full(half, 2.0); w[0] = 1.0
    return {(d, p): float(np.sum(w * np.concatenate(A[p]) ** d) / nt / g2 ** (d * p / 2)) for d, p in ds_ps}
cases = [(3, p) for p in (2.5, 2.9, 3.0, 3.2, 10 / 3, 3.5)] + [(2, p) for p in (3.0, 3.5, 3.8, 4.0)]
print('gaussian weights exp(-k^2/(2 sigma^2)); columns (n,p):', ' '.join('(%d,%.3f)' % (d + 1, p) for d, p in cases))
for s in (0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64):
    r = R(s, cases)
    print('sigma=%5.1f : ' % s + ' '.join('%8.3f' % r[c] for c in cases), flush=True)
