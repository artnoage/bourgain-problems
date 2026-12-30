"""5.1/5.2, question (b): do small-amplitude solutions of (S1)-(S3) with a kink exist at all, and what do they have to satisfy?
Toy of a first state on the grid Z/N: p = 1 mod 4 prime, P = 81, sign S_1(n) = S_p(n) for |n| <= L and g_4(n) beyond (period 81), kink as in 5.1
with iota = 1/(40p).  Q~, H~ are made as in the text: normalised projections of Q_K, H_K, then the correction Q - theta w (conjugate gradients).
Reported: overlap of the spectra, sup of the active parts, and  I = int x d_t y  (must be -pi/8 = -0.392699)."""
import numpy as np, math, sys
from gad import smoothstep
def run(p, mult, Lfrac):
    P = 81; N = p * P * mult; t = np.arange(N) / N; t = np.where(t > .5, t - 1, t)
    io = 1 / (40 * p); c0, c1, c2, c3 = -io / 4, 0, io / 4, io / 2
    up = lambda s: smoothstep(s)                                     # 0 for s<=0, 1 for s>=1, smooth
    # b: -pi/2 near c0, 0 near c1, then up to 3pi/4 and back to pi/2; the time spent above pi/2 is tuned so that int sin 2b = 0
    s1 = (t - c0) / (c1 - c0); s2 = (t - c1) / (c2 - c1)
    def bb(h): return np.where(s2 <= 0, -np.pi / 2 * (1 - up((s1 - .1) / .8)), np.pi / 2 * up((s2 - .05) / .35) + h * (up((s2 - .4) / .15) - up((s2 - .75) / .15)))
    inn = (t >= c1) & (t <= c2); lo, hi = 0, np.pi / 4
    for _ in range(60):
        h = (lo + hi) / 2
        if np.sin(2 * bb(h))[inn].sum() > 0: lo = h
        else: hi = h
    b = bb(h); QK = np.where((t >= c0) & (t <= c2), np.cos(b), 0.0); QK[abs(QK) < 1e-15] = 0
    HK = np.where(inn, .5 * np.sin(b), 0.0); HK = np.where((t > c2), .5 * (1 - up((t - c3) / (io / 4))), HK)
    n = np.fft.fftfreq(N, 1 / N).astype(np.int64)
    leg = np.array([1] + [1 if pow(k, (p - 1) // 2, p) == 1 else -1 for k in range(1, p)]); Sp = leg[n % p]
    r = n % P; g = np.where(np.minimum(r, P - r) <= P / 8, -1, 1); L = int(Lfrac * N / 2); S1 = np.where(abs(n) <= L, Sp, g)
    F, Fi = np.fft.fft, lambda a: np.fft.ifft(a).real
    Q0 = Fi(F(QK) * (1 + Sp)) / (1 + 1 / p); H0 = Fi(F(HK) * (1 - Sp)) / (1 - 1 / p)
    theta = up((abs(t) - 1 / (20 * p)) / (.2 / p))
    def correct(f, V):
        mask = V; psi = Fi(F(f) * mask); w = np.zeros(N); r_ = psi.copy(); d = r_.copy(); rs = (r_ @ r_); r0 = rs; it = 0
        while rs > 1e-26 * max(r0, 1e-300) and it < 4000:
            Ad = Fi(F(theta * d) * mask); a = rs / (d @ Ad); w += a * d; r_ -= a * Ad; rn = r_ @ r_; d = r_ + rn / rs * d; rs = rn; it += 1
        return f - theta * w, it, abs(psi).max()
    Q, i1, s_1 = correct(Q0, S1 == -1); H, i2, s_2 = correct(H0, S1 == 1)
    x, y = Q - QK, H - HK
    ov = max(abs(F(Q))[S1 == -1].max(), abs(F(H))[S1 == 1].max()) / N
    dy = np.fft.ifft(2j * np.pi * np.where(abs(n) == N // 2, 0, n) * F(y)).real
    near = abs(t) <= 1 / (20 * p)
    print("p=%4d N=%8d L=%.2f*N/2: wrong-sign coefficients %.1e; sup|x|=%.3f sup|y|=%.3f (2/sqrt p = %.3f), active part on |t|<=1/(20p): %.1e; CG steps %d,%d, size of tails %.1e, %.1e;  int x dy = %.6f  (-pi/8 = %.6f); int xy = %.2e, int Q_K H_K = %.1e" % (
        p, N, Lfrac, ov, abs(x).max(), abs(y).max(), 2 / math.sqrt(p), max(abs(x[near]).max(), abs(y[near]).max()), i1, i2, s_1, s_2, (x * dy).mean(), -math.pi / 8, (x * y).mean(), (QK * HK).mean()))
for p in (29, 101, 257): run(p, 400, .5)
run(101, 400, .1)
