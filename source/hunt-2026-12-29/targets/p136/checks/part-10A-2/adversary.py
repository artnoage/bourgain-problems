"""Search for a violation.
Part A: arbitrary band edges (no periodicity): sign of rho_k and (53.4), also with very narrow bands and very small gaps.
Part B: periodic case, |I| = M fixed: smallest eigenvalue of -D^2H^* over many choices of I (N up to 8), and I = (M,0,...,0)-like points.
"""
import numpy as np, fg_np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
def partA(trials=4000):
    worst = np.inf; pos = 0; cnt = 0; worstcase = None; bad = 0; eigmin = np.inf
    for t in range(trials):
        N = rng.integers(1, 9)
        kind = rng.integers(0, 4)
        L = rng.random(2*N)                      # lengths: band, gap, band, gap ...
        if kind == 1: L = 10.0**rng.uniform(-3, 1, 2*N)
        if kind == 2: L[0::2] = 10.0**rng.uniform(-2.5, -0.5, N)     # narrow bands
        if kind == 3: L[1::2] = 10.0**rng.uniform(-6, 0, N)          # small gaps
        e = np.cumsum(L)
        xm = e[0::2]; xp = e[1::2]
        ratio = 1.0
        n = 400
        try: g = fg_np.FG((xm+xp)/2, L[1::2]/2, n).quant()
        except AssertionError: bad += 1; continue
        # accuracy control: (53.2') for P with a finer rule
        q = -g.rho*g.sig/g.mom2; cnt += N
        if np.any(g.rho >= 0): pos += 1; print("rho >= 0!", xm, xp, g.rho)
        if q.min() < worst: worst = q.min(); worstcase = (kind, xm, xp, q)
        ev = np.linalg.eigvalsh(-(g.Hess+g.Hess.T)/2)[0]; eigmin = min(eigmin, ev)
        if ev <= 0: print("nonpositive eigenvalue", ev, xm, xp)
    print("A: %d spectra, %d gaps, rho_k>=0: %d, failures of the solver: %d, min of -rho_k sigma_k/int(l-mu)^2 = %.12f, min eigenvalue of -(53.3) = %.3e" % (trials, cnt, pos, bad, worst, eigmin))
    print("   worst case kind", worstcase[0], "xm", worstcase[1], "xp", worstcase[2], "quotients", worstcase[3])
def eig(I, n=64):
    g = fg_np.path(np.maximum(np.array(I, float), 1e-9), n=n, steps=8).quant()
    return np.linalg.eigvalsh(-(g.Hess+g.Hess.T)/2)[0], g
def partB():
    for M in (0.1, 1.0, 10.0, 100.0):
        e1, g1 = eig([M], 128)
        best = {}
        for N in (2, 4, 8):
            b = (np.inf, None)
            tests = [np.eye(N)[0], np.eye(N)[1], np.ones(N), 1/np.arange(1, N+1), np.eye(N)[0]+0.3*np.eye(N)[1]]
            tests += [np.abs(rng.standard_normal(N))**rng.uniform(0.5, 4) for _ in range(10 if N < 8 else 4)]
            for v in tests:
                I = M*v/np.linalg.norm(v)
                try: e, g = eig(I, 96 if M > 5 else 48)
                except Exception as ex: print("   fail", M, N, repr(ex)[:60]); continue
                if e < b[0]: b = (e, I)
            best[N] = b
        print("B: M=%6.1f  I=(M): %.5f   " % (M, e1), "   ".join("N=%d: %.5f at %s" % (N, best[N][0], np.array2string(best[N][1], precision=3)) for N in best), flush=True)
if __name__ == "__main__":
    partA(); sys.stdout.flush(); partB()
