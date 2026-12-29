"""Numerical examples for item 9 of the audit of note_lossfree_n_ge_3.tex.  Floating point: observation only, no proof.

Periodic model: f_c(X) = a_c e(c.X) on a large box, c = k/N; the quotient ||sum f_c||_p / (sum ||f_c||_p^2)^{1/2} becomes
    ||sum_k a_k e(k.x + |k|^2 t)||_{L^p(T^{d+1})} / |a|_2 ,   d = n-1.
E1  a_k = 1 on {0..N-1}^d for n = 3, 4 (the norm factorises over the coordinates for fixed t)
E2  a line of N caps in R^3 (one coordinate only)
E3  n = 3: best coefficient vector found by the monotone power iteration, N = 4, 8, 16
E4  n = 3: several frequencies per cap (long packets in some caps, short packets in others, unequal masses), N = 2..5
All numbers printed are the quotient of norms (not its p-th power).
"""
import sys, time
import numpy as np, scipy.fft as sf
rng = np.random.default_rng(29122026)

def flat(N, ps, dims, ox=4, ot=8):
    """returns {(d,p): quotient}; t-average over [0,1/2] by symmetry (midpoint rule)"""
    M, Tn = ox * N, ot * N * N // 2
    k = np.arange(N); acc = {(d, p): 0.0 for d in dims for p in ps}
    bs = max(1, min(Tn, 2**24 // M))
    for s in range(0, Tn, bs):
        t = (np.arange(s, min(s + bs, Tn)) + 0.5) / (2 * Tn)
        c = np.zeros((len(t), M), dtype=np.complex128)
        c[:, :N] = np.exp(2j * np.pi * ((np.outer(t, k * k)) % 1.0))
        a2 = np.abs(sf.fft(c, axis=1, workers=8))**2 / N
        for p in ps:
            v = (a2 ** (p / 2)).mean(1)
            for d in dims:
                acc[(d, p)] += (v ** d).sum()
    return {k_: (v / Tn) ** (1 / k_[1]) for k_, v in acc.items()}

print("E1/E2  quotient for all-ones coefficients")
P3, P4, P1 = (2.5, 2.9, 3.0, 3.1, 3.5, 3.9, 4.0), (2.5, 2.6, 8 / 3, 2.8, 3.2, 10 / 3), (3.0, 4.0, 5.0, 5.9, 6.0)
allp = sorted(set(P3 + P4 + P1))
print("   n=3 box  p =", P3, "| n=4 box  p =", tuple(round(p, 3) for p in P4), "| line in R^3  p =", P1)
for N in (4, 8, 16, 32, 64, 128, 256, 512):
    r = flat(N, allp, (1, 2, 3))
    print("  N=%4d " % N, ' '.join('%.4f' % r[(2, p)] for p in P3), ' | ', ' '.join('%.4f' % r[(3, p)] for p in P4), ' | ',
          ' '.join('%.4f' % r[(1, p)] for p in P1), flush=True)

# ---------------------------------------------------------------- E3
def ratio_and_grad(a, N, p, M, Tn, ph):
    """a: N x N coefficients; returns L^p norm and the gradient direction A^*(|F|^{p-2}F)"""
    S, G = 0.0, np.zeros_like(a)
    for s in range(0, Tn, 64):
        e = ph[s:s + 64]
        c = np.zeros((len(e), M, M), dtype=np.complex128); c[:, :N, :N] = a[None] * e
        F = sf.fft2(c, workers=8)
        A = np.abs(F); w = A ** (p - 2); S += (w * A * A).sum()
        G += (sf.ifft2(w * F, workers=8)[:, :N, :N] * np.conj(e)).sum(0)
    nrm = (S / (Tn * M * M)) ** (1 / p)
    return nrm, G

print("E3  n = 3, power iteration a <- A^*(|F|^{p-2}F), best quotient over several starts")
for p in (2.9, 3.0, 4.0):
    for N in (4, 8, 16):
        M, Tn = 4 * N, 8 * N * N
        k = np.arange(N); t = (np.arange(Tn) + 0.5) / Tn
        ph = np.exp(2j * np.pi * ((t[:, None, None] * (k[:, None]**2 + k[None, :]**2)) % 1.0))
        best = 0.0
        starts = 6 if N < 16 else 3
        for st in range(starts):
            if st == 0:
                a = np.ones((N, N), complex)
            elif st == 1:
                a = np.exp(-((k[:, None] - (N - 1) / 2)**2 + (k[None, :] - (N - 1) / 2)**2) / (N / 3)**2).astype(complex)
            else:
                a = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) * rng.random((N, N))**(2 * st)
            a /= np.linalg.norm(a)
            last = 0
            for it in range(40 if N < 16 else 15):
                nrm, G = ratio_and_grad(a, N, p, M, Tn, ph)
                if nrm - last < 1e-6:
                    break
                last = nrm; a = G / np.linalg.norm(G)
            best = max(best, nrm)
        print("  p=%.1f N=%2d  best quotient %.4f" % (p, N, best), flush=True)

# ---------------------------------------------------------------- E4
print("E4  n = 3, caps with several frequencies: quotient ||F||_p/(sum||f_c||_p^2)^{1/2} and the quotient of (1.1), int|F|^p/(m^{q-1}E)")
def e4(N, p, trials):
    # frequencies (2k+j, |2k+j|^2 + mm), j in {0,1}^2, mm in {-2..2}; x-period 2N, t-period (2N)^2
    M, Tn = 8 * N, 64 * N * N
    M = min(M, 64); q = p / 2
    out = [0.0, 0.0]
    x = np.arange(M)
    for tr in range(trials):
        caps = []
        for k1 in range(N):
            for k2 in range(N):
                amp = 10.0 ** rng.uniform(-1.0, 1.0) if tr % 2 else 1.0
                kind = rng.integers(0, 3)             # 0: one frequency (long), 1: few, 2: all (short packet)
                fr = [(2 * k1 + j1, 2 * k2 + j2, mm) for j1 in (0, 1) for j2 in (0, 1) for mm in range(-2, 3)]
                if kind == 0:
                    fr = [fr[rng.integers(len(fr))]]
                elif kind == 1:
                    fr = [fr[i] for i in rng.choice(len(fr), 5, replace=False)]
                shift = rng.random(3) * (tr % 3 > 0)
                co = [amp * np.exp(2j * np.pi * np.dot(shift, (a, b, m))) for a, b, m in fr]
                caps.append((fr, co))
        F2, nF, sup2, l2, lp = None, 0.0, np.zeros(len(caps)), np.zeros(len(caps)), np.zeros(len(caps))
        for s in range(0, Tn, 32):
            t = (np.arange(s, min(s + 32, Tn))) / Tn
            tot = np.zeros((len(t), M, M), dtype=np.complex128)
            for ic, (fr, co) in enumerate(caps):
                c = np.zeros((len(t), M, M), dtype=np.complex128)
                for (a, b, m), cc in zip(fr, co):
                    c[:, a, b] += cc * np.exp(2j * np.pi * t * (a * a + b * b + m))
                f = sf.fft2(c, workers=8); A2 = np.abs(f)**2
                sup2[ic] = max(sup2[ic], A2.max()); l2[ic] += A2.sum(); lp[ic] += (A2**q).sum()
                tot += f
            nF += (np.abs(tot)**p).sum()
        V = Tn * M * M
        nF /= V; l2 /= V; lp /= V
        out[0] = max(out[0], nF**(1 / p) / np.sqrt((lp**(2 / p)).sum()))
        out[1] = max(out[1], nF / (sup2.sum()**(q - 1) * l2.sum()))
    return out
for p in (2.9, 3.0):
    for N, tr in ((2, 12), (3, 10), (4, 8), (5, 6)):
        o = e4(N, p, tr)
        print("  p=%.1f N=%d  max over %d random configurations: %.4f   %.4f" % (p, N, tr, o[0], o[1]), flush=True)
