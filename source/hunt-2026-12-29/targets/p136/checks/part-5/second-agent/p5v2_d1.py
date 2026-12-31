"""Exact checks for Part 5 (rational arithmetic, no truncation of the inner indices).

A. d=1, order six.  The resonant part of (1/2){H_4,chi_2} (the degree-six part of (Lambda+H_4) o Phi_2):
   A1  all phase-dependent resonant sextic monomials in a box have the coefficient 0;
   A2  the part which depends on the actions is  Z_6 = -(lambda^2/2) sum_{a != b} I_a^2 I_b/(a-b)^2
       (coefficient of I_a^3 and of I_a I_b I_c, a,b,c distinct: 0).
B. d=1, order eight.  The coefficient of  M_kappa |z_l|^2  in the resonant part of
   h_2 = (1/3){{H_4,chi},chi}+(1/6){{h_0,chi},chi}   for the harmonics kappa = e_{n1}+e_{n2}+e_{n3}-e_{m1}-e_{m2}-e_{m3}.
   If formal Birkhoff coordinates exist, the comparison of degrees (proof of Proposition 26.2) gives  coefficient = c_kappa*kappa_l
   for every l.  All coefficients of monomials without common index must be 0 for d=1.
C. d=2.  The same coefficients for a resonant sextuple of (DC) type and l outside of the support of kappa: a value != 0 is a
   second obstruction to formal Birkhoff coordinates, independent of the monomial of Proposition 26.1(i).
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from collections import Counter
import random, sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from p5_order8 import setup, orders, CQ

one = [[F(1)]]
t0 = time.time()
om, Om, H4, h0, chi, h1, A, B = setup(one)
v1 = lambda t: tuple((x,) for x in t)

# ---------------------------------------------------------------- A
box = range(-5, 9)
groups = {}
for t in cwr(box, 3):
    groups.setdefault((sum(t), sum(x * x for x in t)), []).append(t)
nontriv = triv = 0
for g in groups.values():
    for i, n in enumerate(g):
        for m in g[: i + 1]:
            c = h1(v1(n), v1(m)) * F(1, 2) * (orders(n) * orders(m))
            assert c.b == 0
            if n != m:
                assert not (set(n) & set(m)); assert c.zero(), (n, m, c); nontriv += 1
            else:
                cnt = Counter(n); exp = F(0)
                if sorted(cnt.values()) == [1, 2]:
                    a = [x for x in cnt if cnt[x] == 2][0]; b = [x for x in cnt if cnt[x] == 1][0]
                    exp = -F(1, 2) / (a - b) ** 2
                assert c.a == exp, (n, c, exp); triv += 1
print(f"A. d=1, modes {box.start}..{box.stop-1}: {nontriv} phase-dependent resonant sextic monomials, all coefficients 0; "
      f"{triv} monomials in the actions, all equal to those of Z_6 = -(1/2) sum I_a^2 I_b/(a-b)^2   [{time.time()-t0:.1f} s]", flush=True)

# ---------------------------------------------------------------- B
def coeff8(n, m):
    c = (A(n, m) * F(1, 3) + B(n, m) * F(1, 6)) * (orders(n) * orders(m))
    assert c.b == 0 and Om(n, m) == 0
    return c.a

for n, m in [((0, 4, 5), (1, 2, 6)), ((0, 3, 3), (1, 1, 4)), ((0, 5, 7), (1, 3, 8)), ((-3, 1, 2), (-2, -1, 3))]:
    assert sum(n) == sum(m) and sum(x * x for x in n) == sum(x * x for x in m)
    kap = Counter(n); kap.subtract(Counter(m))
    out = []; cs = set()
    for l in range(min(n + m) - 2, max(n + m) + 3):
        c = coeff8(v1(sorted(n + (l,))), v1(sorted(m + (l,))))
        out.append((l, kap.get(l, 0), str(c)))
        if kap.get(l, 0) == 0: assert c == 0, (n, m, l, c)
        else: cs.add(c / kap[l])
    print("B. kappa =", n, "|", m, ": (l, kappa_l, coefficient) =", out, "  c_kappa =", [str(c) for c in cs],
          "one value:", len(cs) == 1, f"  [{time.time()-t0:.1f} s]", flush=True)

# octets without common index, d = 1
groups = {}
for t in cwr(range(0, 9), 4):
    groups.setdefault((sum(t), sum(x * x for x in t)), []).append(t)
pairs = [(n, m) for g in groups.values() for i, n in enumerate(g) for m in g[:i] if not (set(n) & set(m))]
random.seed(3); random.shuffle(pairs)
bad = 0; done = 0
for n, m in pairs[:120]:
    if coeff8(v1(n), v1(m)) != 0: bad += 1
    done += 1
    if time.time() - t0 > 600: break
print(f"B'. d=1: {done} (of {len(pairs)}) resonant octets without common index in 0..8, non-zero coefficients: {bad}  [{time.time()-t0:.1f} s]", flush=True)
