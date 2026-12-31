#!/usr/bin/env python3
"""Audit 1 of Part 7: exact checks (integers and Gaussian rationals only) of
 (1) Lemma 40.2 (a), (b), (c) and (40.1);
 (2) Step 1 of Proposition 40.4: chains, invariant subspace, surviving terms, no term mixes low modes and E;
 (3) Step 2: the vector field (40.5), computed from the definition (40.2) monomial by monomial, against my own closed form of the
     reduced system (40.12), at random rational points, with low modes;
 (4) negative controls: other switch mode, reference actions that are not doubled, an action vector off the affine subspace.
Written independently of check7.py."""
import random, sys
from flint import fmpq
random.seed(20261231)

def q(t):
    v = {t + a: 1 for a in (0, 4, 7, 11)}
    v.update({t + b: -1 for b in (1, 2, 9, 10)})
    return v
def scale(k, s): return {n: s * x for n, x in k.items()}
def add(*ks):
    r = {}
    for k in ks:
        for n, x in k.items():
            r[n] = r.get(n, 0) + x
    return {n: x for n, x in r.items() if x}
def D(c): return scale(q(24 * c + 1), 2)
def Y(c): return scale(q(24 * c + 13), 2)
SWITCH = 4
def b(c): return 24 * c + SWITCH
def nu_j(c):
    k, nu = c + 1, 0
    while k % 2 == 0: k //= 2; nu += 1
    return nu, (k - 1) // 2
def succ(c): return c + 2 ** (nu_j(c)[0] + 1)
def S(v, n): return sum(x for k, x in v.items() if k >= n)

# ---------------------------------------------------------------- (1) Lemma 40.2
def lemma402():
    for t in range(1, 400):
        v = q(t)
        for n in range(1, t + 30):
            a = n - t
            assert S(v, n) == (-1 if a in (1, 8, 9) else 1 if a in (3, 4, 11) else 0)
        for r in range(4):
            assert sum(x * k ** r for k, x in v.items()) == 0
    vecs = [f(c) for c in range(12) for f in (D, Y)]
    top = 24 * 12 + 1
    tails = [[S(v, n) for n in range(1, top)] for v in vecs]
    for i, x in enumerate(tails):
        for j, y in enumerate(tails):
            assert sum(a * b_ for a, b_ in zip(x, y)) == (24 if i == j else 0)
    for _ in range(300):
        t = random.randint(1, 60)
        g = {n: fmpq(random.randint(0, 50), random.randint(1, 9)) for n in range(1, 90)}
        tail, Sg = fmpq(0), {}
        for n in range(89, 0, -1):
            tail += g[n]; Sg[n] = tail
        lhs = sum((Sg.get(n, fmpq(0)) * S(q(t), n) for n in range(1, 90)), fmpq(0))
        G = lambda a: g.get(t + a, fmpq(0))
        assert lhs == G(4) + G(5) + G(6) + G(7) - G(1) - G(2) - G(9) - G(10)
    print("Lemma 40.2 (a), (b), (c) and (40.1): exact, t < 400, 24 vectors, 300 random sequences: OK")

# ---------------------------------------------------------------- monomials of P
def re_zeta(coef, gam, k):
    """coef * prod_{n in gam} gamma_n^{gam[n]} * Re zeta^k as a list of (coefficient, {mode: (power of zeta, power of conj zeta)})"""
    out = []
    for s in (1, -1):
        e = {}
        for n, g in gam.items(): e[n] = (g, g)
        for n, x in k.items():
            x *= s
            a, c = e.get(n, (0, 0))
            e[n] = (a + x, c) if x > 0 else (a, c - x)
        out.append((fmpq(coef) / 2, e))
    return out
def ones(v, s=1): return {n: s for n in v}
def terms(c):
    """the three kinds of terms of -P with the index c, from (40.2)"""
    p = succ(c); Dc, Dp, Yc, Yp = D(c), D(p), Y(c), Y(p)
    t1 = re_zeta(1, {}, add(Dc, scale(Dp, -2)))
    t2 = re_zeta(1, {b(c): 1}, Yp)
    t3 = (re_zeta(1, {**ones(Dc), **ones(Yc), **ones(Yp)}, add(Yp, scale(Yc, -1)))
          + re_zeta(1, {**ones(Yc), **ones(Yp)}, add(Yp, Yc, scale(Dc, -1)))
          + re_zeta(fmpq(-1, 2), ones(Yc, 2), add(scale(Yp, 2), scale(Dc, -1)))
          + re_zeta(fmpq(-1, 2), ones(Yp, 2), add(Dc, scale(Yc, -2))))
    return {"e": t1, "s": t2, "R": t3}

