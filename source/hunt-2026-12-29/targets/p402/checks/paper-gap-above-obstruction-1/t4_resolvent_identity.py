#!/usr/bin/env python3
"""Test of Section 5.2 for a real group: (5.2), (5.3), (5.8) and the formula for R(s;z,w).

d = 2.  Gamma = <a, b>, a free Schottky group in Isom(H^3): a preserves, b REVERSES the orientation.
S is built as in Section 4.1: all gamma != 1 with r/C_1 <= lambda <= C_1 r, a maximal r-separated subset
(greedy), psi_a and w_a as in the text, F_{s,w} = chi_0(dist) h^{-s} G_s(dist).
Checked (double precision, absolutely convergent region Re s > delta):
 (i)   the balls B(p_a,(C_1+1) r), a in S, cover the limit set, and Psi = 1 within distance r of it;
 (ii)  w_a = 0 on B(q_a, 1/(C_1(C_1+3)));
 (iii) P_s(L_s F) = P_s(Psi F);
 (iv)  sum_gamma G_s(dist(gamma z,w)) = sum (1-chi_0) G_s + h(z)^s ( q_s (1-L_s)^{-1} F_{s,w} )(z),
       with (1-L_s)^{-1} as a Neumann series; q_s is a finite sum.
"""
import cmath
import math
import numpy as np
import random

random.seed(3)
D = 2


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


class M:
    __slots__ = ("p", "q", "lam", "O")

    def __init__(s, p, q, lam, O):
        s.p, s.q, s.lam, s.O = p, q, lam, O

    def act(s, z):
        """action on Z = R^d x [0,oo); returns (gamma z, |gamma'(z)|)"""
        w = [z[i] - s.q[i] for i in range(D)] + [z[D]]
        n = dot(w, w)
        w = [x / n for x in w]
        y = [s.p[i] + s.lam * sum(s.O[i][j] * w[j] for j in range(D)) for i in range(D)]
        return tuple(y) + (s.lam * w[D],), s.lam / n


def refl(v):
    n = dot(v, v)
    return [[(i == j) - 2 * v[i] * v[j] / n for j in range(D)] for i in range(D)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(D)) for j in range(D)] for i in range(D)]


def inv(g):
    return M(g.q, g.p, g.lam, [list(t) for t in zip(*g.O)])


def prod(g, h):
    e = [x - y for x, y in zip(h.p, g.q)]
    p = g.act(tuple(h.p) + (0.0,))[0][:D]
    q = inv(h).act(tuple(g.q) + (0.0,))[0][:D]
    return M(list(p), list(q), g.lam * h.lam / dot(e, e), mm(mm(g.O, refl(e)), h.O))


def rot(t):
    return [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]


def det(O):
    return O[0][0] * O[1][1] - O[0][1] * O[1][0]


# x -> p + lam O J(x-q) preserves the orientation of R^2 iff det O = -1
ga = M([-1.0, 0.1], [1.0, -0.2], 0.36 * 0.36, mm(rot(0.7), [[1, 0], [0, -1]]))
gb = M([0.15, 1.05], [-0.1, -1.0], 0.33 * 0.33, rot(1.9))
print("det O_a =", round(det(ga.O), 12), "(orientation preserving), det O_b =", round(det(gb.O), 12), "(orientation reversing)")
gens = {"a": ga, "A": inv(ga), "b": gb, "B": inv(gb)}
swap = {"a": "A", "A": "a", "b": "B", "B": "b"}

LEN = 7
level = [("", None)]
group = []
cur = [(k, g) for k, g in gens.items()]
for L in range(1, LEN + 1):
    group += cur
    if L < LEN:
        nxt = []
        for w, g in cur:
            if g.lam < 1e-11:
                continue
            for k, h in gens.items():
                if swap[k] != w[-1]:
                    nxt.append((w + k, prod(g, h)))
        cur = nxt
