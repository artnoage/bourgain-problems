# Toy (II'), complete stage with the exact correction of step D (small absolute L; the amplitude is then not controlled, only exactness is tested).
# Based on toy_stage2.py: faster version of toy_stage.py: default correction, gadget step C, correction with theta_C, descent a = N t, exact flux removal (step E).
# One pair gadget (TYPE 1 or 2).  P = 81 instead of 3^e, e >= 7.  Formulas literally those of 5.7, 5.8(1), 5.9, Lemmas 3.2-3.4.
# New variables live on finite groups: carriers rho = +-1, v_G on K_v = (Z/2)^{l+1} (symmetric reduction in w_2..w_l by Krawtchouk polynomials).
# Array layout: F[a, b1, w1, w0, j, b, t]
import numpy as np, sys, time
from math import comb
import scipy.fft as sf
W8 = 8
TYPE = int(sys.argv[1]) if len(sys.argv) > 1 else 1
R = int(sys.argv[2]) if len(sys.argv) > 2 else 8
FE = int(sys.argv[3]) if len(sys.argv) > 3 else 9
LABS = int(sys.argv[4]) if len(sys.argv) > 4 else 16
l = R + 2; P = 81; s = P // 16; N = 3 ** FE; n = 2 * N; eps2 = 0.004; alpha = 1.0
L = LABS
T0 = time.time()
def say(*a): print(*a); sys.stdout.flush()
t = np.arange(n) / n; tc = (t + 0.5) % 1 - 0.5
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def sm(x): return f0(x) / (f0(x) + f0(1 - x))
kap = 6 * eps2
def prof(x): return kap * sm(2 * x) + (1 - kap) * sm(2 * x - 1)
t1, t2, h = 0.30, 0.38, 0.03
rho = prof((t - t1) / h) * prof((t2 - t) / h)
c = rho * (1 + 0.15 * np.cos(2 * np.pi * 7 * t)); cp = rho * (1 - 0.10 * np.sin(2 * np.pi * 5 * t))
sg = np.array([1.0, -1.0])
jj = np.arange(l); pj = np.array([comb(l - 1, j) for j in jj]) / 2.0 ** (l - 1)
w1 = sg[:, None, None]; w0 = sg[None, :, None]; Sig = (2 * jj - (l - 1))[None, None, :]
one3 = np.ones((2, 2, l)); w1 = w1 * one3; w0 = w0 * one3; Sig = Sig * one3
phi = R * w1 + Sig; pv = one3 * pj / 4
isZ = np.abs(phi - 1) < 1e-9; Aset = isZ & (w0 > 0); Bset = isZ & (w0 < 0); AB = isZ
m = np.where(w1 > 0, 1 / (2 * R), (R - 1) / (2 * R))
E = lambda F: (pv * F).sum()
o = (~isZ).astype(float); bas = [one3, w1, Sig]
G3 = np.array([[E(o * x * y) for y in bas] for x in bas])
lam = sum(q * b for q, b in zip(np.linalg.solve(G3, [0, -1 / R, 0]), bas)); lam0 = sum(q * b for q, b in zip(np.linalg.solve(G3, [1, 0, 0]), bas))
mu_ = np.sqrt(E(o * lam ** 2) / E(o))
chi = 2 ** (l + 1) * m * Bset + o * (lam + mu_ * w0 * w1); chip = 2 ** (l + 1) * m * Aset + o * (lam - mu_ * w0 * w1); chi0 = o * lam0
def ekr(r, j): return sum((-1) ** (r - i) * comb(j, i) * comb(l - 1 - j, r - i) for i in range(0, r + 1) if i <= j and r - i <= l - 1 - j)
Eh = np.array([[ekr(r, j) / np.sqrt(comb(l - 1, r)) for j in jj] for r in range(l)]); Tf = Eh * pj[None, :]
assert np.allclose(Tf @ Eh.T, np.eye(l))
def had(G, ax, fw):
    a0 = np.take(G, 0, ax); a1 = np.take(G, 1, ax); f = 0.5 if fw else 1.0
    return np.stack([(a0 + a1) * f, (a0 - a1) * f], axis=ax)
