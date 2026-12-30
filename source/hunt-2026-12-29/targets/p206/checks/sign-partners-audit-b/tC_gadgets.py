"""Step C, 5.7: gadgets on the cells of the model of Step B (R = 8, l = 10, v_G in T^11).

For random points of Omega (true walls c_W, c'_W, true labels c_S, c'_S, true cells/sheets/pairings) and for prescribed values of rho
(obtained by moving w close to a wall) we test for every kind of gadget (pair of type 1, 2, Q-single, H-single):
  (F) flux: average of x^{C*} y^{C*} over the FULL group K_n = translations of all b^nu, b^G by {0,1/2}^2 and of v_G by {0,1/2}^{l+1};
  (T) the table S_gad: tau-parity x class [k_v] x (k_b^G = 0 or not) of every term of Q^{C*}-Q^B, H^{C*}-H^B;
  (Z) the frozen set: on W_G: x y = 0, both vanish on W_G \\ F_G; off W_G nothing is frozen;
"""
import numpy as np, math, itertools, sys
from model import *
R = 8
G = Gadget(R); l, n = G.l, G.n
EPS2 = 0.02
th1 = lambda r: smoothstep((r - EPS2) / EPS2)              # 0 for r <= eps2, 1 for r >= 2 eps2
th2 = lambda r: smoothstep((r - 3 * EPS2) / EPS2)           # 0 for r <= 3 eps2, 1 for r >= 4 eps2
Kv = 0.5 * ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)
C0 = [1 << j for j in range(l)]
notC0 = np.array([k for k in range(1 << n) if k not in C0])
rng = np.random.default_rng(5)

def XXP(E, r):
    t1, t2 = th1(r), th2(r)
    X = 1 + t1 * ((1 - t2) * (E['chi0'] - 1) + t2 * (E['chi'] - 1))
    Xp = 1 + t1 * ((1 - t2) * (E['chi0'] - 1) + t2 * (E['chip'] - 1))
    return X, Xp, 1 - t1 * E['phi']

def gadget_fields(typ, xz, xt, yz, yt, Xh, Yh, c, cp, r, v):
    """x^{C*}, y^{C*} at the two points z, z+tau of a pair (or at z for a single), on all K_v-translates of v.
    xz, xt: x^B at z and at z+tau for each b-combination (array nb), the same for y;  Xh, Yh = (x^(z), x^(z+tau)), arrays over the
    b-combinations (used for avg_b in Gamma).  Returns the parts without b^G and the amplitudes A_G, B_G: arrays [2 or 1, nb, 2^n]"""
    E = G.ev(v + Kv); X, Xp, Ps = XXP(E, r)
    ev = lambda a, b: (a + b) / 2
    od = lambda a, b: (a - b) / 2
    if typ == 'Q': return np.array([xz[:, None] * X]), np.array([yz[:, None] * Ps]), None, None, E
    if typ == 'H': return np.array([xz[:, None] * Ps]), np.array([yz[:, None] * Xp]), None, None, E
    W1 = (X * Xp).mean(); W2 = (Ps ** 2).mean(); f = E['f']; lamp = math.sqrt(EPS2)
    xe, xo, ye, yo = ev(xz, xt), od(xz, xt), ev(yz, yt), od(yz, yt)
    Xe, Xo, Ye, Yo = ev(*Xh), od(*Xh), ev(*Yh), od(*Yh)
    if typ == 1:
        Gam = W1 * (Xe * Yo).mean() + W2 * (Xo * Ye).mean()             # odd: value at z; at z+tau it is -Gam
        x = [xe[:, None] * X + s * xo[:, None] * Ps for s in (1, -1)]
        y = [s * yo[:, None] * Xp + ye[:, None] * Ps for s in (1, -1)]
    else:
        Gam = W1 * (Xo * Ye).mean() + W2 * (Xe * Yo).mean()
        x = [s * xo[:, None] * X + xe[:, None] * Ps for s in (1, -1)]
        y = [ye[:, None] * Xp + s * yo[:, None] * Ps for s in (1, -1)]
    AG = np.array([c * lamp * f, c * lamp * f]); BG = np.array([-cp * s * Gam * f / (lamp * (f ** 2).mean()) for s in (1, -1)])
    return np.array(x), np.array(y), AG, BG, E

