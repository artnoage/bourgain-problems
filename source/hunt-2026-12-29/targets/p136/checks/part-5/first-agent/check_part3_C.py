# First agent, 31 December 2026.  Independent exact check of the facts (C1)-(C6) of Part 3, 15.2
# (integer arithmetic; ranks modulo two primes give lower bounds, the explicit null vectors the upper bound).
# Written without looking at configB.py.
from itertools import combinations_with_replacement as cwr
from collections import defaultdict, Counter

D0 = 44
WEAK, SWITCH = {9, 11, 19, 21, 23}, {33, 39}
kind = lambda n: "w" if n % D0 in WEAK else ("s" if n % D0 in SWITCH else "r")

def vec(d):
    return {k: v for k, v in d.items() if v}
def shift(k, j):
    return {n + D0 * j: v for n, v in k.items()}
def dot(k, f):
    return sum(v * f.get(n, 0) for n, v in k.items())

alpha = {24: -1, 25: 2, 27: -2, 28: 1}
beta = {4: -1, 5: 2, 7: -2, 8: 1}
gamma = {37: -1, 38: 2, 40: -2, 41: 1}
zeta = {14: 1, 15: -2, 17: 2, 18: -1}
PAT = [alpha, beta, gamma, zeta]
pats = PAT + [shift(p, 1) for p in PAT]

T = {
 "L1": ({2: -1, 8: 1, 14: 1, 24: -1, 38: -1, 42: 1}, (1, 1, -2, 1, 0, 0, 0, 0)),
 "L2": ({35: 1, 37: -1, 68: -1, 76: 1, 81: 1, 87: -1}, (0, 0, 1, 0, 1, 0, -1, 0)),
 "L3": ({0: 1, 14: -1, 15: -1, 36: 1, 59: 1, 66: -1}, (0, 0, 0, 1, 0, 0, 0, -2)),
 "S0": ({0: 1, 3: -1, 20: -1, 29: 1, 33: 1, 39: -1}, (0,) * 8),
 "S1": ({24: 1, 27: -1, 28: -1, 33: 1, 37: 1, 39: -1}, (0, 0, -1, 0, 0, 0, 0, 0)),
 "kA": ({20: 1, 21: -2, 23: 2, 24: -1}, (1, 0, 0, 0, 0, 0, 0, 0)),
 "kB": ({8: 1, 9: -2, 11: 2, 12: -1}, (0, 1, 0, 0, 0, 0, 0, 0)),
 "kP": ({4: -1, 9: 1, 11: 1, 21: -1, 23: -1, 28: 1}, (1, 1, 0, 0, 0, 0, 0, 0)),
 "kM": ({4: 1, 9: -2, 19: 2, 24: -1}, (1, -1, 0, 0, 0, 0, 0, 0)),
}
one = lambda n: 1
def resonant(k):
    return sum(k.values()) == 0 and sum(n * v for n, v in k.items()) == 0 and sum(n * n * v for n, v in k.items()) == 0
