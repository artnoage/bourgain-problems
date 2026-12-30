"""Question (b): a COMPLETE numerical state of level e = 7 (P = 2187, the patterns Pi_7 of the text) with all of (S1)-(S6), on the grid Z/N.
 x = x~(t) + sum_nu rho(b^nu) A_nu(t),  y = y~(t) + sum_nu rho(b^nu) B_nu(t),  nu = 1..5,  a = (b^1..b^5), O = F_0, E = empty.
usage: python3 t52_fullstate.py p     (p = 101: quick; p = 1009: iota < 1e-5 as demanded in 5.1)"""
import numpy as np, scipy.fft as sf, math, sys, time
from gad import smoothstep as up
p = int(sys.argv[1]); e = 7; P = 3 ** e; s = P // 16; N = p * P * 36; NP = N // P; half = NP // 2; io = 1 / (100 * p); T0 = time.time()
rf = lambda a: sf.rfft(a, workers=8); irf = lambda a: sf.irfft(a, n=N, workers=8)
nn = np.arange(N // 2 + 1, dtype=np.int64)
leg = np.array([1] + [1 if pow(k, (p - 1) // 2, p) == 1 else -1 for k in range(1, p)], dtype=np.int8)
r = (nn % P).astype(np.int32); ar = np.minimum(r, P - r); L = N // 4
Sp = leg[nn % p]; S1 = np.where(nn <= L, Sp, np.where(ar <= P / 8, -1, 1)).astype(np.int8)
W = int(math.ceil(io * N)) + 2; ti = np.arange(-W, W + 1) / N; c0, c1, c2, c3 = -io / 4, 0, io / 4, io / 2
s1 = (ti - c0) / (c1 - c0); s2 = (ti - c1) / (c2 - c1); inn = (ti >= c1) & (ti <= c2)
bb = lambda h: np.where(s2 <= 0, -np.pi / 2 * (1 - up((s1 - .1) / .8)), np.pi / 2 * up((s2 - .05) / .35) + h * (up((s2 - .4) / .15) - up((s2 - .75) / .15)))
lo, hi = 0, np.pi / 4
for _ in range(60):
    h = (lo + hi) / 2
    if np.sin(2 * bb(h))[inn].sum() > 0: lo = h
    else: hi = h
b = bb(h); qk = np.where((ti >= c0) & (ti <= c2), np.cos(b), 0.0); qk[abs(qk) < 1e-15] = 0
hk = np.where(inn, .5 * np.sin(b), 0.0); hk = np.where(ti > c2, .5 * (1 - up((ti - c3) / (io / 4))), hk)
QK = np.zeros(N); HK = np.zeros(N); QK[np.arange(-W, W + 1) % N] = qk; HK[np.arange(-W, W + 1) % N] = hk
V = int(.3 * N / p); th = np.ones(N); tv = np.arange(-V, V + 1) / N; th[np.arange(-V, V + 1) % N] = up((abs(tv) - 2 * io) / (.2 / p))
def correct(f0, mask):
    psi = irf(rf(f0) * mask); w = np.zeros(N); r_ = psi.copy(); d = r_.copy(); rs = r_ @ r_; r0 = rs; it = 0
    while rs > 1e-27 * r0 and it < 400:
        Ad = irf(rf(th * d) * mask); a = rs / (d @ Ad); w += a * d; r_ -= a * Ad; rn = r_ @ r_; d *= rn / rs; d += r_; rs = rn; it += 1
    return f0 - th * w, it
Q, i1 = correct(irf(rf(QK) * (1 + Sp)) / (1 + 1 / p), S1 == -1); H, i2 = correct(irf(rf(HK) * (1 - Sp)) / (1 - 1 / p), S1 == 1)
xt, yt = Q - QK, H - HK
e1 = abs(rf(Q))[S1 == -1].max() / N; e2 = abs(rf(H))[S1 == 1].max() / N; del Q, H
Z = np.arange(-int(2 * io * N), int(2 * io * N) + 1) % N
print("p=%d N=%d e=%d P=%d iota=%.2e; (S1) for k=0: %.1e %.1e (CG %d,%d); sup|x~|=%.4f sup|y~|=%.4f; |x~|,|y~| on |t|<=2 iota: %.1e  [%.0fs]" % (
    p, N, e, P, io, e1, e2, i1, i2, abs(xt).max(), abs(yt).max(), max(abs(xt[Z]).max(), abs(yt[Z]).max()), time.time() - T0), flush=True)
xt[Z] = 0; yt[Z] = 0
dy = irf(rf(yt) * 2j * np.pi * np.where(nn == N // 2, 0, nn)); print("int x~ dy~ = %.6f (-pi/8 = %.6f)" % ((xt * dy).mean(), -math.pi / 8)); del dy
phi = -xt * yt; print("int phi = %.2e, sup|phi| = %.2e" % (phi.mean(), abs(phi).max()))
# ---- flux removal as in Lemmas 3.2-3.4, F^(i) = {|t| <= (1+i/3) iota}
rho = [io * (1 + i / 3) for i in range(4)]; dl = io / 3; j = np.arange(P); lam = math.sqrt(abs(phi).max())
d_or = np.minimum(np.arange(NP), NP - np.arange(NP)) / N; d_ce = abs(np.arange(NP) - half) / N
cent = lambda a: np.roll(a, half).reshape(P, NP); unc = lambda M: np.roll(M.reshape(-1), -half)
def right_inverse(J):
    g = [x for x in np.round(np.linspace(0, P, 2 * s, endpoint=False)).astype(int) + 3 if True][:2 * s - len(J)]
    z = np.array([f / P for f in J] + [(x + 1 / 3) / P for x in (g if not J else [y for y in np.round(np.linspace(0, P, 2 * s, endpoint=False)).astype(int)[1:]])])
    assert len(z) == 2 * s and len(set(np.round(z * 3 * P).astype(int) % (3 * P))) == 2 * s
    B0 = np.prod(2 * np.sin(np.pi * (j[:, None] / P - z[None, :])), 1); B1 = np.prod(2 * np.sin(2 * np.pi * (j[:, None] / P - z[None, :])), 1)
    B0[J] = 0; B1[J] = 0; B0 /= abs(B0).max(); B1 /= abs(B1).max()
    Jc = np.setdiff1d(j, J); n = len(Jc); rr = np.arange(0, s + 1)
    C0 = np.concatenate([np.cos(2 * np.pi * np.outer(rr, Jc) / P), np.sin(2 * np.pi * np.outer(rr[1:], Jc) / P)]) * math.sqrt(2 / P)
    C1 = np.concatenate([np.cos(2 * np.pi * np.outer(2 * rr, Jc) / P), np.sin(2 * np.pi * np.outer(2 * rr[1:], Jc) / P)]) * math.sqrt(2 / P); C0[0] /= math.sqrt(2); C1[0] /= math.sqrt(2)
    m = len(C0); M = np.zeros((n + 2 * m, 2 * n)); M[:n, :n] = np.diag(B0[Jc]); M[:n, n:] = np.diag(B1[Jc]); M[n:n + m, :n] = C0; M[n + m:, n:] = C1
    ew, U = np.linalg.eigh(M @ M.T); keep = ew > 1e-10 * ew[-1]
    R_ = M.T @ (U[:, keep] / ew[keep]) @ U[:n, keep].T                         # minimal-norm right inverse, psi on J^c -> (A_0, A_1) on J^c
    T = np.zeros((2, P, P)); T[0][np.ix_(Jc, Jc)] = R_[:n]; T[1][np.ix_(Jc, Jc)] = R_[n:]
    print("   J=%s: null directions %d, next eigenvalue %.1e, sup-norm of the right inverse %.1f" % (J, (~keep).sum(), ew[keep][0], abs(T).sum(2).max())); return B0, B1, T
pi = [np.where(ar <= s, -1, 1), np.where(np.isin(r, [(2 * x) % P for x in range(-s, s + 1)]), -1, 1), np.where((ar > 0) & (ar <= 2 * s), -1, 1)]
sx = abs(xt).copy(); sy = abs(yt).copy(); tot = np.zeros(N); worst = 0; F1 = np.arange(-int(rho[1] * N), int(rho[1] * N) + 1) % N
def pair(A, B, k, name):
    global sx, sy, tot, worst
    a, b_ = abs(rf(A)) / N, abs(rf(B)) / N; ea = a[pi[k] == -1].max(); m = pi[k] == 1
    if k == 2: ea = max(ea, a[0]); m = m.copy(); m[0] = False
    eb = b_[m].max(); worst = max(worst, ea, eb); sx += math.sqrt(3) * abs(A); sy += math.sqrt(3) * abs(B); tot += A * B
    print("   pair %-7s pi^%d: wrong classes %.1e / %.1e; sup|A|=%.3f sup|B|=%.3f; on F^(1): %.1e  [%.0fs]" % (name, k, ea, eb, abs(A).max(), abs(B).max(), max(abs(A[F1]).max(), abs(B[F1]).max()), time.time() - T0), flush=True)
om_p = 1 - up((d_ce - rho[2] - .1 * dl) / (.8 * dl))                            # omega'_1 (centred numbering), omega'_2 = 1 - omega'_1
fr = np.fft.fftfreq(P, 1 / P); D = (np.where(abs(fr) > 2 * s, 1.0, 0.0) * P / (P - 4 * s - 1)); D = np.fft.ifft(D).real
al1 = unc(1 - D[:, None] * om_p[None, :]); al2 = unc(1 - np.cos(2 * np.pi * j / P)[:, None] * om_p[None, :])
bar = phi.reshape(P, NP).mean(0); barf = np.tile(bar, P)
pair(barf * al1 / lam, lam * al2, 2, "first"); psi = phi - barf * al1 * al2; del al1, al2, barf
for beta, J in ((1, [0]), (2, [])):
    B0, B1, T = right_inverse(J); d = d_ce if beta == 1 else d_or
    w1 = lambda d: 1 - up((d - rho[1] - .1 * dl) / (.3 * dl)); om = w1(d) if beta == 1 else 1 - w1(d)
    omt = 1 - up((d - rho[1] - .5 * dl) / (.4 * dl)) if beta == 1 else up((d - rho[1] - .02 * dl) / (.07 * dl))
    assert (omt[om > 0] == 1).all(); M = cent(psi) if beta == 1 else psi.reshape(P, NP); col = om > 0; back = unc if beta == 1 else (lambda X: X.reshape(-1))
    if beta == 1: assert abs(M[0, col]).max() == 0
    for i, Bi in enumerate((B0, B1)):
        A = np.zeros((P, NP)); A[:, col] = (T[i] @ M[:, col]) * om[col] / lam; BB = lam * Bi[:, None] * omt[None, :]
        c = math.sqrt(max(abs(BB).max(), 1e-300) / max(abs(A).max(), 1e-300)); pair(back(A * c).copy(), back(BB / c).copy(), i, "beta=%d" % beta)
print("(S6): sup |x~ y~ + sum A B| = %.1e;   (S1) carriers: worst %.1e" % (abs(tot - phi).max(), worst))
al = max(sx.max(), sy.max()); print("(S4): bound for sup|x|, sup|y| over all b: %.3f, %.3f  (times sqrt p: %.1f)" % (sx.max(), sy.max(), al * math.sqrt(p)))
print("(S5): max over M = 3^7..3^13 of (floor(2 iota M)+1)/M = %.2e <= 1/400;  |O| = 2 iota = %.2e" % (max((math.floor(2 * io * 3 ** k) + 1) / 3 ** k for k in range(7, 14)), 2 * io))