# ---------------------------------------------------------------- (2) Step 1
def chain(nu, j): return 2 ** nu * (2 * j + 1) - 1
def Eset(nu, m):
    E = set()
    for j in range(m + 1): E |= set(D(chain(nu, j)))
    for j in range(m + 2): E |= set(Y(chain(nu, j)))
    E.add(b(chain(nu, m)))
    return E
def step1():
    cnt = 0
    for c in range(0, 300):
        nu, j = nu_j(c)
        assert chain(nu, j) == c and succ(c) == chain(nu, j + 1)
        for kind, ms in terms(c).items():
            for coef, e in ms:
                cells = {(n - 1) // 24 for n in e}
                assert cells == {c, succ(c)}                       # both cells occur in every monomial
                assert all(a + b_ >= 2 and (a + b_) % 2 == 0 for a, b_ in e.values())   # every mode at least twice
                for r in range(4):                                # resonance (40.1), all four moments
                    assert sum((a - b_) * n ** r for n, (a, b_) in e.items()) == 0
    for nu in range(0, 5):
        for m in range(1, 6):
            E = Eset(nu, m); cm = chain(nu, m)
            assert len(E) == 8 * (m + 1) + 8 * (m + 2) + 1
            for Np in range(0, 2 ** nu):
                low = set(range(1, 24 * Np + 1)); assert not (low & E)
                space = low | E
                want = {("e", chain(nu, j)) for j in range(m)} | {("s", cm)} | {("R", chain(nu, j)) for j in range(m + 1)}
                got = set()
                for c in range(0, chain(nu, m + 3) + 1):
                    for kind, ms in terms(c).items():
                        alive = [set(e) <= space for _, e in ms]
                        assert all(alive) or not any(alive)
                        if alive[0]:
                            modes = set().union(*[set(e) for _, e in ms])
                            assert modes <= E or modes <= low
                            if modes <= E: got.add((kind, c))
                            else: assert succ(c) <= Np - 1
                        cnt += 1
                assert got == want
    print("Step 1: chains, every monomial contains each mode an even number >= 2 of times, surviving terms as claimed,",
          "no term with modes in both sets: OK (nu <= 4, m <= 5, all N' <= 2^nu - 1;", cnt, "terms)")

# ---------------------------------------------------------------- Gaussian rationals
class G:
    __slots__ = ("x", "y")
    def __init__(s, x, y=0): s.x, s.y = fmpq(x) if not isinstance(x, fmpq) else x, fmpq(y) if not isinstance(y, fmpq) else y
    def __mul__(s, o):
        if isinstance(o, G): return G(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
        return G(s.x * o, s.y * o)
    def __add__(s, o): return G(s.x + o.x, s.y + o.y)
    def conj(s): return G(s.x, -s.y)
def gpow(z, k):
    if k < 0: return gpow(z.conj(), -k)                            # only for |z| = 1
    r = G(1)
    for _ in range(k): r = r * z
    return r
def unit():
    s = fmpq(random.randint(-6, 6), random.randint(1, 5)); d = 1 + s * s
    return G((1 - s * s) / d, 2 * s / d) * random.choice([G(1), G(0, 1), G(-1), G(0, -1)])

def field(gam, w, eps, cells):
    """right side of (40.5) divided by zeta_n, for the modes with gamma_n > 0; P from (40.2), all c in cells"""
    acc = {n: G(0) for n in gam}
    for c in cells:
        for ms in terms(c).values():
            for coef, e in ms:
                if not set(e) <= set(gam): continue                # contains a zero mode at least twice: value and gradient 0
                val = G(coef)
                for n, (a, b_) in e.items():
                    val = val * (gam[n] ** ((a + b_) // 2)) * gpow(w[n], a - b_)
                for n, (a, b_) in e.items():
                    if b_: acc[n] = acc[n] + val * fmpq(b_)          # conj(zeta_n) d/d conj(zeta_n)
    out = {}
    for n in gam:
        om = fmpq(n * n) - 2 * sum((min(k, n) * g for k, g in gam.items()), fmpq(0))
        dP = acc[n] * (-1 / gam[n])                                # P = - sum of terms
        out[n] = G(0, om) + G(0, 1) * dP * eps
    return out

def Qp(r, p): return (6 * r + 2 * p) ** 2 * (12 * r + 2 * p) ** 2 * (6 * r - 2 * p) ** 4
def dlogQ(r, p): return 4 / (6 * r + 2 * p) + 4 / (12 * r + 2 * p) - 8 / (6 * r - 2 * p)

def reduced(P, eX, rho, kap, eps, m):
    """my closed form: H = |P|^2/2 + sum u_j cos e_j + sum w_j (1 - (1 - cos A_j)(1 - cos B_j)); returns 48 kappa H_X and -48 kappa H_P"""
    r = rho; d = P[:m + 1]; y = P[m + 1:]; zd = eX[:m + 1]; zy = eX[m + 1:]
    HX = [fmpq(0)] * (2 * m + 3); HP = [fmpq(x) for x in P]
    iD = lambda j: j
    iY = lambda j: m + 1 + j
    for j in range(m):
        a = eps / 48 * kap ** 22 * Qp(r[j], d[j]) * Qp(r[j + 1], d[j + 1]) ** 2
        z = zd[j] * gpow(zd[j + 1], -2)
        HX[iD(j)] -= a * z.y; HX[iD(j + 1)] += 2 * a * z.y
        HP[iD(j)] += a * dlogQ(r[j], d[j]) * z.x; HP[iD(j + 1)] += 2 * a * dlogQ(r[j + 1], d[j + 1]) * z.x
    a = eps / 48 * kap ** 7 * r[-1] * Qp(r[m + 1], y[m + 1])       # J^0 of the switch mode is rho = r[-1]
    z = zy[m + 1]; HX[iY(m + 1)] -= a * z.y; HP[iY(m + 1)] += a * dlogQ(r[m + 1], y[m + 1]) * z.x
    for j in range(m + 1):
        a = eps / 48 * kap ** 38 * Qp(r[j], d[j]) * Qp(r[j], y[j]) ** 2 * Qp(r[j + 1], y[j + 1]) ** 2
        A = zy[j + 1] * zy[j].conj(); B = zy[j + 1] * zy[j] * zd[j].conj()
        f = 1 - (1 - A.x) * (1 - B.x)
        dA = -A.y * (1 - B.x); dB = -(1 - A.x) * B.y               # derivatives of f with respect to A and B
        HX[iY(j + 1)] += a * (dA + dB); HX[iY(j)] += a * (-dA + dB); HX[iD(j)] += a * (-dB)
        HP[iD(j)] += a * f * dlogQ(r[j], d[j]); HP[iY(j)] += 2 * a * f * dlogQ(r[j], y[j]); HP[iY(j + 1)] += 2 * a * f * dlogQ(r[j + 1], y[j + 1])
    return [48 * kap * x for x in HX], [-48 * kap * x for x in HP]

def state(nu, m, Np, doubled=True):
    kap = fmpq(random.randint(1, 30), random.randint(10, 60)); eps = fmpq(random.randint(1, 9), random.randint(3, 40))
    rho_ = fmpq(1, random.choice([1, 2, 3, 5, 8]))
    if random.random() < 0.5: rho = [max(fmpq(1, 2 ** j), rho_) for j in range(m + 2)]
    else:                                                           # any other decreasing reference actions (Remark 40.5)
        rho = [fmpq(1)]
        for j in range(m + 1): rho.append(rho[-1] * fmpq(random.randint(5, 10), 10))
    P = [fmpq(random.randint(-20, 20), 10) * rho[j if j <= m else j - m - 1] for j in range(2 * m + 3)]
    J = {}
    for j in range(m + 2):
        c = chain(nu, j)
        for v, use in ((D(c), j <= m), (Y(c), True)):
            if use:
                t = min(v)
                for n in v: J[n] = rho[j] * (12 if doubled and n - t in (4, 7) else 6)
    J[b(chain(nu, m))] = rho[-1]
    gam = {n: kap * x for n, x in J.items()}
    for j in range(m + 1):
        for n, x in D(chain(nu, j)).items(): gam[n] += kap * x * P[j]
    for j in range(m + 2):
        for n, x in Y(chain(nu, j)).items(): gam[n] += kap * x * P[m + 1 + j]
    E = set(gam); assert E == Eset(nu, m) and all(x > 0 for x in gam.values())
    for n in range(1, 24 * Np + 1):
        if random.random() < 0.8: gam[n] = fmpq(random.randint(1, 40), random.randint(5, 30))
    w = {n: unit() for n in gam}
    return kap, eps, rho, P, J, gam, w, E

def step2(nu, m, Np, doubled=True, off=False):
    kap, eps, rho, P, J, gam, w, E = state(nu, m, Np, doubled)
    if off:
        n = random.choice(sorted(set(D(chain(nu, 0))))); gam[n] += kap / 3
    cells = range(0, chain(nu, m + 2) + 1)
    f = field(gam, w, eps, cells)
    eX = []
    for v in [D(chain(nu, j)) for j in range(m + 1)] + [Y(chain(nu, j)) for j in range(m + 2)]:
        z = G(1)
        for n, x in v.items(): z = z * gpow(w[n], x)
        eX.append(z)
    dP, dX = reduced(P, eX, rho, kap, eps, m)
    vec = [D(chain(nu, j)) for j in range(m + 1)] + [Y(chain(nu, j)) for j in range(m + 2)]
    ok = True
    dJ = {n: fmpq(0) for n in E}
    for p, v in zip(dP, vec):
        for n, x in v.items(): dJ[n] += p * x
    ok &= all(2 * f[n].x * gam[n] == kap * dJ[n] for n in E)                                   # gamma' = kappa Delta(P')
    ok &= all(sum((f[n].y * x for n, x in v.items()), fmpq(0)) == dx for v, dx in zip(vec, dX))   # D.phi' = X'
    # low modes: the closed system with the constant M
    M = kap * sum(J.values(), fmpq(0)); low = {n: g for n, g in gam.items() if n not in E}
    fl = field(low, w, eps, range(0, max(Np, 1)))
    ok &= all(fl[n].x == f[n].x and fl[n].y - 2 * n * M == f[n].y for n in low)
    # splitting H_BO(low + E) = H_BO(low) + H_BO(E) - 2 G L
    def hbo(g):
        top = max(g) if g else 0; tail = fmpq(0); s = fmpq(0)
        for n in range(top, 0, -1):
            tail += g.get(n, fmpq(0)); s += n * n * g.get(n, fmpq(0)) - tail * tail
        return s
    gE = {n: gam[n] for n in E}
    ok &= hbo(gam) == hbo(low) + hbo(gE) - 2 * sum(gE.values(), fmpq(0)) * sum((n * g for n, g in low.items()), fmpq(0))
    if not off and doubled:
        ok &= hbo(gE) == hbo({n: kap * x for n, x in J.items()}) - 24 * kap ** 2 * sum((p * p for p in P), fmpq(0))
    return bool(ok)

if __name__ == "__main__":
    lemma402(); step1()
    tot = 0
    for nu in range(0, 4):
        for m in (1, 2, 3):
            for Np in sorted({0, 2 ** nu - 1, random.randint(0, 2 ** nu - 1)}):
                for _ in range(3):
                    assert step2(nu, m, Np), (nu, m, Np); tot += 1
    print("Step 2: vector field (40.5) from (40.2) = reduced system (40.12) in my closed form, low modes, splitting of H_BO: exact in", tot, "cases: OK")
    print("negative control, reference actions 6 rho_j for all n    :", [step2(1, 1, 1, doubled=False) for _ in range(4)], "(must be False)")
    print("negative control, gamma off the affine subspace           :", [step2(1, 1, 1, off=True) for _ in range(4)], "(must be False)")
    SWITCH = 6
    print("negative control, switch mode 24c+6 (as in Part 6)        :", [step2(1, 1, 1) for _ in range(4)], "(must be False)")
