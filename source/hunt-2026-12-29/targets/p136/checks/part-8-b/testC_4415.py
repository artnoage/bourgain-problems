"""Test C: the estimate (44.15) with finite gap potentials, E = set (43.7) of the chain nu = p-2, p = 2:
   B = 64, L = 129, M = 7, rho_j = max(2^-j, (j+1)^-7), actions 0 < I_n <= 9 kappa rho_j(n).
Prints  max_j |D_j . dV3| / (kappa^{3/2} rho_j)  and the same with kappa^2.
"""
import numpy as np, sys, time
from chain import solve, leading, PI

def thue(a): return (-1) ** bin(a).count("1")

def setup(m, r=5, nu=0, M=None):
    B = 2 ** (r + 1); L = 2 * B + 1
    if M is None: M = r + 2
    n_ = lambda i: 2 ** nu * (2 * i + 1)
    tau = np.array([thue(a) for a in range(B)])
    modes = []; blk = []; D = {}; Y = {}
    for j in range(m + 2):
        if j <= m:
            D[j] = np.arange(len(modes), len(modes) + B)
            modes += [n_(j * L + a) for a in range(B)]; blk += [j] * B
        Y[j] = np.arange(len(modes), len(modes) + B)
        modes += [n_(j * L + B + a) for a in range(B)]; blk += [j] * B
        if j == m:
            modes += [n_(j * L + 2 * B)]; blk += [j]
    return np.array(modes, float), np.array(blk), D, Y, tau, M

def rho(j, M): return np.maximum(2.0 ** (-j), (j + 1.0) ** (-M))

def ratios(dV3, D, Y, tau, M, kappa):
    out = {}
    for name, S in (("D", D), ("Y", Y)):
        out[name] = np.array([2 * np.dot(tau, dV3[S[j]]) / (kappa ** 1.5 * rho(j, M)) for j in sorted(S)])
    return out

def make_I(kind, blk, D, Y, tau, M, kappa, rng):
    base = 9 * kappa * rho(blk.astype(float), M)
    if kind == "max": f = np.ones(len(blk))
    elif kind == "random": f = rng.uniform(0.0001, 1, len(blk))
    elif kind == "sec45": f = rng.uniform(1 / 3., 1, len(blk))
    elif kind == "corr+" or kind == "corr-":
        f = np.full(len(blk), 1.0); sg = 1 if kind == "corr+" else -1
        for S in (D, Y):
            for j in S: f[S[j]] = np.where(sg * tau > 0, 1.0, 1e-6)
    elif kind == "blockD":      # only D groups large
        f = np.full(len(blk), 1e-6)
        for j in D: f[D[j]] = 1.0
    return base * f

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("p = 2, chain nu = 0 (B = 64, L = 129, M = 7); columns: max_j |S.dV3|/(kappa^1.5 rho_j) over all D_j, Y_j; block where attained; value for the last three blocks")
    for m in (1, 3, 8, 16):
        n, blk, D, Y, tau, M = setup(m)
        for kappa in ((0.1, 0.01, 0.001) if m == 3 else (0.03,)):
            for kind in ("max", "random", "sec45", "corr+", "corr-", "blockD"):
                I = make_I(kind, blk, D, Y, tau, M, kappa, rng)
                t0 = time.time()
                s = solve(n, I, Q=5)
                R = ratios(s['dV3'], D, Y, tau, M, kappa)
                a = np.abs(np.concatenate([R['D'], R['Y']]))
                k = int(np.argmax(a)); lab = "D%d" % k if k <= m else "Y%d" % (k - m - 1)
                lead = ratios(leading(n, I), D, Y, tau, M, kappa)
                al = np.abs(np.concatenate([lead['D'], lead['Y']]))
                print("m=%2d |E|=%5d kappa=%.3g %-7s max ratio=%.4e at %-4s (third order polynomial: %.4e)  /kappa^2: %.4e  last D: %.2e  last Y: %.2e  [%.1fs]" % (
                    m, len(n), kappa, kind, a.max(), lab, al.max(), a.max() / kappa ** .5, abs(R['D'][-1]), abs(R['Y'][-1]), time.time() - t0), flush=True)
