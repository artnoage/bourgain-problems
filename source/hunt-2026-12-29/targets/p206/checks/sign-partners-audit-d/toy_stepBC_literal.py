# Toy (III): literal pointwise implementation of 5.6 and 5.7 (all variables continuous, random points):
# reference values x0,y0 (Lemma 4.3), cells and sheets, q0,h0, carriers, walls c_W (Lemma 4.1 with a large prime), gadgets.
# Checked: (5.4), (5.5), (5.6), (5.7) also by brute force, table of S_new, table of S_gad, flux claim 5.7(3), frozen set 5.7(4).
import numpy as np, sys
from itertools import product
from math import comb
from sympy import nextprime
mpp = int(sys.argv[1]) if len(sys.argv) > 1 else 2          # m''
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
npts = int(sys.argv[3]) if len(sys.argv) > 3 else 40
rng = np.random.default_rng(seed)
alpha = 0.8; R = 8; l = R + 2; eps2 = 0.01; mp = 1; m = mp + mpp
Klist = [np.array(k) / 2 for k in product((0, 1), repeat=mpp)]; nK = len(Klist)
par = lambda i, j: (-1) ** bin(i & j).count("1")
kbits = lambda i: np.array([(i >> (mpp - 1 - s)) & 1 for s in range(mpp)])   # index -> bits, same order as product
# ---------- a state (x,y) with sum over K-orbits of xy = 0:  x = sum_i f_i, y = sum_i g_i, class(f_i)=class(g_i), sum f_i g_i = 0
cz = rng.normal(size=12)
def xy(t, a1, a2):          # a2 shape (...,mpp)
    psi = np.exp(-1 / np.maximum(1e-9, (np.sin(np.pi * t) ** 2 - .05))) * (np.sin(np.pi * t) ** 2 > .05) * 2.3
    f1 = .5 * np.cos(2 * np.pi * a2[..., 0]) * (1 + .3 * np.sin(2 * np.pi * (t + a1))); 
    if mpp == 1:            # classes 1 and 0
        f2 = .35 * np.cos(4 * np.pi * a2[..., 0] + cz[0]) + .3 * np.sin(2 * np.pi * (a1 - 2 * t)); G = np.sin(2 * np.pi * a2[..., 0] + cz[1])
        return psi * (f1 + f2), psi * G * (f2 - f1)
    f2 = .4 * np.sin(2 * np.pi * a2[..., 1] + cz[2]) * (1 + .2 * np.cos(2 * np.pi * (a1 + 3 * t)))
    G = np.cos(2 * np.pi * a2[..., 0] + cz[3]) * np.cos(2 * np.pi * a2[..., 1]) 
    x = f1 + f2; y = G * (f2 - f1)
    if mpp >= 3:
        f3 = .3 * np.cos(2 * np.pi * a2[..., 2] + cz[4]); G3 = np.cos(2 * np.pi * (a2[..., 2] + a2[..., 0])) * .7      # f3 (class 001) with f1 (class 100)
        x = x + f3; y = y + G3 * (f3 - f1) * 1.0
        # sum: classes: f1*[-G f1 - G3 f1]..., only products in the trivial class survive; G f2 (class 100) pairs with f1, -G f1 (010) with f2, G3 f3 (100) with f1, -G3 f1 (001) with f3
    return psi * x, psi * y
