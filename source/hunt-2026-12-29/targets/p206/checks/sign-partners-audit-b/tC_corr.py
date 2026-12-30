"""Step C, two independent tests.

(I)  Black-box: correlation of (Q^{C*}-Q^B)(z) and (H^{C*}-H^B)(z+h), z over the pair of sheets x K_v x translations of b^nu, b^G, for
     shifts h that move all variables (rho(z) /= rho(z+h)) with z+h in the same pair of sheets (h near 0 or near tau).
(II) Conservation of int x dy: for an arbitrary derivation D in the OLD variables (values Dx, Dy, Dc', D rho chosen at random),
       sum over the pair, mean over K_v, b^nu, b^G of  x^{C*} D y^{C*}  =  sum over the pair of { W3 (x^B D y^B)_ev-part + D W3 * x_o y_o },
     and the torus mean of W3 is 1, of D W3 is 0: so int x^{C*} D y^{C*} = int x^B D y^B, although |x^{C*}|,|y^{C*}| = O(alpha/R) off the frozen set.
     Moreover x^{C*} D y^{C*} = 0 on W_G, so the ACTIVE part carries the whole integral.
"""
import numpy as np, math, itertools
from model import *
from tC_gadgets import G, l, n, Kv, EPS2, th1, th2, XXP
rng = np.random.default_rng(23)

def fields(typ, xe, xo, ye, yo, X, Xp, Ps):
    """parts without b^G at the sheets s = +1 (z), -1 (z+tau)"""
    if typ == 1:
        return [xe * X + s * xo * Ps for s in (1, -1)], [s * yo * Xp + ye * Ps for s in (1, -1)]
    return [s * xo * X + xe * Ps for s in (1, -1)], [ye * Xp + s * yo * Ps for s in (1, -1)]

def Gam(typ, W1, W2, xe, xo, ye, yo):
    return W1 * (xe * yo).mean() + W2 * (xo * ye).mean() if typ == 1 else W1 * (xo * ye).mean() + W2 * (xe * yo).mean()

