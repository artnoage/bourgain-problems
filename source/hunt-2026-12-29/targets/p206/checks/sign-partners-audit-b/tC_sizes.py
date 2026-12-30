"""5.7(5): sizes.  One cell, synthetic isotropic data with |x-x°|,|y-y°| <= delta_1 and (S6) exactly; c = C1*rho, c' = C1*rho (worst case of (5.2)).
Compares the true suprema of the remaining parts with every bound stated in the text, in the regimes rho <= 4 eps_2, rho > 4 eps_2."""
import numpy as np, math, itertools
from gad import Gadget
from model import rho, smoothstep
rng = np.random.default_rng(2)
from lem43 import lemma43
from fractions import Fraction as Fr

def run(R, C1, m2, ntr=40):
    G = Gadget(R); l, n = G.l, G.n; nK = 2 ** m2; al = 1.0
    CK = 1 + math.sqrt(3) * (3 + 4 * (nK - 1))
    # choice of eps_2, delta_1 according to the text: all "other terms" <= alpha/16
    eps2 = 0.09
    while True:
        T1 = 8 * C1 * eps2 * (2 ** (l + 2) + 2 * l) + math.sqrt(3) * C1 * 2 ** (2 * l + 11) * math.sqrt(eps2)
        if T1 <= 1 / 40: break
        eps2 /= 2
    d1 = 1e-2
    while True:
        eta = CK * math.sqrt(d1)
        T2 = C1 * eta * 2 * l + math.sqrt(3) * 8 * C1 * l * l * eta ** 2 / math.sqrt(eps2)
        if eta <= 1 and T1 + math.sqrt(3) * C1 * math.sqrt(eps2) + T2 <= 1 / 16: break
        d1 /= 2
    print("R=%d C1=%.1f |K|=%d: C_K=%.1f, eps_2=2^%.1f, delta_1=2^%.1f" % (R, C1, nK, CK, math.log2(eps2), math.log2(d1)))
    th1 = lambda r: smoothstep((r - eps2) / eps2); th2 = lambda r: smoothstep((r - 3 * eps2) / eps2)
    Kv = 0.5 * ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)
    res = {}
    def upd(k, v, b):
        o = res.get(k, (0, b)); res[k] = (max(o[0], v), max(b, o[1]))
    for tr in range(ntr):
        # isotropic data on K
        sigma = 3; s = 2 ** sigma
        while True:
            xo = rng.integers(-s, s + 1, nK); yo = rng.integers(-s, s + 1, nK)
            if (xo * yo).sum() == 0 and abs(xo * yo).sum() > 0: break
        xo = xo / s; yo = yo / s
        # perturbation with sum x y = 0: x = x° + d1*u (|x|<=1), y = y° + d1*v, one v solved exactly
        while True:
            u = rng.uniform(-1, 1, nK) * .2; v = rng.uniform(-1, 1, nK) * .2
            x = np.clip(xo + d1 * u, -1, 1); ex = x - xo
            k1 = int(np.argmax(abs(xo)))
            y = np.clip(yo + d1 * v, -1, 1); ey = y - yo
            # sum (x°+ex)(y°+ey) = sum ex*y° + x°*ey + ex*ey = 0  -> solve for ey[k1]
            rest = (ex * yo).sum() + (xo * ey).sum() - xo[k1] * ey[k1] + (ex * ey).sum() - ex[k1] * ey[k1]
            ey[k1] = -rest / x[k1]
            if abs(ey[k1]) <= d1 and abs(yo[k1] + ey[k1]) <= 1: break
        r = xo * ey + ex * yo + ex * ey                          # = x y - x° y°, computed without cancellation
        # sheets (kappa, kQ, kH): q0(kappa,kQ), h0(kappa,kH)
        def spread(val):
            c = int(round(abs(val) * s)); a = np.zeros(s); a[:c] = np.sign(val); rng.shuffle(a); return a
        q0 = np.array([spread(a) for a in xo]); h0 = np.array([spread(b) for b in yo])
        sheets = [(k, i, j) for k in range(nK) for i in range(s) for j in range(s)]
        Q = np.array([q0[k, i] for k, i, j in sheets]); H = np.array([h0[k, j] for k, i, j in sheets]); KK = np.array([z[0] for z in sheets])
        lam = math.sqrt(d1)
        A = [-lam * (Q - xo[KK]), ex[KK] / lam]; B = [ey[KK] / lam, -lam * (H - yo[KK])]
        for tau in range(1, nK):
            A.append(np.full(len(Q), lam * al)); B.append(-(r[KK] - r[KK ^ tau]) / (lam * al * nK))
        A = np.array(A); B = np.array(B); nb = len(A)
        r4 = [rho((rng.random(2) + 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])) % 1) for _ in range(nb)]
        combos = np.array(list(itertools.product(*r4)))
        dx = ex[KK] + combos @ A; dy = ey[KK] + combos @ B                          # x^ - q0, y^ - h0
        upd('(5.8) |x^-q0|,|y^-h0|', max(abs(dx).max(), abs(dy).max()), CK * math.sqrt(d1))
        upd('avg_b(x^ y^) - q0 h0  (abs.)', abs((Q * dy + H * dx + dx * dy).mean(0)).max(), 1e-12)
        plus = np.nonzero(Q * H == 1)[0]; minus = np.nonzero(Q * H == -1)[0]; assert len(plus) == len(minus); rng.shuffle(minus)
        jobs = [(1 if Q[a] == Q[b] else 2, a, b) for a, b in list(zip(plus, minus))[:3]]
        qs = np.nonzero((Q != 0) & (H == 0))[0][:2]; hs = np.nonzero((Q == 0) & (H != 0))[0][:2]
        jobs += [('Q', a, a) for a in qs] + [('H', a, a) for a in hs]
        for typ, a, b in jobs:
            for r_ in (.5 * eps2, 1.5 * eps2, 2.5 * eps2, 3.5 * eps2, 4 * eps2, 4.001 * eps2, 1e-3, .1, 1.0):
                c = C1 * r_
                v0 = 0.5 * rng.integers(0, 2, n) + (rng.random(n) - .5) * 2 * rng.choice([.2, .2435, .2445, .2495])
                E = G.ev(v0 + Kv); t1, t2 = th1(r_), th2(r_)
                X = 1 + t1 * ((1 - t2) * (E['chi0'] - 1) + t2 * (E['chi'] - 1)); Xp = 1 + t1 * ((1 - t2) * (E['chi0'] - 1) + t2 * (E['chip'] - 1)); Ps = 1 - t1 * E['phi']
                upd('|X|,|X\'|', max(abs(X).max(), abs(Xp).max()), 2 ** (l + 2)); upd('|Psi|', abs(Ps).max(), 2 * l)
                f = E['f']; W1 = (X * Xp).mean() if r_ < 4 * eps2 else (E['chi'] * E['chip']).mean(); W2 = (Ps ** 2).mean()
                if r_ >= 4 * eps2: W1 = 0.0 if abs(W1) < 1e-9 else W1
                xz, xt = Q[a] + dx[:, a], Q[b] + dx[:, b]; yz, yt = H[a] + dy[:, a], H[b] + dy[:, b]
                ev = lambda s1, s2: (s1 + s2) / 2
                od = lambda s1, s2: (s1 - s2) / 2
                # parts, computed without cancellation
                xe = ev(Q[a], Q[b]) + ev(dx[:, a], dx[:, b]); xo_ = od(Q[a], Q[b]) + od(dx[:, a], dx[:, b])
                ye = ev(H[a], H[b]) + ev(dy[:, a], dy[:, b]); yo_ = od(H[a], H[b]) + od(dy[:, a], dy[:, b])
                AG = BG = np.zeros(1 << n)
                if typ in (1, 2):
                    Gam = W1 * (xe * yo_).mean() + W2 * (xo_ * ye).mean() if typ == 1 else W1 * (xo_ * ye).mean() + W2 * (xe * yo_).mean()
                    lp = math.sqrt(eps2); AG = c * lp * f; BG = -c * Gam * f / (lp * (f ** 2).mean())
                    upd('|A_G|', abs(AG).max(), C1 * math.sqrt(eps2))
                    if r_ <= 4 * eps2:
                        upd('|Gamma| rho<=4e2', abs(Gam), 2 ** (2 * l + 8)); upd('|B_G| rho<=4e2', abs(BG).max(), C1 * 2 ** (2 * l + 11) * math.sqrt(eps2))
                    else:
                        upd('|Gamma| rho>4e2', abs(Gam), 4 * l * l * CK ** 2 * d1); upd('|B_G| rho>4e2', abs(BG).max(), 8 * C1 * l * l * CK ** 2 * d1 / math.sqrt(eps2))
                    x = c * (xe[:, None] * X + xo_[:, None] * Ps) if typ == 1 else c * (xo_[:, None] * X + xe[:, None] * Ps)
                    y = c * (yo_[:, None] * Xp + ye[:, None] * Ps) if typ == 1 else c * (ye[:, None] * Xp + yo_[:, None] * Ps)
                elif typ == 'Q': x = c * xz[:, None] * X; y = c * yz[:, None] * Ps
                else: x = c * xz[:, None] * Ps; y = c * yz[:, None] * Xp
                WG = (r_ > 2 * eps2) & E['AB'] & E['inint']
                s3 = math.sqrt(3); rem = 0
                if (~WG).any():
                    rem = max((abs(x) + s3 * abs(AG))[:, ~WG].max(), (abs(y) + s3 * abs(BG))[:, ~WG].max())
                eta = CK * math.sqrt(d1)
                if r_ <= 4 * eps2: upd('remaining, rho<=4e2', rem, 8 * C1 * eps2 * (2 ** (l + 2) + 2 * l) + s3 * max(C1 * math.sqrt(eps2), C1 * 2 ** (2 * l + 11) * math.sqrt(eps2)))
                else: upd('remaining, rho>4e2', rem, 2 * C1 * 8 / R + C1 * eta * 2 * l + s3 * max(C1 * math.sqrt(eps2), 8 * C1 * l * l * eta ** 2 / math.sqrt(eps2)))
                if WG.any():
                    upd('frozen part', max((abs(x))[:, WG].max(), abs(y)[:, WG].max()), 2 * C1 * 2 ** (l + 2))
                    assert abs((x * y)[:, WG]).max() <= 1e-10
    for k, (v, b) in res.items():
        print("   %-32s  seen %.3e   bound %.3e   %s" % (k, v, b, "ok" if v <= b * (1 + 1e-12) else "VIOLATED"))
        assert v <= b * (1 + 1e-9)

run(8, 1.0, 1); run(8, 3.0, 2, 15); run(10, 2.0, 1, 8)
