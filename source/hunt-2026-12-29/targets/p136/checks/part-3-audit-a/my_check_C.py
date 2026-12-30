#!/usr/bin/env python3
"""Referee's own exact check of the finite facts (C1)-(C6) of 15.2 of NOTE-PART-3.md.
Written from the definitions in the text only, before opening configB.py.
Exact integer / Fraction arithmetic (no floating point)."""
from fractions import Fraction
from itertools import combinations_with_replacement, combinations
from collections import defaultdict
import sys

D0 = 44
WEAK = {9, 11, 19, 21, 23}
SWITCH = {33, 39}

def cls(n):
    j, r = divmod(n, D0)
    if r in WEAK:
        return ('w', j)
    if r in SWITCH:
        return ('s', j)
    return ('r', j)

def vec(d):
    return {k: v for k, v in d.items() if v != 0}

def shift(k, j):
    return {n + D0 * j: v for n, v in k.items()}

def dot(k, f):
    """k dict, f dict or function"""
    if callable(f):
        return sum(v * f(n) for n, v in k.items())
    return sum(v * f.get(n, 0) for n, v in k.items())

alpha = vec({24: -1, 25: 2, 27: -2, 28: 1})
beta = vec({4: -1, 5: 2, 7: -2, 8: 1})
gamma = vec({37: -1, 38: 2, 40: -2, 41: 1})
zeta = vec({14: 1, 15: -2, 17: 2, 18: -1})
PATS = {'alpha': alpha, 'beta': beta, 'gamma': gamma, 'zeta': zeta}

one = lambda n: 1
lin = lambda n: n
quad = lambda n: n * n
odd = lambda n: n % 2

def is_res(k):
    return dot(k, one) == 0 and dot(k, lin) == 0 and dot(k, quad) == 0

def l1(k):
    return sum(abs(v) for v in k.values())

def l2sq(k):
    return sum(v * v for v in k.values())

def is_neutral(k):
    s = defaultdict(int)
    for n, v in k.items():
        s[cls(n)] += v
    return all(v == 0 for v in s.values())

def weakweight(k):
    return sum(abs(v) for n, v in k.items() if cls(n)[0] == 'w')

def switchweight(k):
    return sum(abs(v) for n, v in k.items() if cls(n)[0] == 's')

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and cond

print("== (C1)")
sup = [set(p) for p in PATS.values()]
check("patterns disjoint supports", all(a.isdisjoint(b) for a, b in combinations(sup, 2)))
check("patterns regular modes", all(cls(n) == ('r', 0) for p in PATS.values() for n in p))
check("patterns |.|^2=10", all(l2sq(p) == 10 for p in PATS.values()))
check("patterns orthogonal to 1,n,n^2,odd", all(dot(p, f) == 0 for p in PATS.values() for f in (one, lin, quad, odd)))
nreg = sum(1 for n in range(44) if cls(n) == ('r', 0))
check("37 regular modes", nreg == 37)

# ---------------------------------------------------------------- exact rank over Q
def rank_Q(rows):
    """fraction-free exact rank over Q (Fractions)"""
    rows = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][c]
        prow = [x / p for x in rows[rk]]
        rows[rk] = prow
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], prow)]
        rk += 1
        if rk == len(rows):
            break
    return rk

print("== (C2)")
modes1 = [n for n in range(44) if cls(n)[0] in 'rw']
check("42 regular+weak modes in cell", len(modes1) == 42)
funcs9 = [[1 if cls(n) == ('r', 0) else 0 for n in modes1],
          [1 if cls(n) == ('w', 0) else 0 for n in modes1],
          [n % 2 for n in modes1], [n for n in modes1], [n * n for n in modes1]] + \
         [[p.get(n, 0) for n in modes1] for p in PATS.values()]
check("(C2) nine functions independent", rank_Q(funcs9) == 9)

print("== enumeration of all sextics in C0 u C1")
N = 88
by = defaultdict(list)
for t in combinations_with_replacement(range(N), 3):
    by[(sum(t), sum(x * x for x in t))].append(t)
sextics = []
for key, lst in by.items():
    for a, b in combinations(lst, 2):
        if set(a) & set(b):
            continue
        k = defaultdict(int)
        for x in a: k[x] += 1
        for x in b: k[x] -= 1
        k = vec(k)
        sextics.append(k)
print("number of sextics (up to sign) in 88 modes:", len(sextics))
check("all have |k|_1=6 and resonant", all(l1(k) == 6 and is_res(k) for k in sextics))
print("values of |k|^2:", sorted(set(l2sq(k) for k in sextics)))
check("(C6) |k|^2<=10", max(l2sq(k) for k in sextics) <= 10)
check("(C6) orthogonal to odd", all(dot(k, odd) == 0 for k in sextics))

PAT8 = [shift(p, j) for j in (0, 1) for p in PATS.values()]
K0 = [k for k in sextics if is_neutral(k) and switchweight(k) == 0 and weakweight(k) <= 2
      and all(dot(k, p) == 0 for p in PAT8)]
