"""(1) max coefficient of N^t as |X| grows (uniformity in |X|), X quasi-independent modulo Gamma_1 but in general NOT independent.
(2) negative control: X with one relation modulo Gamma_1.
(3) structured fibres a_i, b_i, a_i+b_i, a_i-b_i ... with small overlaps; |X| up to 9, d = 5..8, Gamma_1 = Z_2^{2d}.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(11)
def psi(u): return u / np.maximum(1.0, np.abs(u))

def qi(ys, M):
    r = len(ys)
    return not any(any(n) and sum(a * b for a, b in zip(n, ys)) % M == 0 for n in itertools.product((-1, 0, 1), repeat=r))

def coefs(f, ys, M, t):
    """f: array (r, size1) of values psi(S_x) on the dual of Gamma_1, flattened group array shape 'shape'"""
    r = len(ys); shape = f.shape[1:]
    N = np.ones(shape + (M,))
    pts = np.arange(M)
    for x in range(r):
        a = (t[x] * f[x])[..., None] * np.exp(2j * np.pi * ys[x] * pts / M)
        N = N * (1 + 0.5 * a.real)
    c = np.fft.fftn(N) / N.size
    return N, c

def mult(ys, M):
    m = np.zeros(M); m[0] = 1.0
    for y in ys:
        m = m + 0.5 * np.roll(m, y) + 0.5 * np.roll(m, -y)
    return m

print('--- (1) uniformity in |X| : Gamma_1 = Z_2^8, Gamma_2 = Z_M, random free fibres, random phases')
n1 = 8; d = 6
for M, r in ((8, 1), (8, 2), (8, 3), (16, 4), (32, 5), (64, 6), (128, 7), (256, 8), (512, 9)):
    ys = None
    for tries in range(4000):
        c = sorted(rng.choice(np.arange(1, M), size=r, replace=False).tolist())
        if qi(c, M): ys = c; break
    if ys is None: ys = [2 ** j for j in range(r)]
    assert qi(ys, M)
    f = []
    grid = np.array(list(itertools.product((0, 1), repeat=n1)))
    for x in range(r):
        while True:                      # d independent vectors of F_2^8
            H = rng.integers(0, 2, size=(d, n1))
            v = {0}
            ok = True
            for h in H:
                a = int(''.join(map(str, h)), 2)
                if a in v: ok = False; break
                v |= {w ^ a for w in v}
            if ok: break
        eps = np.exp(2j * np.pi * rng.random(d))
        S = ((-1.0) ** (grid @ H.T)) @ eps / math.sqrt(d)
        f.append(psi(S).reshape((2,) * n1))
    f = np.array(f)
    best = 0
    for tr in range(3):
        t = np.exp(2j * np.pi * rng.random(r))
        N, c = coefs(f, ys, M, t)
        a = np.abs(c); z = (0,) * a.ndim; tot = a[z]; a[z] = 0; best = max(best, a.max())
    m = mult(ys, M)
    print(f"|X|={r} M={M} X={ys}: max coefficient {best:.4f}, int N = {tot:.12f}, max over chi of (0.2)-sum: {m.max():.6f}, chi!=0: {m[1:].max():.6f}")

print('--- (2) negative control: relation y_3 = y_1 + y_2 modulo Gamma_1, equal real fibres of one element (psi(S) = S)')
ys = [1, 2, 3]; M = 16
f = np.ones((3, 2), complex)
N, c = coefs(f, ys, M, np.ones(3))
print('int N =', c[0, 0].real, ' (0.2)-sum at 0:', mult(ys, M)[0])

print('--- (3) structured fibres with small overlap, Gamma_2 = F_2^r')
def structured(d):
    n = 2 * d
    E = np.eye(n, dtype=int)
    A = E[:d]; B = E[d:]
    fam = [A, B]
    for sh in range(1, d):
        fam.append((A + np.roll(B, sh, axis=0)) % 2)
        if len(fam) >= 5: break
    fam.append((A + np.roll(A, 1, axis=0)) % 2)[:0] if False else None
    fam.append(np.array([(A[i] + B[i]) % 2 for i in range(d)]))
    return fam
def rank2(H):
    v = {0}
    for h in H:
        a = int(''.join(map(str, h)), 2)
        if a in v: return False
        v |= {w ^ a for w in v}
    return True
for d in (4, 5, 6, 7):
    n = 2 * d
    fam = [H for H in structured(d) if rank2(H)]
    grid = np.array(list(itertools.product((0, 1), repeat=n)), dtype=np.int8)
    for r in range(1, len(fam) + 1):
        if (2 ** n) * 2 ** r > 2 ** 21: break
        f = []
        for H in fam[:r]:
            S = ((-1.0) ** (grid @ H.T.astype(np.int8))) @ np.exp(2j * np.pi * rng.random(d)) / math.sqrt(d)
            f.append(psi(S))
        N = np.ones((2,) * n + (2,) * r)
        t = np.exp(2j * np.pi * rng.random(r))
        for x in range(r):
            y = np.array([1.0, -1.0]).reshape((1,) * n + tuple(2 if j == x else 1 for j in range(r)))
            N = N * (1 + 0.5 * (t[x] * f[x]).real.reshape((2,) * n + (1,) * r) * y)
        c = np.abs(np.fft.fftn(N)) / N.size
        c0 = c.flat[0]; c.flat[0] = 0
        # maximum by |I_0|
        by = {}
        for I in itertools.product((0, 1), repeat=r):
            by[sum(I)] = max(by.get(sum(I), 0), c[(slice(None),) * n + I].max())
        print(f"d={d} |X|={r}: int N={c0:.10f} max={c.max():.4f}; by |I_0|: " + ' '.join(f"{k}:{v:.4f}" for k, v in sorted(by.items())))
