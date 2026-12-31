"""Exact tests (rational arithmetic) of Lemma 6.1 (products and brackets, weights, order in z), Lemma 6.3 (change of frame).
Series in a frame are dicts {(k,m): coefficient}; polynomials in u, ubar are dicts {(a,b): coefficient}.
The bracket is computed independently of the paper: in the variables u, ubar, with J = u ubar - xi inserted."""
import random
from fractions import Fraction as Fr
from itertools import product
from math import comb
random.seed(7)

class Frame:
    def __init__(s, modes, inner, xi, t, zeta):
        s.modes, s.inner, s.xi, s.t, s.zeta = modes, inner, xi, t, zeta     # t = exp(-2 tau)
    # conversion frame -> polynomial in u, ubar
    def to_poly(s, P):
        out = {}
        for (k, m), c in P.items():
            terms = {(tuple(max(x, 0) for x in k), tuple(max(-x, 0) for x in k)): c}
            for j, mj in enumerate(m):
                new = {}
                for (a, b), d in terms.items():
                    for r in range(mj + 1):
                        co = comb(mj, r) * (-s.xi[j]) ** (mj - r)
                        if co == 0: continue
                        a2 = a[:j] + (a[j] + r,) + a[j + 1:]; b2 = b[:j] + (b[j] + r,) + b[j + 1:]
                        new[(a2, b2)] = new.get((a2, b2), 0) + d * co
                terms = new
            for key, d in terms.items(): out[key] = out.get(key, 0) + d
        return {k: v for k, v in out.items() if v != 0}
    def from_poly(s, p):
        out = {}
        for (a, b), c in p.items():
            k = tuple(x - y for x, y in zip(a, b)); q = [min(x, y) for x, y in zip(a, b)]
            terms = {(): c}
            for j, qj in enumerate(q):
                new = {}
                for m, d in terms.items():
                    for r in range(qj + 1):
                        co = comb(qj, r) * s.xi[j] ** (qj - r)
                        if co == 0: continue
                        new[m + (r,)] = new.get(m + (r,), 0) + d * co
                terms = new
            for m, d in terms.items(): out[(k, m)] = out.get((k, m), 0) + d
        return {k: v for k, v in out.items() if v != 0}
    def w(s, nu, k, m, tilde):
        if nu is None: return 1
        n = abs(s.modes[nu]) + 1
        if (k[nu], m[nu]) == (0, 1): return n
        if tilde and k[nu] != 0: return n
        return 1
    # majorant as polynomial in y: {S: coefficient}
    def maj(s, P, nu=None, tilde=False):
        out = {}
        for (k, m), c in P.items():
            S = tuple(abs(x) + 2 * y for x, y in zip(k, m))
            co = abs(c) * s.w(nu, k, m, tilde)
            for j, mj in enumerate(m): co *= s.t[j] ** mj
            out[S] = out.get(S, 0) + co
        return out
    # a polynomial in y written in z, y = zeta + z for inner modes
    def in_z(s, p):
        out = {}
        for S, c in p.items():
            terms = {(): c}
            for j, e in enumerate(S):
                new = {}
                for t, d in terms.items():
                    if s.inner[j]:
                        for r in range(e + 1):
                            new[t + (r,)] = new.get(t + (r,), 0) + d * comb(e, r) * s.zeta[j] ** (e - r)
                    else: new[t + (e,)] = new.get(t + (e,), 0) + d
                terms = new
            for t, d in terms.items(): out[t] = out.get(t, 0) + d
        return out

def pmul(p, q):
    out = {}
    for A, c in p.items():
        for B, d in q.items():
            K = tuple(x + y for x, y in zip(A, B)); out[K] = out.get(K, 0) + c * d
    return out
def padd(p, q, f=1):
    out = dict(p)
    for A, c in q.items(): out[A] = out.get(A, 0) + f * c
    return out
def pder(p, j):
    out = {}
    for S, c in p.items():
        if S[j] > 0:
            T = S[:j] + (S[j] - 1,) + S[j + 1:]; out[T] = out.get(T, 0) + c * S[j]
    return out
def umul(p, q):
    out = {}
    for (a, b), c in p.items():
        for (a2, b2), d in q.items():
            K = (tuple(x + y for x, y in zip(a, a2)), tuple(x + y for x, y in zip(b, b2))); out[K] = out.get(K, 0) + c * d
    return out
def uder(p, j, bar):
    out = {}
    for (a, b), c in p.items():
        v = b if bar else a
        if v[j] > 0:
            v2 = v[:j] + (v[j] - 1,) + v[j + 1:]; K = (a, v2) if bar else (v2, b); out[K] = out.get(K, 0) + c * v[j]
    return out
def ubracket_over_i(p, q, n):
    """{p,q}/(-i)"""
    out = {}
    for j in range(n):
        out = padd(out, umul(uder(p, j, False), uder(q, j, True)))
        out = padd(out, umul(uder(p, j, True), uder(q, j, False)), -1)
    return {k: v for k, v in out.items() if v != 0}