print("|K0| up to sign:", len(K0))
check("|K0|=353", len(K0) == 353)
# structure of K0: no weak mode or exactly one pair e_n - e_n' of weak modes of one cell
def okweak(k):
    w = [(n, v) for n, v in k.items() if cls(n)[0] == 'w']
    if not w: return True
    return len(w) == 2 and sorted(v for _, v in w) == [-1, 1] and cls(w[0][0]) == cls(w[1][0])
check("K0 weak structure", all(okweak(k) for k in K0))
print("  with no weak mode:", sum(1 for k in K0 if weakweight(k) == 0), " with one weak pair:", sum(1 for k in K0 if weakweight(k) == 2))
print("  supported in one cell C0:", sum(1 for k in K0 if all(n < 44 for n in k)),
      " in C1:", sum(1 for k in K0 if all(n >= 44 for n in k)),
      " in both:", sum(1 for k in K0 if any(n < 44 for n in k) and any(n >= 44 for n in k)))

print("== (C3)")
modes2 = [n for n in range(88) if cls(n)[0] in 'rw']
check("84 modes", len(modes2) == 84)
rowsK = [[k.get(n, 0) for n in modes2] for k in K0]
f15 = []
for j in (0, 1):
    f15.append([1 if cls(n) == ('r', j) else 0 for n in modes2])
    f15.append([1 if cls(n) == ('w', j) else 0 for n in modes2])
    for p in PATS.values():
        q = shift(p, j)
        f15.append([q.get(n, 0) for n in modes2])
f15.append([n % 2 for n in modes2])
f15.append([n for n in modes2])
f15.append([n * n for n in modes2])
check("15 functions independent (rank over Q)", rank_Q(f15) == 15)
check("15 functions orthogonal to K0", all(sum(a * b for a, b in zip(r, f)) == 0 for r in rowsK for f in f15))
rk = rank_Q(rowsK)
print("rank of K0 over Q:", rk)
check("(C3) rank K0 = 69", rk == 69)

print("== (C4),(C5)")
L1v = vec({2: -1, 8: 1, 14: 1, 24: -1, 38: -1, 42: 1})
L2v = vec({35: 1, 37: -1, 68: -1, 76: 1, 81: 1, 87: -1})
L3v = vec({0: 1, 14: -1, 15: -1, 36: 1, 59: 1, 66: -1})
S0v = vec({0: 1, 3: -1, 20: -1, 29: 1, 33: 1, 39: -1})
S1v = vec({24: 1, 27: -1, 28: -1, 33: 1, 37: 1, 39: -1})
kA = vec({20: 1, 21: -2, 23: 2, 24: -1})
kB = vec({8: 1, 9: -2, 11: 2, 12: -1})
kP = vec({4: -1, 9: 1, 11: 1, 21: -1, 23: -1, 28: 1})
kM = vec({4: 1, 9: -2, 19: 2, 24: -1})
table = {
    'L1': (L1v, (1, 1, -2, 1), (0, 0, 0, 0)),
    'L2': (L2v, (0, 0, 1, 0), (1, 0, -1, 0)),
    'L3': (L3v, (0, 0, 0, 1), (0, 0, 0, -2)),
    'S0': (S0v, (0, 0, 0, 0), (0, 0, 0, 0)),
    'S1': (S1v, (0, 0, -1, 0), (0, 0, 0, 0)),
    'kA': (kA, (1, 0, 0, 0), (0, 0, 0, 0)),
    'kB': (kB, (0, 1, 0, 0), (0, 0, 0, 0)),
    'kP': (kP, (1, 1, 0, 0), (0, 0, 0, 0)),
    'kM': (kM, (1, -1, 0, 0), (0, 0, 0, 0)),
}
for name, (k, p0, p1) in table.items():
    a = tuple(dot(k, p) for p in PATS.values())
    b = tuple(dot(k, shift(p, 1)) for p in PATS.values())
    c = is_res(k) and l1(k) == 6 and is_neutral(k) and a == p0 and b == p1
    check(f"{name}: neutral sextic with products {a} {b}, |k|^2={l2sq(k)}", c)
for name in ('L1', 'L2', 'L3'):
    check(f"{name} only regular modes", all(cls(n)[0] == 'r' for n in table[name][0]))
for name in ('S0', 'S1'):
    k = table[name][0]
    check(f"{name}: e33-e39 plus regular modes", k.get(33) == 1 and k.get(39) == -1 and all(cls(n) == ('r', 0) for n in k if n not in (33, 39)))
for name in ('kA', 'kB', 'kP', 'kM'):
    k = table[name][0]
    reg = {n: v for n, v in k.items() if cls(n)[0] == 'r'}
    check(f"{name}: weak weight 4 and two regular modes {reg}", weakweight(k) == 4 and sorted(reg.values()) == [-1, 1] and switchweight(k) == 0)
    print("      values of the patterns at these modes:", {n: {pn: p.get(n, 0) for pn, p in PATS.items() if p.get(n, 0)} for n in reg})

print("ALL OK" if ok else "SOME CHECK FAILED")
