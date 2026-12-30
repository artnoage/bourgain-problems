"""Chain of crossings of 4.10 in the toy model, solved as ONE boundary value problem for an orbit on the energy level H=E:
x(0) = g_0, x(end) = g_N0, both on the sections q = pi/2, pi(N0+1/2), no condition at the intermediate sections except that the
mesh nodes are placed there (the time between sections is unknown).  So a solution is an orbit without corners.
Afterwards we look whether the crossing points lie inside the gates |2 Y_a.(X-X_l^o)| <= 1."""
import sys, time
import numpy as np
from scipy.linalg import solve_banded
from toy import Hgrad, Hess, params, JJ


def mesh(T, h0=0.05, flat=6.0, ratio=1.06, hmax=200.0):
    """graded mesh of [0,1] for a segment of duration ~T, fine at both ends"""
    h = []
    t = 0.0
    hh = h0
    while t < T / 2:
        h.append(hh)
        t += hh
        if t > flat:
            hh = min(hh * ratio, hmax)
    h = np.array(h)
    h = np.concatenate([h, h[::-1]])
    return h / h.sum()


def chain(par, R, ell, dele, N0, th0=0.0, verbose=True, tol=1e-10, frac=np.pi):
    mu, eps0, kap, w0, kk, eta1, eta2, s = par
    # gates
    lat = lambda X: np.round((X * 2 * kap - np.pi) / (2 * np.pi)) * (np.pi / kap) + np.pi / (2 * kap)
    Xo = [lat(np.zeros(2))]
    Xh = Xo[0].copy()
    for l in range(N0):
        al = th0 + l * dele
        Xh = Xh + ell * np.array([np.cos(al), np.sin(al)])
        Xo.append(lat(Xh))
    Xo = np.array(Xo)
    dX = np.diff(Xo, axis=0)
    len_ = np.linalg.norm(dX, axis=1)
    e = dX / len_[:, None]
    ang = np.unwrap(np.arctan2(e[:, 1], e[:, 0]))
    if verbose:
        print("direction changes needed: max |e_l-e_{l-1}| =", np.abs(np.diff(ang)).max(), " total", ang[-1] - ang[0])
    ms = mesh(ell / R)
    ns = len(ms)
    n = ns * N0
    if verbose:
        print("steps per segment", ns, "total", n)
    lam = np.sqrt(40 * mu)
    cum = np.concatenate([[0], np.cumsum(ms)])
    z = np.zeros((n + 1, 9))
    for l in range(N0):
        T = len_[l] / R
        t = cum * T
        # crossing l at t=0, crossing l+1 at t=T
        qq = np.pi * l + 2 * np.arctan(np.exp(np.minimum(lam * t, 700))) + 2 * np.arctan(np.exp(np.maximum(lam * (t - T), -700)))
        sl = slice(ns * l, ns * (l + 1) + 1)
        z[sl, 7] = qq
        z[sl, 3] = np.sqrt(mu / 10) * np.abs(np.sin(qq))
        z[sl, 1:3] = R * e[l]
        z[sl, 5:7] = Xo[l] + cum[:, None] * dX[l]
        z[sl, 8] = T
    hs = np.tile(ms, N0)
    is_sec = np.zeros(n, bool)
    is_sec[ns * np.arange(1, N0)] = True  # nodes that are intermediate sections
    N = 9 * (n + 1)
    KL, KU = 13, 12
    secq = {ns * l: np.pi * (l + 0.5) for l in range(1, N0)}
    sec_nodes = np.array(sorted(secq))
    for it in range(60):
        zm = 0.5 * (z[1:, :8] + z[:-1, :8])
        T = z[1:, 8]  # value of T belonging to the step (i,i+1) is stored at node i+1
        _, G = Hgrad(zm, par)
        fG = G @ JJ.T
        F = np.zeros((n, 9))
        F[:, :8] = z[1:, :8] - z[:-1, :8] - (hs * T)[:, None] * fG
        # 9th row of step i: T_{i+1}-T_i = 0, except at section nodes i: q_i = pi(l+1/2)
        F[:, 8] = z[1:, 8] - z[:-1, 8]
        F[sec_nodes, 8] = z[sec_nodes, 7] - np.array([secq[i] for i in sec_nodes])
        H0, G0 = Hgrad(z[:1, :8], par)
        bcL = np.array([z[0, 4], z[0, 5] - Xo[0, 0], z[0, 6] - Xo[0, 1], z[0, 7] - np.pi / 2, H0[0] - R * R / 2])
        bcR = np.array([z[-1, 4], z[-1, 5] - Xo[-1, 0], z[-1, 6] - Xo[-1, 1], z[-1, 7] - np.pi * (N0 + 0.5)])
        res = np.concatenate([bcL, F.ravel(), bcR])
        nr = np.abs(res).max()
        if verbose:
            print(f"  it {it}: residual {nr:.3e}")
        if nr < tol:
            break
        HH = Hess(zm, par)
        B = np.einsum('ij,njk->nik', JJ, HH) * (0.5 * hs * T)[:, None, None]
        L = np.zeros((n, 9, 9))
        Rr = np.zeros((n, 9, 9))
        L[:, :8, :8] = -np.eye(8) - B
        Rr[:, :8, :8] = np.eye(8) - B
        Rr[:, :8, 8] = -hs[:, None] * fG
        L[:, 8, 8] = -1
        Rr[:, 8, 8] = 1
        L[sec_nodes, 8, :] = 0
        Rr[sec_nodes, 8, :] = 0
        L[sec_nodes, 8, 7] = 1
        ab = np.zeros((KL + KU + 1, N))
        rows = 5 + 9 * np.arange(n)
        cols = 9 * np.arange(n)
        for a in range(9):
            for b in range(9):
                ab[KU + (5 + a - b), cols + b] = L[:, a, b]
                ab[KU + (5 + a - b - 9), cols + 9 + b] = Rr[:, a, b]
        def put(r, c, v):
            ab[KU + r - c, c] = v
        for r, c in enumerate([4, 5, 6, 7]):
            put(r, c, 1.0)
        for c in range(8):
            put(4, c, G0[0, c])
        for r, c in enumerate([4, 5, 6, 7]):
            put(5 + 9 * n + r, 9 * n + c, 1.0)
        dz = solve_banded((KL, KU), ab, -res).reshape(n + 1, 9)
        mx = np.abs(dz[:, [0, 1, 2, 3, 4, 7]]).max()
        st = min(1.0, 0.3 / mx) if mx > 0 else 1.0
        z = z + st * dz
    else:
        print("NO CONVERGENCE")
        return None
    return z, Xo, e, ns, hs