E4 = 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
worst1 = worst2 = worst3 = 0; gross1 = 0
for trial in range(300):
    typ = 1 + trial % 2
    nb = 3
    # x^ at (z, z+tau) and y^ at (z+h, z+h+tau): arbitrary affine functions of the rho(b^nu)   (this is the general form of 5.6)
    r1, r2 = rng.choice([.5, 1.5, 2.5, 3.5, 6, 30], 2) * EPS2
    b = rng.random((nb, 2)); hb = rng.random((nb, 2))
    R1 = [rho((b[i] + E4) % 1) for i in range(nb)]; R2 = [rho((b[i] + hb[i] + E4) % 1) for i in range(nb)]
    idx = np.array(list(itertools.product(range(4), repeat=nb)))
    M1 = np.stack([R1[i][idx[:, i]] for i in range(nb)], 1); M2 = np.stack([R2[i][idx[:, i]] for i in range(nb)], 1)
    cx = rng.normal(size=(2, nb + 1)); cy = rng.normal(size=(2, nb + 1))           # rows: even, odd part
    xe, xo = (cx[k, 0] + M1 @ cx[k, 1:] for k in (0, 1)); ye, yo = (cy[k, 0] + M2 @ cy[k, 1:] for k in (0, 1))
    v = 0.5 * rng.integers(0, 2, n) + (rng.random(n) - .5) * 2 * .2440; hv = np.zeros(n) if trial % 3 == 0 else (rng.random(n) - .5) * .01 + 0.5 * rng.integers(0, 2, n)
    X1, Xp1, P1 = XXP(G.ev(v + Kv), r1); X2, Xp2, P2 = XXP(G.ev(v + hv + Kv), r2)
    c1, c2 = rng.uniform(.5, 1.5, 2)
    xs, _ = fields(typ, xe[:, None], xo[:, None], ye[:, None], yo[:, None], X1 - 1, Xp1 - 1, P1 - 1)
    _, ys = fields(typ, xe[:, None], xo[:, None], ye[:, None], yo[:, None], X2 - 1, Xp2 - 1, P2 - 1)
    tot = sum((c1 * a * c2 * b_).mean() for a, b_ in zip(xs, ys))
    gross = sum(abs(a * b_).mean() for a, b_ in zip(xs, ys))
    # the b^G-parts: rho(b^G) A_G(z) * rho(b^G+h) B_G(z+h), A even, B odd
    f1 = G.ev(v + Kv)['f']; f2 = G.ev(v + hv + Kv)['f']
    ga = Gam(typ, (X2 * Xp2).mean(), (P2 ** 2).mean(), *(cx[k, 0] + M2 @ cx[k, 1:] for k in (0, 1)), ye, yo)
    tot += sum((f1 * (-s * ga) * f2).mean() for s in (1, -1))
    worst1 = max(worst1, abs(tot) / max(gross, 1e-3)); gross1 = max(gross1, gross)

    # (II)
    r = r1; t1p, t2p = 1 / EPS2 * rng.normal(), 1 / EPS2 * rng.normal()                # D theta_1, D theta_2 (arbitrary numbers; 0 where theta_i is constant)
    if th1(r) in (0.0, 1.0): t1p = 0.0
    if th2(r) in (0.0, 1.0): t2p = 0.0
    E = G.ev(v + Kv); t1, t2 = th1(r), th2(r)
    X, Xp, P = XXP(E, r)
    DXp = t1p * ((1 - t2) * (E['chi0'] - 1) + t2 * (E['chip'] - 1)) + t1 * t2p * (E['chip'] - E['chi0'])
    DP = -t1p * E['phi']
    ye, yo = (cy[k, 0] + M1 @ cy[k, 1:] for k in (0, 1)); dy = rng.normal(size=(2, nb + 1)); Dye, Dyo = (dy[k, 0] + M1 @ dy[k, 1:] for k in (0, 1))
    x_, y_ = fields(typ, xe[:, None], xo[:, None], ye[:, None], yo[:, None], X, Xp, P)
    _, Dy1 = fields(typ, xe[:, None], xo[:, None], Dye[:, None], Dyo[:, None], X, Xp, P)
    _, Dy2 = fields(typ, xe[:, None], xo[:, None], ye[:, None], yo[:, None], X * 0, DXp, DP)
    lhs = sum((a * (d1 + d2)).mean() for a, d1, d2 in zip(x_, Dy1, Dy2)) / 2
    # B_G-part: A_G D B_G is odd: cancels in the pair (A_G even, B_G odd for every value of the old variables)
    chibar = E['chi'].mean(); W3 = 1 - t1 + t1 * chibar; DW3 = t1p * (chibar - 1)
    extra = (xo * yo).mean() if typ == 1 else (xe * ye).mean()
    rhs = W3 * (xe * Dye + xo * Dyo).mean() + DW3 * extra
    size = max(1.0, abs(x_[0]).max() * abs(Dy1[0] + Dy2[0]).max())
    worst2 = max(worst2, abs(lhs - rhs) / size)
    if r > 2 * EPS2:
        W = E['AB'] & E['inint']
        if W.any(): worst3 = max(worst3, max(abs((a * (d1 + d2))[:, W]).max() for a, d1, d2 in zip(x_, Dy1, Dy2)))
print("(I)  300 random configurations: max |correlation|/size = %.1e  (largest size %.1e)" % (worst1, gross1))
print("(II) conservation of x Dy on pairs: max relative error %.1e;  max |x^{C*} D y^{C*}| on W_G = %.1e" % (worst2, worst3))
# torus means of W3 and D W3: mean over v of avg_v chi~ = E chi = 1
s = (np.arange(4096) + .5) / 4096 - .5
print("     mean over v of avg_v chi~ = %.12f" % ((G.eta1d(s).mean() / G.int1) ** n))

# how the active part carries the integral: R = 8, mean over the unfrozen part of chi (1 - phi), and typical sizes
un = ~G.AB
print("     E[chi (1-phi)] over the unfrozen points = %.12f;  sup|chi| there = %.3f, rms|1-phi| = %.2f" % (
    (G.chi * (1 - G.phi) * un).mean(), abs(G.chi[un]).max(), math.sqrt(((1 - G.phi) ** 2 * un).mean())))