def lea(A, B):
    return all(c <= B.get(K, 0) for K, c in A.items())

def rnd_series(nm, terms, kmax=2, mmax=2):
    P = {}
    for _ in range(terms):
        k = tuple(random.randint(-kmax, kmax) for _ in range(nm)); m = tuple(random.choice([0, 0, 1, 1, 2][:3 + mmax]) for _ in range(nm))
        P[(k, m)] = Fr(random.randint(-9, 9), random.randint(1, 5))
    return {a: b for a, b in P.items() if b != 0}

def rnd_frame():
    modes = random.sample(range(-9, 10), random.choice([1, 2, 3])); nm = len(modes)
    inner = [random.random() < 0.7 for _ in modes]
    zeta = [Fr(random.randint(1, 8), random.randint(1, 6)) if a else Fr(0) for a in inner]
    # extreme choice allowed by the paper:  <n> xi <= zeta^2/4, t <= 1/4
    xi = [z * z / 4 / (abs(n) + 1) * random.choice([1, 1, Fr(1, 2), 0]) if a else Fr(0) for z, n, a in zip(zeta, modes, inner)]
    t = [Fr(1, random.choice([4, 4, 5, 20])) if a else Fr(1) for a in inner]
    return Frame(modes, inner, xi, t, zeta)

bad_y_order = 0
N = 1500
for trial in range(N):
    F = rnd_frame(); nm = len(F.modes)
    P = rnd_series(nm, random.choice([1, 1, 2, 3])); Q = rnd_series(nm, random.choice([1, 1, 2, 3]))
    if not P or not Q: continue
    pu, qu = F.to_poly(P), F.to_poly(Q)
    assert F.from_poly(pu) == P
    prod = F.from_poly(umul(pu, qu)); br = F.from_poly(ubracket_over_i(pu, qu, nm))
    for nu in [None] + list(range(nm)):
        tilde = nu is not None
        A = F.maj(P, nu); B = F.maj(Q, nu, True)
        lhs, rhs = F.maj(prod, nu), pmul(A, B)
        assert lea(F.in_z(lhs), F.in_z(rhs)), 'product'
        rhs2 = {}
        for j in range(nm):
            rhs2 = padd(rhs2, {K: c / F.t[j] for K, c in pmul(pder(A, j), pder(B, j)).items()})
        lhs2 = F.maj(br, nu)
        assert lea(F.in_z(lhs2), F.in_z(rhs2)), 'bracket'
        if not lea(lhs2, rhs2): bad_y_order += 1
print('Lemma 6.1: products and brackets ok in', N, 'random frames; order in y (not z) violated in', bad_y_order, 'cases (as the paper says)')

# Is the weight tilde t for F necessary? test the bracket with t_nu for both factors (should fail)
F = Frame([3], [True], [Fr(1, 16)], [Fr(1, 4)], [Fr(1)])
P = {((1,), (0,)): Fr(1)}; Q = {((-1,), (1,)): Fr(1)}
br = F.from_poly(ubracket_over_i(F.to_poly(P), F.to_poly(Q), 1)); A = F.maj(P, 0); B = F.maj(Q, 0); 
rhs = {K: c / F.t[0] for K, c in pmul(pder(A, 0), pder(B, 0)).items()}
print('bracket with t_nu instead of tilde t_nu: order holds?', lea(F.in_z(F.maj(br, 0)), F.in_z(rhs)))

# Lemma 6.3: change of the frame i -> i+1: some outer modes become inner, tau grows for inner modes
cnt = 0
for trial in range(N):
    F1 = rnd_frame(); nm = len(F1.modes)
    # new frame: old inner modes stay inner with same xi and smaller t; outer modes may become inner
    inner2, xi2, t2, z2 = [], [], [], []
    for j in range(nm):
        if F1.inner[j]:
            inner2.append(True); xi2.append(F1.xi[j]); t2.append(F1.t[j] * random.choice([1, Fr(1, 2)])); z2.append(F1.zeta[j])
        elif random.random() < 0.8:
            z = Fr(random.randint(1, 8), random.randint(1, 6)); inner2.append(True); z2.append(z)
            xi2.append(z * z / 4 / (abs(F1.modes[j]) + 1) * random.choice([1, Fr(1, 3)])); t2.append(Fr(1, 4))
        else: inner2.append(False); xi2.append(Fr(0)); t2.append(Fr(1)); z2.append(Fr(0))
    F2 = Frame(F1.modes, inner2, xi2, t2, z2)
    P = rnd_series(nm, random.choice([1, 2, 3]))
    if not P: continue
    P2 = F2.from_poly(F1.to_poly(P))
    for nu in [None] + list(range(nm)):
        assert lea(F2.in_z(F2.maj(P2, nu)), F2.in_z(F1.maj(P, nu))), 'frame'
        cnt += 1
print('Lemma 6.3 ok,', cnt, 'comparisons')
