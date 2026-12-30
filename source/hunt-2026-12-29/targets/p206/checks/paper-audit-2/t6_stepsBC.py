"""Finite model of Steps B and C.  K=(Z/2)^2, K_sigma=(Z/2)^3, one frozen sheet class, l=10, R=8."""
import numpy as np, itertools, math
rng = np.random.default_rng(11)
al = 1.0
mm, sg = 2, 3
K = list(itertools.product((0, 1), repeat=mm)); KS = list(itertools.product((0, 1), repeat=sg))
nK, nS = len(K), len(KS)
add = lambda a, b: tuple((x + y) % 2 for x, y in zip(a, b))
iK = {k: i for i, k in enumerate(K)}; iS = {k: i for i, k in enumerate(KS)}

def rho_orbit():
    b = rng.random(2); out = []
    for e in itertools.product((0, .5), repeat=2):
        c1, c2 = np.cos(2 * np.pi * (b[0] + e[0])), np.cos(2 * np.pi * (b[1] + e[1])); s1, s2 = np.sin(2 * np.pi * (b[0] + e[0])), np.sin(2 * np.pi * (b[1] + e[1]))
        out.append((c1 + c2 + s1 * s2) / math.sqrt(c1 * c1 + c2 * c2 + (s1 * s2) ** 2))
    out = np.array(out); assert abs(out.mean()) < 1e-12 and abs((out ** 2).mean() - 1) < 1e-12 and np.abs(out).max() <= math.sqrt(3) + 1e-12
    return out

def data(delta1):
    """x0,y0 in Z/8 with sum x0 y0=0; x,y within delta1, sum xy=0; class 0 is frozen (x=y=0)."""
    while True:
        x0 = rng.integers(-8, 9, nK) / 8.; y0 = rng.integers(-8, 9, nK) / 8.; x0[0] = y0[0] = 0
        if (x0 * y0).sum() == 0 and (np.abs(x0 * y0) > 0).sum() >= 2 and (np.abs(x0) < 1).all() and (np.abs(y0) < 1).all():
            x = x0 + delta1 * rng.uniform(-.4, .4, nK); y = y0 + delta1 * rng.uniform(-.4, .4, nK); x[0] = y[0] = 0
            j = np.argmax(np.abs(x0)); y[j] = -(x * y)[np.arange(nK) != j].sum() / x[j]
            if np.abs(y - y0).max() <= delta1 and np.abs(x - x0).max() <= delta1: return x0, y0, x, y