# ---------- constants of step B
M0 = 32; M = 64; sig_i, sig_j, sig_y = 2, 5, 4       # x0(k1)=m1/4, x0 in m1 Z/32, y0 in Z/16  -> all in Z/2^sigma
sigma = max(sig_i, sig_j, sig_y, sig_j + sig_y - sig_i); Ns = 2 ** sigma; D = 1 + m + 2 * sigma
q = nextprime(int((16 * (M + D)) ** 2))
while q % 4 != 1: q = nextprime(q)
eps = 1 / (5 * q)
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-12)), 0.0)
def sm(x): return f0(x) / (f0(x) + f0(1 - x))
nrm = lambda z: np.abs((z + .5) % 1 - .5)
zeta0 = lambda z: 1 - sm((nrm(z) - eps) / eps)
def leg(a): 
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)
kq = lambda j: (1 / q) if j % q == 0 else (1 + leg(j % q) * np.sqrt(q)) / q
def cW(w, p):       # c_W, c'_W up to the normalisation of c_W (denominator in [9/10,11/10], returned as 1)
    js = set()
    for k in range(M):               # || M(w+j/q) || <= 2 eps  <->  w + j/q within 2eps/M of k/M
        j = round((k / M - w) * q)
        if nrm(M * (w + j / q)) <= 2 * eps: js.add(j % q)
    for pi in p:
        j = round(((-M * pi - w) % 1) * q)
        for jj in (j - 1, j, j + 1):
            if nrm(M * pi + w + jj / q) <= 2 * eps: js.add(jj % q)
    js = sorted(js)
    z = lambda j: 1 - np.prod([1 - zeta0(M * (w + j / q))] + [1 - zeta0(M * pi + w + j / q) for pi in p])
    zz = np.array([z(j) for j in js]); K_ = np.array([[0 if a == b else kq(b - a) for b in js] for a in js]).reshape(len(js), len(js))
    b = np.linalg.solve(np.eye(len(js)) + zz[:, None] * K_ / (1 + 1 / q), zz / (1 + 1 / q)) if js else np.zeros(0)
    b1 = np.linalg.solve(np.eye(len(js)) - zz[:, None] * K_ / (1 - 1 / q), zz / (1 - 1 / q)) if js else np.zeros(0)
    Tb = sum(kq(j) * v for j, v in zip(js, b) if j != 0); Tb1 = sum(kq(j) * v for j, v in zip(js, b1) if j != 0); z0 = z(0)
    return (1 - z0) * (1 - Tb), (1 - z0) * (1 + Tb1), 1 - z0, len(js)
def dyadic(x, y):   # Lemma 4.3 for vectors in units of alpha, x.y = 0
    if np.all(np.abs(x * y) < 1e-14): return np.round(x * Ns) / Ns, np.round(y * Ns) / Ns
    x = x * .85; y = y * .85; k1 = np.argmax(np.abs(x * y)); m1 = int(2 * np.floor(x[k1] * 2 ** sig_i / 2) + 1); X = m1 / 2 ** sig_i
    x0 = m1 * np.round(x * 2 ** sig_j / m1) / 2 ** sig_j; y0 = np.round(y * 2 ** sig_y) / 2 ** sig_y; x0[np.abs(x) < 1e-14] = 0; y0[np.abs(y) < 1e-14] = 0
    x0[k1] = X; y0[k1] = 0; y0[k1] = -(x0 * y0).sum() / X
    return x0, y0
def rho(b):
    c1, c2, s1, s2 = np.cos(2 * np.pi * b[..., 0]), np.cos(2 * np.pi * b[..., 1]), np.sin(2 * np.pi * b[..., 0]), np.sin(2 * np.pi * b[..., 1])
    return (c1 + c2 + s1 * s2) / np.sqrt(c1 ** 2 + c2 ** 2 + (s1 * s2) ** 2)
