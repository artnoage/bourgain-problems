#!/usr/bin/env python3
"""Second own program of auditor 1: here the measure nu is GIVEN first (with a large atom, or uniform on a coset plus a small part, or with very small masses).

Part B1 (exact)     Theta*(S) from the rank function r(X) = rank (chi(x))_{x in X, chi in S} of all 2^|G| sets X (exact elimination modulo two large primes, exact fractions for nu).
Part A  (double)    direct maximisation of J(w span S') over all weights w, from random starts, WITHOUT any knowledge of the structure:
                    is the best value <= Theta*(S') and close to it?  what is |K'(x,y)| |rho(x)-rho(y)| (2.6) and the defect in (2.5) at the end?
Part B2 (50 digits) the limit space W' from the chain of sets (Newton iteration on each level); then w_N = w N^{l-i} on level i with N = 10^4, 10^8, 10^12:
                    J(w_N span S') -> Theta*(S'), kernels -> K', (2.5), (2.7), J(W) <= Theta*(S), and (2.8) for the LARGEST T with S'+T in S, a random and adversarial.
Telescoping sum     sum_j Theta*((j+1)T_0) - Theta*(jT_0) = entropy of the masses of the cosets of the annihilator of <T> (exactly as it should be).
"""
import itertools, random, sys, math
from fractions import Fraction as Fr
from math import gcd
import numpy as np, mpmath as mp
from scipy.optimize import minimize
from scipy.linalg import qr
mp.mp.dps = 50
rng = random.Random(777); nprng = np.random.default_rng(777)