print("number of elements used:", len(group), " smallest lambda:", min(g.lam for _, g in group))
# crude estimate of delta
for dl in [x / 100 for x in range(5, 80)]:
    L5 = sum(g.lam ** dl for w, g in group if len(w) == 5)
    L4 = sum(g.lam ** dl for w, g in group if len(w) == 4)
    if L5 < L4:
        print("critical exponent delta is about", dl)
        break

# limit points: images of a limit point under long words
lim = [g.act(tuple(ga.p) + (0.0,))[0] for w, g in group if len(w) == 5 and w[-1] != "A"]


def dist(u, v):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(u, v)))


# "r small" is needed for the contraction on supp w_a: |a'| <= C_1 (C_1+3)^2 r < 1
r, C1 = 0.0015, 6.0
print("C_1 (C_1+3)^2 r =", C1 * (C1 + 3) ** 2 * r)
cand = [(w, g) for w, g in group if r / C1 <= g.lam <= C1 * r]
S = []
for w, g in sorted(cand, key=lambda t: (len(t[0]), t[0])):
    if all(dist(g.p, h.p) >= r for _, h in S):
        S.append((w, g))
print("S:", " ".join(w for w, _ in S), " candidates:", len(cand))
assert all(any(dist(x[:D], g.p) <= (C1 + 1) * r for _, g in S) for x in lim)


def smooth(t):
    """0 for t<=0, 1 for t>=1, smooth"""
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    a, b = math.exp(-1 / t), math.exp(-1 / (1 - t))
    return a / (a + b)


def phi(t):
    return 1 - smooth(t - (C1 + 2))


def f0(t):
    return smooth(4 * t - 1) / t if t > 0 else 0.0


def psis(z):
    ph = [phi(dist(z, list(g.p) + [0.0]) / r) for _, g in S]
    P = sum(ph)
    f = f0(P)
    return [x * f for x in ph]


def Psi(z):
    return sum(psis(z))


for x in lim[:200]:
    for _ in range(5):
        v = [random.gauss(0, 1) for _ in range(3)]
        n = math.sqrt(dot(v, v))
        t = r * random.random()
        y = (x[0] + t * v[0] / n, x[1] + t * v[1] / n, x[2] + abs(t * v[2] / n))
        assert abs(Psi(y) - 1) < 1e-14
print("(i) covering and Psi = 1 near the limit set: ok")

cnt = 0
for i, (w, g) in enumerate(S):
    for _ in range(200):
        R0 = 1 / (C1 * (C1 + 3))
        v = [random.gauss(0, 1) for _ in range(3)]
        n = math.sqrt(dot(v, v))
        t = R0 * random.random() ** 0.3
        z = (g.q[0] + t * v[0] / n, g.q[1] + t * v[1] / n, abs(t * v[2] / n))
        gz, _ = g.act(z)
        assert psis(gz)[i] == 0.0
        cnt += 1
print("(ii) w_a = 0 on B(q_a, 1/(C_1(C_1+3))): ok,", cnt, "points")


def hyp(a, b, c, x):
    tot, t, k = 0, 1, 0
    while abs(t) > 1e-18 * (abs(tot) + 1e-300) or k < 20:
        tot += t
        t = t * (a + k) * (b + k) / ((c + k) * (k + 1)) * x
        k += 1
        if k > 100000:
            raise RuntimeError
    return tot


import mpmath


def make(s):
    pref = complex(mpmath.gamma(s) * mpmath.rgamma(s - D / 2 + 1)) / (2 * math.pi ** (D / 2))

    def G(ch):
        return pref * (2 * ch) ** (-s) * hyp(s / 2, (s + 1) / 2, s - D / 2 + 1, 1 / ch ** 2)

    return G


def chd(z, w):
    return (sum((z[i] - w[i]) ** 2 for i in range(D)) + z[D] ** 2 + w[D] ** 2) / (2 * z[D] * w[D])


def chi0(t):
    return smooth(t - 1)