def spread(m):              # function K_sigma -> {0,1,-1} with mean m in Z/8
    k = int(round(m * 8)); v = np.zeros(8); v[:abs(k)] = np.sign(k); rest = 8 - abs(k); j = rng.integers(0, rest // 2 + 1) if k else 0
    v[abs(k):abs(k) + j] = 1; v[abs(k) + j:abs(k) + 2 * j] = -1
    return rng.permutation(v)

def walsh(F):               # transform over all (Z/2)-coordinates of K x KS x KS
    A = F.reshape((2,) * (mm + 2 * sg)); return np.fft.fftn(A) / A.size

R, l = 8, 10
W = np.array(list(itertools.product((1, -1), repeat=l + 1)))        # w1..wl,w0
om = R * W[:, 0] + W[:, 1:l].sum(1); Zp = (om == 1) & (W[:, l] == 1); Zm = (om == 1) & (W[:, l] == -1); ic = ~(Zp | Zm)
Psi_ = np.concatenate([np.ones((len(W), 1)), W[:, :l]], 1).astype(float); Gm = (Psi_ * ic[:, None]).T @ Psi_ / len(W)
la = Psi_ @ np.linalg.solve(Gm, np.array([0, -1 / R] + [0] * (l - 1))); la0 = Psi_ @ np.linalg.solve(Gm, np.array([1.] + [0] * l))
muu = math.sqrt((ic * la ** 2).mean() / ic.mean()); wt = np.where(W[:, 0] == 1, 1 / (2 * R), (R - 1) / (2 * R))
chi = len(W) * wt * Zm + ic * (la + muu * W[:, l] * W[:, 0]); chip = len(W) * wt * Zp + ic * (la - muu * W[:, l] * W[:, 0]); chi0 = ic * la0
print("gadget: E chi chi' = %.1e, outside Z-: %.3f <= 4/R" % ((chi * chip).mean(), np.abs(chi[~Zm]).max()))

mx = dict(avgb=0, hat=0, tabB=0, flux=0, fluxsm=0, frozen=0, tabC=0, small=0)
for trial in range(12):
    d1 = 10. ** -rng.integers(1, 6)
    x0, y0, x, y = data(d1)
    xx = np.zeros((nK, nS, nS)); yy = xx.copy(); q0 = xx.copy(); h0 = xx.copy(); X0 = xx.copy(); Y0 = xx.copy(); U = xx.copy()
    for i in range(nK):
        xx[i] = x[i]; yy[i] = y[i]; X0[i] = x0[i]; Y0[i] = y0[i]; U[i] = i != 0
        q0[i] = (spread(x0[i]) if x0[i] else np.zeros(8))[:, None]; h0[i] = (spread(y0[i]) if y0[i] else np.zeros(8))[None, :]
    nU = nK - 1; lam = math.sqrt(d1); qs = q0 - X0; hs = h0 - Y0; ex = xx - X0; ey = yy - Y0; r = xx * yy - X0 * Y0
    assert abs((q0 * h0).sum()) < 1e-9
    A = [-lam * qs, ex / lam]; B = [ey / lam, -lam * hs]; taus = [k for k in K if any(k)]
    for t in taus:
        perm = [iK[add(k, t)] for k in K]; one = U * U[perm]
        A.append(lam * al * one); B.append(-one * (r - r[perm]) / (lam * al * nU))
    # (5.7): brute force over the orbits of all b^nu
    rh = [rho_orbit() for _ in A]; combos = np.array(list(itertools.product(range(4), repeat=len(A))))          # 4^5
    RH = np.array([rh[i][combos[:, i]] for i in range(len(A))])                                                # nu x combos
    xh = (xx + qs)[..., None] + np.tensordot(np.array(A), RH, ([0], [0])); yh = (yy + hs)[..., None] + np.tensordot(np.array(B), RH, ([0], [0]))
    mx['avgb'] = max(mx['avgb'], np.abs((xh * yh).mean(-1) - q0 * h0).max())
    mx['hat'] = max(mx['hat'], max(np.abs(xh - q0[..., None]).max(), np.abs(yh - h0[..., None]).max()) / math.sqrt(d1))
    # Table 2: Walsh supports.  indices (k'' ; kQ ; kH) mod 2
    idx = np.array(list(itertools.product((0, 1), repeat=mm + 2 * sg))); kk, kQ, kH = idx[:, :mm], idx[:, mm:mm + sg].any(1), idx[:, mm + sg:].any(1)
    def bad(F, ok): return np.abs(walsh(F).reshape(-1)[~ok]).max()
    e = [bad(qs, kQ & ~kH), bad(hs, ~kQ & kH), bad(xx, ~kQ & ~kH), bad(yy, ~kQ & ~kH), bad(A[0], kQ), bad(B[0], ~kQ), bad(A[1], ~kH), bad(B[1], kH)]
    for i, t in enumerate(taus):
        par = (kk @ np.array(t)) % 2 == 0; e += [bad(A[2 + i], par), bad(B[2 + i], ~par)]
    mx['tabB'] = max(mx['tabB'], max(e))

    # Step C
    prod = q0 * h0; sh = [tuple(z) for z in np.argwhere(np.ones_like(q0))]
    plus = [z for z in sh if prod[z] > .5]; minus = [z for z in sh if prod[z] < -.5]; assert len(plus) == len(minus)
    perm = rng.permutation(len(minus)); pairs = [(plus[i], minus[perm[i]]) for i in range(len(plus))]
    Qs = [z for z in sh if abs(q0[z]) > .5 and h0[z] == 0]; Hs = [z for z in sh if abs(h0[z]) > .5 and q0[z] == 0]
    gads = [("pair", *pairs[i]) for i in rng.choice(len(pairs), min(6, len(pairs)), replace=False)] + [("Q", Qs[0], None)] * bool(Qs) + [("H", Hs[0], None)] * bool(Hs)
    eps2 = 1e-3
    for (kind, z, z2) in gads:
        for rhoS in (1.3 * eps2, 2.5 * eps2, 3.5 * eps2, 10 * eps2, .7):
            th = lambda u: 0 if u <= 0 else 1 if u >= 1 else u * u * (3 - 2 * u)
            t1 = th((rhoS - eps2) / eps2); t2 = th((rhoS - 3 * eps2) / eps2); c = rhoS * rng.uniform(.3, 3); cp = rhoS * rng.uniform(.3, 3)
            for (scale, eta1) in ((rng.uniform(0, 2), 1.), (0., rng.random()), (0., 1.)):
                X = 1 + t1 * ((1 - t2) * (scale * chi0 - 1) + t2 * (scale * chi - 1)); Xp = 1 + t1 * ((1 - t2) * (scale * chi0 - 1) + t2 * (scale * chip - 1))
                Ps = 1 - t1 * eta1 * om; f = 1 - eta1 * (Zp | Zm); m1 = (X * Xp).mean(); m2 = (Ps ** 2).mean(); lp = math.sqrt(eps2) * al
                rg = rho_orbit()
                if kind == "pair":
                    typ1 = q0[z] == q0[z2]; assert typ1 == (h0[z] == -h0[z2]) and (typ1 or (q0[z] == -q0[z2] and h0[z] == h0[z2]))
                    xe, xo = (xh[z] + xh[z2]) / 2, (xh[z] - xh[z2]) / 2; ye, yo = (yh[z] + yh[z2]) / 2, (yh[z] - yh[z2]) / 2
                    Gam = m1 * (xe * yo).mean() + m2 * (xo * ye).mean() if typ1 else m1 * (xo * ye).mean() + m2 * (xe * yo).mean()
                    for sgn in (1, -1):              # at z and at z2 (odd parts and Gamma change sign)
                        AG = c * lp * f; BG = -cp * sgn * Gam * f / (lp * (f ** 2).mean())
                        a, b_, a2, b2 = (c * xe, c * sgn * xo, cp * sgn * yo, cp * ye) if typ1 else (c * sgn * xo, c * xe, cp * ye, cp * sgn * yo)
                        XC = np.outer(a, X) + np.outer(b_, Ps); YC = np.outer(a2, Xp) + np.outer(b2, Ps)
                        flux = np.mean([((XC + g * AG) * (YC + g * BG)).mean() for g in rg]); mx['flux'] = max(mx['flux'], abs(flux))
                        if rhoS > 2 * eps2 and eta1 == 1:
                            w = Zp | Zm; mx['frozen'] = max(mx['frozen'], max(np.abs((XC + g * AG) * (YC + g * BG))[:, w].max() for g in rg))
                            if scale == 0: mx['frozen'] = max(mx['frozen'], np.abs(XC[:, w]).max(), np.abs(YC[:, w]).max())
                        if rhoS >= 4 * eps2:
                            w = ~((Zp | Zm) & (scale > 0)); mx['small'] = max(mx['small'], np.abs(X[~(Zm & (scale > 0))]).max() * R, np.abs(Xp[~(Zp & (scale > 0))]).max() * R)
                else:
                    XC, YC = (np.outer(c * xh[z], X), np.outer(cp * yh[z], Ps)) if kind == "Q" else (np.outer(c * xh[z], Ps), np.outer(cp * yh[z], Xp))
                    mx['flux'] = max(mx['flux'], abs((XC * YC).mean()))
                # Table 3, v-part: X-1, X'-1 orthogonal to w_1..w_l and to 1; Psi-1 only w_1..w_l
                C0 = W[:, :l].astype(float)
                # mean of X-1 vanishes only after integration over v_0; the mod-2 classes are what matters here:
                e1 = max(np.abs(C0.T @ (X - 1)).max(), np.abs(C0.T @ (Xp - 1)).max()) / len(W)
                co = C0.T @ (Ps - 1) / len(W); e2 = np.abs((Ps - 1) - C0 @ co).max()
                mx['tabC'] = max(mx['tabC'], e1, e2)
print("Step B: |avg_b(x^y^) - q0h0| = %.1e ; max|x^-q0|/sqrt(delta1) = %.2f (bounded) ; Table 2 violations %.1e" % (mx['avgb'], mx['hat'], mx['tabB']))
print("Step C: |flux| = %.1e ; product on W_G %.1e ; Table 3 (v-part) violations %.1e ; R*max|X| away from Z^-+supp eta = %.2f <= 8" % (mx['flux'], mx['frozen'], mx['tabC'], mx['small']))

# Step D: injectivity of n+N.k on |n|,|k|<=L and |N.d|>=N1/2
bad = 0
for _ in range(20000):
    m = rng.integers(1, 5); L = int(rng.integers(0, 6)); N1 = 3 ** int(math.ceil(math.log(16 * (L + 1), 3)))
    d = rng.integers(-(N1 // 4), N1 // 4 + 1, m)
    if d.any(): bad += abs(sum(int(d[j]) * N1 ** (j + 1) for j in range(m))) < N1 / 2
print("Step D: violations of |N.d|>=N1/2:", bad)
