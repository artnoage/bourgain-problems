# Toy IV: step D (5.8) alone, with L FIXED and N_1 = 3^f growing.  One fast variable a (m = 1), no further variables.
# Checked: (i) the positivity constant c_0 of Lemma 2.3 does not go to 0 when N_1 grows; (ii) the wrong-sign part after the
# substitution a = N_1 t goes to 0; (iii) the correction theta_D w is small in sup norm, vanishes on the frozen set and removes
# the wrong-sign part exactly.  P = 81, g_e with the threshold P/8 of the text, |R^-| = 20, |R^0| = 21, nu_P(theta_D) <= 4.
import numpy as np, sys, time
import scipy.fft as sf
from scipy.linalg import eigh_tridiagonal
P = 81; L = int(sys.argv[1]) if len(sys.argv) > 1 else 4
FS = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [4, 5, 6, 7]
T0 = time.time()
def say(*a): print(*a); sys.stdout.flush()
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def sm(x): return f0(x) / (f0(x) + f0(1 - x))
def dist(x, y): return np.abs((x - y + 0.5) % 1 - 0.5)
def theta(t, a):
    s1 = sm((dist(t, 0.0) - 0.005) / 0.04); s2 = sm((dist(t, 0.4) - 0.010) / 0.04); s3 = sm((dist(a, 0.3) - 0.15) / 0.2)
    return s1 * (1 - (1 - s2) * (1 - s3))
def gP(n): r = np.abs(n) % P; r = np.minimum(r, P - r); return np.where(8 * r <= P, -1, 1)
Rm = [r for r in range(P) if 3 * P < 8 * r < 5 * P]; R0 = [r for r in range(P) if 8 * min(r, P - r) <= P]
# ---- state before the descent: Q^C, H^C on T x T with spectra separated by S^C (k odd: +, k even: - for |(n,k)| <= L; g_e(n) beyond)
nt, na = (int(sys.argv[3]) if len(sys.argv) > 3 else 1024), 64
t = np.arange(nt)[:, None] / nt; a = np.arange(na)[None, :] / na
nf = np.fft.fftfreq(nt, 1 / nt).astype(int)[:, None]; kf = np.fft.fftfreq(na, 1 / na).astype(int)[None, :]
low = np.maximum(np.abs(nf), np.abs(kf)) <= L
SC = np.where(low, np.where(kf % 2 != 0, 1, -1), gP(nf) * np.ones_like(kf))
an = lambda t0, q: (1 - q * q) / (1 - 2 * q * np.cos(2 * np.pi * (t - t0)) + q * q)
Q0 = 0.2 * an(0.13, 0.70) * np.cos(2 * np.pi * a) + 0.1 * an(0.61, 0.72) * np.cos(6 * np.pi * a + 1.0)
H0 = 0.15 * an(0.77, 0.72) + 0.15 * an(0.29, 0.70) * np.cos(4 * np.pi * a + 0.5)
th = theta(t, a)
F2 = lambda X: sf.fft2(X) / (nt * na)
I2 = lambda C: sf.ifft2(C * nt * na).real
def cg(apply, psi, ip, tol=1e-12, itmax=20000):
    """conjugate gradients; also returns the smallest Ritz value (from the Lanczos matrix), an estimate of c_0 from above"""
    w = np.zeros_like(psi); r = psi.copy(); p = r.copy(); rr = ip(r, r); r0 = rr; it = 0; al_, be_ = [], []
    while rr > tol ** 2 * r0 and it < itmax and r0 > 1e-60:
        A = apply(p); pA = ip(p, A); al = rr / pA; w += al * p; r -= al * A; rn = ip(r, r); be = rn / rr; p = r + be * p; rr = rn; it += 1; al_.append(al); be_.append(be)
    if it < 2: return w, it, np.nan
    al_, be_ = np.array(al_), np.array(be_); d = 1 / al_; d[1:] += be_[:-1] / al_[:-1]; e = np.sqrt(be_[:-1]) / al_[:-1]
    return w, it, eigh_tridiagonal(d, e, select="i", select_range=(0, 0), eigvals_only=True)[0]