PP = np.array([list(g.p) + [0.0] for _, g in S])
QQ = np.array([list(g.q) + [0.0] for _, g in S])
LL = np.array([g.lam for _, g in S])
OO = np.zeros((len(S), 3, 3))
for _i, (_, _g) in enumerate(S):
    OO[_i, :2, :2] = _g.O
    OO[_i, 2, 2] = 1.0


def branches(ze):
    """all (a z, |a'(z)|, w_a(z)) with w_a(z) != 0"""
    v = np.asarray(ze) - QQ
    n2 = (v * v).sum(1)
    az = PP + (LL / n2)[:, None] * np.einsum('aij,aj->ai', OO, v)
    dd = np.sqrt(((az[:, None, :] - PP[None, :, :]) ** 2).sum(2)) / r
    out = []
    for i in range(len(S)):
        if dd[i, i] < C1 + 3:
            ph = [phi(t) for t in dd[i] if t < C1 + 3]
            out.append((tuple(az[i]), LL[i] / n2[i], phi(dd[i, i]) * f0(sum(ph))))
    return out


def run(s, z, w):
    G = make(s)
    pref = complex(mpmath.gamma(s) * mpmath.rgamma(s - D / 2 + 1)) / (2 * math.pi ** (D / 2))

    def F(ze):
        """F_{s,w}, by the formula that is smooth up to h = 0"""
        N = sum((ze[i] - w[i]) ** 2 for i in range(D)) + ze[D] ** 2 + w[D] ** 2
        u = (2 * ze[D] * w[D] / N) ** 2
        c0 = chi0(math.acosh(max(1.0, 1 / math.sqrt(u)))) if u > 0 else 1.0
        if c0 == 0:
            return 0j
        return c0 * pref * w[D] ** s * N ** (-s) * hyp(s / 2, (s + 1) / 2, s - D / 2 + 1, u)

    # left side
    full = [(z, 1.0)] + [g.act(z) for _, g in group]
    lhs = sum(G(chd(gz, w)) for gz, _ in full)
    first, nfirst = 0, 0
    for gz, _ in full:
        ch = chd(gz, w)
        c = 1 - chi0(math.acosh(ch))
        if c != 0:
            first += c * G(ch)
            nfirst += 1

    # (iii) for F = F_{s,w}
    lam_side = 0
    for gz, cf in full:
        for az, acf, ps in branches(gz):
            lam_side += (cf * acf) ** s * ps * F(az)
    psi_side = sum(cf ** s * Psi(gz) * F(gz) for gz, cf in full)

    # (1-L_s)^{-1} F at a point by the Neumann series, branches of weight below 1e-13 are dropped
    def H(ze, weight):
        tot = F(ze)
        for az, acf, ps in branches(ze):
            c = acf ** s * ps
            if abs(c) * weight > 1e-13:
                tot += c * H(az, abs(c) * weight)
        return tot

    q, nq = 0, 0
    for gz, cf in full:
        c = 1 - Psi(gz)
        if abs(c) > 1e-15:
            nq += 1
            q += cf ** s * c * H(gz, abs(cf ** s))
    rhs = first + z[D] ** s * q
    return lhs, rhs, lam_side, psi_side, nfirst, nq


for s, z, w in ((2.6 + 3.0j, (0.3, 0.2, 0.4), (-0.5, 0.35, 0.8)),
                (2.1 - 5.0j, (-0.9, 0.2, 0.25), (0.2, 0.9, 0.15)),
                (1.7 + 9.0j, (2.0, -1.5, 0.05), (0.0, 0.0, 1.0))):
    lhs, rhs, A, B, nf, nq = run(s, z, w)
    print(f"s={s}: (iii) |P(L F)-P(Psi F)|/|P(Psi F)| = {abs(A - B) / abs(B):.2e};  "
          f"(iv) sum G = {lhs:.12g}, right side = {rhs:.12g}, rel. error {abs(lhs - rhs) / abs(lhs):.2e} "
          f"(terms in the first sum: {nf}, in q_s: {nq})", flush=True)
