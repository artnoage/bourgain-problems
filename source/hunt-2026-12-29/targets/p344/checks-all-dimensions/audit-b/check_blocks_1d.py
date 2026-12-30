#!/usr/bin/env python3
"""Model test for item (e), second part: thousands of scales.

Slabs are intervals (the caps lie on one line of R^d and only slabs transversal to it matter); the combinatorics of
Section 8 of RESULT.md is the same.  Exact integer arithmetic.  Lacunary sets with one branching per scale and
different distributions of the mass over the M scales; the number of blocks is compared for growing M.
"""
import random

INF = 10 ** 9


def heaviest(xs, ms, W):
    """alive points sorted by position; closed windows of length W"""
    best, ba, bb, a, cur = -1, 0, 0, 0, 0
    for b in range(len(xs)):
        cur += ms[b]
        while xs[b] - xs[a] > W:
            cur -= ms[a]
            a += 1
        if cur > best:
            best, ba, bb = cur, a, b
    return best, ba, bb


def classify(x, m, scales, invb):
    tot, out = sum(m), []
    order = sorted(range(len(x)), key=lambda k: x[k])
    for ib in invb:
        idx = order[:]
        rj, used = [INF] * len(x), 0
        for si, r in enumerate(scales):
            while idx:
                best, a, b = heaviest([x[k] for k in idx], [m[k] for k in idx], 2 * r)
                if best * ib < tot:
                    break
                for k in idx[a:b + 1]:
                    rj[k] = si
                del idx[a:b + 1]
                used += 1
        assert used <= ib
        out.append(rj)
    return out


def blocks(rj, m, nsc, inv_eps):
    """rj: list (over waves) of lists (over j); m: masses of the waves"""
    at = [dict() for _ in rj]
    for i, R in enumerate(rj):
        for row in R:
            for k, v in enumerate(row):
                if v != INF:
                    at[i].setdefault(v, set()).add(k)
    tots = [sum(mm) for mm in m]
    cnt, a = 0, 0
    while a < nsc:
        cur = [set() for _ in rj]
        b = a
        while b + 1 < nsc:
            new = [cur[i] | at[i].get(b + 1, set()) for i in range(len(rj))]
            if all(sum(m[i][k] for k in new[i]) * inv_eps <= tots[i] for i in range(len(rj))):
                cur, b = new, b + 1
            else:
                break
        cnt += 1
        a = b + 1
    return cnt


def comb(M, g):
    """one branching per scale: c_k = g^M - g^{M-k}"""
    return [g ** M - g ** (M - k) for k in range(1, M + 1)]


def main():
    g, Y, inv_eta = 4, 5, 2
    invb = [inv_eta ** j for j in range(1, Y + 1)]
    for inv_eps in (4, 16):
        for M in (50, 100, 200, 400, 800):
            rnd = random.Random(M)
            x = comb(M, g)
            masses = {
                'equal': [1] * M,
                '1/k': [10 ** 9 // k for k in range(1, M + 1)],
                '1/(M+1-k)': [10 ** 9 // (M + 1 - k) for k in range(1, M + 1)],
                'random': [rnd.choice((1, 1, 1, 30, 200)) for _ in range(M)],
            }
            scales = [1 << e for e in range(0, 2 * M + 2)]
            R = {nm: classify(x, mm, scales, invb) for nm, mm in masses.items()}
            single = {nm: blocks([R[nm]], [mm], len(scales), inv_eps) for nm, mm in masses.items()}
            names = list(masses)[:3]
            tri = blocks([R[nm] for nm in names], [masses[nm] for nm in names], len(scales), inv_eps)
            bound1, bound3 = 1 + Y * Y * inv_eps, 1 + 3 * Y * Y * inv_eps
            assert all(v <= bound1 for v in single.values()) and tri <= bound3
            print(f"a^epsB={inv_eps:3d} dyadic scales={len(scales):5d} blocks for one wave {single} (bound {bound1}); "
                  f"three waves together {tri} (bound {bound3})", flush=True)


main()
