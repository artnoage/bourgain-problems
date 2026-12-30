"""Chain of crossings of 4.10 in the TRUE geometry of the note: B=2, m=4, vectors k_i, Y_a, J^0 as in (4.1), 4.5; phase space H x H of
dimension 2(5m-3+2+1) = 40, i.e. 20 degrees of freedom.  mu, eps0 and the strength of the locks are free parameters (the values of the
note are far below any number that a computer can see), R = 1/16 as in the note.  One boundary value problem on {H=E}, no corners:
x(0) = g_0^o, x(end) = g_N0^o.  Unknown times between the sections; the mesh nodes number ns*l are on q = pi(l+1/2).
Evidence only, not proof."""
import sys, time
import numpy as np
from scipy.linalg import solve_banded

R = 1 / 16
CUBE = np.array([-1., 3, -3, 1])


class Geo:
    def __init__(s, B, m, mu, eps0, lock):
        s.B, s.m, s.mu, s.eps0, s.lock = B, m, mu, eps0, lock
        N = 5 * m + 5
        s.kap = float(B) ** (-m)
        LOCK = np.convolve(CUBE, np.array([-1., 0, 0, 0, 0, B]))
        s.k = np.zeros((5 * m - 3, N))
        for i in range(5 * m - 3):
            s.k[i, i:i + 9] = LOCK
        s.Y = np.zeros((2, N))
        for a in (0, 1):
            s.Y[a, 5 * m + a:5 * m + a + 4] = CUBE
        s.J0 = np.array([float(B) ** (-(n // 5)) for n in range(N)])
        E = lambda y: np.array([float(B) ** (-(n // 5)) * y[n % 5] for n in range(N)])
        s.sigm = np.sqrt(sum(float(B) ** (-2 * j) for j in range(m + 1)))
        y1, y2 = np.array([-1, 3, -3, 1, 0.]), np.array([0, -1, 3, -3, 1.])
        # e0 = E_y, y = y*/(sigma_m |y*|), e0perp orthogonal to it in U
        ys = np.array([-9, 22, -12, -6, 5]) / 35
        e0 = E(ys) / (s.sigm * np.linalg.norm(ys))
        t = E(y1); t = t - (t @ e0) * e0; t /= np.linalg.norm(t)
        s.UB = np.stack([e0, t], 1)
        s.VB = np.linalg.qr(s.k.T)[0]
        s.nv = s.VB.shape[1]
        s.C = np.concatenate([s.VB, s.UB], 1)
        s.D = s.C.shape[1]
        s.K = s.k @ s.C
        s.yc = s.Y @ s.C
        s.ak, s.aY = np.abs(s.k), np.abs(s.Y)
        s.JJ = np.zeros((2 * s.D + 2, 2 * s.D + 2))
        d = s.D + 1
        s.JJ[:d, d:] = -np.eye(d)
        s.JJ[d:, :d] = np.eye(d)

    def ev(s, z, hess=True):
        """z (n, 2D+2) = (c, varpi, xi, q).  H, grad, Hessian"""
        D = s.D
        n = z.shape[0]
        c, w, xi, q = z[:, :D], z[:, D], z[:, D + 1:2 * D + 1], z[:, 2 * D + 1]
        J = s.J0 + c @ s.C.T
        A = np.exp(np.log(J / s.kap) @ s.aY.T)  # (n,2)
        uA = np.einsum('an,kn,nd->kad', s.aY, 1 / J, s.C)
        W_ = s.lock * np.exp(np.log(J / s.J0) @ s.ak.T)  # (n,nk)
        uW = np.einsum('in,kn,nd->kid', s.ak, 1 / J, s.C)
        psi2 = 2 * xi @ s.yc.T
        C2, S2 = np.cos(psi2), np.sin(psi2)
        th = xi @ s.K.T
        sth2, s2th, c2th = np.sin(th) ** 2, np.sin(2 * th), np.cos(2 * th)
        mP = (1 - w ** 2) * (1 - 9 * w ** 2) ** 3
        d1 = -2 * w * (1 - 9 * w ** 2) ** 3 - 54 * w * (1 - w ** 2) * (1 - 9 * w ** 2) ** 2
        d2 = -2 * (1 - 9 * w ** 2) ** 3 + 2 * 108 * w ** 2 * (1 - 9 * w ** 2) ** 2 - 54 * (1 - w ** 2) * (1 - 9 * w ** 2) ** 2 \
            + 1944 * w ** 2 * (1 - w ** 2) * (1 - 9 * w ** 2)
        F = 1 + s.eps0 * (A * C2).sum(1)
        sq, scq, ccq = np.sin(q) ** 2, np.sin(2 * q), 2 * np.cos(2 * q)
        mu, e0 = s.mu, s.eps0
        W = mu * mP * F * sq + (W_ * sth2).sum(1)
        H = 0.5 * (c ** 2).sum(1) + 10 * w ** 2 - W
        GA = e0 * np.einsum('ka,kad->kd', A * C2, uA)
        GY = e0 * np.einsum('ka,ad->kd', -2 * A * S2, s.yc)
        g = np.zeros((n, 2 * D + 2))
        g[:, :D] = c - (mu * mP * sq)[:, None] * GA - np.einsum('ki,kid->kd', W_ * sth2, uW)
        g[:, D] = 20 * w - mu * d1 * sq * F
        g[:, D + 1:2 * D + 1] = -(mu * mP * sq)[:, None] * GY - (W_ * s2th) @ s.K
        g[:, 2 * D + 1] = -mu * mP * F * scq
        if not hess:
            return H, g
        M = np.zeros((n, 2 * D + 2, 2 * D + 2))
        iJ2 = 1 / J ** 2
        a_ = slice(0, D); x_ = slice(D + 1, 2 * D + 1); iq = 2 * D + 1
        # cc
        cc = np.einsum('ka,kad,kae->kde', e0 * A * C2, uA, uA) - np.einsum('kn,nd,ne->kde', ((e0 * A * C2) @ s.aY) * iJ2, s.C, s.C, optimize=True)
        cc = (mu * mP * sq)[:, None, None] * cc
        cc += np.einsum('ki,kid,kie->kde', W_ * sth2, uW, uW, optimize=True) - np.einsum('kn,nd,ne->kde', ((W_ * sth2) @ s.ak) * iJ2, s.C, s.C, optimize=True)
        M[:, a_, a_] = np.eye(D) - cc
        cw = -(mu * d1 * sq)[:, None] * GA
        M[:, a_, D] = cw; M[:, D, a_] = cw
        cx = -(mu * mP * sq)[:, None, None] * np.einsum('ka,kad,ae->kde', -2 * e0 * A * S2, uA, s.yc) - np.einsum('ki,kid,ie->kde', W_ * s2th, uW, s.K, optimize=True)
        M[:, a_, x_] = cx; M[:, x_, a_] = np.swapaxes(cx, 1, 2)
        cq = -(mu * mP * scq)[:, None] * GA
        M[:, a_, iq] = cq; M[:, iq, a_] = cq
        M[:, D, D] = 20 - mu * d2 * sq * F
        wx = -(mu * d1 * sq)[:, None] * GY
        M[:, D, x_] = wx; M[:, x_, D] = wx
        wq = -mu * d1 * F * scq
        M[:, D, iq] = wq; M[:, iq, D] = wq
        xx = -(mu * mP * sq)[:, None, None] * np.einsum('ka,ad,ae->kde', -4 * e0 * A * C2, s.yc, s.yc) - np.einsum('ki,id,ie->kde', 2 * W_ * c2th, s.K, s.K, optimize=True)
        M[:, x_, x_] = xx
        xq = -(mu * mP * scq)[:, None] * GY
        M[:, x_, iq] = xq; M[:, iq, x_] = xq
        M[:, iq, iq] = -mu * mP * F * ccq
        return H, g, M


def selftest(G):
    rng = np.random.default_rng(0)
    z = np.zeros((1, 2 * G.D + 2))
    z[0, :G.D] = rng.normal(size=G.D) * 0.002; z[0, G.D - 2:G.D] += [R * .6, R * .8]
    z[0, G.D] = 0.02; z[0, G.D + 1:2 * G.D + 1] = rng.normal(size=G.D) * .3; z[0, -1] = 1.1
    H, g, M = G.ev(z)
    n = z.shape[1]
    gn = np.zeros(n); Mn = np.zeros((n, n))
    for i in range(n):
        h = 1e-5
        a = z.copy(); a[0, i] += h; b = z.copy(); b[0, i] -= h
        Ha, ga = G.ev(a, False); Hb, gb = G.ev(b, False)
        gn[i] = (Ha[0] - Hb[0]) / (2 * h); Mn[i] = (ga[0] - gb[0]) / (2 * h)
    print("derivative test: grad %.1e, Hessian %.1e" % (np.abs(gn - g[0]).max(), np.abs(Mn - M[0]).max()))


def mesh(T, h0, flat, r1, t1, r2):
    h, t, hh = [], 0.0, h0
    while t < T / 2:
        h.append(hh); t += hh
        if t > flat:
            hh *= r1 if t < t1 else r2
    h = np.array(h)
    h = np.concatenate([h, h[::-1]])
    return h / h.sum()


def chain(G, ell, dele, N0, th0, verbose=True, tol=1e-7, maxit=40):
    D = G.D; nz = 2 * D + 3; d = D + 1
    Mx = 2 * G.yc[:, D - 2:D]  # phases 2 psi_a = Mx eta at Q=0
    lat = lambda eta: np.linalg.solve(Mx, np.pi + 2 * np.pi * np.round((Mx @ eta - np.pi) / (2 * np.pi)))
    Xo = [lat(np.zeros(2))]; Xh = Xo[0].copy()
    for l in range(N0):
        al = th0 + l * dele
        Xh = Xh + ell * np.array([np.cos(al), np.sin(al)])
        Xo.append(lat(Xh))
    Xo = np.array(Xo)
    dX = np.diff(Xo, axis=0); len_ = np.linalg.norm(dX, axis=1); e = dX / len_[:, None]
    lam = np.sqrt(40 * G.mu)
    ms = mesh(ell / R, 0.12 / lam, 4 / lam, 1.07, 60 / lam, 1.5)
    ns = len(ms); n = ns * N0
    if verbose:
        print(f"steps per arc {ns}, unknowns {nz*(n+1)}; phases per pendulum time: {2*np.linalg.norm(G.yc[0,D-2:D])*R/lam:.3f}")
    cum = np.concatenate([[0], np.cumsum(ms)])
    z = np.zeros((n + 1, nz))
    for l in range(N0):
        T = len_[l] / R; t = cum * T
        qq = np.pi * l + 2 * np.arctan(np.exp(np.minimum(lam * t, 700))) + 2 * np.arctan(np.exp(np.maximum(lam * (t - T), -700)))
        sl = slice(ns * l, ns * (l + 1) + 1)
        z[sl, 2 * D + 1] = qq
        z[sl, D] = np.sqrt(G.mu / 10) * np.abs(np.sin(qq))
        z[sl, D - 2:D] = R * e[l]
        z[sl, 2 * D - 1:2 * D + 1] = Xo[l] + cum[:, None] * dX[l]
        z[sl, 2 * D + 2] = T
    hs = np.tile(ms, N0)
    sec = ns * np.arange(1, N0)
    secq = np.pi * (np.arange(1, N0) + 0.5)
    nb = D + 2  # left boundary conditions: xi, q, H
    N = nz * (n + 1)
    KL, KU = nb + nz - 1, 2 * nz - 1 - nb
    I = np.eye(nz - 1)
    scale = None
    for it in range(maxit):
        zm = 0.5 * (z[1:, :-1] + z[:-1, :-1]); T = z[1:, -1]
        Hm, g, M = G.ev(zm)
        fG = g @ G.JJ.T
        F = np.zeros((n, nz))
        F[:, :-1] = z[1:, :-1] - z[:-1, :-1] - (hs * T)[:, None] * fG
        F[:, -1] = z[1:, -1] - z[:-1, -1]
        F[sec, -1] = z[sec, 2 * D + 1] - secq
        H0, G0 = G.ev(z[:1, :-1], False)
        bcL = np.concatenate([z[0, d:2 * D - 1], z[0, 2 * D - 1:2 * D + 1] - Xo[0], [z[0, 2 * D + 1] - np.pi / 2, H0[0] - R * R / 2]])
        bcR = np.concatenate([z[-1, d:2 * D - 1], z[-1, 2 * D - 1:2 * D + 1] - Xo[-1], [z[-1, 2 * D + 1] - np.pi * (N0 + 0.5)]])
        res = np.concatenate([bcL, F.ravel(), bcR])
        nr = np.abs(res).max()
        if verbose:
            print(f"  it {it}: residual {nr:.3e}", flush=True)
        if nr < tol:
            break
        Bm = np.einsum('ij,njk->nik', G.JJ, M) * (0.5 * hs * T)[:, None, None]
        L = np.zeros((n, nz, nz)); Rr = np.zeros((n, nz, nz))
        L[:, :-1, :-1] = -I - Bm; Rr[:, :-1, :-1] = I - Bm
        Rr[:, :-1, -1] = -hs[:, None] * fG
        L[:, -1, -1] = -1; Rr[:, -1, -1] = 1
        L[sec, -1, :] = 0; Rr[sec, -1, :] = 0; L[sec, -1, 2 * D + 1] = 1
        ab = np.zeros((KL + KU + 1, N))
        cols = nz * np.arange(n)
        for a in range(nz):
            for b in range(nz):
                ab[KU + nb + a - b, cols + b] = L[:, a, b]
                ab[KU + nb + a - b - nz, cols + nz + b] = Rr[:, a, b]
        for r, c in enumerate(list(range(d, 2 * D + 2))):
            ab[KU + r - c, c] = 1.0
        for c in range(nz - 1):
            ab[KU + (nb - 1) - c, c] = G0[0, c]
        for r, c in enumerate(list(range(d, 2 * D + 2))):
            ab[KU + nb + nz * n + r - (nz * n + c), nz * n + c] = 1.0
        dz = solve_banded((KL, KU), ab, -res, overwrite_ab=True, overwrite_b=True, check_finite=False).reshape(n + 1, nz)
        mx = np.abs(dz[:, list(range(0, 2 * D - 1)) + [2 * D + 1]]).max()
        z = z + min(1.0, 0.3 / max(mx, 1e-300)) * dz
    else:
        print("NO CONVERGENCE"); return None
    return z, Xo, e, ns, hs, Mx


def report(G, out, N0):
    z, Xo, e, ns, hs, Mx = out
    D = G.D
    cr = z[ns * np.arange(N0 + 1)]
    phi = (cr[:, 2 * D - 1:2 * D + 1] - Xo) @ Mx.T
    Q = np.linalg.norm(z[:, D + 1:2 * D - 1], axis=1)
    mid = z[ns * np.arange(N0) + ns // 2]
    ang = np.unwrap(np.arctan2(mid[:, D - 1], mid[:, D - 2]))
    H, _ = G.ev(z[:, :-1], False)
    y0 = G.UB[1]  # chain index n=1 is the frequency 4
    J4 = 1 + mid[:, :D] @ G.C[1]
    J = G.J0 + z[:, :D] @ G.C.T
    print("   crossings: max|phi_a| = %.3f (gate 1), max Theta = %.4f (<0.1), max|Q| at crossings %.1e, on the orbit %.1e" % (
        np.abs(phi).max(), (2 - np.cos(phi).sum(1)).max(), np.linalg.norm(cr[:, D + 1:2 * D - 1], axis=1).max(), Q.max()))
    print("   angle of p_U: %.6f -> %.6f (planned %.6f -> %.6f);  J_4: %.6f -> %.6f;  |p_U|/R in [%.6f, %.6f]" % (
        ang[0], ang[-1], np.arctan2(e[0, 1], e[0, 0]), np.unwrap(np.arctan2(e[:, 1], e[:, 0]))[-1], J4[0], J4[-1],
        (np.linalg.norm(mid[:, D - 2:D], axis=1) / R).min(), (np.linalg.norm(mid[:, D - 2:D], axis=1) / R).max()))
    print("   max|H-E|/E = %.1e, max|varpi| = %.4f, max|p_V| = %.1e, J/J0 in [%.4f, %.4f], q monotone: %s" % (
        np.abs(H - R * R / 2).max() / (R * R / 2), np.abs(z[:, D]).max(), np.linalg.norm(z[:, :D - 2], axis=1).max(),
        (J / G.J0).min(), (J / G.J0).max(), bool((np.diff(z[:, 2 * D + 1]) > -1e-9).all())))
    return ang


if __name__ == "__main__":
    N0 = int(sys.argv[1]); dele = float(sys.argv[2]); th0 = float(sys.argv[3])
    mu = float(sys.argv[4]) if len(sys.argv) > 4 else 2e-4
    eps0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.2
    lock = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-4
    ell = float(sys.argv[7]) if len(sys.argv) > 7 else 2e5
    G = Geo(2, 4, mu, eps0, lock)
    selftest(G)
    t0 = time.time()
    out = chain(G, ell, dele, N0, th0)
    if out:
        report(G, out, N0)
    print("   wall time %.0f s" % (time.time() - t0))