def fx(F):   # characters of the finite variables (real)
    G = np.moveaxis(np.tensordot(F, Tf.T, axes=([4], [0])), -1, 4)
    for ax in (0, 1, 2, 3, 5): G = had(G, ax, True)
    return G
def ix(G):
    for ax in (0, 1, 2, 3, 5): G = had(G, ax, False)
    return np.moveaxis(np.tensordot(G, Eh, axes=([4], [0])), -1, 4)
rf = lambda F: sf.rfft(F, axis=-1, workers=W8) / n
irf = lambda C: sf.irfft(C * n, n=n, axis=-1, workers=W8)
nn = np.arange(n // 2 + 1); nP = np.minimum(nn % P, P - nn % P); g = np.where(4 * nP <= P, -1, 1)   # threshold P/4 instead of P/8: in the toy nu/P is 9/81 (text: 3.1e-3), so a larger |R| is needed for a comparable nu/|R|
def corr(Fk, V, th, sel, name, tol=1e-12, itmax=3000):
    """Fk[kappa..., t] character coefficients; for the columns sel: subtract theta(t) w, spec w in V, P_V(theta w) = P_V F."""
    X = Fk[sel]; psi = irf(np.where(V, rf(X), 0)); w = np.zeros_like(psi); r = psi.copy(); p = r.copy(); rr = (r * r).mean(-1); r0 = rr.copy(); it = 0; lo = 1e9
    act = r0 > 1e-40
    while it < itmax and np.any(act & (rr > tol ** 2 * r0.max())):
        Ap = irf(np.where(V, rf(th * p), 0)); pAp = (p * Ap).mean(-1); pp = (p * p).mean(-1); ok = (pAp > 0) & (rr > 1e-3 * tol ** 2 * r0.max())
        a = np.where(ok, rr / np.where(ok, pAp, 1), 0); lo = min(lo, (pAp[ok] / pp[ok]).min()); w += a[:, None] * p; r -= a[:, None] * Ap; rn = (r * r).mean(-1)
        be = np.where(ok, rn / np.where(ok, rr, 1), 0); p = r + be[:, None] * p; rr = np.where(ok, rn, rr); it += 1
    X -= th * w; Y = Fk.copy(); Y[sel] = X
    res = np.sqrt((np.abs(np.where(V, rf(X), 0)) ** 2).sum(-1).max())
    say("   correction %s: cols=%d |V|=%d ||psi||_2=%.2e -> residual %.1e, sup_t|theta w| (single col)=%.2e, it=%d, min Rayleigh seen=%.3g  [%.0fs]" % (name, sel.sum(), V.sum(), np.sqrt(r0.sum()), res, np.abs(th * w).max(), it, lo, time.time() - T0))
    return Y
# ---------- state after step B:  x^B = c xhat, y^B = c' yhat  (b1: carrier with small parts of the wrong parity)
e1 = 0.006 * (1 + 0.5 * np.cos(2 * np.pi * 11 * t)); e2 = 0.006 * (1 + 0.5 * np.sin(2 * np.pi * 13 * t))
full = (2, 2, 2, 2, l, 2, n)
S = lambda x, ax: np.asarray(x).reshape([-1 if i == ax else 1 for i in range(7)])
a7 = S(sg, 0); b17 = S(sg, 1); b7 = S(sg, 5); Tt = lambda F: S(F, 6); V7 = lambda F: F[None, None, :, :, :, None, None]
if TYPE == 1: xh = alpha + Tt(e1) * a7 * b17; yh = Tt(alpha - e1 * e2 / alpha) * a7 + Tt(e2) * b17
else:         xh = Tt(alpha - e1 * e2 / alpha) * a7 + Tt(e1) * b17; yh = alpha + Tt(e2) * a7 * b17
say("TYPE %d R=%d l=%d P=%d N=3^%d n=%d L=%d L/N=%.3f" % (TYPE, R, l, P, FE, n, L, L / N))
say("avg_b(xhat yhat) - q0h0:", np.abs((xh * yh).mean(axis=1, keepdims=True) - alpha ** 2 * a7).max())
bq = 0.9 * sm((tc + 0.010) / 0.004) * sm((-0.0005 - tc) / 0.004); bh = 0.7 * sm((tc - 0.0005) / 0.004) * sm((0.010 - tc) / 0.004)
if TYPE == 1: Qf = Tt(bq) * np.ones((2, 1, 1, 1, 1, 1, 1)); Hf = Tt(bh) * a7
else:         Qf = Tt(bq) * a7; Hf = Tt(bh) * np.ones((2, 1, 1, 1, 1, 1, 1))
theta = np.clip(sm((np.abs(tc) - 0.014) / 0.02), 0, 1)
sig0 = 1 if TYPE == 1 else -1; par = np.array([1, -1]); low = nn <= L
SBlow = sig0 * par[:, None] * par[None, :]                  # S^B(n,k,k_b1) for |n|<=L   [k,kb1]
def fx2(F): return had(had(F, 0, True), 1, True)
def ix2(F): return had(had(F, 0, False), 1, False)
xB0 = np.broadcast_to(Tt(c) * xh, (2, 2, 1, 1, 1, 1, n))[:, :, 0, 0, 0, 0]; yB0 = np.broadcast_to(Tt(cp) * yh, (2, 2, 1, 1, 1, 1, n))[:, :, 0, 0, 0, 0]
Qf2 = np.broadcast_to(Qf, (2, 2, 1, 1, 1, 1, n))[:, :, 0, 0, 0, 0]; Hf2 = np.broadcast_to(Hf, (2, 2, 1, 1, 1, 1, n))[:, :, 0, 0, 0, 0]
QBk = corr(fx2(Qf2 + xB0), (~low) & (g == -1), theta, SBlow == 1, "Q^B"); HBk = corr(fx2(Hf2 + yB0), (~low) & (g == 1), theta, SBlow == -1, "H^B")
SB = np.where(low, SBlow[:, :, None], g)
say("   forbidden coefficients of Q^B, H^B: %.1e %.1e" % (np.abs(np.where(SB == -1, rf(QBk), 0)).max(), np.abs(np.where(SB == 1, rf(HBk), 0)).max()))
QB = ix2(QBk)[:, :, None, None, None, None, :]; HB = ix2(HBk)[:, :, None, None, None, None, :]; xB = QB - Qf; yB = HB - Hf
# ---------- step C
th1 = sm((rho - eps2) / eps2); th2 = sm((rho - 3 * eps2) / eps2)
X = 1 + Tt(th1) * ((1 - Tt(th2)) * (V7(chi0) - 1) + Tt(th2) * (V7(chi) - 1)); Xp = 1 + Tt(th1) * ((1 - Tt(th2)) * (V7(chi0) - 1) + Tt(th2) * (V7(chip) - 1)); Psi = 1 - Tt(th1) * V7(phi)
f = 1 - AB.astype(float); avf2 = E(f ** 2); Wv = V7(pv)
W1 = (X * Xp * Wv).sum(axis=(2, 3, 4), keepdims=True); W2 = (Psi ** 2 * Wv).sum(axis=(2, 3, 4), keepdims=True)
ev = lambda F: (F + F[::-1]) / 2
od = lambda F: (F - F[::-1]) / 2
B2 = lambda F: np.broadcast_to(F, (2, 2, 1, 1, 1, 1, n))
if TYPE == 1: Gam = W1 * B2(ev(xh * np.ones((2, 1, 1, 1, 1, 1, 1))) * od(yh)).mean(axis=1, keepdims=True) + W2 * B2(od(xh * np.ones((2, 1, 1, 1, 1, 1, 1))) * ev(yh)).mean(axis=1, keepdims=True)
else:         Gam = W1 * B2(od(xh) * ev(yh * np.ones((2, 1, 1, 1, 1, 1, 1)))).mean(axis=1, keepdims=True) + W2 * B2(ev(xh) * od(yh * np.ones((2, 1, 1, 1, 1, 1, 1)))).mean(axis=1, keepdims=True)
lamp = np.sqrt(eps2) * alpha; on = (rho > 0).astype(float); isl = Tt(on)
AG = Tt(c) * lamp * V7(f); BG = -Tt(cp) * Gam * V7(f) / (lamp * avf2)
if TYPE == 1: xC = isl * (ev(xB) * X + od(xB) * Psi + b7 * AG) + (1 - isl) * xB; yC = isl * (od(yB) * Xp + ev(yB) * Psi + b7 * BG) + (1 - isl) * yB
else:         xC = isl * (od(xB) * X + ev(xB) * Psi + b7 * AG) + (1 - isl) * xB; yC = isl * (ev(yB) * Xp + od(yB) * Psi + b7 * BG) + (1 - isl) * yB
xC = np.broadcast_to(xC, full); yC = np.broadcast_to(yC, full)
say("sizes: sup|A_G|=%.3f sup|B_G|=%.3f, W1 max %.3f, W1 for rho>=4eps2: %.1e" % (np.abs(AG).max(), np.abs(BG).max(), W1.max(), np.abs(W1[..., rho >= 4 * eps2]).max()))
W6 = V7(pv) / 4
say("avg_n(x^C* y^C*): sup over (t,a) = %.1e" % np.abs((xC * yC * W6).sum(axis=(1, 2, 3, 4, 5))).max())
cQ = fx(Qf + xC); cH = fx(Hf + yC); del xC, yC
r_ = S(np.arange(l), 4); k1 = S(np.arange(2), 2); k0 = S(np.arange(2), 3); kb = S(np.arange(2), 5); kp = S(par, 0)
inC0 = ((k1 == 1) & (k0 == 0) & (r_ == 0)) | ((k1 == 0) & (k0 == 0) & (r_ == 1)); sk = np.where(inC0, -1, 1)
gad0 = (k1 == 0) & (k0 == 0) & (r_ == 0) & (kb == 0)
Sg = np.broadcast_to(np.where(kb == 0, (1 if TYPE == 1 else -1) * sk * kp, kp), full[:-1] + (1,))[..., 0]; gad = np.broadcast_to(~gad0, full[:-1] + (1,))[..., 0]
say("claim 5.7(2): sup of columns of Q^C* with k_gad!=0, S_gad=-1: %.1e ; of H^C* with S_gad=+1: %.1e" % (np.abs(cQ[gad & (Sg == -1)]).max(), np.abs(cH[gad & (Sg == 1)]).max()))
th3 = np.where(rho >= 2 * eps2, 0.0, sm((2 * eps2 - rho) / (1.0 * eps2))); thC = theta * th3
say("nu_P(theta_C)=%d, |R-|=%d, |R0|=%d" % ((thC <= 0).reshape(P, n // P).sum(axis=0).max(), 40, 41))
cQ = corr(cQ, (~low) & (g == -1), thC, gad & (Sg == 1), "Q^C"); cH = corr(cH, (~low) & (g == 1), thC, gad & (Sg == -1), "H^C")
SC = np.where(~gad[..., None], SB[:, :, None, None, None, None, :], np.where(low, Sg[..., None], g))
mx = lambda C, S_, v: max(np.abs(np.where(S_[i, j] == v, rf(C[i, j]), 0)).max() for i in range(2) for j in range(2))
say("forbidden coefficients of Q^C, H^C w.r.t. S^C: %.1e %.1e" % (mx(cQ, SC, -1), mx(cH, SC, 1)))
QC = ix(cQ); HC = ix(cH); del cQ, cH
AB7 = V7(AB); WG = Tt(rho > 2 * eps2) & AB7; FG = Tt(rho >= 3 * eps2) & AB7
xc = QC - Qf; yc = HC - Hf
say("on W_G: sup|x y|=%.1e ; on W_G minus F_G: sup|x|,|y| = %.1e %.1e" % (np.abs(np.where(WG, xc * yc, 0)).max(), np.abs(np.where(WG & ~FG, xc, 0)).max(), np.abs(np.where(WG & ~FG, yc, 0)).max()))
xr = np.where(WG, 0, xc); yr = np.where(WG, 0, yc)
say("active part after step C: sup|x^C|=%.4f sup|y^C|=%.4f (alpha=1, 8/R bound of the text for smooth version; here chi<=%.3f off B); frozen parts sup %.1f, %.1f" % (np.abs(xr).max(), np.abs(yr).max(), np.abs(chi[~Bset]).max(), np.abs(np.where(WG, xc, 0)).max(), np.abs(np.where(WG, yc, 0)).max()))
say("avg_n(x^C y^C) sup = %.1e ; near F_0: sup|x^C|,|y^C| for |t|<=.014: %.1e %.1e" % (np.abs((xr * yr * W6).sum(axis=(1, 2, 3, 4, 5))).max(), np.abs(xr[..., np.abs(tc) <= .014]).max(), np.abs(yr[..., np.abs(tc) <= .014]).max()))
del xc, yc
# ---------- step D: a = N t: on the grid t=i/(2N) this is a = i mod 2
even = np.arange(n) % 2 == 0
dn = lambda F: np.where(even, F[0], F[1])
QD = dn(QC); HD = dn(HC); xD = dn(xr); yD = dn(yr); QfDt = dn(np.broadcast_to(Qf, (2, 1, 1, 1, 1, 1, n))); HfDt = dn(np.broadcast_to(Hf, (2, 1, 1, 1, 1, 1, n)))
del QC, HC, xr, yr
def fxD(F):
    G = np.moveaxis(np.tensordot(F, Tf.T, axes=([3], [0])), -1, 3)
    for ax in (0, 1, 2, 4): G = had(G, ax, True)
    return G
SD = np.broadcast_to(g, (2, 2, 2, l, 2, n // 2 + 1)).copy(); SCb = np.broadcast_to(SC, (2, 2, 2, 2, l, 2, n // 2 + 1))
SD[..., :L + 1] = SCb[0][..., :L + 1]; SD[..., N - L:N + 1] = SCb[1][..., L::-1]
cQD = rf(fxD(QD)); cHD = rf(fxD(HD)); eQ = np.abs(np.where(SD == -1, cQD, 0)); eH = np.abs(np.where(SD == 1, cHD, 0))
say("step D: wrong-sign part of Q^down: max coeff %.1e, l2 %.1e ; of H^down: %.1e, %.1e" % (eQ.max(), np.sqrt((eQ ** 2).sum()), eH.max(), np.sqrt((eH ** 2).sum())))
del cQD, cHD, eQ, eH, SCb
# exact correction of step D (Lemmas 2.3, 2.4) with theta_D(t,v), zero set = (F^C)^[r_1]
th0 = sm((np.abs(tc) - 0.0135) / 0.02); thAB = th0 * np.where(rho >= 2.1 * eps2, 0.0, sm((2.1 * eps2 - rho) / (1.0 * eps2)))
thD = np.where(AB[None, :, :, :, None, None], thAB, th0); assert (thD[..., np.abs(tc) <= .0135] == 0).all()
say("nu_P(theta_D)=%d ; |R| = 40, 41 (needed: >= 2 nu for Lemma 2.3)" % (thAB <= 0).reshape(P, n // P).sum(axis=0).max())
def ixD(G):
    for ax in (0, 1, 2, 4): G = had(G, ax, False)
    return np.moveaxis(np.tensordot(G, Eh, axes=([3], [0])), -1, 3)
wD = (pv / 4)[None, :, :, :, None, None] / n
def corrD(F, V, name, tol=1e-10, itmax=6000):
    PV = lambda Z: ixD(irf(np.where(V, rf(fxD(Z)), 0)))
    psi = PV(F); w = np.zeros_like(psi); r = psi.copy(); p = r.copy(); rr = (r * r * wD).sum(); r0 = rr; it = 0; lo = 9
    while rr > tol ** 2 * r0 and it < itmax:
        A = PV(thD * p); pA = (p * A * wD).sum(); lo = min(lo, pA / (p * p * wD).sum()); a = rr / pA; w += a * p; r -= a * A; rn = (r * r * wD).sum(); p = r + (rn / rr) * p; rr = rn; it += 1
        if it % 200 == 0: say("      it %d  residual %.1e  [%.0fs]" % (it, (rr / r0) ** .5, time.time() - T0))
    G = F - thD * w; say("   step D correction %s: ||error||_2=%.2e, sup|theta_D w|=%.2e, it=%d, min Rayleigh %.2g, remaining forbidden coefficient %.1e  [%.0fs]" % (name, r0 ** .5, np.abs(thD * w).max(), it, lo, np.abs(np.where(V, rf(fxD(G)), 0)).max(), time.time() - T0)); return G
Q1 = corrD(QD, SD == -1, "Q^D"); H1 = corrD(HD, SD == 1, "H^D"); xD = xD + (Q1 - QD); yD = yD + (H1 - HD); QD, HD = Q1, H1; del Q1, H1, SD
say("   x^D, y^D on Phi^{-1}(F^(4)): %.1e %.1e" % (np.abs(np.where(thD == 0, xD, 0)).max(), np.abs(np.where(thD == 0, yD, 0)).max()))
pD = (pv / 4)[None, :, :, :, None, None]
phi0 = (xD * yD * pD).sum(axis=(0, 1, 2, 3, 4))
say("sup|phi_0| = %.2e, int phi_0 = %.2e, int Q H = %.2e, int Q_f H_f = %.1e" % (np.abs(phi0).max(), phi0.mean(), (QD * HD * pD).sum() / n, ((QD - xD) * (HD - yD) * pD).sum() / n))
# ---------- step E: exact flux removal
def mufun(d): return sm(d)
mu0 = sm((np.abs(tc) - 0.012) / 0.001)                                  # zero on F^(2), one off F^(3) for v not in A u B
muAB = mu0 * np.where(rho >= 2.5 * eps2, 0.0, sm((2.5 * eps2 - rho) / (0.25 * eps2)))
pAB = E(AB.astype(float)); den = pAB * muAB + (1 - pAB) * mu0
ph = {}
for nm, mu in (("AB", muAB), ("oth", mu0)): ph[nm] = np.where(den > 0, -phi0 * mu / np.where(den > 0, den, 1), 0.0)
say("step E: |avg_n phi + phi_0| sup = %.1e, sup|phi|=%.2e, int phi=%.2e" % (np.abs(pAB * ph["AB"] + (1 - pAB) * ph["oth"] + phi0).max(), max(np.abs(ph[k]).max() for k in ph), (pAB * ph["AB"] + (1 - pAB) * ph["oth"]).mean()))
F1 = {"AB": (np.abs(tc) <= .011) | (rho >= 2.75 * eps2), "oth": np.abs(tc) <= .011}
F2 = {"AB": (np.abs(tc) <= .012) | (rho >= 2.5 * eps2), "oth": np.abs(tc) <= .012}
F3 = {"AB": (np.abs(tc) <= .013) | (rho >= 2.25 * eps2), "oth": np.abs(tc) <= .013}
say("nu_P(F^(3)) = %d (AB), %d (other); 2s = %d" % (F3["AB"].reshape(P, -1).sum(0).max(), F3["oth"].reshape(P, -1).sum(0).max(), 2 * s))
rr = np.arange(P); DFT = lambda A: np.fft.fft(A, axis=0) / P
def dist(r): r = r % P; return np.minimum(r, P - r)
Z0 = [r for r in range(-s, s + 1)]; Z1 = [2 * r for r in range(-s, s + 1)]
def nullb(rs, J):       # real functions on Z/P, zero on J, with vanishing Fourier coefficients at rs
    rows = [np.cos(2 * np.pi * r * rr / P) for r in rs] + [np.sin(2 * np.pi * r * rr / P) for r in rs] + [np.eye(P)[j] for j in J]
    U, sv, Vt = np.linalg.svd(np.array(rows)); rk = (sv > 1e-9).sum(); return Vt[rk:].T
cache = {}
def lem32(J):
    if J in cache: return cache[J]
    gs = [x for x in range(P) if x not in J][:: max(1, (P - len(J)) // max(1, 2 * s - len(J)))][: 2 * s - len(J)]
    z = [f_ / P for f_ in J] + [(q + 1 / 3) / P for q in gs]; assert len(z) == 2 * s
    B0 = np.prod([2 * np.sin(np.pi * (rr / P - z_)) for z_ in z], axis=0); B1 = np.prod([2 * np.sin(2 * np.pi * (rr / P - z_)) for z_ in z], axis=0)
    B0[list(J)] = 0; B1[list(J)] = 0; B0 /= np.abs(B0).max(); B1 /= np.abs(B1).max()
    N0 = nullb(Z0, J); N1 = nullb(Z1, J); Mx = np.hstack([B0[:, None] * N0, B1[:, None] * N1]); pin = np.linalg.pinv(Mx, rcond=1e-11)
    G0 = N0 @ pin[: N0.shape[1]]; G1 = N1 @ pin[N0.shape[1]:]
    # Lemma 3.3
    a2 = B0 ** 2 / (B0 ** 2).mean(); rs = range(-2 * s, 2 * s + 1); Jc = [x for x in range(P) if x not in J]
    M3 = np.array([np.cos(2 * np.pi * r * np.array(Jc) / P) / P for r in range(0, 2 * s + 1)] + [np.sin(2 * np.pi * r * np.array(Jc) / P) / P for r in range(1, 2 * s + 1)])
    rhs = np.zeros(4 * s + 1); rhs[0] = 1; sol = np.linalg.lstsq(M3, rhs, rcond=None)[0]; a1 = np.zeros(P); a1[Jc] = sol
    cache[J] = (B0, B1, G0, G1, a1, a2); return cache[J]
q_ = n // P; Nb = q_ if FE < 9 else max(1, q_ // (2 if FE < 10 else 6)); cen = np.arange(Nb) * (q_ / Nb); wid = q_ / Nb
worst = {"id": 0, "A": 0, "B": 0, "vanF1": 0}; nJ = 0; al1 = {}; al2 = {}; lamE = np.sqrt(max(np.abs(ph[k]).max() for k in ph)); tot = {}
pos = np.arange(q_)
hat = lambda b, w: np.maximum(0, 1 - np.abs((pos - cen[b] + q_ / 2) % q_ - q_ / 2) / w)      # hat functions, sum = 1 for w = wid
spec_checks = []; rng = np.random.default_rng(1); samples = set(rng.choice(Nb, size=min(Nb, 12), replace=False))
for nm in ("AB", "oth"):
    f1 = F1[nm].reshape(P, q_); f2 = F2[nm].reshape(P, q_); f3 = F3[nm].reshape(P, q_); PH = ph[nm].reshape(P, q_)
    A1 = np.zeros((P, q_)); A2 = np.zeros((P, q_)); bad = 0
    for b in range(Nb):
        om = hat(b, wid); I = om > 0; J = tuple(np.where(f2[:, I].any(axis=1))[0]); bad += (~f3[list(J)][:, I]).sum() if J else 0
        B0, B1, G0, G1, a1, a2 = lem32(J); A1 += a1[:, None] * om; A2 += a2[:, None] * om
    bar = PH.mean(axis=0); psi = PH - bar * A1 * A2; S_ = bar * A1 / lamE * (lamE * A2)
    fft = lambda Z: np.fft.rfft(Z.reshape(n)) / n
    a00 = (a00 if nm != "AB" else 0.0) + (pAB if nm == "AB" else 1 - pAB) * (bar * A1 / lamE).mean()
    Aa = fft(bar * A1 / lamE); Bb = fft(lamE * A2); p2 = np.where((nP > 0) & (nP <= 2 * s), -1, 1)
    spec_checks.append(("pi^2 " + nm, np.abs(Aa[(p2 == -1)]).max(), np.abs(Bb[(p2 == 1) & (nn > 0)]).max(), abs(Aa[0])))
    worst["A"] = max(worst["A"], np.abs(bar * A1 / lamE).max() / lamE); worst["B"] = max(worst["B"], np.abs(A2).max())
    worst["vanF1"] = max(worst["vanF1"], np.abs(A1[f1]).max(), np.abs(A2[f1]).max())
    for b in range(Nb):
        om = hat(b, wid); I = om > 0; J = tuple(np.where(f1[:, I].any(axis=1))[0]); bad += (~f2[list(J)][:, I]).sum() if J else 0
        B0, B1, G0, G1, _, _ = lem32(J); a0 = np.zeros((P, q_)); a1_ = np.zeros((P, q_)); a0[:, I] = G0 @ psi[:, I]; a1_[:, I] = G1 @ psi[:, I]
        a0 = a0 * om / lamE; a1_ = a1_ * om / lamE; omt = I.astype(float)
        b0 = lamE * B0[:, None] * omt; b1 = lamE * B1[:, None] * omt; S_ = S_ + a0 * b0 + a1_ * b1
        worst["A"] = max(worst["A"], np.abs(a0).max() / lamE, np.abs(a1_).max() / lamE); worst["vanF1"] = max(worst["vanF1"], np.abs(a0[f1]).max(), np.abs(b0[f1]).max(), np.abs(a1_[f1]).max(), np.abs(b1[f1]).max())
        if b in samples:
            p0 = np.where(nP <= s, -1, 1); e1set = np.isin(nn % P, [(2 * r) % P for r in range(-s, s + 1)]); p1 = np.where(e1set, -1, 1)
            for i, (aa, bb, pp) in enumerate(((a0, b0, p0), (a1_, b1, p1))):
                spec_checks.append(("pi^%d %s beta=%d" % (i, nm, b), np.abs(fft(aa)[pp == -1]).max() / max(1e-300, np.abs(fft(aa)).max()), np.abs(fft(bb)[pp == 1]).max() / np.abs(fft(bb)).max(), 0))
    tot[nm] = S_; worst["id"] = max(worst["id"], np.abs(S_ - PH).max()); say("   class %s: sheets violating nesting: %d, number of different J so far: %d" % (nm, bad, len(cache)))
say("Lemma 3.4: sup|sum A_nu B_nu - phi| = %.1e (sup|phi| = %.1e); n_c = %d; sup|A_nu|,|B_nu| <= %.1f, %.1f times ||phi||^(1/2) = %.1e; zero on F^(1): %.1e" % (worst["id"], lamE ** 2, 1 + 4 * Nb, worst["A"], worst["B"], lamE, worst["vanF1"]))
say("   (0,0)-coefficient of the A of the pi^2 pair (mean over t and v): %.1e" % a00)
for x in spec_checks[:2] + sorted(spec_checks[2:], key=lambda x: -max(x[1], x[2]))[:4]: say("   spectra (largest forbidden coefficient of A, of B; (0,0)-coefficient of A):", x)
fin = phi0 + pAB * tot["AB"].reshape(n) + (1 - pAB) * tot["oth"].reshape(n)
say("(S6) of the new state: sup|avg(x_+ y_+)| = %.1e ; amplitude of new state: sup|x^D|=%.4f, sup|y^D|=%.4f plus sqrt3*C*||phi||^(1/2)" % (np.abs(fin).max(), np.abs(xD).max(), np.abs(yD).max()))
nuF = max((F1["AB"] | (rho > 0)).reshape(P, -1).sum(0).max(), 0)
say("[%.0f s]" % (time.time() - T0))
