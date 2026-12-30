# Toy (I): the first state (Lemma 6.1) with a real kink.  p = 101, P = 81 (s = 5) instead of p large, P = 3^7.
# Everything lives on the grid Z/n, n = p*P*2^k, so the multipliers S_p, g, pi^i are exact (they are periodic mod n).
import numpy as np, sys, time
import scipy.fft as sf
from scipy.optimize import brentq
p = int(sys.argv[1]) if len(sys.argv) > 1 else 101
k2 = int(sys.argv[2]) if len(sys.argv) > 2 else 256
P = 81; s = 5; n = p * P * k2; iota = 1 / (25 * p); T0 = time.time()
t = np.arange(n) / n; tc = np.where(t >= .5, t - 1, t)
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def sm(x): return f0(x) / (f0(x) + f0(1 - x))
def say(*a): print(*a); sys.stdout.flush()
# kink: b on [c0,c2]
c0, c1, c2, c3 = -iota / 4, 0.0, iota / 4, iota / 2
def bfun(tt, om):       # -pi/2 -> 0 on [c0,c1], 0 -> pi/2+om -> pi/2 on [c1,c2]
    u = (tt - c0) / (c1 - c0); v = (tt - c1) / (c2 - c1)
    a = -np.pi / 2 * (1 - sm((u - .05) / .9))
    b = (np.pi / 2 + om) * sm((v - .03) / .42) - om * sm((v - .55) / .42)
    return np.where(tt < c1, a, b)
gr = np.linspace(c1, c2, 20001)
F = lambda om: np.trapezoid(np.sin(2 * bfun(gr, om)), gr)
om = brentq(F, 0.05, np.pi / 4 + .3)
def disc_int(om):
    b = bfun(tc, om); I = (tc >= c1) & (tc <= c2); return np.sin(2 * b[I]).sum()
