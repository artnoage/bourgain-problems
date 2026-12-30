"""The reduced truncated Hamiltonian (4.9)/(4.10) of the note in its true geometry (vectors k_i, Y_a, J^0, truncation), with
mu, eps0 and the lock strength as free parameters.  Random pointwise tests of (4.12), Lemma 4.3(a),(c),(d), the subsolution of
Lemma 4.4 and inequality (4.17) of Lemma 4.5."""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(1)
R = 1 / 16
Een = R * R / 2


def polymul(a, b):
    return np.convolve(a, b)


CUBE = np.array([-1, 3, -3, 1])


class Model:
    def __init__(s, B, m, mu, eps0, lock):
        s.B, s.m, s.mu, s.eps0, s.lock = B, m, mu, eps0, lock
        N = 5 * m + 5
        s.kap = float(B) ** (-m)
        LOCK = np.convolve(CUBE, np.array([-1, 0, 0, 0, 0, B]))
        s.k = np.zeros((5 * m - 3, N))
        for i in range(5 * m - 3):
            s.k[i, i:i + 9] = LOCK
        s.Y = np.zeros((2, N))
        for a in (0, 1):
            s.Y[a, 5 * m + a:5 * m + a + 4] = CUBE
        s.J0 = np.array([float(B) ** (-(n // 5)) for n in range(N)])
        y1, y2 = np.array([-1, 3, -3, 1, 0.]), np.array([0, -1, 3, -3, 1.])
        E = lambda y: np.array([float(B) ** (-(n // 5)) * y[n % 5] for n in range(N)])
        s.UB = np.linalg.qr(np.stack([E(y1), E(y2)], 1))[0]  # orthonormal basis of U
        s.VB = np.linalg.qr(s.k.T)[0]
        s.nv = s.VB.shape[1]
        # coordinates: P=(cV (nv), cU (2), varpi), x=(qV, xU, q); chain part = VB cV + UB cU
        s.C = np.concatenate([s.VB, s.UB], 1)
        s.absk = np.abs(s.k)
        s.absY = np.abs(s.Y)
        # normalisation of the locks: w_i = lock * prod (J/Jref)^|k| (so that they are not absurdly small for this test)
        s.logref = s.absk @ np.log(s.J0)

    # truncation Upsilon: smooth, = r on [1/2,2], range in [1/4,4]
    @staticmethod
    def ups(r):
        out = np.array(r, float)
        hi = r > 2
        out[hi] = 2 + 2 * np.tanh((r[hi] - 2) / 2)
        lo = r < .5
        out[lo] = .5 - .25 * np.tanh((.5 - r[lo]) / .25)
        return out

    def parts(s, c, varpi, x):
        """c: chain coordinates of p in the basis C; x=(chain coords of Q+X, q)"""
        J = s.J0 * s.ups(1 + (s.C @ c) / s.J0)
        jp = s.ups(np.array([1 - varpi, 1 + 3 * varpi, 1 - 3 * varpi, 1 + varpi]))
        mP = jp[0] * jp[1] ** 3 * jp[2] ** 3 * jp[3]
        A = np.exp(s.absY @ np.log(J / s.kap))
        w = s.lock * np.exp(s.absk @ np.log(J) - s.logref)
        y = s.C @ x[:-1]
        psi = s.Y @ y
        WP = s.mu * mP * (1 + s.eps0 * (A * np.cos(2 * psi)).sum()) * np.sin(x[-1]) ** 2
        WL = (w * np.sin(s.k @ y) ** 2).sum()
        return WP, WL, A, w, mP, psi

    def W(s, P, x):
        WP, WL, *_ = s.parts(P[:-1], P[-1], x)
        return WP + WL

    def H(s, P, x):
        return 0.5 * (P[:-1] @ P[:-1]) + 10 * P[-1] ** 2 - s.W(P, x)

    def dW(s, P, x, only=None, h=1e-6):
        """gradient in P (in the pairing coordinates) by central differences"""
        g = np.zeros(len(P))
        for i in range(len(P)):
            hh = h if i == len(P) - 1 else h * s.kap
            a = P.copy(); a[i] += hh
            b = P.copy(); b[i] -= hh
            if only is None:
                g[i] = (s.W(a, x) - s.W(b, x)) / (2 * hh)
            else:
                g[i] = (only(a) - only(b)) / (2 * hh)
        return g

    def L(s, x, v, potential=None, it=60):
        """max p.v over {H<=E}: fixed point  p = t*Minv v + Minv dW(p), Minv=diag(1,..,1,1/20)"""
        Mi = np.ones(len(v)); Mi[-1] = 1 / 20
        pot = (lambda P: s.W(P, x)) if potential is None else potential
        P = np.zeros(len(v))
        for k in range(it):
            Wv = pot(P)
            g = s.dW(P, x, only=pot)
            # p = Mi*(t v + g), t>0 with H=E  (W frozen)
            a = 0.5 * (Mi * v * v).sum(); b = (Mi * v * g).sum(); c = 0.5 * (Mi * g * g).sum() - Wv - Een
            t = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
            Pn = Mi * (t * v + g)
            if np.abs(Pn - P).max() < 1e-15:
                P = Pn
                break
            P = Pn
        return P @ v, P


def tests(B, m, mu, eps0, lock, ntest=400):
    M = Model(B, m, mu, eps0, lock)
    d = M.nv + 3
    r1 = np.pi / (16 * (B + 1))
    lam_min = np.linalg.eigvalsh(M.k @ M.k.T)[0]
    cst2 = lock * 4.0 ** (-8 * (B + 1)) * 4 / np.pi ** 2 * lam_min  # c_*^2 of (4.11) in this normalisation
    low = {'a': np.inf, 'c': np.inf}
    up = {'d': -np.inf}
    sub = -np.inf
    l412 = [np.inf, -np.inf]
    nan = [0, 0]
    for n in range(ntest):
        big = n % 2
        Qv = rng.normal(size=M.nv); Qv *= (rng.uniform(0, 6) if big else rng.uniform(0, r1)) / np.linalg.norm(Qv)
        X = rng.normal(size=2) * rng.uniform(0, 3) / M.kap
        q = rng.uniform(-4, 4)
        x = np.concatenate([Qv, X, [q]])
        v = rng.normal(size=d); v[-1] *= 10.0 ** rng.uniform(-3, 2); v[:M.nv] *= 10.0 ** rng.uniform(-3, 1)
        nv_ = np.sqrt(v[:-1] @ v[:-1] + v[-1] ** 2 / 20)
        Lx, P = M.L(x, v)
        if not np.isfinite(Lx):
            nan[0] += 1
            continue
        l412[0] = min(l412[0], Lx / (R * nv_)); l412[1] = max(l412[1], Lx / (R * nv_))
        e = rng.normal(size=2); e /= np.linalg.norm(e)
        s2 = np.sin(q) ** 2
        vo = np.linalg.norm(v[:-1])
        # (a) first part, any Q
        low['a'] = min(low['a'], (Lx - R * (e @ v[M.nv:M.nv + 2])) / (mu * s2 * nv_))
        # L0
        v0 = v.copy(); v0[-1] = 0
        pot = lambda P: M.parts(P[:-1], P[-1], x)[1]
        L0, P0 = M.L(x, v0, potential=pot)
        low['c'] = min(low['c'], (Lx - L0) / (mu * s2 * vo))
        up['d'] = max(up['d'], (Lx - L0) / (mu * s2 * vo + v[-1] ** 2 / vo))
        # Lemma 4.4: the momentum of the subsolution lies in D_x (f = -4), any Q
        cst = np.sqrt(cst2)
        for sg in (1, -1):
            for sg2 in (1, -1):
                fv = brentq(lambda u: 10 * u * u - mu * (1 - u * u) * (1 - 9 * u * u) ** 3 * (1 - 4 * eps0) * s2, 0, 1 / 6)
                gC = cst * Qv if np.linalg.norm(Qv) < r1 else 0 * Qv
                p = np.concatenate([sg2 * gC, R * e, [sg * fv]])
                sub = max(sub, (M.H(p, x) - Een) / mu)
    print(f"B={B} m={m} mu={mu} eps0={eps0} lock={lock}: (4.12) L/(R|v|) in [{l412[0]:.6f},{l412[1]:.4f}]; "
          f"4.3(a) min ratio {low['a']:.4f}; 4.3(c) min ratio {low['c']:.4f}; 4.3(d) max ratio {up['d']:.3f}; "
          f"4.4 max (H(p)-E)/mu = {sub:.2e} (must be <= 0)")
    # (4.17) of Lemma 4.5: pointwise at the centre
    worst = -np.inf
    for n in range(ntest):
        th = rng.uniform(0, 2 * np.pi); e = np.array([np.cos(th), np.sin(th)])
        # X with 2psi_a = pi + small
        Yc = M.Y @ M.C
        Ty = Yc[:, M.nv:]
        X = np.linalg.solve(Ty, np.array([np.pi / 2, np.pi / 2]) + rng.uniform(-0.01, 0.01, 2))
        Q0 = rng.normal(size=M.nv); Q0 *= 10.0 ** rng.uniform(-6, -3) / np.linalg.norm(Q0)
        lamb = rng.uniform(0, 1)
        q = rng.uniform(np.pi / 2, np.pi)
        x = np.concatenate([Q0 * lamb, X, [q]])
        A = M.parts(np.concatenate([np.zeros(M.nv), R * e]), 0.0, x)[2]
        psi = M.parts(np.concatenate([np.zeros(M.nv), R * e]), 0.0, x)[5]
        fs = (A * np.cos(2 * psi)).sum() + 1e-3
        mPf = lambda u: (1 - u * u) * (1 - 9 * u * u) ** 3
        s2 = np.sin(q) ** 2
        vp = brentq(lambda u: 10 * u * u - mu * mPf(u) * (1 + eps0 * fs) * s2, 0, 1 / 6)
        dm = (mPf(vp + 1e-6) - mPf(vp - 1e-6)) / 2e-6
        qd = 20 * vp - mu * dm * (1 + eps0 * fs) * s2
        v = np.concatenate([-Q0, R * e, [qd]])
        Lx, P = M.L(x, v)
        if not np.isfinite(Lx):
            nan[1] += 1
            continue
        lhs = Lx - (R * R + vp * qd)
        worst = max(worst, lhs / (3 * Q0 @ Q0))
    print(f"      (4.17): max of (L - p*.v0)/(3|Q0|^2) = {worst:.4f} (must be <= 1)")
    print(f"      samples without a value of L (iteration failed): {nan[0]} of {ntest} in the first part, {nan[1]} of {ntest} in (4.17)")


if __name__ == "__main__":
    tests(2, 4, 1e-3, 1e-7, 1e-4)
    tests(2, 4, 1e-2, 1e-6, 1e-3)
    tests(3, 4, 1e-3, 1e-8, 1e-4, 200)
    tests(2, 4, 1e-3, 1e-7, 1e-6)
    tests(3, 4, 1e-3, 1e-8, 1e-6, 200)