def main(m2, ntrial):
    S = StepB(m2=m2, sigma=2); N = 2 ** S.n_hat
    done = {}; worst = {}
    trial = 0
    while trial < ntrial:
        # a point of Omega with a prescribed rho: w at distance d in (eps, 2 eps) from the wall Mw = 0, or generic
        t = float(rng.choice([.35, .65]) + rng.uniform(-.045, .045)); A = rng.random(S.n_hat)
        target = [None, .5 * EPS2, 1.5 * EPS2, 2.5 * EPS2, 3.5 * EPS2, .3][trial % 6]
        u = rng.random(S.Lab.n1); cS, cSp, rS = S.Lab.cS(u, t)
        if rS < .9: continue
        if target is None: w = rng.random()
        else:
            lo, hi = S.eps, 2 * S.eps                         # 1 - zeta_0 increases from 0 to 1
            for _ in range(200):
                mid = (lo + hi) / 2
                if rS * (1 - S.W.zeta0(np.float64(mid))) < target: lo = mid
                else: hi = mid
            w = (rng.integers(S.M) + lo) / S.M % 1.0
        p = S.p_of(t, A)
        if S.omega(w, p) <= S.eps / 2: continue
        cW, cWp = S.W.c(w, p); c, cp = cS * cW, cSp * cWp; r = float(rS * S.W.oneminus(np.float64(w), p))
        if target is not None and abs(r - target) > .02 * target: continue
        O = S.orbit(t, A, w, .05); d = O['d']
        if not d['gad']: continue
        trial += 1
        nb = len(O['A'])
        r4 = [rho((rng.random(2) + 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])) % 1) for _ in range(nb)]
        combos = np.array(list(itertools.product(*r4)))
        xh = O['x'] + O['qs'] + combos @ O['A']; yh = O['y'] + O['hs'] + combos @ O['B']      # [b-combination, shift]
        where = {int(z): i for i, z in enumerate(O['z'])}
        used = set()
        for z, (typ, tau) in d['gad'].items():
            if z in used: continue
            used.add(z); used.add(z ^ tau)
            key = (typ, trial % 6)
            if done.get(key, 0) >= 3: continue
            done[key] = done.get(key, 0) + 1
            i, j = where[z], where[z ^ tau]
            for vmode in range(3):
                if vmode == 0: v = rng.random(n)
                elif vmode == 1: v = 0.5 * rng.integers(0, 2, n) + (rng.random(n) - .5) * 2 * .2435      # in K_v + supp eta
                else: v = 0.5 * rng.integers(0, 2, n) + (rng.random(n) - .5) * 2 * .2449                 # in K_v + {eta_1 = 1}
                xb, yb = c * xh, cp * yh
                x, y, AG, BG, E = gadget_fields(typ, xb[:, i], xb[:, j], yb[:, i], yb[:, j], (xh[:, i], xh[:, j]), (yh[:, i], yh[:, j]), c, cp, r, v)
                # (F): average over b^nu, v_G, b^G; b^G-average of (x + rho A)(y + rho B) = x y + A B (enumerated below for one case)
                fl = (x * y).mean((1, 2))
                if AG is not None:
                    rg = rho((rng.random(2) + 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])) % 1)
                    fl4 = np.mean([((x + q * AG[:, None]) * (y + q * BG[:, None])).mean((1, 2)) for q in rg], axis=0)
                    fl = fl + (AG * BG).mean(1); assert abs(fl - fl4).max() < 1e-9
                scale = max(1e-300, abs(x * y).max())
                worst[('flux', typ)] = max(worst.get(('flux', typ), 0), abs(fl).max() / max(scale, 1e-9))
                # (T): classes
                for F, amp, base, sign in ((x, AG, xb, 1), (y, BG, yb, -1)):
                    D = F - np.array([base[:, i], base[:, j]][:len(F)])[:, :, None]
                    D = D[:, int(rng.integers(len(combos)))]                              # one random value of the b^nu
                    H = np.array([wht(D[s]) for s in range(len(D))])                      # [sheet, class of k_v]
                    if typ in ('Q', 'H'):
                        bad = C0 if (typ == 'Q') == (sign == 1) else notC0
                        val = abs(H[0][bad]).max()
                    else:
                        e, o = (H[0] + H[1]) / 2, (H[0] - H[1]) / 2
                        # S_gad = +-s e(k.tau) (+ for type 1).  bad = classes with S_gad = -sign
                        sg = sign * (1 if typ == 1 else -1)
                        # want s*e = sg.  even part (e=1): bad where s = -sg ; odd part (e=-1): bad where s = sg
                        badE = C0 if sg == 1 else notC0; badO = notC0 if sg == 1 else C0
                        val = max(abs(e[badE]).max(), abs(o[badO]).max())
                        val = max(val, abs(amp[0] - sign * amp[1]).max())                     # A_G even, B_G odd
                    worst[('table', typ)] = max(worst.get(('table', typ), 0), val / max(abs(D).max(), 1e-9))
                # (Z)
                if r > 2 * EPS2:
                    W = E['AB'] & E['inint']; Fz = W & E['insupp'] & (r >= 3 * EPS2)
                    xx = x if AG is None else x + 1.3 * AG[:, None]; yy = y if BG is None else y - .7 * BG[:, None]
                    if W.any():
                        assert abs((xx * yy)[:, :, W]).max() < 1e-12
                        out = W & ~Fz
                        if out.any(): assert abs(xx[:, :, out]).max() < 1e-12 and abs(yy[:, :, out]).max() < 1e-12
                        worst['frozen points tested'] = worst.get('frozen points tested', 0) + int(W.sum())
    print("m''=%d: number of gadgets tested by (type, rho-regime 0..5 = generic, .5, 1.5, 2.5, 3.5 eps_2, .3):" % m2)
    print("   ", dict(sorted(done.items(), key=str)))
    for k, v in worst.items(): print("   ", k, v if isinstance(v, int) else "%.2e" % v)

if __name__ == "__main__":
    main(1, 60)
    main(2, 24)
