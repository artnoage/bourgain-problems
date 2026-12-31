"""Check of the second derivation of Step 2 (smoothing + exponential moments), in Z_N.

For weights w on S (sum w = 1), beta = 1, g = sum w_chi conj(chi), g' = average of k samples:
   E ||g' - g||_inf <= 2 eta + (1/lam) ( log(1/|N_eta|) + log 2 + 2 lam^2/k ),   N_eta = {y : sum w |chi(y)-1|^2 < eta^2},
for every eta, lam > 0; optimal lam: 2 eta + 2 sqrt(2 (log(1/|N_eta|)+log 2)/k).
Also the symmetrisation bound (5.3) of the text is compared.
"""
import math
import numpy as np

rng = np.random.default_rng(2)


def run(N, S, w, k, reps, name):
    S = np.asarray(S)
    w = np.asarray(w, float) / np.sum(w)
    y = np.arange(N)
    r2 = np.zeros(N)
    for c, ww in zip(S, w):
        r2 += ww * (2 - 2 * np.cos(2 * np.pi * c * y / N))
    a = np.zeros(N)
    np.add.at(a, S % N, w)
    g = np.fft.fft(a)                                     # sum w conj(chi)(x)
    act = sym = 0.0
    for _ in range(reps):
        smp = rng.choice(len(S), k, p=w)
        e = np.zeros(N)
        np.add.at(e, S[smp] % N, 1 / k)
        act += np.abs(np.fft.fft(e) - g).max() / reps
        e = np.zeros(N)
        np.add.at(e, S[smp] % N, rng.choice([-1, 1], k) / k)
        sym += 2 * np.abs(np.fft.fft(e)).max() / reps
    best = (9, 0, 0)
    for eta in np.linspace(0.01, 1.4, 140):
        mN = (r2 < eta ** 2).mean()
        b = 2 * eta + 2 * math.sqrt(2 * (math.log(1 / mN) + math.log(2)) / k)
        best = min(best, (b, eta, mN))
    print(f"N={N} {name} k={k}: E||g'-g|| = {act:.4f} <= symmetrised {sym:.4f}; second derivation bound {best[0]:.4f} (eta={best[1]:.2f}, |N_eta|={best[2]:.2e})")
    assert act <= best[0] and act <= sym * 1.02


for N, S, name in ((4096, range(1, 101), "S={1..100}"), (30030, range(1, 3001), "S={1..3000}"),
                   (3 ** 10, [3 ** j for j in range(10)], "S={3^j}"),
                   (3 ** 9, sorted({(3 ** i + 3 ** j) % 3 ** 9 for i in range(9) for j in range(i)}), "S={3^i+3^j}"),
                   (30030, rng.choice(np.arange(1, 30030), 2000, replace=False), "S=random 2000")):
    S = list(S)
    for k in (50, 400, 3000):
        run(N, S, np.ones(len(S)), k, 20, name + " uniform")
        run(N, S, rng.exponential(size=len(S)) ** 3, k, 20, name + " random weights")