if __name__ == "__main__":
    R = 0.5
    N0 = int(sys.argv[1]); ell = float(sys.argv[2]); dele = np.pi / N0 if len(sys.argv) < 4 else float(sys.argv[3])
    par = params()
    t0 = time.time()
    out = chain(par, R, ell, dele, N0, tol=1e-8)
    if out:
        z, Xo, e, ns, hs = out
        kap = par[2]
        cr = z[ns * np.arange(N0 + 1), :8]
        phi = 2 * kap * (cr[:, 5:7] - Xo)
        print("crossings: max |phi_a| = %.4f (gate: 1), max Theta = %.4f (Step 1: < 0.1), max |Q| = %.4f" % (
            np.abs(phi).max(), (2 - np.cos(phi).sum(1)).max(), np.abs(cr[:, 4]).max()))
        mid = z[ns * np.arange(N0) + ns // 2, :8]
        an = np.unwrap(np.arctan2(mid[:, 2], mid[:, 1]))
        print("angle of p_U in the middle of the arcs: first %.4f last %.4f; |p_U| in [%.6f, %.6f]" % (
            an[0], an[-1], np.linalg.norm(mid[:, 1:3], axis=1).min(), np.linalg.norm(mid[:, 1:3], axis=1).max()))
        print("p_1 changes from %.4f to %.4f" % (mid[0, 1], mid[-1, 1]))
        Hv, _ = Hgrad(z[:, :8], par)
        print("max |H-E| = %.2e, total time %.1f, max|Q| on the orbit %.4f, max |vp| %.4f" % (
            np.abs(Hv - R * R / 2).max(), z[ns * np.arange(1, N0 + 1), 8].sum(), np.abs(z[:, 4]).max(), np.abs(z[:, 3]).max()))
        # does q=pi(l+1/2) occur only once per crossing (Step 2)?
        print("q monotone:", bool((np.diff(z[:, 7]) > -1e-9).all()), " wall time %.1f s" % (time.time() - t0))
        np.savez_compressed("chain_%d.npz" % N0, z=z, Xo=Xo, e=e, ns=ns, hs=hs, par=np.array(par))
