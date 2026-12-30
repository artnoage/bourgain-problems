"""Toy version of Step D.  P=27, one fast variable a (m=1), one further variable a_n (kept as a frequency k_n in {-2..2}).
Q, H have random coefficients with exponential decay and are separated by a random even sign S for |(n,k)|<=L and by g(n) for
|(n,k)|>L.  Substitute a=N_1 t, define S^D as in 5.8(1), compute the errors, correct by positivity with a cut-off theta_D(t,N_1 t)
that vanishes near a closed set, and check exact disjointness."""
import numpy as np
rng = np.random.default_rng(4)
P, L = 27, 4
g = lambda n: np.where(np.minimum(n % P, P - n % P) <= 3, -1, 1)          # |n|_P <= P/8
KN = np.arange(-2, 3)

for N1, dec in ((243, .02), (243, .04), (729, .01), (729, .02)):
    M = N1 * 81                                                   # grid on T, frequencies |n'| < M/2
    nmax, kmax = N1, 24                                           # box of the coefficients of Q^C, H^C
    n = np.arange(-nmax, nmax + 1); k = np.arange(-kmax, kmax + 1)
    NN, KK, KKn = np.meshgrid(n, k, KN, indexing="ij")
    S = g(NN).copy(); inner = np.maximum(np.maximum(np.abs(NN), np.abs(KK)), np.abs(KKn)) <= L
    r = rng.choice([-1, 1], NN.shape); r = np.where(r + r[::-1, ::-1, ::-1] == 0, np.sign(NN * 10007 + KK * 101 + KKn) * r, r)
    r = np.where(r == 0, 1, r); assert (r == r[::-1, ::-1, ::-1]).all()
    S = np.where(inner, r, S)
    def rnd():
        c = (rng.normal(size=NN.shape) + 1j * rng.normal(size=NN.shape)) * np.exp(-dec * (np.abs(NN) + 3 * np.abs(KK) + np.abs(KKn)))
        return (c + np.conj(c[::-1, ::-1, ::-1])) / 2
    Q = rnd() * (S == 1); H = rnd() * (S == -1)
    assert abs((Q * np.conj(H)).sum()) == 0
    # descent: frequency (n,k,kn) -> (n+N1 k, kn)
    def desc(F):
        out = np.zeros((M, len(KN)), complex); idx = (NN + N1 * KK) % M
        np.add.at(out, (idx.reshape(-1), (KKn + 2).reshape(-1)), F.reshape(-1)); return out
    assert nmax + N1 * kmax < M / 2
    Qd, Hd = desc(Q), desc(H)
    f = np.arange(M); f = np.where(f > M // 2, f - M, f)
    SD = np.repeat(g(f)[:, None], len(KN), 1)
    taken = np.zeros_like(SD)
    for (i, j, l) in np.argwhere(np.maximum(np.abs(NN), np.abs(KK)) <= L):
        SD[(n[i] + N1 * k[j]) % M, l] = S[i, j, l]; taken[(n[i] + N1 * k[j]) % M, l] += 1
    assert taken.max() == 1                                        # S^D is well defined
    neg = (-np.arange(M)) % M; assert (SD == SD[neg][:, ::-1]).all()  # S^D is even
    e1 = np.sqrt((np.abs(Qd) ** 2 * (SD == -1)).sum()); e2 = np.sqrt((np.abs(Hd) ** 2 * (SD == 1)).sum())
    # cut-off: theta(t, N1 t) with zero set {|t|<=r} u {t in arc, |N1 t - .3|<=.05}; a P-fibre has at most 2 zeros; it does not depend on a_n
    t = np.arange(M) / M; d = lambda x: np.abs((x + .5) % 1 - .5)
    pos = lambda x: np.minimum(1, np.maximum(0, x))
    th = pos((d(t) - .45 / P) * 60) * np.maximum(pos((d(t - .4) - .3 / P) * 60), pos((d(N1 * t - .3) - .05) * 5))
    nu = (th.reshape(P, -1) == 0).sum(0).max()
    def correct(F, V):
        psi = F * V
        def op(w): return np.fft.fft(th[:, None] * np.fft.ifft(w, axis=0), axis=0) * V
        w = np.zeros_like(psi); res = psi - op(w); p = res.copy(); rs = (np.abs(res) ** 2).sum(); r0 = rs; it = 0
        while rs > 1e-30 * r0 and it < 4000:
            Ap = op(p); a = rs / (np.conj(p) * Ap).sum().real; w += a * p; res -= a * Ap; r2 = (np.abs(res) ** 2).sum(); p = res + (r2 / rs) * p; rs = r2; it += 1
        return F - np.fft.fft(th[:, None] * np.fft.ifft(w, axis=0), axis=0), w, it
    QD, w1, i1 = correct(Qd, SD == -1); HD, w2, i2 = correct(Hd, SD == 1)
    zero = th == 0
    ch = max(np.abs((np.fft.ifft(QD - Qd, axis=0) * M)[zero]).max(), np.abs((np.fft.ifft(HD - Hd, axis=0) * M)[zero]).max())
    im = max(np.abs(QD - np.conj(QD[neg][:, ::-1])).max(), np.abs(HD - np.conj(HD[neg][:, ::-1])).max())
    print("N1=%d decay %.2f nu_P=%d: error before %.1e %.1e ; after: %.1e %.1e ; |w| %.1e %.1e ; change on the zero set %.1e ; reality %.1e ; int QH before %.1e after %.1e ; CG %d %d" % (
        N1, dec, nu, e1, e2, np.sqrt((np.abs(QD) ** 2 * (SD == -1)).sum()), np.sqrt((np.abs(HD) ** 2 * (SD == 1)).sum()), np.linalg.norm(w1), np.linalg.norm(w2), ch, im,
        abs((Qd * np.conj(Hd)).sum()), abs((QD * np.conj(HD)).sum()), i1, i2))
