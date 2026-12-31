"""Section 5 as a whole on a concrete example: Gamma_1 = F_2^n, X = r independent elements modulo Gamma_1, fibres = random independent d-subsets.
For 2-groups the coefficient of N^t at (sum_{x in I_0} x) + w is int w prod_{x in I_0} (1/2) Re(t_x psi(S_x)); it is computed for all w, all I_0 with |I_0| <= 3;
for |I_0| >= 4 it is at most 2^{-|I_0|} <= 1/16 trivially, and random samples are computed.
Output: max coefficient by |I_0|, the mean over t of int p^t N^t, the bound sup_g sum_x |S_x(g)| sqrt(d) for ||p^t||, and the quotient (a lower bound for
sup |int p dnu| / ||p|| over nu with the given coefficients)."""
import itertools, math
import numpy as np
rng = np.random.default_rng(2)
def psi(u): return u / np.maximum(1.0, np.abs(u))
def wht(a):
    a = a.copy(); n = a.shape[-1]; h = 1
    while h < n:
        a = a.reshape(a.shape[:-1] + (n // (2 * h), 2, h)) if False else a
        b = a.reshape(a.shape[0], -1, 2, h)
        a = np.stack([b[:, :, 0] + b[:, :, 1], b[:, :, 0] - b[:, :, 1]], axis=2).reshape(a.shape[0], n)
        h *= 2
    return a / n
def independent(n, d):
    while True:
        v = {0}; H = []
        for _ in range(d):
            a = int(rng.integers(1, 1 << n))
            if a in v: break
            v |= {w ^ a for w in v}; H.append(a)
        if len(H) == d: return H
for n, r, ds in ((10, 40, (3, 5, 7, 9)), (12, 40, (4, 7, 10, 12))):
    N = 1 << n; g = np.arange(N)
    pop = np.array([bin(i).count('1') & 1 for i in range(N)])
    for d in ds:
        S = np.zeros((r, N), complex); fib = []
        for x in range(r):
            H = independent(n, d); fib.append(H)
            for h in H: S[x] += np.exp(2j * np.pi * rng.random()) * (1 - 2.0 * pop[g & h])
        S /= math.sqrt(d)
        ov = max(max(np.bincount([a ^ b for a in fib[i] for b in fib[j]])) for i in range(r) for j in range(i))
        f = psi(S); t = np.exp(2j * np.pi * rng.random(r)); R = 0.5 * (t[:, None] * f).real
        m = {1: np.abs(wht(R)).max()}
        for k in (2, 3):
            best = 0; batch = []
            for I in itertools.combinations(range(r), k):
                batch.append(np.prod(R[list(I)], axis=0))
                if len(batch) == 256: best = max(best, np.abs(wht(np.array(batch))).max()); batch = []
            if batch: best = max(best, np.abs(wht(np.array(batch))).max())
            m[k] = best
        smp = np.array([np.prod(R[rng.choice(r, size=k, replace=False)], axis=0) for k in range(4, 12) for _ in range(40)])
        m['>=4 (sample)'] = np.abs(wht(smp)).max()
        mean = math.sqrt(d) / 4 * np.minimum(np.abs(S), np.abs(S) ** 2).mean(axis=1).sum()
        norm = math.sqrt(d) * np.abs(S).sum(axis=0).max()
        print(f"n={n} |X|={r} log|G1|={n * math.log(2):.2f} d={d:2d} max overlap={ov}: coefficients " + ' '.join(f"|I0|={k}: {v:.4f}" for k, v in m.items()) +
              f"; mean int pN = {mean:.2f} (>= sqrt(d)|X|/16 = {math.sqrt(d) * r / 16:.2f}); ||p|| <= {norm:.2f}; quotient {mean / norm:.3f}", flush=True)
