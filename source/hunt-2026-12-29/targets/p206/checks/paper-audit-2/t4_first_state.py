"""First state (Lemma 6.1) with small primes p: Q0 = (1+1/p)^{-1}(1+S_p)Qk, H0 = (1-1/p)^{-1}(1-S_p)Hk."""
import numpy as np
from math import pi
for p in (13, 29, 101, 401, 1009):
    G = 4000                                  # points per interval of length 1/p; iota = 1/(400p) -> 10 points
    G = 8000; n = p * G
    iota = 20 / n                             # = 1/(400 p)
    m = 80                                    # finer kink grid: rescale so that iota corresponds to m*... points
    # use a grid that resolves the kink: only multiples of 1/p shifts matter, so work on [-1/(2p),1/(2p)) x Z/p
    g = 200000                                # points on one interval of length 1/p
    s = (np.arange(g) - g // 2) / g / p
    io = 1 / (400 * p)
    c0, c1, c2, c3 = -io / 4, 0, io / 4, io / 2
    def sm(x): x = np.clip(x, 0, 1); return x ** 3 * (10 - 15 * x + 6 * x * x)
    def kink(lam):
        b = np.full(g, np.nan)
        a = (s >= c0) & (s <= c1); b[a] = -pi / 2 * (1 - sm((s[a] - c0) / (c1 - c0)))
        a2 = (s > c1) & (s <= c2); x = (s[a2] - c1) / (c2 - c1); b[a2] = pi / 2 * sm(x) + lam * 16 * x ** 3 * (1 - x) ** 3 * 4 * sm(x)
        Q = np.where(np.isnan(b), 0, np.cos(np.nan_to_num(b)))
        H = np.zeros(g); H[a2] = .5 * np.sin(b[a2]); a3 = (s > c2) & (s <= c3); H[a3] = .5
        a4 = (s > c3) & (s < .75 * io); H[a4] = .5 * (1 - sm((s[a4] - c3) / (.25 * io)))
        return Q, H, b
    lo, hi = 0., 3.
    for _ in range(60):
        mid = (lo + hi) / 2; Q, H, b = kink(mid)
        if (Q * H).sum() > 0: lo = mid
        else: hi = mid
    Q, H, b = kink(lo)
    leg = -np.ones(p); leg[(np.arange(1, p) ** 2) % p] = 1; leg[0] = 0
    kap = (1 + leg * np.sqrt(p)) / p; kap[0] = 1 / p
    # Q0(s + j/p) = (1+1/p)^{-1} (delta_{j0} + kappa(-j)) Q(s)   (kappa is even)
    wq = (kap + (np.arange(p) == 0)) / (1 + 1 / p); wh = ((np.arange(p) == 0) - kap) / (1 - 1 / p)
    assert abs(wq[0] - 1) < 1e-12 and abs(wh[0] - 1) < 1e-12
    # spectra: DFT in j at residue r:  sum_j w_j e(-rj/p) -> multiplier; must be 0 for S=-1 resp. S=1
    mq = np.fft.fft(wq); mh = np.fft.fft(wh); S = np.where(leg == 0, 1, leg)
    dH = np.gradient(H, s)
    A_k = (Q * dH).sum() * (s[1] - s[0])
    print("p=%5d  max b=%.3f  int QkHk=%.1e  multipliers off the allowed classes %.1e %.1e ; sup|x|sqrt p=%.3f sup|y|sqrt p=%.3f (<=2(1+..));  int Qk dHk - pi/8 = %.1e;  int Q0 dH0 / (pi/8) = %.2e ; (S6) defect before flux removal: int xy = %.2e" % (
        p, np.nanmax(b), (Q * H).sum() / g / p, np.abs(mq[S == -1]).max(), np.abs(mh[S == 1]).max(), np.abs(wq[1:]).max() * np.sqrt(p), np.abs(wh[1:]).max() * np.sqrt(p) * .5,
        A_k - pi / 8, (wq * wh).sum() * A_k / (pi / 8), (wq[1:] * wh[1:]).sum() * (Q * H).sum() / g / p))
print("note: sum_j wq wh = 1 - (1-1/p^2)^{-1} sum_{j != 0} kappa(j)^2 = 0 exactly")