om = brentq(disc_int, om - .05, om + .05)
b = bfun(tc, om); on02 = (tc >= c0) & (tc <= c2)
QK = np.where(on02, np.cos(b), 0.0); QK[np.abs(QK) < 1e-17] = 0
HK = np.where((tc >= c1) & (tc <= c2), .5 * np.sin(b), 0.0); HK = np.where(tc > c2, .5 * (1 - sm((tc - c3) / (iota / 4))), HK)
say("p=%d P=%d n=%d; overshoot b_max=pi/2+%.3f (<= 3pi/4: %s); int Q_K H_K = %.1e; sup|Q_K|=%.3f sup|H_K|=%.3f; points in F_0: %d" % (p, P, n, om, om <= np.pi / 4, (QK * HK).mean(), np.abs(QK).max(), np.abs(HK).max(), (np.abs(tc) <= iota).sum()))
nn = np.arange(n // 2 + 1)
leg = np.array([1] + [1 if pow(a, (p - 1) // 2, p) == 1 else -1 for a in range(1, p)]); Sp = leg[nn % p]
nP = np.minimum(nn % P, P - nn % P); g = np.where(4 * nP <= P, -1, 1)
rf = lambda x: sf.rfft(x, workers=8) / n
irf = lambda X: sf.irfft(X * n, n=n, workers=8)
Q0 = irf((1 + Sp) * rf(QK)) / (1 + 1 / p); H0 = irf((1 - Sp) * rf(HK)) / (1 - 1 / p)
Z = np.abs(tc) <= 1 / (12 * p)
say("(1) Q_0 = Q_K, H_0 = H_K on |t|<=1/(12p): %.1e %.1e ; sup|Q_0-Q_K| = %.4f, sup|H_0-H_K| = %.4f, 2/sqrt p = %.4f" % (np.abs((Q0 - QK)[Z]).max(), np.abs((H0 - HK)[Z]).max(), np.abs(Q0 - QK).max(), np.abs(H0 - HK).max(), 2 / np.sqrt(p)))
L = int(n * 0.3); S1 = np.where(nn <= L, Sp, g)
th = sm((np.abs(tc) * 12 * p - 1) / 1.5); assert (th[Z] == 0).all()
def corr(F, V, name, tol=1e-13, itmax=6000):
    psi = irf(np.where(V, rf(F), 0)); w = 0 * psi; r = psi.copy(); q = r.copy(); rr = (r * r).mean(); r0 = rr; it = 0; lo = 9
    while rr > tol ** 2 * r0 and it < itmax and rr > 1e-36:
        A = irf(np.where(V, rf(th * q), 0)); a = rr / (q * A).mean(); lo = min(lo, (q * A).mean() / (q * q).mean()); w += a * q; r -= a * A; rn = (r * r).mean(); q = r + rn / rr * q; rr = rn; it += 1
    say("   correction %s: ||psi||=%.2e, sup|theta w|=%.2e, it=%d, min Rayleigh seen %.2g [%.0fs]" % (name, r0 ** .5, np.abs(th * w).max(), it, lo, time.time() - T0)); return F - th * w
Qt = corr(Q0, S1 == -1, "Q"); Ht = corr(H0, S1 == 1, "H")
say("(2) forbidden coefficients: Q~ on {S_1=-1}: %.1e, H~ on {S_1=1}: %.1e; largest allowed: %.1e %.1e" % (np.abs(rf(Qt)[S1 == -1]).max(), np.abs(rf(Ht)[S1 == 1]).max(), np.abs(rf(Qt)).max(), np.abs(rf(Ht)).max()))
xt = Qt - QK; yt = Ht - HK
say("    sup|x~|=%.4f sup|y~|=%.4f; zero on |t|<=1/(12p): %.1e %.1e; int x~y~ = %.1e" % (np.abs(xt).max(), np.abs(yt).max(), np.abs(xt[Z]).max(), np.abs(yt[Z]).max(), (xt * yt).mean()))
xt[Z] = 0; yt[Z] = 0
# (3) Lemma 3.4 with the two covers by two arcs
phi = -xt * yt; q_ = n // P; pos = np.arange(q_); d = np.minimum(pos, q_ - pos) / n      # distance to P^{-1}Z
PH = np.roll(phi, 0).reshape(P, q_)
# sheets: over arc U1 (|t|<2/(36p) mod 1/P): sheet j = nearest multiple j/P; over U2: sheet j = [j/P,(j+1)/P]
near = lambda r1, r2: 1 - sm((d * 36 * p - r1) / (r2 - r1))      # =1 for d<=r1/(36p), 0 for d>=r2/(36p)
om1 = near(1.2, 1.9); om2 = 1 - om1                               # partition for (F1,F2): supp om1 in {d<2/(36p)}, supp om2 in {d>1/(36p)}
op1 = near(2.2, 2.9); op2 = 1 - op1                               # partition for (F2,F3)
def nullb(rs, J):
    rr = np.arange(P); rows = [np.cos(2 * np.pi * r * rr / P) for r in rs] + [np.sin(2 * np.pi * r * rr / P) for r in rs] + [np.eye(P)[j] for j in J]
    U, sv, Vt = np.linalg.svd(np.array(rows)); return Vt[(sv > 1e-9).sum():].T
def lem32(J):
    rr = np.arange(P); gs = [int(3 + x * (P - 4) / (2 * s)) for x in range(2 * s - len(J))]; assert not set(gs) & set(J)
    z = [f / P for f in J] + [(q + 1 / 3) / P for q in gs]
    B0 = np.prod([2 * np.sin(np.pi * (rr / P - a)) for a in z], axis=0); B1 = np.prod([2 * np.sin(2 * np.pi * (rr / P - a)) for a in z], axis=0)
    B0[list(J)] = 0; B1[list(J)] = 0; B0 /= np.abs(B0).max(); B1 /= np.abs(B1).max()
    N0 = nullb(range(-s, s + 1), J); N1 = nullb([2 * r for r in range(-s, s + 1)], J); pin = np.linalg.pinv(np.hstack([B0[:, None] * N0, B1[:, None] * N1]), rcond=1e-11)
    Jc = [x for x in range(P) if x not in J]
    M3 = np.array([np.cos(2 * np.pi * r * np.array(Jc) / P) / P for r in range(2 * s + 1)] + [np.sin(2 * np.pi * r * np.array(Jc) / P) / P for r in range(1, 2 * s + 1)]); rh = np.zeros(4 * s + 1); rh[0] = 1
    a1 = np.zeros(P); a1[Jc] = np.linalg.lstsq(M3, rh, rcond=None)[0]
    return B0, B1, N0 @ pin[:N0.shape[1]], N1 @ pin[N0.shape[1]:], a1, B0 ** 2 / (B0 ** 2).mean()
J0 = lem32((0,)); Je = lem32(())
# Over U1 the sheet of a point (j,pos) is j if pos is small and j+1 if pos is close to q_
right = pos > q_ // 2
def tosheet(v, U1):          # function on Z/P -> function on the points (j,pos)
    A = np.repeat(v[:, None], q_, axis=1)
    if U1: A[:, right] = np.roll(v, -1)[:, None]
    return A
def apply(G, psi, U1):       # linear map on fibres in the numbering of the sheets
    X = psi.copy()
    if U1: X[:, right] = np.roll(psi[:, right], 1, axis=0)
    Y = G @ X
    if U1: Y[:, right] = np.roll(Y[:, right], -1, axis=0)
    return Y
A1 = op1 * tosheet(J0[4], True) + op2 * tosheet(Je[4], False); A2 = op1 * tosheet(J0[5], True) + op2 * tosheet(Je[5], False)
bar = PH.mean(axis=0); lam = np.sqrt(np.abs(phi).max()); psi = PH - bar * A1 * A2
pairs = [(bar * A1 / lam, lam * A2, 2)]
for (B0, B1, G0, G1, _, _), om, U1, omt in ((J0, om1, True, near(1.9, 2.0)), (Je, om2, False, 1 - near(1.0, 1.2))):
    pairs.append((om * apply(G0, psi, U1) / lam, lam * omt * tosheet(B0, U1), 0)); pairs.append((om * apply(G1, psi, U1) / lam, lam * omt * tosheet(B1, U1), 1))
tot = sum(a * b_ for a, b_, _ in pairs)
say("(3) n_c = %d; sup|sum A_nu B_nu + x~ y~| = %.1e (sup|x~y~|=%.1e)" % (len(pairs), np.abs(tot - PH).max(), np.abs(phi).max()))
pis = {0: np.where(nP <= s, -1, 1), 1: np.where(np.isin(nn % P, [(2 * r) % P for r in range(-s, s + 1)]), -1, 1), 2: np.where((nP > 0) & (nP <= 2 * s), -1, 1)}
F1 = np.abs(tc) <= 1 / (36 * p)
for i, (a, b_, pi) in enumerate(pairs):
    fa = rf(a.reshape(n)); fb = rf(b_.reshape(n)); ex = nn > 0 if pi == 2 else nn >= 0
    say("    pair %d (pi^%d): sup|A|=%.3f sup|B|=%.3f (units ||phi||^(1/2)); forbidden: A %.1e, B %.1e%s; zero on F^(1): %.0e %.0e" % (i + 1, pi, np.abs(a).max() / lam, np.abs(b_).max() / lam, np.abs(fa[pis[pi] == -1]).max(), np.abs(fb[(pis[pi] == 1) & ex]).max(), "; A^(0)=%.1e, B^(0)=%.1e" % (abs(fa[0]), abs(fb[0])) if pi == 2 else "", np.abs(a.reshape(n)[F1]).max(), np.abs(b_.reshape(n)[F1]).max()))
x_all = np.abs(xt) + np.sqrt(3) * sum(np.abs(a.reshape(n)) for a, _, _ in pairs); y_all = np.abs(yt) + np.sqrt(3) * sum(np.abs(b_.reshape(n)) for _, b_, _ in pairs)
say("(4) amplitude of the first state (P=81 instead of 3^7): sup|x| <= %.3f, sup|y| <= %.3f = C_*/sqrt p with C_* = %.1f; (S6): %.1e" % (x_all.max(), y_all.max(), max(x_all.max(), y_all.max()) * np.sqrt(p), np.abs(xt * yt + tot.reshape(n)).max()))
