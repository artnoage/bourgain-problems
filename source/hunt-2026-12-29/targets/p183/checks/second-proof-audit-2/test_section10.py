"""Section 10 at real stopping times: sample nu by the chain, take arcs I = B(x0, rho_I), run W_k until nu(W_k^{-1}(2I)) >= 1/8 and
check  P(T<inf) <= 8 nu(2I),  (10.5) S' <= 5 Lambda_0/rho_I on I,  (10.6) distortion <= 220 Lambda_0^2, with Lambda_0 := 1/|S((2I)^c)| (sharpest use),
and the identity (10.4)  int psi dnu = E[1_{T<inf} int psi(W_T y) dnu(y)]."""
import numpy as np
rng = np.random.default_rng(5)
lam = 0.5
npts = 400_000
for E in (0.3, 1.9, 2.3):
    A = [np.array([[E - lam, -1.0], [1.0, 0.0]]), np.array([[E + lam, -1.0], [1.0, 0.0]])]
    th = rng.uniform(0, np.pi, npts)
    v = np.vstack([np.cos(th), np.sin(th)])
    for it in range(400):
        c = rng.integers(0, 2, npts)
        a = np.where(c == 0, E - lam, E + lam)
        v = np.vstack([a * v[0] - v[1], v[0]])
        v /= np.sqrt(v[0] ** 2 + v[1] ** 2)
    ang = np.sort(np.arctan2(v[1], v[0]) % np.pi)

    def nu_arc(lo, hi):
        lo %= np.pi
        hi %= np.pi
        cnt = lambda t: np.searchsorted(ang, t) / npts
        return cnt(hi) - cnt(lo) if hi >= lo else 1 - (cnt(lo) - cnt(hi))

    act = lambda g, t: np.arctan2(g[1, 0] * np.cos(t) + g[1, 1] * np.sin(t), g[0, 0] * np.cos(t) + g[0, 1] * np.sin(t)) % np.pi
    der = lambda g, t: 1 / ((g[0, 0] * np.cos(t) + g[0, 1] * np.sin(t)) ** 2 + (g[1, 0] * np.cos(t) + g[1, 1] * np.sin(t)) ** 2)
    for rhoI in (0.02, 0.004):
        x0 = ang[rng.integers(0, npts)]
        m2 = nu_arc(x0 - 2 * rhoI, x0 + 2 * rhoI)
        if m2 >= 0.125:
            print("E=%.1f: 2I too heavy, skipped" % E); continue
        # triangle function psi on I
        psi = lambda t: np.maximum(0, 1 - np.abs((t - x0 + np.pi / 2) % np.pi - np.pi / 2) / (0.8 * rhoI))
        lhs = psi(ang).mean()
        runs, hit, acc, r5, r6 = 6000, 0, 0.0, 0.0, 0.0
        sub = ang[::200]
        for r in range(runs):
            Sinv = np.eye(2)  # W_k
            S = np.eye(2)
            alive = True
            for k in range(4000):
                j = rng.integers(0, 2)
                Sinv = Sinv @ A[j]
                S = np.array([[0, 1.0], [-1.0, A[j][0, 0]]]) @ S  # A^{-1} S
                lo, hi = act(S, x0 - 2 * rhoI), act(S, x0 + 2 * rhoI)
                a = nu_arc(lo, hi)
                if a >= 0.125:
                    hit += 1
                    acc += psi(act(Sinv, sub)).mean()
                    comp = (lo - hi) % np.pi
                    tt = np.linspace(x0 - rhoI, x0 + rhoI, 9)
                    d = der(S, tt)
                    Lam = max(1.0, 1 / comp)
                    r5 = max(r5, d.max() * rhoI / (5 * Lam))
                    r6 = max(r6, d.max() / d.min() / (220 * Lam ** 2))
                    break
                if a < 1e-7 * m2 or np.abs(S).max() > 1e7:
                    break
        print("E=%.1f rho_I=%.3f  nu(2I)=%.4f  P(T<inf)=%.4f <= 8nu(2I)=%.4f ; int psi dnu=%.5f  (10.4) rhs=%.5f ; (10.5) %.3f  (10.6) %.4f (<=1)"
              % (E, rhoI, m2, hit / runs, 8 * m2, lhs, acc / runs, r5, r6), flush=True)
