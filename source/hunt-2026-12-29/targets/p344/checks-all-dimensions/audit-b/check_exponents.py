#!/usr/bin/env python3
"""Exact (rational) check of all inequalities in Sections 9.1 and 9.7 of RESULT.md, Part I.

Written independently from the text: (A) every displayed inequality of the text is checked at the vertices of
the polytope on which it is claimed (all functions are affine in the variables once n,q are fixed);
(B) an independent linear program: maximise the true exponent min(D0,D1)+N2 over all admissible drops.
"""
from fractions import Fraction as Fr
from itertools import combinations
import sys


def solve(A, b):
    """solve square system over Q; None if singular"""
    n = len(A)
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]


def vertices(cons, nv):
    """cons: list of (a, b) meaning a.x <= b. returns the vertices (bounded polytope assumed)."""
    vs = set()
    for S in combinations(range(len(cons)), nv):
        x = solve([list(cons[i][0]) for i in S], [cons[i][1] for i in S])
        if x is None:
            continue
        if all(sum(ai * xi for ai, xi in zip(a, x)) <= b for a, b in cons):
            vs.add(tuple(x))
    return vs


def params(n, q):
    n = Fr(n)
    qm = (n - 1) / (n - 2)
    assert 1 < q < qm <= 2
    P = {}
    P['n'], P['q'], P['qm'], P['p'] = n, q, qm, 2 * q
    P['cq'] = (qm - q) / (2 * (n - 1))
    P['om'] = P['cq'] / (8 * n)
    P['ep'] = min(P['cq'] / 8, (q - 1) / 2)
    P['c3'] = 1 / (40 * n)
    P['kinf'] = 16 * n * P['c3']
    assert P['kinf'] == Fr(2, 5)
    P['eta'] = P['eB'] = P['cq'] * P['c3'] / 32
    P['c0'] = P['c1'] = (q - 1) * P['eB'] / 8
    x = 4 / ((q - 1) * P['eta'])
    P['Y'] = Fr(-((-x.numerator) // x.denominator))
    P['a1'] = 1 / (n - 1) - P['om']
    P['a2'] = 1 / (n - 2) - P['om']
    return P


def check(n, q, verbose=False):
    P = params(n, q)
    n = P['n']
    q, qm, p = P['q'], P['qm'], P['p']
    cq, om, ep, c3, kinf, eta, eB, c0, c1, Y, a1, a2 = (P[k] for k in
        ('cq', 'om', 'ep', 'c3', 'kinf', 'eta', 'eB', 'c0', 'c1', 'Y', 'a1', 'a2'))
    bad = []

    def ck(name, cond):
        if not cond:
            bad.append(name)

    # 9.1
    ck('cq<1/(2(n-1))', cq < 1 / (2 * (n - 1)))
    ck('om bound', 0 < om < 1 / (16 * n * (n - 1)) and om < 1 / (2 * n))
    ck('a1 range', 0 < a1 < 1 / (n - 1))
    ck('a2 range', 0 < a2 < 1 / (n - 2))
    ck('ep range', 0 < ep < q - 1)
    ck('(9.0)-1', (q - 1) * eB >= p * c0 + c1)
    ck('(9.0)-2', Y * eta * (q - 1 - ep) >= 2)
    ck('(9.0)-3', (n + 2) * c0 <= c3)
    ck('(9.0)-4', 8 * c0 <= eB)
    ck('pc0>=c1 (N0)', p * c0 >= c1)
    ck('E: -p+pc0-eB(q-1)<=-p-c1', p * c0 - eB * (q - 1) <= -c1)
    ck('9.2: 2-2c0-n c0/2 > 2-(n+2)c0', 2 * c0 + n * c0 / 2 < (n + 2) * c0)
    ck('9.2: 2+2c0-5c0<2-2c0', 2 * c0 - 5 * c0 < -2 * c0)
    # case 1
    ck('a1>=15/(16(n-1))', a1 >= Fr(15) / (16 * (n - 1)))
    ck('a1 kinf>=15c3', a1 * kinf >= 15 * c3)
    ck('a1(2n+3(n-1))<=8', a1 * (2 * n + 3 * (n - 1)) <= 8)
    ck('2 a2 (n-1)<=2qm<=4', 2 * a2 * (n - 1) <= 2 * qm <= 4)
    e1 = q * c3 + 2 * n * a1 * c0 - a1 * (kinf - 3 * (n - 1) * c0)
    ck('case1 <= -12c3', e1 <= -12 * c3)
    ck('case1 <= -c1', e1 <= -c1)
    # case 2
    e2 = q * kinf + eB - (q - 1 - ep) * Y * eta
    ck('case2', e2 <= Fr(4, 5) + eB - 2 and e2 <= -c1)
    ck('N2 k range', kinf + eta <= 1)
    # y in N2/Prop 7.1: beta<=2 is trivial

    # ---- case 3: displayed inequalities at vertices. variables (kb,hb,y)
    # common polytope: c3-eta<=kb<=kinf, 0<=hb<=kb+eta, 0<=y<=(Y-1)eta
    base = [((-1, 0, 0), -(c3 - eta)), ((1, 0, 0), kinf), ((0, -1, 0), Fr(0)), ((-1, 1, 0), eta),
            ((0, 0, -1), Fr(0)), ((0, 0, 1), (Y - 1) * eta)]
    base = [(tuple(Fr(x) for x in a), Fr(b)) for a, b in base]
    half = 1 / (2 * (n - 1))
    A3 = base + [((-half, Fr(1), Fr(-1)), Fr(0))]      # hb-y <= kb/(2(n-1))
    B3 = base + [((half, Fr(-1), Fr(1)), Fr(0))]       # hb-y >= kb/(2(n-1))
    VA, VB = vertices(A3, 3), vertices(B3, 3)
    assert VA and VB
    for (kb, hb, y) in VA:
        e_true = 2 * n * a1 * c0 - a1 * (kb + (n - 1) * (hb - 3 * c0)) + q * (hb + eta) + eB - (q - 1 - ep) * y
        e_a = 8 * c0 - a1 * (kb + (n - 1) * hb) + q * hb + 2 * eta + eB - (q - 1 - ep) * y
        ck('3a def', e_true <= e_a)
        ck('3a a1 ineq', a1 * (kb + (n - 1) * hb) >= kb / (n - 1) + hb - n * om * (kb + eta))
        ck('3a second', (q - 1) * hb - (q - 1 - ep) * y <= kb / (2 * (n - 1)) + ep * (kb + eta))
        s1 = -kb / (2 * (n - 1)) + cq / 4 * (kb + eta) + 2 * eta + eB + 8 * c0
        s2 = -Fr(3, 4) * cq * kb + 3 * eta + eB + 8 * c0
        ck('3a chain1', e_a <= s1)
        ck('3a chain2', s1 <= s2)
        s3 = -Fr(3, 4) * cq * c3 + 5 * eta + 2 * eB
        ck('3a final', s2 <= s3 and s3 == -Fr(17, 32) * cq * c3 and s3 <= -c1)
    for (kb, hb, y) in VB:
        e_true = 2 * a2 * (n - 1) * c0 + a2 * (y + eta) - a2 * (n - 1) * hb + q * (hb + eta) + eB - (q - 1 - ep) * y
        e_b = 4 * c0 + a2 * (y + eta) - a2 * (n - 1) * hb + q * hb + 2 * eta + eB - (q - 1 - ep) * y
        ck('3b def', e_true <= e_b)
        s1 = -(qm - q) * (hb - y) + (n * om + ep) * (kb + eta) + 3 * eta + eB + 4 * c0
        s2 = -cq * kb + cq / 4 * (kb + eta) + 3 * eta + eB + 4 * c0
        s3 = -Fr(3, 4) * cq * kb + 4 * eta + eB + 4 * c0
        ck('3b chain1', e_b <= s1)
        ck('3b chain2', s1 <= s2)
        ck('3b chain3', s2 <= s3)
        s4 = -Fr(3, 4) * cq * c3 + 5 * eta + 2 * eB
        ck('3b final', s3 <= s4 and s4 <= -c1)
    ck('nom+ep<=cq/4', n * om + ep <= cq / 4)
    ck('a2<=qm-1<=1', a2 <= qm - 1 <= 1)
    ck('a2(n-1)=qm-(n-1)om', a2 * (n - 1) == qm - (n - 1) * om)

    # ---- (B) independent LP. variables (kb,hb,y,t): maximise t <= both exponents (h>0)
    cons = [(a + (Fr(0),), b) for a, b in base]
    # t + a1*kb + (a1(n-1)-q) hb + (q-1-ep) y <= 2 n a1 c0 + q eta + eB
    cons.append(((a1, a1 * (n - 1) - q, q - 1 - ep, Fr(1)), 2 * n * a1 * c0 + q * eta + eB))
    # t + (a2(n-1)-q) hb + (q-1-ep-a2) y <= 2 a2 (n-1) c0 + a2 eta + q eta + eB
    cons.append(((Fr(0), a2 * (n - 1) - q, q - 1 - ep - a2, Fr(1)), 2 * a2 * (n - 1) * c0 + a2 * eta + q * eta + eB))
    cons.append(((Fr(0), Fr(0), Fr(0), Fr(-1)), Fr(100)))
    V = vertices(cons, 4)
    best = max(V, key=lambda v: v[3])
    ck('LP h>0 <= -17/32 cq c3', best[3] <= -Fr(17, 32) * cq * c3)
    # h = 0: only D0 is used, hb=0
    e0 = 2 * n * a1 * c0 - a1 * (c3 - eta - 3 * (n - 1) * c0) + q * eta + eB
    ck('h=0', e0 <= -c1)
    worst = max(e1, e2, best[3], e0)
    if verbose:
        print(f"n={int(n)} q={float(q):.9f} p={float(p):.6f} worst/(-c1)={float(worst/-c1):.4f} "
              f"worst/(-cq c3)={float(worst/(-cq*c3)):.4f} at (kb,hb,y)/c3="
              f"{tuple(round(float(x/c3),4) for x in best[:3])} Y={float(Y):.3g} bad={bad}")
    return bad, worst, P


if __name__ == '__main__':
    allbad = []
    cnt = 0
    for n in (3, 4, 5, 6, 7, 10, 25, 100):
        qm = Fr(n - 1, n - 2)
        qs = Fr(n, n - 1)
        L = []
        for e in (Fr(1, 10**2), Fr(1, 10**4), Fr(1, 10**8)):
            L += [1 + e * (qm - 1), qs - e * (qs - 1), qs + e * (qm - qs), qm - e * (qm - 1)]
        L += [qs, (1 + qm) / 2]
        L += [1 + (qm - 1) * Fr(k, 37) for k in range(1, 37)]
        for q in sorted(set(L)):
            bad, worst, P = check(n, q, verbose=(n <= 6 and q in L[:14]))
            cnt += 1
            if bad:
                allbad.append((n, q, bad))
    print("number of (n,q):", cnt, " failures:", allbad)