def primes_for(N):
    out = []; p = (10 ** 9 // N) * N + 1
    def isp(q):
        if q % 2 == 0: return False
        i = 3
        while i * i <= q:
            if q % i == 0: return False
            i += 2
        return True
    while len(out) < 2:
        if isp(p): out.append(p)
        p += N
    return out

class Group:
    def __init__(s, mod):
        s.mod = mod; s.el = list(itertools.product(*[range(m) for m in mod])); s.n = len(s.el); s.ix = {g: i for i, g in enumerate(s.el)}
        s.N = 1
        for m in mod: s.N = s.N * m // gcd(s.N, m)
        s.e = [[sum((s.N // m) * a * b for m, a, b in zip(mod, c, x)) % s.N for x in s.el] for c in s.el]
        s.add = [[s.ix[tuple((a + b) % m for a, b, m in zip(g, h, mod))] for h in s.el] for g in s.el]
        s.neg = [s.ix[tuple((-a) % m for a, m in zip(g, mod))] for g in s.el]
        s.roots = [mp.expjpi(mp.mpf(2 * j) / s.N) for j in range(s.N)]
        s.cr = np.exp(2j * np.pi * np.arange(s.N) / s.N)
        s.pr = []
        for p in primes_for(s.N):
            g = 2
            while True:
                z = pow(g, (p - 1) // s.N, p)
                if all(pow(z, s.N // q, p) != 1 for q in range(2, s.N + 1) if s.N % q == 0): break
                g += 1
            s.pr.append((p, [pow(z, j, p) for j in range(s.N)]))
        s.cache = {}
    def rank_table(s, S):
        key = tuple(sorted(S))
        if key in s.cache: return s.cache[key]
        n = s.n; tables = []
        for p, z in s.pr:
            r = [0] * (1 << n); vec = [[z[s.e[c][x]] for c in key] for x in range(n)]
            def rec(x, mask, basis):
                if x == n: r[mask] = len(basis); return
                rec(x + 1, mask, basis)
                if len(basis) == len(key): rec(x + 1, mask | 1 << x, basis); return
                v = vec[x]
                for q, b in basis:
                    if v[q]:
                        f = v[q]; v = [(a - f * c) % p for a, c in zip(v, b)]
                q = next((i for i, a in enumerate(v) if a), None)
                if q is None: rec(x + 1, mask | 1 << x, basis)
                else:
                    iv = pow(v[q], p - 2, p); rec(x + 1, mask | 1 << x, basis + [(q, [a * iv % p for a in v])])
            rec(0, 0, []); tables.append(r)
        assert tables[0] == tables[1]
        s.cache[key] = tables[0]; return tables[0]

def chain(G, S, nu):
    """repeatedly the SMALLEST (by inclusion) set X > X0 with the least ratio (r(X)-r(X0))/(nu(X)-nu(X0)); exact"""
    r = G.rank_table(S); den = 1; n = G.n
    for v in nu: den = den * v.denominator // gcd(den, v.denominator)
    N = [int(v * den) for v in nu]; full = (1 << n) - 1; mass = [0] * (1 << n)
    for m in range(1, 1 << n): low = m & -m; mass[m] = mass[m ^ low] + N[low.bit_length() - 1]
    X0 = 0; out = []
    while X0 != full:
        rest = full ^ X0; sub = rest; best = None
        while sub:
            a, b = r[X0 | sub] - r[X0], mass[sub]
            if best is None or a * best[1] < best[0] * b or (a * best[1] == best[0] * b and bin(sub).count("1") < bin(best[2]).count("1")): best = (a, b, sub)
            sub = (sub - 1) & rest
        out.append(([x for x in range(n) if best[2] >> x & 1], best[0], Fr(best[1], den))); X0 |= best[2]
    lam = [Fr(d) / m for _, d, m in out]; assert all(a <= b for a, b in zip(lam, lam[1:]))
    return out
F = lambda q: mp.mpf(q.numerator) / q.denominator
def theta(ch): return mp.fsum(F(m) * mp.log(F(Fr(d) / m)) for _, d, m in ch)

def null_and_restrict(G, S, before, Y, d):
    """basis (columns) of {p in span S : p = 0 on before} restricted to Y, 50 digits, dimension d is known from the exact ranks"""
    S = sorted(S); m = len(S); A = mp.matrix(len(before), m) if before else None
    rows = [[G.roots[G.e[c][x]] for c in S] for x in before]; piv = []; r = 0
    for col in range(m):
        if r == len(rows): break
        p = max(range(r, len(rows)), key=lambda i: abs(rows[i][col]))
        if abs(rows[p][col]) < mp.mpf(10) ** -30: continue
        rows[r], rows[p] = rows[p], rows[r]; q = rows[r][col]; rows[r] = [v / q for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(col); r += 1
    basis = []
    for col in range(m):
        if col in piv: continue
        v = [mp.mpc(0)] * m; v[col] = mp.mpc(1)
        for i, pc in enumerate(piv): v[pc] = -rows[i][col]
        basis.append(v)
    cols = [[mp.fsum(b[j] * G.roots[G.e[c][x]] for j, c in enumerate(S)) for x in Y] for b in basis]
    red = []; keep = []
    for c in cols:                                                      # select independent columns
        v = c[:]
        for p, b in red:
            f = v[p]; v = [a - f * z for a, z in zip(v, b)]
        p = max(range(len(v)), key=lambda i: abs(v[i]))
        if abs(v[p]) > mp.mpf(10) ** -30: q = v[p]; red.append((p, [a / q for a in v])); keep.append(c)
    assert len(keep) == d, (len(keep), d)
    return mp.matrix([[keep[j][i] for j in range(d)] for i in range(len(Y))]) if d else None

def proj(V, t):
    """projection matrix onto the span of the columns of diag(e^{t/2}) V"""
    m = V.rows; d = V.cols; A = mp.matrix(m, d)
    for i in range(m):
        e = mp.exp(t[i] / 2)
        for j in range(d): A[i, j] = e * V[i, j]
    M = A.H * A
    return A * (M ** -1) * A.H, mp.log(abs(mp.det(M)))

def newton(V, target):
    """weights e^{t_x} with leverage scores equal to target (sum = dim)"""
    m = V.rows; t = [mp.mpf(0)] * m
    if V.cols == m or m == 1: return t
    q, ld = proj(V, t); f = ld - mp.fsum(a * b for a, b in zip(target, t))
    for it in range(400):
        g = [mp.re(q[i, i]) - target[i] for i in range(m)]
        if max(abs(v) for v in g) < mp.mpf(10) ** -42: return t
        H = mp.matrix(m, m)
        for i in range(m):
            for j in range(m): H[i, j] = (mp.re(q[i, i]) if i == j else 0) - abs(q[i, j]) ** 2 + mp.mpf(1) / m
        s = mp.lu_solve(H, mp.matrix([-v for v in g])); step = mp.mpf(1); big = max(abs(v) for v in s)
        if big > 5: step = 5 / big
        dec = mp.fsum(a * b for a, b in zip(g, s))
        while True:
            t2 = [a + step * b for a, b in zip(t, s)]; q2, ld2 = proj(V, t2); f2 = ld2 - mp.fsum(a * b for a, b in zip(target, t2))
            if f2 <= f + step * dec / 10 + mp.mpf(10) ** -44 or step < mp.mpf(10) ** -12: break
            step /= 2
        t, q, f = t2, q2, f2
    raise RuntimeError("no convergence")

def direct(G, S, nu):
    """maximise J over all weights, no structure used: double precision for the search, 50 digits for the final evaluation"""
    S = sorted(S); n = G.n; nf = np.array([float(v) for v in nu]); V = np.array([[G.cr[G.e[c][x]] for c in S] for x in range(n)])
    def fun(t):
        # rows sorted by size and column pivoting: row-wise stable also for very different weights
        o = np.argsort(-t); A = np.exp((t[o] - t.max()) / 2)[:, None] * V[o]; Q, _, _ = qr(A, mode="economic", pivoting=True); q = Q @ Q.conj().T
        tau = np.maximum(np.real(np.diag(q)), 1e-300); g = np.zeros(n)
        g[o] = nf[o] - (np.abs(q) ** 2 * (nf[o] / tau)[:, None]).sum(axis=0)
        return -float(np.sum(nf[o] * np.log(tau / nf[o]))), -g
    best = None
    for _ in range(5):
        t0 = nprng.normal(size=n) * nprng.choice([.1, 1, 3])
        res = minimize(fun, t0, jac=True, method="L-BFGS-B", bounds=[(-60, 60)] * n, options=dict(maxiter=4000, maxfun=8000, ftol=1e-16, gtol=1e-12))
        old = mp.mp.dps; mp.mp.dps = 170                                  # the weights may differ by a factor e^120
        q, _ = proj(mp.matrix([[mp.expjpi(mp.mpf(2 * G.e[c][x]) / G.N) for c in S] for x in range(n)]), [mp.mpf(float(v)) for v in res.x]); mp.mp.dps = old
        J = mp.fsum(F(nu[x]) * mp.log(mp.re(q[x, x]) / F(nu[x])) for x in range(n))
        if best is None or J > best[0]: best = (J, q, res.x.max() - res.x.min())
    J, q, spread = best; rho = [mp.re(q[x, x]) / F(nu[x]) for x in range(n)]
    d25 = max(abs(mp.fsum(abs(q[x, y]) ** 2 / F(nu[y]) / rho[x] for x in range(n)) - 1) for y in range(n))
    d26 = max(abs(q[x, y]) ** 2 / mp.re(q[x, x] * q[y, y]) * abs(mp.log(rho[x] / rho[y])) for x in range(n) for y in range(n))
    return J, float(d25), float(d26), spread

def measures(G):
    n = G.n; out = []
    for kind in ("atom", "atom", "coset", "small", "random"):
        w = [Fr(rng.randrange(1, 12)) for _ in range(n)]
        if kind == "atom": w[rng.randrange(n)] = sum(w) * Fr(rng.choice((1, 2, 5, 20)))
        if kind == "small":
            for x in rng.sample(range(n), max(1, n // 3)): w[x] *= Fr(1, rng.choice((10 ** 3, 10 ** 6)))
        if kind == "coset":                                             # uniform on a coset of the kernel of a character, plus a small part
            c = rng.randrange(1, n); e0 = G.e[c][rng.randrange(n)]
            w = [Fr(1) if G.e[c][x] == e0 else Fr(rng.randrange(1, 5), 200) for x in range(n)]
        s = sum(w); out.append((kind, [v / s for v in w]))
    return out

def main():
    groups = [(2, 2), (4,), (3,), (6,), (2, 2, 2), (2, 4), (8,), (3, 3), (2, 5), (2, 2, 3), (4, 3)]
    tot = dict(cases=0, levels={}, not_attained=0); A_gap = -1.0; A_low = 1.0; w25 = w26 = 0.0; mx28 = mp.mpf(-9); mxr = mp.mpf(-9); d25 = d26 = dJ = dK = mp.mpf(0); minWW = mp.mpf(9); nf = 0; tele = mp.mpf(0); mgam = mp.mpf(9); entl = mp.mpf(9)
    for mod in groups:
        G = Group(mod); n = G.n
        for kind, nu in sum((measures(G) for _ in range(5 if n <= 6 else 4 if n <= 9 else 2)), []):
            T = {rng.randrange(1, n) for _ in range(rng.choice((1, 1, 2)))}; T0 = T | {G.neg[t] for t in T} | {0}
            mult = [{0}]
            while True:
                nx = {G.add[s][t] for s in mult[-1] for t in T0}
                if nx == mult[-1]: break
                mult.append(nx)
            th = [theta(chain(G, S, nu)) for S in mult]
            # telescoping:  Theta({0}) = 0 and Theta(<T>) = entropy of the masses of the cosets of the annihilator
            cos = {}
            for x in range(n):
                key = tuple(G.e[c][x] for c in sorted(mult[-1])); cos[key] = cos.get(key, Fr(0)) + nu[x]
            ent = -mp.fsum(F(v) * mp.log(F(v)) for v in cos.values()); tele = max(tele, abs(th[-1] - th[0] - ent), abs(th[0])); assert all(b - a >= -mp.mpf(10) ** -40 for a, b in zip(th, th[1:]))
            j = rng.randrange(max(1, len(mult) - 1)); S1 = mult[j]; S = mult[min(j + 1, len(mult) - 1)]
            if rng.random() < .3 and n > 4:                             # arbitrary sets S' in S = S'+T
                S1 = set(rng.sample(range(n), rng.randrange(1, n // 2 + 1))); S = {G.add[s][t] for s in S1 for t in T0}
            ch = chain(G, S1, nu); t1 = theta(ch); t2 = theta(chain(G, S, nu)); gam = t2 - t1; mgam = min(mgam, gam); assert gam >= -mp.mpf(10) ** -40
            lam = [Fr(d) / m for _, d, m in ch]; nl = len(set(lam)); tot["levels"][nl] = tot["levels"].get(nl, 0) + 1; tot["cases"] += 1; tot["not_attained"] += nl > 1
            # Part A
            v, a25, a26, spread = direct(G, S1, nu); A_gap = max(A_gap, float(v - t1)); A_low = min(A_low, float(v - t1)); w25 = max(w25, a25); w26 = max(w26, a26)
            assert v <= t1 + mp.mpf(10) ** -30
            # Part B2
            sn = [mp.sqrt(F(v)) for v in nu]; q1 = mp.matrix(n, n); q2 = mp.matrix(n, n); tt = [mp.mpf(0)] * n; before = []; rS = G.rank_table(S); lev = [0] * n
            for i, (Y, d, m) in enumerate(ch):
                V = null_and_restrict(G, S1, before, Y, d); t = newton(V, [F(lam[i] * nu[x]) for x in Y]); Q, _ = proj(V, t)
                b0 = sum(1 << x for x in before); d2 = rS[b0 | sum(1 << x for x in Y)] - rS[b0]
                V2 = null_and_restrict(G, S, before, Y, d2); Q2, _ = proj(V2, t)
                for a, x in enumerate(Y):
                    tt[x] = t[a]; lev[x] = i
                    for b, y in enumerate(Y): q1[x, y] = Q[a, b]; q2[x, y] = Q2[a, b]
                before = before + Y
            rho = [mp.re(q1[x, x]) / F(nu[x]) for x in range(n)]; KW = [mp.re(q2[x, x]) / F(nu[x]) for x in range(n)]
            J1 = mp.fsum(F(nu[x]) * mp.log(rho[x]) for x in range(n)); JW = mp.fsum(F(nu[x]) * mp.log(KW[x]) for x in range(n)); assert abs(J1 - t1) < mp.mpf(10) ** -35 and JW <= t2 + mp.mpf(10) ** -35; minWW = min(minWW, t2 - JW)
            for y in range(n):
                d25 = max(d25, abs(mp.fsum(abs(q1[x, y]) ** 2 / F(nu[y]) / rho[x] for x in range(n)) - 1))
            # the finite weights w_N
            VS = mp.matrix([[G.roots[G.e[c][x]] for c in sorted(S1)] for x in range(n)])
            prev = None
            for e in (4, 8, 12):
                old = mp.mp.dps; mp.mp.dps = 50 + 2 * e * len(ch)
                qN, _ = proj(VS, [tt[x] - 2 * lev[x] * e * mp.log(10) for x in range(n)]); mp.mp.dps = old
                JN = mp.fsum(F(nu[x]) * mp.log(mp.re(qN[x, x]) / F(nu[x])) for x in range(n)); err = max(abs(qN[x, y] - q1[x, y]) for x in range(n) for y in range(n)); assert JN <= t1 + mp.mpf(10) ** -35
            dJ = max(dJ, t1 - JN); dK = max(dK, err)
            k = [[abs(q1[x, y]) ** 2 / (F(nu[x]) * F(nu[y])) / rho[x] for y in range(n)] for x in range(n)]
            entl = min(entl, t1 - mp.fsum(F(nu[x]) * F(nu[y]) * k[x][y] * mp.log(k[x][y]) for x in range(n) for y in range(n) if k[x][y] > mp.mpf(10) ** -60))
            r = [KW[x] / rho[x] - 1 for x in range(n)]; intlog = mp.fsum(F(nu[x]) * mp.log(1 + max(v, 0)) for x, v in enumerate(r)); err2 = 2 * mp.fsum(F(nu[x]) * min(r[x], 1) for x in range(n))
            TT = [c for c in range(n) if all(G.add[s][c] in S for s in S1)]
            for Tx in (TT, sorted(T0), sorted(T)):
                VT = mp.matrix([[G.roots[G.e[c][x]] for c in Tx] for x in range(n)]); pT, _ = proj(VT, [mp.log(F(nu[x])) for x in range(n)])
                B = mp.matrix(n, n)
                for x in range(n):
                    for y in range(n): B[x, y] = sn[x] * pT[x, y] * sn[y] - F(nu[x]) * F(nu[y]) * k[x][y]
                Bn = np.array([[complex(B[x, y]) for y in range(n)] for x in range(n)]); mu = max(0, -np.linalg.eigvalsh((Bn + Bn.conj().T) / 2)[0]) + 1e-12
                best = None
                for tr in range(30):
                    a = np.exp(2j * np.pi * nprng.random(n)) if tr % 3 else nprng.choice([1, -1, 1j, -1j], size=n)
                    for _ in range(300):
                        z = Bn @ a + mu * a; a2 = np.where(np.abs(z) > 1e-300, z / np.maximum(np.abs(z), 1e-300), a)
                        if np.max(np.abs(a2 - a)) < 1e-13: break
                        a = a2
                    val = float(np.real(np.vdot(a, Bn @ a)))
                    if best is None or val > best[0]: best = (val, a)
                nf += 30
                am = [mp.mpc(complex(z)) for z in best[1]]; am = [z / abs(z) for z in am]
                val = mp.re(mp.fsum(mp.conj(am[x]) * B[x, y] * am[y] for x in range(n) for y in range(n)))
                assert val <= err2 + mp.mpf(10) ** -30 and val <= 3 * gam + mp.mpf(10) ** -30, (mod, kind, val, err2, gam)
                if err2 > mp.mpf(10) ** -20: mxr = max(mxr, val / err2)
                if gam > mp.mpf(10) ** -20: mx28 = max(mx28, val / gam)
        print(mod, "cases so far", tot["cases"], "levels", tot["levels"], "| direct max - Theta*: [%.1e, %.1e], defects (2.5) %.1e (2.6) %.1e" % (A_low, A_gap, w25, w26), "| (||Pi a||^2-I)/(2 int min(r,1)) <=", mp.nstr(mxr, 5), ", /gamma <=", mp.nstr(mx28, 5), flush=True)
    print("50 digits: defect of (2.5)", mp.nstr(d25, 3), "; Theta*-J(w_N span S') for N=10^12", mp.nstr(dJ, 3), "; kernel distance", mp.nstr(dK, 3), "; min Theta(S)-J(W)", mp.nstr(minWW, 3), "; min Theta(S')-entropy(k)", mp.nstr(entl, 3), "; telescoping defect", mp.nstr(tele, 3), "; functions", nf, "; min gamma", mp.nstr(mgam, 3))
main()
