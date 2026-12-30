"""
Item (f): sup over ALL coefficient arrays a on [N]^3 of  int |sum a_k e(k.x+|k|^2 t)|^p / |a|_2^p  (n=4),
by the monotone ascent a <- T^*(|Ta|^{p-2} Ta)/norm.   Also the same for [N]^2 (n=3), [N] (n=2).
"""
import numpy as np, scipy.fft as sf, sys, time
rng = np.random.default_rng(5)

def setup(N, d, over=3):
    k = np.arange(N) - N // 2
    K2 = sum(np.meshgrid(*([k ** 2] * d), indexing='ij'))
    K2 = K2 - K2.min()
    nt = 2 * int(K2.max()) + 1
    nx = sf.next_fast_len(over * N)
    return K2, nt, nx

def step(a, K2, nt, nx, p, d, block=16):
    N = a.shape[0]; ax = tuple(range(1, d + 1)); sl = tuple(slice(0, N) for _ in range(d))
    b = np.zeros_like(a); val = 0.0
    for i in range(0, nt, block):
        ts = np.arange(i, min(nt, i + block)) / nt
        ph = np.exp(2j * np.pi * K2[None] * ts.reshape((-1,) + (1,) * d))
        A = np.zeros((len(ts),) + (nx,) * d, complex)
        A[(slice(None),) + sl] = a[None] * ph
        F = sf.ifftn(A, axes=ax, workers=8) * nx ** d
        m = np.abs(F)
        val += np.sum(m ** p)
        G = m ** (p - 2) * F
        B = sf.fftn(G, axes=ax, workers=8)[(slice(None),) + sl] / nx ** d
        b += np.sum(B * ph.conj(), axis=0)
    val /= nt * nx ** d
    return val, b / nt

def ascend(a, N, d, p, iters, tol=1e-5):
    K2, nt, nx = setup(N, d)
    a = a / np.linalg.norm(a); hist = []
    for it in range(iters):
        v, b = step(a, K2, nt, nx, p, d)
        hist.append(v)
        a = b / np.linalg.norm(b)
        if it > 3 and hist[-1] - hist[-2] < tol * hist[-1]: break
    return hist, a

def starts(N, d):
    g = np.stack(np.meshgrid(*([np.arange(N) - (N - 1) / 2] * d), indexing='ij'), -1)
    r = np.linalg.norm(g, axis=-1)
    yield 'flat', np.ones((N,) * d)
    yield 'gauss', np.exp(-r ** 2 / (N / 3.0) ** 2)
    yield 'random complex', rng.normal(size=(N,) * d) + 1j * rng.normal(size=(N,) * d)
    yield 'random sparse', (rng.random((N,) * d) < 0.15) * np.exp(2j * np.pi * rng.random((N,) * d))
    if d >= 2:
        yield 'hyperplane', (np.abs(g[..., 0] - 0.5) < 0.6).astype(float) + 1e-3 * rng.normal(size=(N,) * d)
        yield 'oblique plane', (np.abs(g @ np.ones(d)) < 0.9).astype(float) + 1e-3 * rng.normal(size=(N,) * d)

if __name__ == '__main__':
    t0 = time.time()
    for d, Ns in ((1, (8, 16, 32, 64)), (2, (4, 8, 16, 32)), (3, (4, 8, 16))):
        for p in ((2.9, 3.0, 3.2) if d == 3 else (3.0, 3.5, 3.8) if d == 2 else (3.0, 5.0, 5.7)):
            for N in Ns:
                it = 60 if N <= 8 or d <= 2 else 12
                res = []
                for name, a in starts(N, d):
                    if d == 3 and N == 16 and name in ('random sparse', 'random complex'): continue
                    h, _ = ascend(a.astype(complex), N, d, p, it)
                    res.append('%s %.3f->%.3f' % (name, h[0], h[-1]))
                print('n=%d p=%.2f N=%2d : ' % (d + 1, p, N), ' | '.join(res), ' [%ds]' % (time.time() - t0), flush=True)
