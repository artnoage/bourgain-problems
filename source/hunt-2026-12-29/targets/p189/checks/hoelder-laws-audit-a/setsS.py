"""The sets S_B of 2.4, computed with exact rational polynomials and certified real roots (python-flint).
For t=e^{-eta L} (in the text eta=beta/12) we check on random instances
  (ii)  number of maximal intervals of S_B  <= |B|^2+|B|, and of {P_w^2 > t^2 P^2} <= |B|,
  (iii) every e in S_B has distance < C_3 = 4 D e^{eta} from sigma(H_B),
and the case analysis of the second derivation (A): for e in S_B cap S_B' one of the three conclusions holds.
Evidence only for the probabilistic statements; the inequalities on each instance are checked with certified roots."""
import sys
import random
from math import exp, log
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from flint import fmpq, fmpq_mat, fmpq_poly, fmpz, arb, ctx
from laws import CANTOR3, GAUSS, CAUCHY, lattice

LAWS = {"cantor*3": (CANTOR3, 3.0), "gauss": (GAUSS, 1.0), "cauchy": (CAUCHY, 1.0)}
Q = 2 ** 24


def rat(v):
    return fmpq(int(round(v * Q)), Q)


def polys(H, n, x, ws):
    """P=det(H-e), P_w = P*G(x,w) as polynomials in e (exact)."""
    M = fmpq_mat(n, n, [H[i][j] for i in range(n) for j in range(n)])
    c = [fmpq(a) for a in M.charpoly().coeffs()]          # det(e-H)=sum c_i e^i
    # columns H^k delta_x
    vec = [fmpq(1) if i == x else fmpq(0) for i in range(n)]
    pw = []
    for _ in range(n):
        pw.append(vec)
        vec = [sum((H[i][j] * vec[j] for j in range(n) if H[i][j] != 0), fmpq(0)) for i in range(n)]
    # adj(e-H)[w,x] = sum_j e^j sum_{i>j} c_i H^{i-j-1}[w,x];   (H-e)^{-1} = -adj(e-H)/det(e-H)
    P = fmpq_poly(c)
    out = {}
    for w in ws:
        co = []
        for j in range(n):
            co.append(sum((c[i] * pw[i - j - 1][w] for i in range(j + 1, n + 1)), fmpq(0)))
        out[w] = -fmpq_poly(co)
    return P, out


def real_roots(p):
    """certified real roots (as arb), multiplicity ignored"""
    if p.degree() < 1:
        return []
    r = []
    pz = p.numer()
    pz = pz // pz.content() if pz.content() != 1 else pz
    for z, m in pz.complex_roots():
        if z.imag == 0 or z.imag.contains(0):
            assert z.imag == 0, z
            r.append(z.real)
    return sorted(r, key=lambda a: float(a.mid()))


def exq(a):
    """exact rational midpoint of a certified (about 200 bit) root enclosure"""
    m, e = a.mid().man_exp()
    m, e = int(m), int(e)
    return fmpq(m * 2 ** e) if e >= 0 else fmpq(m, 2 ** (-e))


def fl(q):
    return float(arb(q).mid())


def sgn(p, q):
    v = p(q)
    return (v > 0) - (v < 0)


def set_S(P, Pw, t):
    """returns the list of maximal intervals of S_B (floats of certified end points), eigenvalues, and max number of intervals per w"""
    evq = sorted(exq(a) for a in real_roots(P))
    ints = [(a, a) for a in evq]
    mx = 0
    for w, pw in Pw.items():
        rts = sorted(exq(a) for a in real_roots(pw - t * P) + real_roots(pw + t * P))
        F = pw * pw - t * t * P * P
        cnt = 0
        for a, b in zip(rts, rts[1:]):
            if a == b:
                continue
            if sgn(F, (a + b) / 2) > 0:
                ints.append((a, b))
                cnt += 1
        mx = max(mx, cnt)
    ints.sort()
    merged = []
    for a, b in ints:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    # every eigenvalue must lie in S_B, and the number of intervals is exact up to the (200 bit) root enclosures
    return [[fl(a), fl(b)] for a, b in merged], [fl(q) for q in evq], mx