half2 = np.array([[0, 0], [0, .5], [.5, 0], [.5, .5]])
# ---------- gadget functions on {+-1}^{l+1}, order (w_1..w_l,w_0)
Wg = np.array(list(product((1, -1), repeat=l + 1))); w0 = Wg[:, l]; phiG = R * Wg[:, 0] + Wg[:, 1:l].sum(1); Z = phiG == 1; A = Z & (w0 == 1); B = Z & (w0 == -1)
mm = np.where(Wg[:, 0] == 1, 1 / (2 * R), (R - 1) / (2 * R)); one = (~Z).astype(float); bas = np.column_stack([np.ones(len(Wg)), Wg[:, :l]])
Gm = (bas * one[:, None]).T @ bas / len(Wg); v_ = np.zeros(l + 1); v_[1] = -1 / R; lam = bas @ np.linalg.solve(Gm, v_); v0 = np.zeros(l + 1); v0[0] = 1; lam0 = bas @ np.linalg.solve(Gm, v0)
mu = np.sqrt((one * lam ** 2).mean() / one.mean()); chi = 2 ** (l + 1) * mm * B + one * (lam + mu * w0 * Wg[:, 0]); chip = 2 ** (l + 1) * mm * A + one * (lam - mu * w0 * Wg[:, 0]); chi0 = one * lam0
eta1d = lambda v: 1 - sm((np.abs(v) - .235) / .008); eta1_1d = lambda v: 1 - sm((np.abs(v) - .2445) / .005); gr = np.linspace(-.25, .25, 200001); I1 = np.trapezoid(eta1d(gr), gr)
def gad(v):         # all K_v-translates v+kappa, ordered like Wg up to the shift; returns chi~, chi~', chi~_0, phi~, f on the orbit
    near = np.round(2 * v) / 2; d = v - near; e_ = np.prod(eta1d(d)); e1 = np.prod(eta1_1d(d)); base = (np.round(2 * v).astype(int)) % 2
    pts = (np.array(list(product((0, 1), repeat=l + 1))) + base) % 2; idx = pts @ (2 ** np.arange(l, -1, -1)); nn_ = 2 ** (l + 1) * I1 ** (l + 1)
    return chi[idx] * e_ / nn_, chip[idx] * e_ / nn_, chi0[idx] * e_ / nn_, phiG[idx] * e1, 1 - (A | B)[idx] * e1, (e_ > 0), (A | B)[idx]
th1 = lambda r: sm((r - eps2) / eps2); th2 = lambda r: sm((r - 3 * eps2) / eps2)
wht = lambda F, ax: np.apply_along_axis(lambda v: v, ax, F)
def WHT(F):         # Walsh-Hadamard transform over all axes of size 2^k (in place on flattened bits)
    G = F.reshape((2,) * int(np.log2(F.size)))
    for i in range(G.ndim): a0 = np.take(G, 0, i); a1 = np.take(G, 1, i); G = np.stack([(a0 + a1) / 2, (a0 - a1) / 2], axis=i)
    return G.reshape(F.shape)
