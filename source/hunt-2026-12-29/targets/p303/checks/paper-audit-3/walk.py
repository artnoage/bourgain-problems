"""Independent numerics for the elliptic fibration of a square-lattice coin (audit 3).
Written from scratch from the definitions (8.1), (8.2), (11.1); no code of the authors is used."""
import itertools
import numpy as np

SUBSETS = [I for n in range(5) for I in itertools.combinations(range(4), n)]


def haar(rng, n=4):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / abs(d))
    return q


def normdet(C):
    return C * np.exp(-1j * np.angle(np.linalg.det(C)) / 4)


def Fcoef(C):
    """coefficients F[i,j,k] of X^i Y^j w^k in XY det(1-diag(wX,1/X,wY,1/Y) C)"""
    F = np.zeros((3, 3, 3), complex)
    for I in SUBSETS:
        m = np.linalg.det(C[np.ix_(I, I)]) if I else 1.0
        s = (-1) ** len(I)
        i = 1 + (0 in I) - (1 in I)
        j = 1 + (2 in I) - (3 in I)
        k = (0 in I) + (2 in I)
        F[i, j, k] += s * m
    return F


def abc(F, w):
    G = F[:, :, 0] + F[:, :, 1] * w + F[:, :, 2] * w * w
    return G[:, 2], G[:, 1], G[:, 0]  # coefficient arrays in X (ascending) of Y^2, Y, 1


def quartic(F, w):
    a, b, c = abc(F, w)
    return np.convolve(b, b) - 4 * np.convolve(a, c)  # ascending in X


def g23(f):
    a4, a3, a2, a1, a0 = f[0], f[1] / 4, f[2] / 6, f[3] / 4, f[4]
    g2 = a0 * a4 - 4 * a1 * a3 + 3 * a2 ** 2
    g3 = a0 * a2 * a4 + 2 * a1 * a2 * a3 - a2 ** 3 - a0 * a3 ** 2 - a1 ** 2 * a4
    return g2, g3


def disc_poly(F):
    n = 32
    ws = np.exp(2j * np.pi * np.arange(n) / n)
    vals = []
    for w in ws:
        g2, g3 = g23(quartic(F, w))
        vals.append(g2 ** 3 - 27 * g3 ** 2)
    co = np.fft.fft(vals) / n
    return co  # ascending


def pC(C, z, k):
    d = np.array([np.exp(1j * k[0]), np.exp(-1j * k[0]), np.exp(1j * k[1]), np.exp(-1j * k[1])])
    return np.linalg.det(np.eye(4) - z * d[:, None] * C)


def crit(C):
    """all critical points over C^*: list of dict(w, x, y, z, real, kind)"""
    F = Fcoef(C)
    co = disc_poly(F)
    assert max(abs(co[:4])) < 1e-9 * max(abs(co)) and max(abs(co[21:])) < 1e-9 * max(abs(co)), co
    p = co[4:21]
    ws = np.roots(p[::-1])
    out = []
    for w in ws:
        # Newton polish of (X,Y,w): F=0, F_X=0, F_Y=0
        f = quartic(F, w)
        rts = np.roots(f[::-1])
        # double root: closest pair
        best = min(((abs(rts[i] - rts[j]) / (1 + abs(rts[i])), i, j) for i in range(4) for j in range(i)))
        X = (rts[best[1]] + rts[best[2]]) / 2
        a, b, c = abc(F, w)
        A = np.polyval(a[::-1], X); B = np.polyval(b[::-1], X)
        Y = -B / (2 * A)
        v = np.array([X, Y, w])
        for it in range(12):
            X, Y, W = v
            px = np.array([1, X, X * X]); py = np.array([1, Y, Y * Y]); pw = np.array([1, W, W * W])
            dx = np.array([0, 1, 2 * X]); dy = np.array([0, 1, 2 * Y]); dw = np.array([0, 1, 2 * W])
            d2 = np.array([0, 0, 2.0])
            T = lambda p, q, r: np.einsum('ijk,i,j,k', F, p, q, r)
            g = np.array([T(px, py, pw), T(dx, py, pw), T(px, dy, pw)])
            J = np.array([[T(dx, py, pw), T(px, dy, pw), T(px, py, dw)],
                          [T(d2, py, pw), T(dx, dy, pw), T(dx, py, dw)],
                          [T(dx, dy, pw), T(px, d2, pw), T(px, dy, dw)]])
            try:
                v = v - np.linalg.solve(J, g)
            except np.linalg.LinAlgError:
                break
        X, Y, W = v
        z = np.sqrt(W + 0j)
        x, y = z * X, z * Y
        real = abs(abs(W) - 1) < 1e-8 and abs(abs(x) - 1) < 1e-7 and abs(abs(y) - 1) < 1e-7
        kind = None
        if real:
            k = np.array([np.angle(x), np.angle(y)])
            h = 1e-4
            f0 = lambda a, b: pC(C, z, k + np.array([a, b]))
            p11 = (f0(h, 0) - 2 * f0(0, 0) + f0(-h, 0)) / h ** 2
            p22 = (f0(0, h) - 2 * f0(0, 0) + f0(0, -h)) / h ** 2
            p12 = (f0(h, h) - f0(h, -h) - f0(-h, h) + f0(-h, -h)) / (4 * h * h)
            pz = (pC(C, z + h * 1e-2, k) - pC(C, z - h * 1e-2, k)) / (2e-2 * h)
            H = np.array([[p11, p12], [p12, p22]]) / (1j * z * pz)  # Hessian of omega
            assert np.max(abs(H.imag)) < 1e-3 * (1 + np.max(abs(H.real))), H
            kind = 's' if np.linalg.det(H.real) < 0 else 'e'
        out.append(dict(w=W, x=x, y=y, z=z, real=real, kind=kind, res=np.max(abs(g)), gap=best[0]))
    return out


def word(C):
    cr = crit(C)
    re = sorted([c for c in cr if c['real']], key=lambda c: np.angle(c['w']))
    return ''.join(c['kind'] for c in re), re, cr


if __name__ == '__main__':
    import collections, sys
    rng = np.random.default_rng(1)
    cnt = collections.Counter(); bad = 0
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for t in range(N):
        C = normdet(haar(rng))
        try:
            w, re, cr = word(C)
        except AssertionError as e:
            bad += 1
            continue
        r = len(w)
        # canonical cyclic rotation
        rot = min(w[i:] + w[:i] for i in range(r)) if r else ''
        circ_nonreal = sum(1 for c in cr if not c['real'] and abs(abs(c['w']) - 1) < 1e-8)
        cnt[(r, rot, w.count('s') - w.count('e'))] += 1
        if circ_nonreal:
            print('nonreal on circle', circ_nonreal)
    print('bad', bad)
    for k, v in sorted(cnt.items()):
        print(k, v)