def fix2(X, V, nm):
    pr = lambda Z: I2(np.where(V, F2(Z), 0)); psi = pr(X); w, it, lo = cg(lambda p: pr(th * p), psi, lambda x, y: (x * y).mean())
    Y = X - th * w; say("  %s: wrong-sign part ||psi||_2=%.2e, correction sup|theta w|=%.2e, it=%d, remaining forbidden coefficient %.1e" % (nm, np.sqrt((psi ** 2).mean()), np.abs(th * w).max(), it, np.abs(np.where(V, F2(Y), 0)).max())); return Y
nu = max((theta((x + np.arange(P)) / P, y) == 0).sum() for x in np.linspace(0, 1, 97) for y in np.linspace(0, 1, 60))
say("P=%d L=%d |R^-|=%d |R^0|=%d nu_P(theta_D)=%d (2 nu <= |R|: %s)" % (P, L, len(Rm), len(R0), nu, 2 * nu <= min(len(Rm), len(R0))))
QC = fix2(Q0, SC == -1, "Q^C"); HC = fix2(H0, SC == 1, "H^C")
say("  sup|Q^C|=%.3f sup|H^C|=%.3f, int Q^C H^C = %.1e" % (np.abs(QC).max(), np.abs(HC).max(), (QC * HC).mean()))
cQ = F2(QC); cH = F2(HC)
# ---- descent
for f in FS:
    N = 3 ** f; kmax = na // 2 - 1; nmax = nt // 2 - 1
    M = sf.next_fast_len(2 * (kmax * N + nmax) + 1 + 2 * 4 * N, real=True); tt = np.arange(M) / M
    n1 = np.arange(M // 2 + 1)
    def down(C):
        D = np.zeros(M // 2 + 1, complex)
        for k in range(-kmax, kmax + 1):
            for sgn in (1,):
                idx = np.arange(-nmax, nmax + 1) + N * k; ok = idx >= 0
                np.add.at(D, idx[ok], C[np.arange(-nmax, nmax + 1)[ok] % nt, k % na])
        return D
    SD = gP(n1).copy()
    for k in range(0, L + 1):
        for n in range(-L, L + 1):
            if n + N * k >= 0: SD[n + N * k] = 1 if k % 2 else -1
    thd = theta(tt, (N * tt) % 1)
    rf = lambda x: sf.rfft(x, workers=4) / M; irf = lambda c: sf.irfft(c * M, n=M, workers=4)
    out = []
    for nm, C, sg in (("Q", cQ, -1), ("H", cH, 1)):
        V = SD == sg; X = irf(down(C)); pr = lambda z: irf(np.where(V, rf(z), 0)); psi = pr(X)
        w, it, lo = cg(lambda p: pr(thd * p), psi, lambda x, y: (x * y).mean()); Y = X - thd * w
        # c_0 on the whole space {spec in V}: start the same iteration with a random right-hand side
        rnd = pr(np.random.default_rng(0).standard_normal(M)); _, _, c0 = cg(lambda p: pr(thd * p), rnd, lambda x, y: (x * y).mean(), tol=1e-9, itmax=3000)
        out.append((Y, thd * w))
        say("  N_1=3^%d %s: wrong-sign part max coeff %.1e, l2 %.1e; c_0=%.3e; correction sup|theta_D w|=%.1e (it=%d); after it: forbidden coefficient %.1e; on the frozen set |theta_D w|=%.0e  [%.0fs]"
            % (f, nm, np.abs(np.where(V, rf(X), 0)).max(), np.sqrt((psi ** 2).mean()), c0, np.abs(thd * w).max(), it, np.abs(np.where(V, rf(Y), 0)).max(), np.abs((thd * w)[thd == 0]).max(), time.time() - T0))
    say("        int Q^D H^D = %.1e; sup of all changes %.1e" % ((out[0][0] * out[1][0]).mean(), max(np.abs(out[0][1]).max(), np.abs(out[1][1]).max())))