def job(a):
    nm, D, L, eta, seed, M, full = a
    ctx.prec = 200
    law, sc = LAWS[nm]
    rng = np.random.default_rng(seed)
    A, pts = lattice((2 * L + 1,) * D)
    n = len(pts)
    c = [i for i in range(n) if all(pts[i] == L)][0]
    ws = [i for i in range(n) if max(abs(pts[i] - L)) == L]
    t = rat(exp(-eta * L)) if exp(-eta * L) > 1e-5 else fmpq(int(exp(-eta * L) * 2 ** 60), 2 ** 60)
    tf = float(t.p) / float(t.q)
    C3 = 4 * D * exp(eta)
    st = {"ints": 0, "perw": 0, "dist": 0.0, "meas": 0.0, "meet": 0, "casefail": 0, "cases": [0, 0, 0], "M": M}
    # parameters of derivation (A): tau=t=e^{-beta L/12}
    beta = 12 * eta
    kap = exp(-beta * L / 4)
    kap2 = 2 * (kap / tf) ** 0.5
    kap1 = kap * kap * tf / 4
    for _ in range(M):
        S = []
        for rep in range(2):
            V = sc * law.sample(rng, (n,))
            H = [[(rat(V[i]) if i == j else fmpq(int(A[i, j]))) for j in range(n)] for i in range(n)]
            P, Pw = polys(H, n, c, ws)
            m, ev, mx = set_S(P, Pw, t)
            st["ints"] = max(st["ints"], len(m))
            st["perw"] = max(st["perw"], mx)
            st["meas"] += sum(b - a for a, b in m) / (2 * M)
            for a_, b_ in m:
                for q in (a_, b_, (a_ + b_) / 2):
                    st["dist"] = max(st["dist"], min(abs(q - e) for e in ev))
            S.append((m, ev, P, Pw))
        # intersection
        inter = []
        for a1, b1 in S[0][0]:
            for a2, b2 in S[1][0]:
                lo, hi = max(a1, a2), min(b1, b2)
                if lo <= hi:
                    inter.append((lo, hi))
        if inter:
            st["meet"] += 1
            # case analysis at several points of the intersection
            Hf = []
            for (m, ev, P, Pw) in S:
                Hf.append((np.array(ev), P, Pw))

            def G(k, w, e):
                q = fmpq(*[fmpz(int(u)) for u in float(e).as_integer_ratio()])
                p = Hf[k][1](q)
                if p == 0:
                    return float("inf")
                r = Hf[k][2][w](q) / p
                return abs(float(arb(r).mid()))
            for lo, hi in inter:
                for lam in (0.02, 0.3, 0.5, 0.9):
                    e = lo + lam * (hi - lo)
                    d = min(abs(Hf[0][0] - e))
                    dp = min(abs(Hf[1][0] - e))
                    if d <= kap2 and dp <= kap2:
                        good = min(abs(Hf[0][0][:, None] - Hf[1][0][None]).ravel()) <= 2 * kap2
                        st["cases"][0] += 1
                    elif (d <= kap and dp > kap2) or (dp <= kap and d > kap2):
                        k0 = 0 if d <= kap else 1
                        E = Hf[k0][0][np.argmin(abs(Hf[k0][0] - e))]
                        good = max(G(1 - k0, w, E) for w in ws) > tf / 2 * (1 - 1e-9)
                        st["cases"][1] += 1
                    else:
                        E = Hf[0][0][np.argmin(abs(Hf[0][0] - e))]
                        s = e - E
                        k = np.sign(s) * np.floor(abs(s) / kap1)
                        good = d > kap and dp > kap and d < C3 and max(G(1, w, E + k * kap1) for w in ws) > tf / 2 * (1 - 1e-9)
                        st["cases"][2] += 1
                    if not good:
                        st["casefail"] += 1
    return a, st, n, C3


if __name__ == "__main__":
    jobs = []
    k = 0
    for nm in LAWS:
        for eta in (0.02, 0.1, 0.3):
            for L in (1, 2, 4, 8, 12):
                for p in range(4):
                    k += 1
                    jobs.append((nm, 1, L, eta, k, 60, True))
            for L, M in ((1, 60), (2, 10)):
                for p in range(4):
                    k += 1
                    jobs.append((nm, 2, L, eta, k, M, True))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for a, st, n, C3 in ex.map(job, jobs):
            key = (a[0], a[1], a[2], a[3])
            r = res.setdefault(key, {"n": n, "C3": C3, "ints": 0, "perw": 0, "dist": 0, "meas": 0, "meet": 0, "casefail": 0, "cases": np.zeros(3, int), "M": 0})
            for q in ("ints", "perw", "dist"):
                r[q] = max(r[q], st[q])
            r["meas"] += st["meas"] / 4
            r["meet"] += st["meet"]
            r["casefail"] += st["casefail"]
            r["cases"] += np.array(st["cases"])
            r["M"] += st["M"]
    print("law | D | L | eta | |B| | max #intervals (bound |B|^2+|B|) | max per w (bound |B|) | max dist to spectrum (bound C_3) | mean |S_B| | P(S_B meets S_B') | cases 1,2,3 | failures")
    for (nm, D, L, eta), r in res.items():
        n = r["n"]
        ok = r["ints"] <= n * n + n and r["perw"] <= n and r["dist"] < r["C3"] and r["casefail"] == 0
        print(f"{nm} | {D} | {L} | {eta} | {n} | {r['ints']} ({n*n+n}) | {r['perw']} ({n}) | {r['dist']:.3f} ({r['C3']:.2f}) | {r['meas']:.3f} | {r['meet']/r['M']:.3f} | {tuple(int(v) for v in r['cases'])} | {r['casefail']} | {'ok' if ok else 'VIOLATION'}")
