"""Additional exact checks for the audit.
(1) d=1, omega_n=n^2: the octet n=(0,4,7,11), m=(1,2,9,10) (used in 30.7, "F is not local"): coefficient in
    1/3{{H4,chi},chi}+1/6{{Z4,chi},chi}, from the iterated brackets and from (31.1). Expected 0.
(2) d=1: all resonant octets without a common index in {-6..6} (up to translation and reflection not removed): (31.1) = 0 ?
(3) rectangular irrational torus omega_n = n_1^2 + theta n_2^2: resonant sextuples have S_11=S_22=0, S_12 arbitrary.
    Search a sextuple without common index, S_12 != 0, all nine D != 0, and print sum 1/D as a rational function of theta.
"""
from brackets import *
import itertools
T = Torus([[Fr(1)]])
n, m = tuple((x,) for x in (0, 4, 7, 11)), tuple((x,) for x in (1, 2, 9, 10))
print('(1) brackets, number of modes:', coefficient_order8(T, Fr(1), n, m), ' formula (31.1), nu, pairs:', formula_311(T, Fr(1), n, m))
R = range(-6, 7)
byk = {}
for q in itertools.combinations_with_replacement(R, 4):
    byk.setdefault((sum(q), sum(x * x for x in q)), []).append(q)
cnt = nz = 0
for L in byk.values():
    for a, b in itertools.combinations(L, 2):
        if set(a) & set(b):
            continue
        cnt += 1
        nz += formula_311(T, Fr(1), tuple((x,) for x in a), tuple((x,) for x in b))[0] != 0
print('(2) octets:', cnt, ' with coefficient != 0:', nz)

import sympy as sp
th = sp.symbols('theta')
pts = list(itertools.product(range(-2, 3), repeat=2))
byk = {}
for t in itertools.combinations_with_replacement(pts, 3):
    s = tuple(sum(x[i] for x in t) for i in (0, 1)) + tuple(sum(x[i] ** 2 for x in t) for i in (0, 1))
    byk.setdefault(s, []).append(t)
tot = zero = undefined = 0
ex = []
for L in byk.values():
    for a, b in itertools.combinations(L, 2):
        if set(a) & set(b):
            continue
        if sum(x[0] * x[1] for x in a) == sum(x[0] * x[1] for x in b):
            continue
        D = []
        for k in range(3):
            for i, j in ((0, 1), (0, 2), (1, 2)):
                u, v = sub(a[i], b[k]), sub(a[j], b[k])
                D.append((u[0] * v[0], u[1] * v[1]))
        if (0, 0) in D:
            undefined += 1
            continue
        tot += 1
        S = sp.factor(sp.together(sum(1 / (x + th * y) for x, y in D)))
        if S == 0:
            zero += 1
        elif len(ex) < 3:
            ex.append((a, b, D, S))
print('(3) box |n_i|<=2: sextuples with S_12 != 0, all D != 0:', tot, ' sum identically 0 in theta:', zero, ' some D = 0:', undefined)
for a, b, D, S in ex:
    print('    n =', a, ' m =', b, ' D = (x + theta y):', D, ' sum 1/D =', S)
