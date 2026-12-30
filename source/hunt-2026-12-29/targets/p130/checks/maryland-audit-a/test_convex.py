"""Second derivation of Lemma 4(b) by convexity: f = sum l_i x_i, x_i = Lambda(phi+beta_i), f' = sum l_i h(x_i), h = 1/N_eps' = pi(1+E^2) + eps^2 kappa(E).
(i) kappa, kappa', kappa'' bounded on R;  (ii) on {|f| <= c rho^2}: |f'| >= rho^2 (1+max x_i^2);  (iii) measure{|f|<=eta} <= C rho^-2 eta;
(iv) {|f|<=eta} is one interval between consecutive poles."""
import numpy as np
from test_lemma4_core import LamF, F, rho_of
from maryland import Lam, tgrid
rng = np.random.default_rng(17)

print("(i) kappa = (h - pi(1+E^2))/eps^2")
for d, eps, K in [(1, 0.05, 64), (1, -0.12, 96), (2, 0.05, 48), (2, -0.1, 64)]:
    import mpmath as mp
    mp.mp.dps = 40
    c = [2 * mp.cos(2 * mp.pi * mp.mpf(k) / K) for k in range(K)]
    t = c if d == 1 else None
    if d == 2:                                  # distribution of sums through a dictionary of values
        t = [a + b for a in c for b in c]
    e = mp.mpf(eps)
    def h(E): return mp.pi / (sum(1 / (1 + (E - e * x) ** 2) for x in t) / len(t))
    pts = [mp.mpf(x) for x in ([-1e6, -1e3, -30, -5, -2, -1, -0.5, 0, 0.3, 1, 1.7, 4, 25, 1e4] if d == 1 else [-1e4, -3, -1, 0, 0.6, 2, 50])]
    st = mp.mpf('1e-6')
    k0, k1, k2 = [], [], []
    for E in pts:
        f = [(h(E + s * st) - mp.pi * (1 + (E + s * st) ** 2)) / e ** 2 for s in (-1, 0, 1)]
        k0.append(abs(f[1])); k1.append(abs(f[2] - f[0]) / (2 * st)); k2.append(abs(f[2] - 2 * f[1] + f[0]) / st ** 2)
    print(f"   d={d} eps={eps}: max|kappa|={mp.nstr(max(k0),5)}, max|kappa'|={mp.nstr(max(k1),5)}, max|kappa''|={mp.nstr(max(k2),5)}")

types = [(1, -1), (2, -2), (2, -1, -1), (-2, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1)]
print("(ii)-(iv)")
n = 1_000_000
phi = (np.arange(n) + 0.5) / n
for d, eps in [(1, 0.0), (1, 0.05), (1, -0.12), (2, 0.05), (2, -0.06)]:
    L = LamF(d, eps)
    La = np.tan(np.pi * (phi + L.de(phi)))
    La1 = np.pi * (1 + La ** 2) * (1 + L.de1(phi))
    wm = 0; wd = np.inf; maxcomp = 0; nz = 0
    for l in types:
        for trial in range(60):
            m = len(l)
            sc = 10 ** rng.uniform(-2, 0)
            s_ = (rng.random(m) * sc * n).astype(int) % n
            rho = rho_of(s_ / n)
            if rho < 2e-3: continue
            X = np.array([np.roll(La, -s) for s in s_]); X1 = np.array([np.roll(La1, -s) for s in s_])
            f = np.tensordot(np.array(l, float), X, 1); f1 = np.tensordot(np.array(l, float), X1, 1)
            mx = 1 + np.max(X ** 2, axis=0)
            sel = np.abs(f) <= 0.5 * rho ** 2
            if sel.any(): wd = min(wd, np.min(np.abs(f1[sel]) / mx[sel]) / rho ** 2)
            for eta in (1.0, 0.1, 0.01, 1e-3):
                me = np.mean(np.abs(f) <= eta)
                wm = max(wm, me * rho ** 2 / eta)
            # components of {|f|<=0.5 rho^2} inside the intervals between poles
            poles = np.sort((n // 2 - s_) % n)
            S = sel.astype(int); starts = np.where((S == 1) & (np.roll(S, 1) == 0))[0]
            cnt = np.histogram(starts, bins=np.concatenate([[0], np.unique(poles), [n]]))[0]
            if len(cnt) > 1: cnt = np.concatenate([[cnt[0] + cnt[-1]], cnt[1:-1]])
            maxcomp = max(maxcomp, cnt.max() if len(cnt) else 0)
    print(f"   d={d} eps={eps}: min |f'|/(rho^2 (1+X^2)) on |f|<=rho^2/2: {wd:.3g}; max measure*rho^2/eta = {wm:.3g}; max number of components between two poles: {maxcomp}", flush=True)
