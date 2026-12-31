"""Numerical test of (4.1) and of the form with constant 1, for the maximiser nu^M and its own active characters.
G = T, discretised by N points.  For random A, M, delta: nu^M = g dx by the dual problem, T = Act(M) u {0},
S' = an interval or a sumset, S = S' + T, c = 1 - |S'|/|S|, weights and k as in Lemma 4 with nu = nu^M.
With Y = |A|^{-1} sum Re a (so that X = d Y) and s = 2 kappa^2 d the inequalities read
   (4.1)      omega <= 2c + (2/s) (log|S| + 2 D_M + log iint e^{sY(x-x')} dnu_M dnu_M)
   (const 1)  omega <=  c + (1/s) (log|S| + 2 D_M + log iint e^{sY(x-x')} dnu_M dnu_M)
for every s > 0.  Printed: the largest quotient left side / right side with the best s, also with the exact number
D(nu_2 || nu^M x nu^M) in place of log|S|."""
import numpy as np, math, re, time, random
src = open("test_variational.py").read()
src = src[:src.index("t0 = time.time()")].replace("N = 96", "N = 192")
exec(src)
rng = np.random.default_rng(11); random.seed(11)


def onb(phi, nu):
    G = (phi * nu) @ phi.conj().T
    return np.linalg.solve(np.linalg.cholesky(G), phi)


def kernel(S, nu):
    s = np.exp(1j * np.outer(S, x)); n = len(S)
    e = onb(s, nu)
    for it in range(20000):
        kd = np.einsum("ix,ix->x", e, e.conj()).real
        if np.abs(kd - n).max() < 1e-9:
            break
        e = onb(e * np.sqrt(n / kd), nu)
    K = e.T @ e.conj()
    return np.abs(K) ** 2 / n


t0 = time.time()
stat = []; skipped = 0; noact = 0
B = 24
for case in range(30):
    m = random.randint(2, 9)
    A = np.array(sorted(random.sample(range(1, 16), m)))
    delta = random.choice([0.05, 0.1, 0.2, 0.35])
    size = random.choice([0.3, 0.7, 1.2])
    M = size / math.sqrt(m) * (rng.normal(size=(B, m)) + 1j * rng.normal(size=(B, m)))
    chA = np.exp(1j * np.outer(A, x))
    H = (M @ chA).real
    c0, g, V, it = solve(H, delta)
    gap = (V - primal(H, g)).max()
    assert gap < 1e-7, gap
    gh = np.abs(np.fft.fft(g, axis=-1)[:, 1:KM + 1]) / N
    Y = chA.real.mean(0)
    for i in range(B):
        act = [int(k) for k in ks if gh[i, k - 1] > delta - 1e-7]
        if not act:
            noact += 1
        T = sorted(set([0] + act + [-k for k in act]))
        nu = g[i] / N
        om, _ = omega_of(g[i], act, A)
        Z = np.exp(H[i]).mean(); dm = np.exp(H[i]) / Z
        DM = math.log(Z) - V[i]
        conv = np.fft.ifft(np.abs(np.fft.fft(dm)) ** 2).real / N
        best = (9, None)
        for R in (0, 1, 2, 3, 5, 8, 12):
            for kind in (0, 1):
                if kind == 0:
                    Sp = list(range(-R, R + 1))
                else:
                    if R > 3: continue
                    Sp = {0}
                    for _ in range(R):
                        Sp = {a + b for a in Sp for b in T}
                    Sp = sorted(Sp)
                S = sorted({a + b for a in Sp for b in T} | set(Sp)); n = len(S)
                if nu.max() * n > 0.4 or max(S) - min(S) > N // 2:
                    skipped += 1
                    continue
                c = 1 - len(Sp) / n
                k = kernel(S, nu)
                assert np.abs(k @ nu - 1).max() < 1e-6 and k.max() <= n * (1 + 1e-6)
                D2 = float((nu[:, None] * nu[None, :] * k * np.log(np.maximum(k, 1e-300))).sum())
                assert D2 <= math.log(n) + 1e-9
                ss = np.exp(np.linspace(-2, 4, 60))
                lg = np.array([math.log((conv * np.exp(s * Y)).mean()) for s in ss])
                r41 = min(2 * c + 2 / s * (math.log(n) + 2 * DM + l) for s, l in zip(ss, lg))
                r1 = min(c + 1 / s * (math.log(n) + 2 * DM + l) for s, l in zip(ss, lg))
                r1D = min(c + 1 / s * (D2 + 2 * DM + l) for s, l in zip(ss, lg))
                stat.append((om / r41, om / r1, om / r1D, om, c, n, len(act)))
                assert om <= r1D + 1e-6, (om, r1D, A, delta, S, Sp)
st = np.array(stat)
print("cases (M, S', S):", len(st), " skipped (grid too coarse):", skipped, " maximisers without active characters:", noact)
print("largest omega/right side:  (4.1) %.4f   constant 1 with log|S| %.4f   constant 1 with D(nu_2||nu x nu) %.4f" % tuple(st[:, :3].max(0)))
print("omega from %.3f to %.3f, c from %.3f to %.3f, |S| up to %d, active characters k>0 up to %d" % (st[:, 3].min(), st[:, 3].max(), st[:, 4].min(), st[:, 4].max(), st[:, 5].max(), st[:, 6].max()))
print("seconds", round(time.time() - t0, 1))
