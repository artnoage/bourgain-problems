#!/usr/bin/env python3
"""Exact (Fraction) test of 15.6: tent maps, (15.24), (D1)-(D4), (15.25), and (15.41) (regular modes)."""
import io, contextlib, random
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()):
    import my_check_C as C
from my_check_lemma151 import active, v_vec, modes_E

def theta(x, m):
    t = [x]
    for j in range(m + 1):           # theta_{j+1} for j=0..m
        t.append(min(t[j], Fr(1, 2 ** j) - t[j]))
    return t                         # theta_0..theta_{m+1}

def dotk(k, v): return sum(c * v.get(n, 0) for n, c in k.items())

def test(m, indices, act):
    per, named, tent, bad = act
    h = Fr(1, 2 ** m)
    mx = {'D2': 0, 'D3': 0, 'n2max': 0, 'n2min': 10 ** 9}
    allk = list(per.values()) + list(tent.values())
    for i in indices:
        th = theta(i * h, m)
        assert all(0 <= th[j] <= Fr(1, 2 ** j) for j in range(m + 1))
        assert all((t / h).denominator == 1 for t in th)
        assert th[m] in (0, h) and th[m + 1] == 0
        y = th[:m + 1]
        v = v_vec(m, 1, y)
        # (D1)
        assert all((x / h).denominator == 1 for x in v.values())
        n2 = sum(x * x for x in v.values())
        n2b = 10 * sum((th[j + 1] - th[j]) ** 2 + (th[j + 1] + th[j] - Fr(1, 2 ** j)) ** 2 + th[j + 1] ** 2 + Fr(1, 4 ** j) for j in range(m + 1))
        assert n2 == n2b and 10 <= n2 <= 30
        mx['n2max'] = max(mx['n2max'], n2); mx['n2min'] = min(mx['n2min'], n2)
        # (15.24)
        for j in range(m + 1):
            be = abs(Fr(1, 2 ** j) - 2 * th[j])
            A, B, P, M = (dotk(tent[(X, j)], v) for X in 'ABPM')
            s, s1 = (A, B) if th[j] <= Fr(1, 2 ** (j + 1)) else (B, A)
            assert s == 0 and abs(s1) == be and abs(P) == be and abs(M) == be and be <= Fr(1, 2 ** j)
            # (D3)
            for r in range(44):
                x = v.get(44 * j + r, 0)
                c = C.cls(r)[0]
                if c == 'r': assert abs(x) <= 2 * Fr(1, 2 ** j)
                else: assert x == 0
                if c == 'r' and all(r not in p for p in C.PATS.values()): assert x == 0
            for X in 'ABPM':
                for n in tent[(X, j)]:
                    assert abs(v.get(n, 0)) <= be
        # permanent harmonics vanish on v (15.16)
        if m <= 6 or i in (0, 2 ** (m - 1)):
            assert all(dotk(k, v) == 0 for k in per.values())
        # (15.25): k.(2 pi 2^m v) in 2 pi Z
            assert all((dotk(k, v) / h).denominator == 1 for k in allk)
        # (D4)
        assert v.get(38, 0) == 2 * th[1]
        if i == 0: assert v.get(38, 0) == 0
        if i == 2 ** (m - 1): assert v.get(38, 0) == 1
        # (D2)
        if i > 0:
            th0 = theta((i - 1) * h, m)
            v0 = v_vec(m, 1, th0[:m + 1])
            d2 = sum((v.get(n, 0) - v0.get(n, 0)) ** 2 for n in set(v) | set(v0))
            mx['D2'] = max(mx['D2'], d2 / h ** 2 / (m + 1))
    return mx

for m in range(1, 11):
    act = active(m)
    mx = test(m, range(0, 2 ** (m - 1) + 1), act)
    print(f"m={m:2d}: all i=0..{2**(m-1)}: ok; |v|^2 in [{float(mx['n2min']):.3f},{float(mx['n2max']):.3f}]  max |v_i-v_(i-1)|^2/((m+1)4^-m) = {float(mx['D2']):.2f}")
random.seed(1)
for m in (15, 20, 30, 40):
    act = active(m)
    idx = [0, 1, 2 ** (m - 1) - 1, 2 ** (m - 1)] + [random.randrange(1, 2 ** (m - 1)) for _ in range(60)]
    mx = test(m, idx, act)
    print(f"m={m:2d}: 64 values of i: ok; |v|^2 in [{float(mx['n2min']):.3f},{float(mx['n2max']):.3f}]  max |v_i-v_(i-1)|^2/((m+1)4^-m) = {float(mx['D2']):.2f}")
# last direction and mu_N
import math
for m in (10, 20):
    th = theta(Fr(1, 2), m)
    n2 = 10 * sum((th[j + 1] - th[j]) ** 2 + (th[j + 1] + th[j] - Fr(1, 2 ** j)) ** 2 + th[j + 1] ** 2 + Fr(1, 4 ** j) for j in range(m + 1))
    print("m", m, "|v_N|^2=", float(n2), " mu_N=1/(2|v_N|)=", 0.5 / math.sqrt(n2))
