"""Independent test of (10.5), (10.6), Lemma 10.2 and Lemma 10.3 (auditor C).

For a real trigonometric polynomial v, a phase x0, a real polynomial ehat(t) and a disc D(c,rp):
 * all determinants P_[a,b](x0+t, ehat(t)) by the three-term recurrence, mp precision;
 * check of the two determinant identities on the circle;
 * p, p1 by the argument principle;
 * Hankel form of m = N/Q on polynomials of degree < P, eigenvalues with respect to the coefficient norm;
 * signature against the change of the number of eigenvalues of the half box below ehat(t);
 * the smallest C20 for which Lemma 10.2 is true in the example, with h read off from |tau|=1 and |tau|<=2.
"""
import sys
import mpmath as mp
import numpy as np

mp.mp.dps = 110


class Model:
    def __init__(self, coeffs, om):
        # v(z) = sum_k 2*lam_k*cos(2 pi k z + ph_k)
        self.co = [(k, mp.mpf(l), mp.mpf(ph)) for (k, l, ph) in coeffs]
        self.om = om

    def v(self, z):
        return mp.fsum([2 * l * mp.cos(2 * mp.pi * k * z + ph) for (k, l, ph) in self.co])

    def lyap(self, e, n=4000, nx=8):
        """crude Lyapunov exponent for real e (double precision)"""
        s = 0.0
        for i in range(nx):
            x = (i + 0.37) / nx
            a = np.array([1.0, 0.0])
            tot = 0.0
            for j in range(n):
                vv = float(self.v(x + j * self.om))
                a = np.array([(float(e) - vv) * a[0] - a[1], a[0]])
                nn = np.hypot(a[0], a[1])
                tot += np.log(nn)
                a = a / nn
            s += tot / n
        return s / nx


def dets(vals, e):
    """vals: list of v at sites a..b.  returns list D[j] = det of first j sites, j=0..len"""
    D = [mp.mpc(1)]
    pm, p = mp.mpc(0), mp.mpc(1)
    for vv in vals:
        pm, p = p, (e - vv) * p - pm
        D.append(p)
    return D


def quantities(M, z, e, K, q):
    """left and right data at one point"""
    vL = [M.v(z - j * M.om) for j in range(1, K + 1)]  # sites -1,-2,...,-K
    vR = [M.v(z + j * M.om) for j in range(1, K + 1)]
    v0 = M.v(z)
    out = []
    for vals in (vL, vR):
        # write site distance d=1..K from 0
        D1 = dets(vals, e)          # D1[j] = det sites 1..j
        D2 = dets(vals[1:], e)      # D2[j] = det sites 2..j+1
        Q = D1[K]
        N = D2[K - 1]
        B = D1[q]
        Y = D2[q - 1]
        X = dets(vals[q + 1:], e)[-1]   # sites q+2..K
        out.append((Q, N, B, Y, X))
    # full box [-K,K]
    full = dets(list(reversed(vL)) + [v0] + vR, e)[-1]
    return out, v0, full


def winding(f):
    s = mp.mpf(0)
    n = len(f)
    for i in range(n):
        s += mp.arg(f[(i + 1) % n] / f[i])
    return int(mp.nint(s / (2 * mp.pi)))


def count(M, x, e, K, side):
    d = np.array([float(M.v(x + side * j * M.om)) for j in range(1, K + 1)])
    h = np.diag(d) + np.diag(np.ones(K - 1), 1) + np.diag(np.ones(K - 1), -1)
    ev = np.linalg.eigvalsh(h)
    gap = np.min(np.abs(ev - float(e)))
    return int(np.sum(ev < float(e))), gap


