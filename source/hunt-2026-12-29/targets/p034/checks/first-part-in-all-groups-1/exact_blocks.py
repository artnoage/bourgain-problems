#!/usr/bin/env python3
"""Exact test (rational numbers and Q(i)) of Section 2 of NOTE-FIRST-PART-IN-ALL-GROUPS.md.   Own program of auditor 1.

Groups: products of Z/2 and Z/4 (characters have values 1, i, -1, -i).  The measure nu is built such that everything is rational:
 * choose a chain 0 = X_0 < X_1 < ... < X_l = G of sets, Y_i = X_i - X_{i-1}, V_i = {p in span(S') : p = 0 on X_{i-1}} restricted to Y_i, d_i = dim V_i;
 * choose rational numbers m(x) > 0;  tau(x) = m(x) v_x^* M_i^{-1} v_x  (x in Y_i),  sum over Y_i = d_i;
 * choose the masses n_i = nu(Y_i) with rho_i = d_i/n_i strictly increasing, and put nu(x) = n_i tau(x)/d_i, w(x)^2 = m(x)/nu(x).
Then W' = sum of the spaces w V_i is the limit of w t^{-i} span(S') for t -> infinity, and K_{W'}(x,x) = rho_i on Y_i.
CERTIFICATE for J(W') = Theta(S'):  tau(X) <= rank(X) for all sets X and all weights, and  sum nu(Y_i) log(tau(Y_i)/nu(Y_i)) <= sum nu(Y_i) log rho_i
by concavity of log and Abel summation, because rho_i increases and rank(X_i) = d_1+...+d_i.
Checked exactly: (2.5), symmetry of k, both marginals, k <= rho, and for functions a with values 1, i, -1, -i
     ||Pi_T a||^2 <= int int k conj(a) a + 2 int min(r,1) dnu            (this is (2.10) with (iii) and (iv); all numbers are rational)
Checked with 40 digits: Theta(S'), Theta(S) from the rank function of all 2^|G| sets, J(W) <= Theta(S), entropy of k <= Theta(S'), and (2.8).
"""
import itertools, random, sys
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp
mp.mp.dps = 40
rng = random.Random(20261231)

