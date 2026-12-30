#!/usr/bin/env python3
"""Referee's own test of 15.4 (list of active harmonics), 15.5 (Lemma 15.1) and 15.6 ((D1)-(D4), (15.23)-(15.25)).
Matrices are built from the definition of P (15.1)-(15.3): all translates of K0,L,S,k^X whose support lies in E.
Ranks: exact (mod a prime = lower bound; upper bound from the exact null vectors).  Gap: floating point."""
import sys, random
from fractions import Fraction as Fr
import numpy as np
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import my_check_C as C

D0 = 44
K0 = C.K0
SP = {'L1': C.L1v, 'L2': C.L2v, 'L3': C.L3v, 'S0': C.S0v, 'S1': C.S1v}
TT = {'A': C.kA, 'B': C.kB, 'P': C.kP, 'M': C.kM}

def modes_E(m):
    E = []
    for j in range(m + 1):
        for r in range(44):
            t = C.cls(44 * j + r)[0]
            if t in 'rw' or (t == 's' and j == m):
                E.append(44 * j + r)
    return E

def canon(k):
    it = tuple(sorted(k.items()))
    neg = tuple((n, -v) for n, v in it)
    return max(it, neg)

def active(m):
    """all k in K (up to sign) with support in E: from the infinite families, translates j=0..m+2"""
    E = set(modes_E(m))
    per, tent, per_named = {}, {}, {}
    partial_bad = 0
    for j in range(0, m + 3):
        for k in K0:
            kk = C.shift(k, j)
            out = sum(abs(v) for n, v in kk.items() if n not in E)
            if out == 0:
                per[canon(kk)] = kk
            elif out < 2:
                partial_bad += 1
        for nme, k in SP.items():
            kk = C.shift(k, j)
            out = sum(abs(v) for n, v in kk.items() if n not in E)
            if out == 0:
                per[canon(kk)] = kk
                per_named[(nme, j)] = kk
            elif out < 2:
                partial_bad += 1
        for nme, k in TT.items():
            kk = C.shift(k, j)
            out = sum(abs(v) for n, v in kk.items() if n not in E)
            if out == 0:
                tent[(nme, j)] = kk
            elif out < 2:
                partial_bad += 1
    return per, per_named, tent, partial_bad

def rank_mod(rows, p=(1 << 61) - 1):
    rows = [{c: v % p for c, v in r.items() if v % p} for r in rows]
    piv = {}
    for r in rows:
        while r:
            c = min(r)
            if c in piv:
                f = r[c]
                q = piv[c]
                for cc, vv in q.items():
                    x = (r.get(cc, 0) - f * vv) % p
                    if x: r[cc] = x
                    else: r.pop(cc, None)
            else:
                inv = pow(r[c], p - 2, p)
                piv[c] = {cc: vv * inv % p for cc, vv in r.items()}
                break
    return len(piv)

def v_vec(m, z, y):
    """(15.14); y list of length m+1 (y_{m+1}=0) -> dict"""
    y = list(y) + [0]
    v = {}
    for j in range(m + 1):
        a = y[j + 1] - y[j]
        b = y[j + 1] + y[j] - Fr(1, 2 ** j) * z
        for coef, pat in ((a, C.alpha), (b, C.beta), (y[j + 1], C.gamma), (Fr(1, 2 ** j) * z, C.zeta)):
            for n, x in pat.items():
                v[44 * j + n] = v.get(44 * j + n, 0) + coef * x
    return v

def main(ms):
    for m in ms:
        E = modes_E(m)
        pos = {n: i for i, n in enumerate(E)}
        per, named, tent, bad = active(m)
        # list in the text
        want = {('L1', j) for j in range(m + 1)} | {('L2', j - 1) for j in range(1, m + 1)} | {('L3', j - 1) for j in range(1, m + 1)} | {('S0', m), ('S1', m)}
        okl = set(named) == want and set(tent) == {(X, j) for X in 'ABPM' for j in range(m + 1)}
        # number of active harmonics per mode
        cnt = [0] * len(E)
        for k in list(per.values()) + list(tent.values()):
            for n in k: cnt[pos[n]] += 1
        # exact null vectors
        nul = []
        for j in range(m + 1):
            nul.append({n: 1 for n in E if C.cls(n) == ('r', j)})
            nul.append({n: 1 for n in E if C.cls(n) == ('w', j)})
        nul.append({n: 1 for n in E if C.cls(n) == ('s', m)})
        nul.append({n: n % 2 for n in E}); nul.append({n: n for n in E}); nul.append({n: n * n for n in E})
        nN = len(nul)
        v1 = [v_vec(m, 1, [0] * (m + 1))] + [v_vec(m, 0, [1 if i == j else 0 for i in range(m + 1)]) for j in range(m + 1)]
        orth = all(sum(v * f.get(n, 0) for n, v in k.items()) == 0 for k in per.values() for f in nul + v1)
        orthV1N = all(sum(x * f.get(n, 0) for n, x in v.items()) == 0 for v in v1 for f in nul)
        scale = 2 ** m
        rk_null = rank_mod([{pos[n]: int(x) for n, x in f.items()} for f in nul] + [{pos[n]: int(x * scale) for n, x in v.items()} for v in v1])
        rk = rank_mod([{pos[n]: v for n, v in k.items()} for k in per.values()])
        # numeric gap
        A = np.zeros((len(per), len(E)))
        for i, k in enumerate(per.values()):
            for n, x in k.items(): A[i, pos[n]] = x
        G = A.T @ A
        w = np.linalg.eigvalsh(G)
        dim_ker = 2 * (m + 1) + 1 + 3 + m + 2
        lam = w[dim_ker]
        print(f"m={m:2d} |E|={len(E):4d} permanent={len(per):5d} list ok={okl} harmonics with exactly 1 mode outside E: {bad}"
              f" max per mode={max(cnt):3d} orth={orth and orthV1N} rank={rk} =|E|-dim ker: {rk == len(E) - dim_ker} (null rank {rk_null}=={dim_ker})"
              f" top zero ev={w[dim_ker-1]:.1e} gap={lam:.3e} gap*(m+1)^4={lam*(m+1)**4:.1f} max ev={w[-1]:.1f}", flush=True)

if __name__ == '__main__':
    ms = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30]
    main(ms)