E = dict(orbit=0, e54=0, dx=0, e56=0, e57=0, e57bf=0, e58=0, Snew=0, Sgad=0, flux=0, frozen=0, WmF=0, vis=0); cnt = {"frozen tests": 0, "max frozen value": 0, "W minus F tests": 0}; types = dict(t1=0, t2=0, Q=0, H=0, none=0); nz = []; wallpts = []
bitsQ = np.array([[(i >> (sigma - 1 - s)) & 1 for s in range(sigma)] for i in range(Ns)])
for it in range(npts):
    t = rng.random(); a1 = rng.random(); a2 = rng.random(mpp); aQ = rng.random(sigma); aH = rng.random(sigma); w = rng.random(); u = rng.random(2)
    p = np.concatenate([[t, a1], 2 * a2, 2 * aQ, 2 * aH]) % 1
    cw, cwp, rw, npt = cW(w, p); wallpts.append(npt); cS = 1 + .3 * np.sin(2 * np.pi * u[0]); cSp = 1 - .2 * np.cos(2 * np.pi * u[1]); c, cp = cw * cS, cwp * cSp
    ro = rw * rng.choice([.012, .017, .025, .035, .06, .6, .9])         # value of rho used in theta_1, theta_2 (rho_S is free here: labels u)
    # cell and its centre
    k0 = np.floor(M * w); wc = (k0 + .5) / M; ki = np.floor(M * p + w - 0) ; pc = (ki + .5 - wc) / M      # p_i near pc
    dp = (p - pc + .5) % 1 - .5; assert np.abs(dp).max() < 1.1 / M + 1e-9
    kap = lambda a, pcx: np.round(2 * ((a - pcx / 2) % 1)).astype(int) % 2
    z0 = kap(a2, pc[2:2 + mpp]); zQ = kap(aQ, pc[2 + mpp:2 + mpp + sigma]); zH = kap(aH, pc[2 + mpp + sigma:])
    iK = int(z0 @ (2 ** np.arange(mpp - 1, -1, -1))); iQ = int(zQ @ (2 ** np.arange(sigma - 1, -1, -1))); iH = int(zH @ (2 ** np.arange(sigma - 1, -1, -1)))
    cellrng = np.random.default_rng(abs(hash((k0,) + tuple(ki))) % 2 ** 32)
    # net point and reference values on the orbit, in canonical order
    be = np.round(pc[:2 + mpp] * M0) / M0; can = np.array([be[2:] % 1 / 2 + k for k in Klist]); xo, yo = xy(be[0], be[1], can); E["orbit"] = max(E["orbit"], abs((xo * yo).sum()))
    X0c, Y0c = dyadic(xo / alpha, yo / alpha); assert np.abs(X0c).max() <= 1 and np.abs(Y0c).max() <= 1
    assert np.allclose(X0c * Ns, np.round(X0c * Ns)) and np.allclose(Y0c * Ns, np.round(Y0c * Ns))
    # point beta_kappa closest to the sheet kappa: sheet kappa is near pc''/2+kappa
    x0 = np.zeros(nK); y0 = np.zeros(nK); xs = np.zeros(nK); ys = np.zeros(nK)
    for i, k in enumerate(Klist):
        d = np.array([nrm(pc[2:2 + mpp] / 2 + k - cc).max() for cc in can]); j = d.argmin(); assert d[j] <= 2 / M0; x0[i] = alpha * X0c[j]; y0[i] = alpha * Y0c[j]
        a2k = pc[2:2 + mpp] / 2 + dp[2:2 + mpp] / 2 + k; xs[i], ys[i] = xy(t, a1, a2k)
    xx, yy = xy(t, a1, a2); assert abs(xs[iK] - xx) < 1e-10 and abs(ys[iK] - yy) < 1e-10
    E["e54"] = max(E["e54"], abs((x0 * y0).sum())); E["dx"] = max(E["dx"], np.abs(xs - x0).max(), np.abs(ys - y0).max())
    U = ~((np.abs(x0) + np.abs(y0) == 0) & (xs == 0) & (ys == 0)); nU = U.sum()
    def spread(v):   # function K_sigma -> {0,+-1} with mean v
        cnt = int(round(v * Ns)); r = np.zeros(Ns)
        if cnt: 
            extra = cellrng.integers(0, (Ns - abs(cnt)) // 2 + 1); arr = [np.sign(cnt)] * abs(cnt) + [1, -1] * extra; r[cellrng.permutation(Ns)[:len(arr)]] = arr
        return r
    q0 = alpha * np.array([spread(v / alpha) for v in x0]); h0 = alpha * np.array([spread(v / alpha) for v in y0])
    qs = q0 - x0[:, None]; hs = h0 - y0[:, None]; Q0 = np.repeat(q0[:, :, None], Ns, 2); H0 = np.repeat(h0[:, None, :], Ns, 1)
    E["e56"] = max(E["e56"], abs((Q0 * H0).sum()))
    d1 = max(np.abs(xs - x0).max(), np.abs(ys - y0).max()) / alpha; d1 = max(d1, 1e-6); la = np.sqrt(d1); ex = xs - x0; ey = ys - y0; r = xs * ys - x0 * y0
    ones3 = np.ones((nK, Ns, Ns)); QS = qs[:, :, None] * ones3; HS = hs[:, None, :] * ones3; b3 = lambda v: v[:, None, None] * ones3
    Al = [-la * QS, b3(ex) / la]; Bl = [b3(ey) / la, -la * HS]
    for tau in range(1, nK):
        o1 = np.array([U[i] and U[i ^ tau] for i in range(nK)]).astype(float); rs = np.array([r[i ^ tau] for i in range(nK)])
        Al.append(b3(la * alpha * o1)); Bl.append(b3(-o1 * (r - rs) / (la * alpha * max(nU, 1))))
    nu = len(Al); S57 = (b3(xs) + QS) * (b3(ys) + HS) + sum(a * b for a, b in zip(Al, Bl)); E["e57"] = max(E["e57"], np.abs(S57 - Q0 * H0).max())
    # S_new table on the orbit: arrays [kappa,kQ,kH], characters: index 0 = trivial
    tr = lambda F: np.abs(WHT(F))
    T1 = tr((c - 1) * b3(xs) + c * QS); T2 = tr((cp - 1) * b3(ys) + cp * HS); v = max(T1[:, 0, 1:].max(), T1[:, 1:, 1:].max(), T2[:, 1:, 0].max(), T2[:, 1:, 1:].max())
    a_, b_ = tr(c * Al[0]), tr(cp * Bl[0]); v = max(v, a_[:, 0, :].max(), b_[:, 1:, :].max()); a_, b_ = tr(c * Al[1]), tr(cp * Bl[1]); v = max(v, a_[:, :, 1:].max(), b_[:, :, 0].max())
    for tau in range(1, nK):
        sg = np.array([par(k, tau) for k in range(nK)]); a_, b_ = tr(c * Al[1 + tau]), tr(cp * Bl[1 + tau]); v = max(v, a_[sg == -1].max(), b_[sg == 1].max())
    E["Snew"] = max(E["Snew"], v)
    # gadgets of the cell
    P_ = np.argwhere(Q0 * H0 > 1e-9); N_ = np.argwhere(Q0 * H0 < -1e-9); assert len(P_) == len(N_)
    z = (iK, iQ, iH); bs = rng.random((nu, 2)); rh = np.array([rho(bs[i] + half2) for i in range(nu)])            # rho on the 4 translates
    combos = np.array(list(product(range(4), repeat=nu))) if nu <= 5 else rng.integers(0, 4, size=(1, nu))
    def hat(zz): return xs[zz[0]] + QS[zz] + sum(rh[i][combos[:, i]] * Al[i][zz] for i in range(nu)), ys[zz[0]] + HS[zz] + sum(rh[i][combos[:, i]] * Bl[i][zz] for i in range(nu))
    def av(F): return F.mean()
    if nu > 5: continue
    X_, Y_ = hat(z); E["e57bf"] = max(E["e57bf"], abs(av(X_ * Y_) - Q0[z] * H0[z])); E["e58"] = max(E["e58"], np.abs(X_ - Q0[z]).max() / (np.sqrt(d1) * alpha), np.abs(Y_ - H0[z]).max() / (np.sqrt(d1) * alpha))
    if it % 2 and len(P_): z = tuple(P_[rng.integers(len(P_))])       # half of the tests: a random pair of the cell
    X_, Y_ = hat(z); prodz = Q0[z] * H0[z]
    v = rng.random(l + 1); 
    if it % 3: v = np.round(2 * v) / 2 + (rng.random(l + 1) - .5) * .4      # inside the supports of eta
    ch, chp, ch0, ph, f, act, ab = gad(v); W = len(ch); t1_, t2_ = th1(ro), th2(ro)
    XX = 1 + t1_ * ((1 - t2_) * (ch0 - 1) + t2_ * (ch - 1)); XP = 1 + t1_ * ((1 - t2_) * (ch0 - 1) + t2_ * (chp - 1)); PS = 1 - t1_ * ph; W1 = (XX * XP).mean(); W2 = (PS ** 2).mean(); lp = np.sqrt(eps2) * alpha; rg = rho(rng.random(2) + half2)
    xb, yb = c * X_, cp * Y_
    if prodz == 0:
        if abs(Q0[z]) > 0: xC, yC = np.outer(xb, XX), np.outer(yb, PS); types["Q"] += 1
        elif abs(H0[z]) > 0: xC, yC = np.outer(xb, PS), np.outer(yb, XP); types["H"] += 1
        else: xC, yC = np.outer(xb, np.ones(W)), np.outer(yb, np.ones(W)); types["none"] += 1
        E["flux"] = max(E["flux"], abs((xC * yC).mean()))
        if ro > 2 * eps2 and (Q0[z] or H0[z]) and act: E["frozen"] = max(E["frozen"], np.abs((xC * yC)[:, ab]).max() if ab.any() else 0)
        continue
    a, b = (P_, N_) if prodz > 0 else (N_, P_); perm = np.random.default_rng(abs(hash((k0,) + tuple(ki))) % 2 ** 31).permutation(len(P_)); ia = np.where((a == np.array(z)).all(1))[0][0]
    zp = tuple(b[perm[ia]] if prodz > 0 else b[np.argsort(perm)[ia]]); Xp, Yp = hat(zp); xbp, ybp = c * Xp, cp * Yp
    ty = 1 if Q0[z] == Q0[zp] else 2; types["t%d" % ty] += 1; assert (ty == 1 and H0[z] == -H0[zp]) or (ty == 2 and H0[z] == H0[zp] and Q0[z] == -Q0[zp])
    ev = lambda A_, B_: ((A_ + B_) / 2, (A_ - B_) / 2)                      # value of F_ev, F_od at z; at z' it is (ev,-od)
    xe, xo_ = ev(xb, xbp); ye, yo_ = ev(yb, ybp); Xe, Xo = ev(X_, Xp); Ye, Yo = ev(Y_, Yp)
    res = []
    for sgn in (1, -1):        # z and z'
        G_ = (W1 * av(Xe * sgn * Yo) + W2 * av(sgn * Xo * Ye)) if ty == 1 else (W1 * av(sgn * Xo * Ye) + W2 * av(Xe * sgn * Yo))
        AG = c * lp * f; BG = -cp * G_ * f / (lp * (f ** 2).mean())
        if ty == 1: x1, x2, y1, y2 = xe, sgn * xo_, sgn * yo_, ye
        else: x1, x2, y1, y2 = sgn * xo_, xe, ye, sgn * yo_
        # full average over b (all translates), v_G (2^{l+1} translates), b^G (4 translates)
        fl = 0
        for g4 in rg: fl += ((np.outer(x1, XX) + np.outer(x2, PS) + g4 * AG[None, :]) * (np.outer(y1, XP) + np.outer(y2, PS) + g4 * BG[None, :])).mean() / 4
        E["flux"] = max(E["flux"], abs(fl)); res.append((x1[0] * (XX - 1) + x2[0] * (PS - 1), y1[0] * (XP - 1) + y2[0] * (PS - 1), AG, BG))
        if ro > 2 * eps2 and act and ab.any():
            xf = np.outer(x1, XX) + np.outer(x2, PS) + rg[0] * AG[None, :]; yf = np.outer(y1, XP) + np.outer(y2, PS) + rg[0] * BG[None, :]
            E["frozen"] = max(E["frozen"], np.abs((xf * yf)[:, ab]).max() / max(1, np.abs(xf[:, ab]).max())); cnt["frozen tests"] += 1; cnt["max frozen value"] = max(cnt["max frozen value"], np.abs(xf[:, ab]).max())
            if ro < 3 * eps2: cnt["W minus F tests"] += 1; E["WmF"] = max(E["WmF"], np.abs(xf[:, ab]).max(), np.abs(yf[:, ab]).max())
    # S_gad: characters of K_v; s=-1 on the classes w_1..w_l
    cl = np.arange(W); inC = np.isin(cl, [2 ** (l - i) for i in range(l)])
    tq = [WHT(res[i][0].copy()) for i in range(2)]; thh = [WHT(res[i][1].copy()) for i in range(2)]; sgT = 1 if ty == 1 else -1
    s_ = np.where(inC, -1, 1)
    vq = np.abs(tq[0] - sgT * s_ * tq[1]).max(); vh = np.abs(thh[0] + sgT * s_ * thh[1]).max(); v0_ = max(abs(tq[0][0] - sgT * tq[1][0]), 0)
    vA = np.abs(res[0][2] - res[1][2]).max(); vB = np.abs(res[0][3] + res[1][3]).max(); E["Sgad"] = max(E["Sgad"], vq, vh, vA, vB)
print("m''=%d |K|=%d sigma=%d |K^|=%d D=%d M=%d q=%d; points on a q-fibre in supp zeta_W: max %d <= M+D=%d" % (mpp, nK, sigma, nK * Ns ** 2, D, M, q, max(wallpts), M + D))
print("random points: %d, gadget types met:" % npts, types)
print("  counters:", cnt)
for k, v in E.items(): print("  %-7s %.2e" % (k, v))