def run(name, M, K, q, x0, c, rp, ecoef, n=1200, verbose=True):
    x0, c, rp = mp.mpf(x0), mp.mpf(c), mp.mpf(rp)
    ecoef = [mp.mpf(a) for a in ecoef]

    def ehat(t):
        s = mp.mpf(0)
        for a in reversed(ecoef):
            s = s * (t - c) + a
        return s

    L4 = mp.mpf(M.lyap(ehat(c)))
    th = [mp.expjpi(2 * (mp.mpf(k) + mp.mpf(1) / 2) / n) for k in range(n)]
    data = []
    err5 = err6 = mp.mpf(0)
    for w in th:
        t = c + rp * w
        e = ehat(t)
        (dl, dr), v0, full = quantities(M, x0 + t, e, K, q)
        data.append((dl, dr))
        for (Q, N, B, Y, X) in (dl, dr):
            err6 = max(err6, abs(N * B - Q * Y - X) / abs(X))
        lhs = full
        rhs = (e - v0) * dl[0] * dr[0] - dl[1] * dr[0] - dl[0] * dr[1]
        err5 = max(err5, abs(lhs - rhs) / abs(dl[0] * dr[0]))
    # upper bounds on |tau|=2 (maximum principle)
    n2 = 240
    up = []
    for k in range(n2):
        t = c + 2 * rp * mp.expjpi(2 * mp.mpf(k) / n2)
        (dl, dr), v0, full = quantities(M, x0 + t, ehat(t), K, q)
        up.append((dl, dr))
    print("== %s  K=%d q=%d L4=%s  err(10.5)=%s err(10.6)=%s" % (name, K, q, mp.nstr(L4, 5), mp.nstr(err5, 3), mp.nstr(err6, 3)))
    res = []
    for side, lab in ((0, 'L'), (1, 'R')):
        Q = [d[side][0] for d in data]
        N = [d[side][1] for d in data]
        X = [d[side][4] for d in data]
        aQ, aB, aX = K * L4, q * L4, (K - q - 1) * L4
        h = mp.mpf(1)
        h = max(h, max(mp.log(abs(u[side][0])) for u in up) - aQ, max(mp.log(abs(u[side][2])) for u in up) - aB,
                max(mp.log(abs(u[side][4])) for u in up) - aX,
                aQ - min(mp.log(abs(f)) for f in Q), aX - min(mp.log(abs(f)) for f in X))
        p, p1 = winding(Q), winding(X)
        h = max(h, p, p1)
        P = p + 2
        m = [N[i] / Q[i] for i in range(n)]
        mom = []
        for k in range(2 * P - 1):
            s = mp.fsum([th[i] ** (k + 1) * m[i] for i in range(n)]) / n
            mom.append(s.real)
        H = mp.matrix(P, P)
        for i in range(P):
            for j in range(P):
                H[i, j] = mom[i + j]
        w = mp.eigsy(H, eigvals_only=True)
        w = sorted([w[i] for i in range(P)], key=lambda x: -abs(x))
        sg = sum(1 if x > 0 else -1 for x in w[:p])
        sd = -1 if side == 0 else 1
        n1, g1 = count(M, x0 + c + rp, ehat(c + rp), K, sd)
        n0, g0 = count(M, x0 + c - rp, ehat(c - rp), K, sd)
        # C20 needed: (p-p1)-th eigenvalue
        need = None
        if p - p1 > 0:
            need = (-(aQ + aB - aX) - mp.log(abs(w[p - p1 - 1]))) / h
        print("  %s: p=%d p1=%d h=%s sig=%d dcount=%d %s (min gap at ends %.1e) logs of |eig|: %s | rank drop: %s | C20 needed: %s" % (
            lab, p, p1, mp.nstr(h, 4), sg, n1 - n0, 'OK' if sg == n1 - n0 else '*** MISMATCH ***', min(g0, g1),
            [mp.nstr(mp.log(abs(x)), 4) for x in w[:p]], [mp.nstr(mp.log(abs(x)), 4) if x != 0 else '-inf' for x in w[p:]],
            mp.nstr(need, 4) if need is not None else 'none'))
        res.append((p, p1, sg, n1 - n0))
    return res


if __name__ == '__main__':
    gold = (mp.sqrt(5) - 1) / 2
    sq2 = mp.sqrt(2) - 1
    amo = Model([(1, '1.6', 0)], gold)
    two = Model([(2, '1.7', 0), (1, '0.4', '0.7')], gold)      # acceleration two in the bulk
    two2 = Model([(1, '1.2', 0), (2, '1.2', '1.1'), (3, '0.3', '2.0')], sq2)
    ok = True
    tests = [
        ('AMO linear', amo, 36, 26, '0.123', '0.2', '0.03', ['0.4', '3']),
        ('AMO quadratic', amo, 36, 26, '0.323', '0.1', '0.05', ['-0.3', '0.5', '40']),
        ('acc2 linear', two, 32, 24, '0.123', '0.2', '0.03', ['0.4', '3']),
        ('acc2 constant energy', two, 32, 24, '0.423', '0.05', '0.03', ['0.9']),
        ('acc2 quadratic', two, 32, 24, '0.223', '0.11', '0.03', ['-1.1', '-2', '60']),
        ('3 harmonics cubic', two2, 30, 22, '0.7', '0.03', '0.03', ['0.2', '4', '10', '-300']),
        ('3 harmonics linear', two2, 30, 22, '0.31', '0.07', '0.04', ['-1.3', '-6']),
    ]
    for (nm, M, K, q, x0, c, rp, ec) in tests:
        r = run(nm, M, K, q, x0, c, rp, ec)
        for (p, p1, sg, dc) in r:
            ok = ok and sg == dc
    print("ALL SIGNATURES AGREE:", ok)
