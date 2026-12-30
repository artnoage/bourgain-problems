"""Numerical check of the additivity in Lemma 4.7(c) and of Lemma 4.7(b) in the toy model:
   err(l') = d(g,g') - R l' - S_e^+(g) - S_e^-(g')   for two arbitrary points g,g' of neighbouring sections q=pi/2, 3pi/2,
where d(g,g') is computed as the action of the orbit on {H=E} from g to g' (one BVP), S^+- by toy_excess.solve_half.
The note claims |err| <= kappa^{-D-1} l^{-1/3}; one expects err ~ const/l'.   Evidence only, not proof."""
import numpy as np
from scipy.linalg import solve_banded
from toy import Hgrad, Hess, params, JJ
from toy_chain import mesh
from toy_excess import solve_half


def segment(g, gp, par, R, tol=1e-9, outer=4):
    """orbit on H=E from g=(Q,X1,X2) at q=pi/2 to gp at q=3pi/2; returns the action int p.dx, T, z"""
    mu = par[0]
    dX = np.array(gp[1:]) - np.array(g[1:])
    len_ = np.linalg.norm(dX)
    e = dX / len_
    ms = mesh(len_ / R, h0=0.02, flat=12.0, ratio=1.03, hmax=20.0)
    n = len(ms)
    lam = np.sqrt(40 * mu)
    cum = np.concatenate([[0], np.cumsum(ms)])
    T = len_ / R
    t = cum * T
    z = np.zeros((n + 1, 9))
    qq = 2 * np.arctan(np.exp(np.minimum(lam * t, 700))) + 2 * np.arctan(np.exp(np.maximum(lam * (t - T), -700)))
    z[:, 7] = qq
    z[:, 3] = np.sqrt(mu / 10) * np.abs(np.sin(qq))
    z[:, 1:3] = R * e
    z[:, 4] = g[0] * np.exp(-0.5 * t) + gp[0] * np.exp(-0.5 * (T - t))
    z[:, 5:7] = np.array(g[1:]) + cum[:, None] * dX
    z[:, 8] = T
    N = 9 * (n + 1)
    KL, KU = 13, 12
    # The midpoint rule conserves H only up to O(h^2) near the crossings; on the long straight part an error dH gives an error
    # dH*l'/R in the action.  So the energy is normalised in the MIDDLE of the arc: Eb is adjusted until H(middle) = E.
    Eb = R * R / 2
    for out in range(outer):
        z = newton(z, g, gp, par, ms, Eb, N, n, KL, KU, tol)
        Hm = Hgrad(z[n // 2:n // 2 + 1, :8], par)[0][0]
        if abs(Hm - R * R / 2) < 1e-13:
            break
        Eb += R * R / 2 - Hm
    zm = 0.5 * (z[1:, :8] + z[:-1, :8])
    d = np.einsum('ij,ij->', zm[:, :4], z[1:, 4:8] - z[:-1, 4:8])
    return d, z[0, 8], z, e, len_


def newton(z, g, gp, par, ms, Eb, N, n, KL, KU, tol):
    for it in range(60):
        zm = 0.5 * (z[1:, :8] + z[:-1, :8])
        TT = z[1:, 8]
        _, G = Hgrad(zm, par)
        fG = G @ JJ.T
        F = np.zeros((n, 9))
        F[:, :8] = z[1:, :8] - z[:-1, :8] - (ms * TT)[:, None] * fG
        F[:, 8] = z[1:, 8] - z[:-1, 8]
        H0, G0 = Hgrad(z[:1, :8], par)
        bcL = np.array([z[0, 4] - g[0], z[0, 5] - g[1], z[0, 6] - g[2], z[0, 7] - np.pi / 2, H0[0] - Eb])
        bcR = np.array([z[-1, 4] - gp[0], z[-1, 5] - gp[1], z[-1, 6] - gp[2], z[-1, 7] - 1.5 * np.pi])
        res = np.concatenate([bcL, F.ravel(), bcR])
        nr = np.abs(res).max()
        if nr < tol:
            break
        HH = Hess(zm, par)
        B = np.einsum('ij,njk->nik', JJ, HH) * (0.5 * ms * TT)[:, None, None]
        L = np.zeros((n, 9, 9)); Rr = np.zeros((n, 9, 9))
        L[:, :8, :8] = -np.eye(8) - B
        Rr[:, :8, :8] = np.eye(8) - B
        Rr[:, :8, 8] = -ms[:, None] * fG
        L[:, 8, 8] = -1; Rr[:, 8, 8] = 1
        ab = np.zeros((KL + KU + 1, N))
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
        z = z + min(1.0, 0.3 / max(mx, 1e-300)) * dz
    else:
        raise RuntimeError("no convergence, residual %.2e" % nr)
    return z


if __name__ == "__main__":
    R = 0.5
    par = params()
    kap = par[2]
    rng = np.random.default_rng(5)
    for trial in range(3):
        X0 = np.array([np.pi / 2, np.pi / 2]) / kap + rng.uniform(-1, 1, 2) / (2 * kap)
        Q0, Q1 = rng.uniform(-0.05, 0.05, 2)
        th = rng.uniform(0, 2 * np.pi)
        ee = np.array([np.cos(th), np.sin(th)])
        ph = rng.uniform(-1, 1, 2)
        print(f"trial {trial}: Q0={Q0:+.3f} Q1={Q1:+.3f} theta={th:.3f}")
        for el in (50, 100, 200, 400, 800):
            # end point: lattice point close to X0+el*ee plus a phase offset
            Xh = X0 + el * ee
            Xl = np.round((Xh * 2 * kap - np.pi) / (2 * np.pi)) * (np.pi / kap) + np.pi / (2 * kap)
            g = (Q0, *X0)
            gp = (Q1, *(Xl + ph / (2 * kap)))
            d, T, z, e, lp = segment(g, gp, par, R)
            Sp = solve_half(g, e, par, R, +1, T=60.0, n=6000)[0]
            Sm = solve_half(gp, e, par, R, -1, T=60.0, n=6000)[0]
            err = d - R * lp - Sp - Sm
            print(f"   l'={lp:8.2f}: d-R l'={d-R*lp:.7f}  S+ + S- = {Sp+Sm:.7f}  err={err:+.2e}  err*l'={err*lp:+.4f}")
