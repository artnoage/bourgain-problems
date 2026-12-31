"""Sanity test of the Theorem (audit e): eigenvalues of R for random coins C = (H-i)(H+i)^{-1}, H Hermitian with random entries (multiples of 1/16).
R = 2 R_* - 1, R_* = (1/2pi) int_{R/pi Z} N^*N ds, computed twice with different resolutions.
All critical points are searched in double precision (vectorised Newton from a 64x64 grid on all four bands), then polished with 400 bits;
check of completeness: number of extrema = number of saddles (Euler characteristic of the torus), at least 8 critical points mod iota.
Numerical, no proof."""
import sys, time, itertools, math
import numpy as np
from fractions import Fraction
from flint import acb, arb, acb_mat, ctx
import endtoend as E

ctx.prec = 400


def coin(rng):
    X = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    H = [[None] * 4 for _ in range(4)]
    f = lambda q: arb(q.numerator) / q.denominator
    for i in range(4):
        for j in range(i, 4):
            a, b = Fraction(round(X[i, j].real * 16), 16), Fraction(round(X[i, j].imag * 16), 16)
            if i == j:
                b = Fraction(0)
            H[i][j] = acb(f(a), f(b))
            H[j][i] = acb(f(a), -f(b))
    I = acb_mat([[acb(1 if i == j else 0) for j in range(4)] for i in range(4)])
    Hm = acb_mat(H)
    return E.midm((Hm - I * acb(0, 1)) * (Hm + I * acb(0, 1)).inv())


def num(R):
    return np.array([[complex(R[i, j]) for j in range(4)] for i in range(4)]) * 2 - np.eye(4)


def crit_double(w, ng=64):
    """critical points (k1,k2,s) mod iota in double precision, with sign of det H"""
    C = np.array([[complex(e) for e in r] for r in w.C])
    sub = [(k, a, b, complex(D)) for k, a, b, D, _ in w.sub]
    K, Aa, Bb, Dd = (np.array(x) for x in zip(*sub))
    g = np.arange(ng) * 2 * np.pi / ng + 0.0123
    k1, k2 = (x.ravel() for x in np.meshgrid(g, g, indexing="ij"))
    D = np.stack([np.exp(1j * k1), np.exp(-1j * k1), np.exp(1j * k2), np.exp(-1j * k2)], -1)
    lam, U = np.linalg.eig(D[:, :, None] * C)
    U = U / np.linalg.norm(U, axis=1, keepdims=True)
    P = abs(U) ** 2
    g1, g2 = P[:, 0] - P[:, 1], P[:, 2] - P[:, 3]
    sel = np.hypot(g1, g2) < 0.6
    X = np.stack([np.repeat(k1[:, None], 4, 1)[sel], np.repeat(k2[:, None], 4, 1)[sel], -np.angle(lam)[sel]], -1).astype(complex)
    fa = np.stack([np.ones(16), Aa, Bb])
    ga = np.stack([Aa, Bb, K])
    for _ in range(40):
        e = np.exp(1j * (X[:, :1] * Aa + X[:, 1:2] * Bb + X[:, 2:] * K)) * Dd
        v = np.einsum("nm,im->ni", e, fa)
        J = 1j * np.einsum("nm,im,jm->nij", e, fa, ga)
        good = abs(np.linalg.det(J)) > 1e-12
        X, v, J = X[good], v[good], J[good]
        dx = np.linalg.solve(J, v[..., None])[..., 0]
        nn = np.linalg.norm(dx, axis=1, keepdims=True)
        dx = dx * np.minimum(1, 0.3 / np.maximum(nn, 1e-300))
        X = X - dx
        X = X[abs(X.imag).max(1) < 3]
    e = np.exp(1j * (X[:, :1] * Aa + X[:, 1:2] * Bb + X[:, 2:] * K)) * Dd
    v = np.einsum("nm,im->ni", e, fa)
    ok = (abs(v).max(1) < 1e-11) & (abs(X.imag).max(1) < 1e-8)
    X, e = X[ok].real, e[ok]
    fs = 1j * (e * K).sum(1)
    h = lambda p, q: -(-(e * p * q).sum(1)) / fs
    detH = (h(Aa, Aa) * h(Bb, Bb) - h(Aa, Bb) ** 2).real
    out = []
    for x, d in zip(X, detH):
        n = math.floor(x[2] / math.pi)
        y = np.array([(x[0] + n * math.pi) % (2 * math.pi), (x[1] + n * math.pi) % (2 * math.pi), x[2] - n * math.pi])
        if all(max(min(abs(y[i] - z[i]), 2 * math.pi - abs(y[i] - z[i])) for i in (0, 1)) > 1e-6 or min(abs(y[2] - z[2]), math.pi - abs(y[2] - z[2])) > 1e-6 for z, _ in out):
            # near s = 0 or pi the reduction mod iota can give both representatives
            y2 = np.array([(y[0] + math.pi) % (2 * math.pi), (y[1] + math.pi) % (2 * math.pi), y[2]])
            if min(y[2], math.pi - y[2]) < 1e-6 and any(max(min(abs(y2[i] - z[i]), 2 * math.pi - abs(y2[i] - z[i])) for i in (0, 1)) < 1e-6 for z, _ in out):
                continue
            out.append((y, d))
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    rng = np.random.default_rng(303)
    gaps = []
    for m in range(n):
        C = coin(rng)
        t0 = time.time()
        cd = crit_double(E.W(C))
        ns_, ne_ = sum(d < 0 for _, d in cd), sum(d > 0 for _, d in cd)
        ex = [tuple(acb(float(q)) for q in y) for y, _ in cd]
        R1, c1 = E.Rstar(C, ex, nq=10, ns=10, verbose=False)
        R2, c2 = E.Rstar(C, ex, nq=16, ns=16, verbose=False)
        R1, R2 = num(R1), num(R2)
        ev = np.linalg.eigvalsh(R2)
        es = sorted(float(s) for s, _ in c2)
        de = min(min(np.diff(es)), es[0] + math.pi - es[-1])
        gaps.append((min(np.diff(ev)), m, abs(R1 - R2).max()))
        print("%2d  extrema %2d saddles %2d (used %2d, least distance of energies %.1e)  eigenvalues %s  min gap %.5f  two resolutions differ by %.1e  (%.0f s)" % (
            m, ne_, ns_, len(c2), de, np.round(ev, 6), min(np.diff(ev)), abs(R1 - R2).max(), time.time() - t0), "" if ne_ == ns_ and ne_ + ns_ == len(c2) >= 8 else "INCOMPLETE")
        sys.stdout.flush()
    gaps.sort()
    print("coins: %d; smallest gap %.5f (coin %d); largest difference of the two resolutions %.1e; smallest gap/difference %.1e" % (
        len(gaps), gaps[0][0], gaps[0][1], max(g[2] for g in gaps), min(g[0] / g[2] for g in gaps)))
