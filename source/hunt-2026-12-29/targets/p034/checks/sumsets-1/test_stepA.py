"""Numerical test of Steps 3 and 4 of the proof of Theorem A on Z/N (dual group Z/N): for random A, M, delta
the measure nu_M, the set E_M, the set S of the procedure in the proof of Fact 2 (c = delta), sigma = |S|^-1 |sum_S s|^2 dx,
mu_M = nu_M - nu_M * sigma: norm <= 2, coefficients <= delta, coefficient 0 at 0, the energy inequality of Step 4,
and the bound log(sup density of sigma) <= q(E_M) * C_3 log(2/eta), eta = (2 delta)^(1/2), C_3 = 7 (q by exhaustive search)."""
import numpy as np, random, math, itertools
rng = np.random.default_rng(5); random.seed(5)


def quasi(Q, N):
    sums = {0}
    for b in Q:                                  # quasi-independent iff all subset sums are different
        new = {(s + b) % N for s in sums}
        if new & sums:
            return False
        sums |= new
    return True


def rank(E, N):
    best = 0
    E = list(E)
    def rec(i, Q):
        nonlocal best
        best = max(best, len(Q))
        if len(Q) + len(E) - i <= best:
            return
        for j in range(i, len(E)):
            if quasi(Q + [E[j]], N):
                rec(j + 1, Q + [E[j]])
    rec(0, [])
    return best


cnt = 0; w1 = w2 = w3 = w4 = 0; empt = 0
for case in range(1500):
    N = random.choice([31, 32, 45, 60, 64, 101])
    A = random.sample(range(1, N), random.randint(1, 8))
    delta = random.choice([0.02, 0.05, 0.1, 0.25, 0.5])
    x = np.arange(N)
    ch = np.exp(2j * np.pi * np.outer(A, x) / N)
    M = random.choice([0.2, 0.6, 1.5]) * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A)))
    H = (M @ ch).real
    Z = np.exp(H).mean(); g = np.exp(H) / Z
    gh = np.fft.fft(g) / N
    E = [k for k in range(1, N) if abs(gh[k]) > delta]
    if E:
        S = {0}; c = delta
        while True:
            for y in E:
                U = S | {(s + y) % N for s in S}
                if len(U) >= (1 + c) * len(S):
                    S = U
                    break
            else:
                break
        f = np.zeros(N); f[list(S)] = 1
        sig = np.abs(np.fft.fft(f)) ** 2 / len(S)
        sh = (np.fft.fft(sig) / N).real
        assert sh.min() > -1e-9 and sh.max() < 1 + 1e-9 and min(sh[k] for k in E) >= 1 - delta - 1e-9
        L = math.log(sig.max())
        eta = math.sqrt(2 * delta)
        if len(E) <= 24:
            q = rank(E, N)
            w4 = max(w4, L / (q * 7 * math.log(2 / eta)))
    else:
        empt += 1
        sig = np.ones(N); sh = np.zeros(N); sh[0] = 1; L = 0
    conv = np.fft.ifft(np.fft.fft(g) * np.fft.fft(sig)).real / N
    mu = g - conv
    mh = np.fft.fft(mu) / N
    w1 = max(w1, np.abs(mu).mean()); w2 = max(w2, np.abs(mh).max() / delta); assert abs(mh[0]) < 1e-9
    left = (H * conv).mean(); right = 4 * L + 4 * math.log(np.exp(H / 4).mean())
    w3 = max(w3, left - right)
    assert np.abs(mu).mean() <= 2 and np.abs(mh).max() <= delta * (1 + 1e-6) and left <= right + 1e-9
    cnt += 1
print("cases", cnt, " E_M empty:", empt, "  max norm of mu_M %.4f (<= 2)   max |mu^|/delta %.6f (<= 1)   max (left - right) in Step 4 %.4f (<= 0)   max log(density)/(C_3 log(2/eta) q) %.3f" % (w1, w2, w3, w4))