class C:                                     # Gaussian rationals
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return C(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return C(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def conj(s): return C(s.a, -s.b)
    def inv(s):
        n = s.a * s.a + s.b * s.b; return C(s.a / n, -s.b / n)
    def scale(s, r): return C(s.a * r, s.b * r)
    def zero(s): return s.a == 0 and s.b == 0
    def abs2(s): return s.a * s.a + s.b * s.b
I4 = [C(1), C(0, 1), C(-1), C(0, -1)]

def nullspace(A, n):                         # basis of {c : A c = 0}, A list of rows
    A = [r[:] for r in A]; piv = []; row = 0
    for col in range(n):
        p = next((i for i in range(row, len(A)) if not A[i][col].zero()), None)
        if p is None: continue
        A[row], A[p] = A[p], A[row]; q = A[row][col].inv(); A[row] = [q * v for v in A[row]]
        for i in range(len(A)):
            if i != row and not A[i][col].zero():
                f = A[i][col]; A[i] = [x - f * y for x, y in zip(A[i], A[row])]
        piv.append(col); row += 1
    out = []
    for col in range(n):
        if col in piv: continue
        v = [C() for _ in range(n)]; v[col] = C(1)
        for i, pc in enumerate(piv): v[pc] = C() - A[i][col]
        out.append(v)
    return out

def inverse(M):
    n = len(M); A = [M[i][:] + [C(1) if j == i else C() for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if not A[i][c].zero()); A[c], A[p] = A[p], A[c]
        q = A[c][c].inv(); A[c] = [q * v for v in A[c]]
        for i in range(n):
            if i != c and not A[i][c].zero():
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [r[n:] for r in A]

class Group:
    def __init__(s, mod):
        s.mod = mod; s.el = list(itertools.product(*[range(m) for m in mod])); s.n = len(s.el); s.ix = {g: i for i, g in enumerate(s.el)}
        s.e = [[sum((4 // m) * a * b for m, a, b in zip(mod, c, x)) % 4 for x in s.el] for c in s.el]      # exponent of chi_c(x)
        s.add = [[s.ix[tuple((a + b) % m for a, b, m in zip(g, h, mod))] for h in s.el] for g in s.el]
        s.neg = [s.ix[tuple((-a) % m for a, m in zip(g, mod))] for g in s.el]
    def chi(s, c, x): return I4[s.e[c][x]]

PR = 998244353                # prime = 1 mod 4 ; ranks mod PR (a lower bound of the rank over Q(i); checked against the chain below)
im = pow(3, (PR - 1) // 4, PR); IP = [1, im, PR - 1, PR - im]
def rank_table(G, S):
    """rank of (chi(x))_{x in X, chi in S} for all X, by reduced bases stored along a depth-first enumeration"""
    S = sorted(S); n = G.n; r = [0] * (1 << n)
    vec = [[IP[G.e[c][x]] for c in S] for x in range(n)]
    def rec(x, mask, basis):
        if x == n:
            r[mask] = len(basis); return
        rec(x + 1, mask, basis)
        v = vec[x][:]
        for p, b in basis:
            if v[p]:
                f = v[p]; v = [(a - f * c) % PR for a, c in zip(v, b)]
        p = next((i for i, a in enumerate(v) if a), None)
        if p is None: rec(x + 1, mask | 1 << x, basis)
        else:
            q = pow(v[p], PR - 2, PR); rec(x + 1, mask | 1 << x, basis + [(p, [a * q % PR for a in v])])
    rec(0, 0, []); return r

def decomposition(G, S, nu):
    """level sets of rho for the maximiser: repeatedly the largest minimiser of (rank(X)-rank(X0))/(nu(X)-nu(X0)); exact"""
    r = rank_table(G, S); den = 1
    for v in nu: den = den * v.denominator // gcd(den, v.denominator)
    N = [int(v * den) for v in nu]; full = (1 << G.n) - 1
    mass = [0] * (1 << G.n)
    for mask in range(1, 1 << G.n):
        low = mask & -mask; mass[mask] = mass[mask ^ low] + N[low.bit_length() - 1]
    X0 = 0; out = []
    while X0 != full:
        bestn, bestd, best = None, None, None
        rest = full ^ X0; sub = rest
        while sub:
            X = X0 | sub; a, b = r[X] - r[X0], mass[X] - mass[X0]
            if best is None or a * bestd < bestn * b or (a * bestd == bestn * b and bin(sub).count("1") > bin(best).count("1")):
                bestn, bestd, best = a, b, sub
            sub = (sub - 1) & rest
        out.append((best, bestn, Fr(bestd, den))); X0 |= best
    return out                                # list of (Y_i as mask, d_i, nu(Y_i))

def theta(dec): return mp.fsum(mp.mpf(n.numerator) / n.denominator * mp.log(mp.mpf(d) * n.denominator / n.numerator) for _, d, n in dec)
def flog(q): return mp.log(mp.mpf(q.numerator) / q.denominator)
def fm(q): return mp.mpf(q.numerator) / q.denominator

def kernel_block(G, S, before, Y, m):
    """V = {p in span S : p=0 on 'before'} on Y;  returns dim and B(x,y) = v_x M^{-1} v_y^* (so that K = w(x) w(y) B)"""
    S = sorted(S); A = [[G.chi(c, x) for c in S] for x in before]
    basis = nullspace(A, len(S)) if before else [[C(1) if i == j else C() for i in range(len(S))] for j in range(len(S))]
    val = {x: [sum((b[j] * G.chi(c, x) for j, c in enumerate(S)), C()) for b in basis] for x in Y}
    # keep a maximal set of basis functions whose restrictions to Y are linearly independent
    red = []; keep = []
    for i in range(len(basis)):
        v = [val[x][i] for x in Y]
        for p, b in red:
            if not v[p].zero():
                f = v[p]; v = [a - f * c for a, c in zip(v, b)]
        p = next((j for j, a in enumerate(v) if not a.zero()), None)
        if p is not None:
            q = v[p].inv(); red.append((p, [q * a for a in v])); keep.append(i)
    val = {x: [val[x][i] for i in keep] for x in Y}; d = len(keep)
    if d == 0: return 0, None, val
    Gm = [[None] * d for _ in range(d)]
    for i in range(d):
        for j in range(d):
            t = C()
            for x in Y: t = t + (val[x][i] * val[x][j].conj()).scale(m[x])
            Gm[i][j] = t                      # Gram matrix <h_i,h_j> in L^2(m)
    try: Gi = inverse(Gm)
    except StopIteration: return d, None, val
    B = {}
    for x in Y:
        for y in Y:
            t = C()
            for i in range(d):
                for j in range(d): t = t + Gi[j][i] * val[x][i] * val[y][j].conj()    # (2.3)
            B[x, y] = t
    return d, B, val

def example(G, S1, T, chain, m, ratio, extra=()):
    """chain: list of disjoint sets Y_1..Y_l with union G; ratio: numbers >1 for rho_{i+1}/rho_i"""
    n = G.n; S = set(S1) | {G.add[s][t] for s in S1 for t in T} | set(extra)
    before = []; blocks = []
    for Y in chain:
        d, B, val = kernel_block(G, S1, before, Y, m)
        if d == 0 or B is None or any(all(v.zero() for v in val[x]) for x in Y): return None
        blocks.append((Y, d, B)); before = before + list(Y)
    assert sum(b[1] for b in blocks) == len(S1)
    rho = [Fr(1)]
    for q in ratio[:len(blocks) - 1]: rho.append(rho[-1] * q)
    tot = sum(Fr(b[1]) / q for b, q in zip(blocks, rho)); rho = [q * tot for q in rho]            # sum d_i/rho_i = 1
    nu = [None] * n; w2 = [None] * n; ro = [None] * n
    K2 = {}
    for (Y, d, B), q in zip(blocks, rho):
        assert sum(m[x] * B[x, x].a for x in Y) == d
        for x in Y:
            nu[x] = m[x] * B[x, x].a / q; w2[x] = m[x] / nu[x]; ro[x] = q
        for x in Y:
            for y in Y: K2[x, y] = w2[x] * w2[y] * B[x, y].abs2()                                   # |K'(x,y)|^2
    assert sum(nu) == 1 and min(nu) > 0
    k = [[K2.get((x, y), Fr(0)) / ro[x] for y in range(n)] for x in range(n)]
    for y in range(n):
        assert sum(K2.get((x, y), Fr(0)) / ro[x] * nu[x] for x in range(n)) == 1                     # (2.5)
        assert sum(k[y][x] * nu[x] for x in range(n)) == 1
        for x in range(n): assert k[x][y] == k[y][x] and 0 <= k[x][y] <= ro[y]
    # the space W for S (limit of the same weights)
    before = []; KW = [None] * n; dd = 0
    for Y, d, B in blocks:
        dS, BS, _ = kernel_block(G, S, before, Y, m); dd += dS
        for x in Y: KW[x] = w2[x] * BS[x, x].a
        before = before + list(Y)
    assert dd == len(S)
    r = [KW[x] / ro[x] - 1 for x in range(n)]; assert min(r) >= 0
    err = 2 * sum(nu[x] * min(r[x], 1) for x in range(n))
    # projection onto span T
    TT = sorted(T); g = [[sum(((G.chi(a, x) * G.chi(b, x).conj()).scale(nu[x]) for x in range(n)), C()) for b in TT] for a in TT]; gi = inverse(g)
    P = [[C() for _ in range(n)] for _ in range(n)]
    for x in range(n):
        for y in range(n):
            t = C()
            for i, a in enumerate(TT):
                for j, b in enumerate(TT): t = t + gi[j][i] * G.chi(a, x) * G.chi(b, y).conj()
            P[x][y] = t
    # Hermitian form  Q(a) = ||Pi a||^2 - int int k conj(a(x)) a(y)
    den = 1; Q = [[None] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            q = (P[x][y] - C(k[x][y])).scale(nu[x] * nu[y]); Q[x][y] = q
            for z in (q.a, q.b): den = den * z.denominator // gcd(den, z.denominator)
    QR = [[int(q.a * den) for q in row] for row in Q]; QI = [[int(q.b * den) for q in row] for row in Q]
    J1 = mp.fsum(fm(nu[x]) * flog(ro[x]) for x in range(n)); JW = mp.fsum(fm(nu[x]) * flog(KW[x]) for x in range(n))
    ent = mp.fsum(fm(nu[x] * nu[y] * k[x][y]) * flog(k[x][y]) for x in range(n) for y in range(n) if k[x][y] > 0)
    return dict(S=S, nu=nu, rho=ro, k=k, r=r, err=err, QR=QR, QI=QI, den=den, J1=J1, JW=JW, ent=ent, blocks=[(Y, d) for Y, d, _ in blocks])

CO = [1, 0, -1, 0]; SI = [0, 1, 0, -1]
def form(ex, a):                             # a(x) = i^{a[x]};  conj(a(x)) a(y) Q(x,y)
    s = 0; QR, QI = ex["QR"], ex["QI"]
    for x, ax in enumerate(a):
        qr, qi = QR[x], QI[x]
        for y, ay in enumerate(a):
            e = (ay - ax) & 3
            s += qr[y] * CO[e] - qi[y] * SI[e]
    return s
def ascend(ex, a):
    n = len(a); val = form(ex, a); imp = True
    while imp:
        imp = False
        for x in range(n):
            for e in range(4):
                if e != a[x]:
                    b = a[:]; b[x] = e; v = form(ex, b)
                    if v > val: a, val, imp = b, v, True
    return a, val

def main():
    stat = dict(examples=0, functions=0, atoms=0, blocks={}, theta_checked=0, notin=0); worst = -1; wr = mp.mpf(-9); wgam = mp.mpf(9); wJ = mp.mpf(9); went = mp.mpf(9); big = 0; best28 = mp.mpf(-9)
    plans = [((2, 2, 2), 120), ((2, 4), 120), ((2, 2), 40), ((4,), 40), ((2, 2, 2, 2), 8), ((4, 4), 8), ((2, 2, 4), 8)]
    for mod, reps in plans:
        G = Group(mod); done = 0; tries = 0
        while done < reps and tries < 4000 * reps:
            tries += 1
            T = {rng.randrange(1, G.n) for _ in range(rng.choice((1, 1, 2)))}
            if rng.random() < .5: T |= {G.neg[t] for t in T} | {0}
            T0 = T | {G.neg[t] for t in T} | {0}
            S1 = {0}
            for _ in range(rng.choice((0, 1, 1, 2))): S1 = {G.add[s][t] for s in S1 for t in T0}
            if rng.random() < .4: S1 = set(rng.sample(range(G.n), rng.randrange(1, max(2, G.n // 2))))
            pts = list(range(G.n)); rng.shuffle(pts); l = rng.choice((1, 2, 2, 3)); cuts = sorted(rng.sample(range(1, G.n), l - 1)) if l > 1 else []
            if l > 1 and rng.random() < .7: cuts[0] = 1; cuts = sorted(set(cuts))                 # first block = one point: a large atom
            chain = [pts[i:j] for i, j in zip([0] + cuts, cuts + [G.n])]
            m = [Fr(rng.choice((1, 1, 2, 3, 5, 40)), rng.choice((1, 1, 2, 7))) for _ in range(G.n)]
            ratio = [Fr(rng.choice((9, 6, 11, 20, 60)), rng.choice((8, 5, 5, 3))) for _ in range(3)]
            if any(q <= 1 for q in ratio): continue
            ex = example(G, S1, T, chain, m, ratio)
            if ex is None: continue
            if len(ex['blocks']) == 1 and done % 4: continue          # at least 3 of 4 examples with several levels
            done += 1; stat["examples"] += 1; nb = len(ex["blocks"]); stat["blocks"][nb] = stat["blocks"].get(nb, 0) + 1
            atom = max(ex["nu"]); stat["atoms"] += atom * len(S1) > 1; big = max(big, atom)
            # Theta from the rank function
            dec1 = decomposition(G, S1, ex["nu"]); th1 = theta(dec1); th2 = theta(decomposition(G, ex["S"], ex["nu"]))
            assert abs(th1 - ex["J1"]) < mp.mpf(10) ** -35, (th1, ex["J1"])
            assert sorted(set(ex["rho"])) == [Fr(d) / nn for _, d, nn in dec1]                      # level sets of rho = rank decomposition
            assert ex["JW"] <= th2 + mp.mpf(10) ** -35 and ex["ent"] <= th1 + mp.mpf(10) ** -35; stat["theta_checked"] += 1
            wJ = min(wJ, th2 - ex["JW"]); went = min(went, th1 - ex["ent"])
            gam = th2 - th1; assert gam >= -mp.mpf(10) ** -35
            # functions a
            lim = ex["err"] * ex["den"]
            cand = []
            if G.n <= 4: cand = [list((0,) + a) for a in itertools.product(range(4), repeat=G.n - 1)]
            elif G.n == 8 and done <= 6: cand = [list((0,) + a) for a in itertools.product(range(4), repeat=7)]
            elif G.n == 8: cand = [[0] + [2 * e for e in a] for a in itertools.product(range(2), repeat=7)]
            vals = []
            for a in cand: vals.append(form(ex, a))
            for _ in range(6 if G.n == 8 else 3):
                a, v = ascend(ex, [rng.randrange(4) for _ in range(G.n)]); vals.append(v)
            stat["functions"] += len(vals); mxv = max(vals)
            assert mxv <= lim, (mod, S1, T, chain)
            q = Fr(mxv, ex["den"])
            if ex["err"] > 0: worst = max(worst, q / ex["err"])
            else: assert q <= 0
            assert fm(q) <= 3 * gam + mp.mpf(10) ** -35
            if gam > mp.mpf(10) ** -30: best28 = max(best28, fm(q) / gam)
        print(mod, "examples", done, "so far: largest (||Pi a||^2 - int int k)/(2 int min(r,1)) = %.4f, /gamma = %s" % (float(worst), mp.nstr(best28, 5)), flush=True)
    print(stat); print("largest atom", big, "=", float(big), "; min Theta(S)-J(W) =", mp.nstr(wJ, 5), "; min Theta(S')-entropy =", mp.nstr(went, 5))
main()
