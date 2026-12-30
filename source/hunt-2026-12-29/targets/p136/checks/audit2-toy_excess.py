"""Minimal excess functions S_e^+(g), S_e^-(g) of the toy model by a boundary value problem on a half line.
S^+ : x(0)=g, at T: Q=0, q=pi, p_U = R e.   S^- : at -T: Q=0, q=0, p_U=R e;  x(0)=g.
The value is int (p.x' - R e.X') dsigma. Midpoint rule on a graded mesh, Newton with sparse LU."""
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla
from toy import Hgrad, Hess, params, JJ


def solve_half(g, e, par, R, sign=+1, T=60.0, h0=0.02, n=1500, verbose=False):
    mu = par[0]
    # graded mesh: sigma from 0 to T, finer at 0
    a = np.linspace(0, 1, n + 1)
    sig = T * (np.expm1(3.0 * a) / np.expm1(3.0))
    if sign < 0:
        sig = -sig[::-1]
    h = np.diff(sig)
    lam = np.sqrt(40 * mu)
    Q0, X10, X20 = g
    z = np.zeros((n + 1, 8))
    # initial guess: separatrix + straight line
    qq = 2 * np.arctan(np.exp(lam * sig))  # pi/2 at 0
    z[:, 7] = qq
    z[:, 3] = np.sqrt(mu / 10) * np.sin(qq)
    z[:, 1] = R * e[0]; z[:, 2] = R * e[1]
    z[:, 5] = X10 + R * e[0] * sig
    z[:, 6] = X20 + R * e[1] * sig
    ex = np.exp(-np.abs(sig) * 0.5)
    z[:, 4] = Q0 * ex
    i0 = 0 if sign > 0 else n
    iT = n if sign > 0 else 0
    N = 8 * (n + 1)
    for it in range(40):
        zm = 0.5 * (z[1:] + z[:-1])
        _, G = Hgrad(zm, par)
        F = z[1:] - z[:-1] - h[:, None] * (G @ JJ.T)
        res = np.zeros(N)
        res[:8 * n] = F.reshape(-1)
        bc = [z[i0, 4] - Q0, z[i0, 5] - X10, z[i0, 6] - X20, z[i0, 7] - np.pi / 2,
              z[iT, 4], z[iT, 7] - (np.pi if sign > 0 else 0.0), z[iT, 1] - R * e[0], z[iT, 2] - R * e[1]]
        res[8 * n:] = bc
        nr = np.abs(res).max()
        if verbose:
            print(it, nr)
        if nr < 1e-11:
            break
        HH = Hess(zm, par)
        B = np.einsum('ij,njk->nik', JJ, HH) * (0.5 * h)[:, None, None]
        L = -np.eye(8)[None] - B
        Rr = np.eye(8)[None] - B
        rows = np.repeat(np.arange(8 * n), 8).reshape(n, 8, 8)
        cl = (8 * np.arange(n))[:, None, None] + np.tile(np.arange(8), (8, 1))[None]
        data = np.concatenate([L.ravel(), Rr.ravel(), np.ones(8)])
        r = np.concatenate([rows.ravel(), rows.ravel(), 8 * n + np.arange(8)])
        cc = np.concatenate([cl.ravel(), (cl + 8).ravel(),
                             [8 * i0 + 4, 8 * i0 + 5, 8 * i0 + 6, 8 * i0 + 7, 8 * iT + 4, 8 * iT + 7, 8 * iT + 1, 8 * iT + 2]])
        A = sps.csc_matrix((data, (r, cc)), shape=(N, N))
        dz = spla.spsolve(A, -res).reshape(n + 1, 8)
        st = min(1.0, 0.5 / max(1e-30, np.abs(dz[:, [3, 4, 7]]).max()))
        z = z + st * dz
    else:
        raise RuntimeError("no convergence")
    zm = 0.5 * (z[1:] + z[:-1])
    dz = z[1:] - z[:-1]
    act = np.einsum('ij,ij->', zm[:, :4], dz[:, 4:])
    exc = act - R * (e[0] * (z[-1, 5] - z[0, 5]) + e[1] * (z[-1, 6] - z[0, 6]))
    Hv, _ = Hgrad(z, par)
    return exc, z, sig, Hv


def S_f(f, par):
    from scipy.integrate import quad
    from scipy.optimize import brentq
    mu, eps0 = par[0], par[1]
    def vpi(q):
        c = mu * (1 + eps0 * f) * np.sin(q) ** 2
        if c == 0:
            return 0.0
        return brentq(lambda v: 10 * v * v - c * (1 - v * v) * (1 - 9 * v * v) ** 3, 0, 1 / 3)
    return quad(vpi, 0, np.pi, epsabs=1e-12, epsrel=1e-12, limit=200)[0]


if __name__ == "__main__":
    R = 0.5
    for kap in (0.5, 0.2, 0.05):
        par = params(kap=kap)
        th = 0.7
        e = np.array([np.cos(th), np.sin(th)])
        A = [(1 + R * e[0]), (1 + R * e[1])]
        fe = -sum(A)
        X0 = np.array([np.pi / 2, np.pi / 2]) / kap  # 2 psi = pi
        T = 60 if kap >= 0.2 else 60
        Sp, z, sig, Hv = solve_half((0, *X0), e, par, R, +1, T=T)
        Sm, zz, _, _ = solve_half((0, *X0), e, par, R, -1, T=T)
        print(f"kap={kap}: at the centre g0: S+={Sp:.8f} S-={Sm:.8f};  S(f_e)/2={S_f(fe, par)/2:.8f} S(0)/2={S_f(0, par)/2:.8f}"
              f" S(-f_e)/2={S_f(-fe, par)/2:.8f};  max|H-E|={np.abs(Hv-R*R/2).max():.1e}, p_U(0)-Re={z[0,1]-R*e[0]:+.2e},{z[0,2]-R*e[1]:+.2e}")
        worst = None
        for ph1 in np.arange(-3, 4) * np.pi / 4:
            row = []
            for ph2 in np.arange(-3, 5) * np.pi / 4:
                X = X0 + np.array([ph1, ph2]) / (2 * kap)
                a_, _, _, _ = solve_half((0, *X), e, par, R, +1, T=T)
                b_, _, _, _ = solve_half((0, *X), e, par, R, -1, T=T)
                Th = 2 - np.cos(ph1) - np.cos(ph2)
                row.append((a_ - Sp, b_ - Sm))
                if Th >= 0.1:
                    m_ = min(a_ - Sp, b_ - Sm) / (par[1] * np.sqrt(par[0]))
                    if worst is None or m_ < worst[0]:
                        worst = (m_, ph1, ph2)
            print("   phi1=%+.2f:" % ph1, " ".join("%+.4f/%+.4f" % r for r in row))
        print("   smallest (S^±(g)-S^±(g0))/(eps0 sqrt mu) on the grid with Theta>=0.1:", worst)
        for Q0 in (0.05, 0.1, 0.2):
            a_, _, _, _ = solve_half((Q0, *X0), e, par, R, +1, T=T)
            b_, _, _, _ = solve_half((Q0, *X0), e, par, R, -1, T=T)
            print(f"   Q0={Q0}: S+ - S+(g0) = {a_-Sp:+.5f},  S- - S-(g0) = {b_-Sm:+.5f}")