def neutral(k):
    c = Counter()
    for n, v in k.items():
        c[(kind(n), n // D0)] += v
    return all(v == 0 for v in c.values())

# (C1)
ok1 = all(kind(n) == "r" for p in pats for n in p)
ok1 &= all(not (set(p) & set(q)) for i, p in enumerate(pats) for q in pats[:i])
ok1 &= all(sum(v * v for v in p.values()) == 10 for p in pats)
ok1 &= all(resonant(p) and sum(v for n, v in p.items() if n % 2) == 0 for p in pats)
print("(C1):", ok1)

def rank_mod(rows, P):
    rows = [[x % P for x in r] for r in rows]
    r, ncol = 0, len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], P - 2, P)
        rows[r] = [x * inv % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
PR = (1000003, 2147483647)

# (C2)
m0 = [n for n in range(D0) if kind(n) != "s"]
fun9 = [[int(kind(n) == "r") for n in m0], [int(kind(n) == "w") for n in m0], [n % 2 for n in m0], m0, [n * n for n in m0]] + \
       [[p.get(n, 0) for n in m0] for p in PAT]
print("(C2): modes", len(m0), " rank of the nine functions", [rank_mod(fun9, P) for P in PR])

# K_0 and (C3)
modes = [n for n in range(2 * D0) if kind(n) != "s"]
groups = defaultdict(list)
for t in cwr(modes, 3):
    # class content (kind, cell) of the triple, so that only neutral pairs are formed
    cl = tuple(sorted((kind(n), n // D0) for n in t))
    groups[(sum(t), sum(n * n for n in t), cl)].append(t)
K0 = []
for lst in groups.values():
    for i, p in enumerate(lst):
        for q in lst[:i]:
            if set(p) & set(q):
                continue
            k = Counter(p)
            k.subtract(Counter(q))
            k = vec(k)
            if sum(abs(v) for n, v in k.items() if kind(n) == "w") > 2:
                continue
            if any(dot(k, f) for f in pats):
                continue
            assert resonant(k) and neutral(k) and sum(map(abs, k.values())) == 6
            K0.append(k)
rows = [[k.get(n, 0) for n in modes] for k in K0]
fun15 = []
for j in (0, 1):
    fun15.append([int(kind(n) == "r" and n // D0 == j) for n in modes])
    fun15.append([int(kind(n) == "w" and n // D0 == j) for n in modes])
    fun15 += [[shift(p, j).get(n, 0) for n in modes] for p in PAT]
fun15 += [[n % 2 for n in modes], modes, [n * n for n in modes]]
orth = all(sum(a * b for a, b in zip(r, f)) == 0 for r in rows for f in fun15)
print("(C3): modes", len(modes), " |K_0| up to sign", len(K0), " orthogonal to the 15 functions:", orth,
      " rank of the 15 functions", [rank_mod(fun15, P) for P in PR], " rank of K_0", [rank_mod(rows, P) for P in PR])

# (C4), (C5)
ok4 = True
for name, (k, prod) in T.items():
    ok4 &= resonant(k) and neutral(k) and sum(map(abs, k.values())) == 6 and tuple(dot(k, f) for f in pats) == prod
ok4 &= all(kind(n) == "r" for x in ("L1", "L2", "L3") for n in T[x][0])
ok4 &= all({n for n in T[x][0] if kind(n) != "r"} == {33, 39} and T[x][0][33] == 1 and T[x][0][39] == -1 for x in ("S0", "S1"))
print("(C4):", ok4)
ok5 = True
for x, reg in (("kA", {20, 24}), ("kB", {8, 12}), ("kP", {28, 4}), ("kM", {4, 24})):
    k = T[x][0]
    ok5 &= sum(abs(v) for n, v in k.items() if kind(n) == "w") == 4
    r = {n: v for n, v in k.items() if kind(n) == "r"}
    ok5 &= set(r) == reg and sorted(r.values()) == [-1, 1]
allpat = set().union(*PAT)
ok5 &= 20 not in allpat and 12 not in allpat and all(abs(alpha.get(n, 0) + beta.get(n, 0)) == 1 for n in (24, 8, 28, 4))
print("(C5):", ok5)

# (C6): all sextics in C_0 u C_1 (also with switch modes, also not neutral)
g2 = defaultdict(list)
for t in cwr(range(2 * D0), 3):
    g2[(sum(t), sum(n * n for n in t))].append(t)
mx, odd_ok, cnt = 0, True, 0
for lst in g2.values():
    for i, p in enumerate(lst):
        for q in lst[:i]:
            if set(p) & set(q):
                continue
            k = Counter(p)
            k.subtract(Counter(q))
            cnt += 1
            mx = max(mx, sum(v * v for v in k.values()))
            odd_ok &= sum(v for n, v in k.items() if n % 2) == 0
print("(C6): sextics up to sign", cnt, " max |k|^2 =", mx, " orthogonal to 1_odd:", odd_ok)
