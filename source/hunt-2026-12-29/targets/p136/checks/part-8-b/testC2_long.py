"""Test C2: long chains.
(a) p = 2, m = 38 (crossover of 2^-j and (j+1)^-7 at j = 37)
(b) p = 3, nu = 1, B = 256, L = 513, M = 9, m = 1, 2
(c) shorter analogues with rho_j = (j+1)^-M only: r = 3 (B = 16, M = 5), r = 1 (B = 4, M = 3), many blocks:
    is max_j |S.dV3|/(kappa^1.5 rho_j) bounded uniformly in m, and what is the size at the end of the chain?
(d) the analytic part alone: probes with actions ~ 0 above a fixed low block: decay of the Thue-Morse sums in N
Also checks the identity sum_n int Gamma ds = 0 (it follows from G = O(z^-3)).
"""
import numpy as np, time
from chain import solve, leading, PI
from testC_4415 import setup, ratios, make_I, thue
import testC_4415 as T

def report(tag, n, blk, D, Y, tau, M, kappa, I, m, Q=5):
    t0 = time.time()
    s = solve(n, I, Q=Q)
    R = ratios(s['dV3'], D, Y, tau, M, kappa)
    a = np.abs(np.concatenate([R['D'], R['Y']])); k = int(np.argmax(a)); lab = "D%d" % k if k <= m else "Y%d" % (k - m - 1)
    gam = (s['w'][None, :] * s['X']).sum(axis=1) * s['de'] ** 2
    print("%s |E|=%5d kappa=%.3g max ratio=%.4e at %-4s | last three D: %s | last three Y: %s | sum int Gamma / sum|int Gamma| = %.1e [%.1fs]" % (
        tag, len(n), kappa, a.max(), lab, " ".join("%.2e" % abs(x) for x in R['D'][-3:]), " ".join("%.2e" % abs(x) for x in R['Y'][-3:]), gam.sum() / np.abs(gam).sum(), time.time() - t0), flush=True)
    return R, s

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    m = 38; kappa = 0.03
    n, blk, D, Y, tau, M = setup(m)
    for kind in ("random", "corr+", "max"):
        report("(a) p=2 m=38 %-7s" % kind, n, blk, D, Y, tau, M, kappa, make_I(kind, blk, D, Y, tau, M, kappa, rng), m, Q=4)
    for m in (1, 2):
        n, blk, D, Y, tau, M = setup(m, r=7, nu=1)
        for kind in ("random", "corr+", "max"):
            report("(b) p=3 m=%d %-7s" % (m, kind), n, blk, D, Y, tau, M, kappa, make_I(kind, blk, D, Y, tau, M, kappa, rng), m, Q=4)
    # polynomial decay only
    T.rho = lambda j, M: (np.asarray(j, float) + 1.0) ** (-M)
    for r, ms in ((3, (4, 16, 64)), (1, (4, 16, 64, 200))):
        for m in ms:
            n, blk, D, Y, tau, M = setup(m, r=r, nu=0)
            for kind in ("random", "corr+", "max"):
                report("(c) r=%d M=%d m=%3d %-7s" % (r, M, m, kind), n, blk, D, Y, tau, M, 0.03, make_I(kind, blk, D, Y, tau, M, 0.03, rng), m, Q=4)
    # (d) analytic part
    print("(d) low modes 1,3,...,2L-1 with I = kappa; probes n = N + 2a, a < B, with I_n = 1e-300-like; Thue-Morse sums of dV3/dI_n")
    for r in (1, 3):
        B = 2 ** (r + 1); L = 2 * B + 1; tau = np.array([thue(a) for a in range(B)]); prev = None
        for j in (4, 8, 16, 32):
            low = 2 * np.arange(L) + 1.0
            pr = 2 * (j * L + np.arange(B)) + 1.0
            nn = np.concatenate([low, pr]); I = np.concatenate([np.full(L, 0.05), np.full(B, 1e-200)])
            s = solve(nn, I, Q=6)
            val = 2 * np.dot(tau, s['dV3'][L:])
            ll = leading(nn, I)[L:]
            N = pr[0]
            print("   r=%d j=%3d N=%5d  S.dV3 = %.4e  (single value %.3e)  third order pol.: %.4e  local exponent: %s   text bound exponent: -%d" % (
                r, j, N, val, s['dV3'][L], 2 * np.dot(tau, ll), "" if prev is None else "%.2f" % (np.log(abs(val / prev[1])) / np.log(N / prev[0])), r + 2))
            prev = (N, val)
