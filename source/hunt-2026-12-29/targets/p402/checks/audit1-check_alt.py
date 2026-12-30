"""Exact (rational) check of the exponent inequalities in the audit's own second derivation of the critical step.
varpi=T^-e, varpi'=T^-e' (e'>=10e by (8.3)); eps6=delta0/2000; varpi'^{eps7'}=varpi^{6 eps6}."""
from fractions import Fraction as F
import random
random.seed(1); worst = {}
def need(name, lhs, rhs):          # lhs > rhs required
    assert lhs > rhs, (name, lhs, rhs)
    worst[name] = min(worst.get(name, F(10**9)), (lhs-rhs)/abs(rhs) if rhs else lhs)
for _ in range(20000):
    d0 = F(random.randint(1, 1000), 1000) if random.random() < .9 else F(1, random.randint(10**3, 10**6))
    d = d0+(2-d0)*F(random.randint(0, 999), 1000) if random.random() < .8 else d0
    e6 = d0/2000; ratio = F(random.randint(1, 1000), 10000)      # e/e' <= 1/10
    e7p = 6*e6*ratio                                             # exponent of varpi' (theta for the lines L)
    # Lemma 8 for heavy circles at level j: w=varpi, theta=varpi^{e6}, d=theta^{2/delta}
    need("w<=c d^4 (levels)", F(1), 8*e6/d); need("w d^-4 <= varpi^{1-1/40}", F(1, 40), 8*e6/d)
    # E_j
    need("E_j radius", (F(1, 2)-F(1, 40)-F(1, 8))/4, F(1, 12)); need("E_j measure", d/12-4*e6, d0/20)
    # E#_N : lines, w=varpi'^{1/4}, theta=varpi'^{e7p}
    need("w<=c d^4 (lines)", F(1, 4), 8*e7p/d); need("w d^-4 <= varpi'^{1/5}", F(1, 4)-8*e7p/d, F(1, 5))
    need("g_L0 <= varpi r'", (F(1, 5)/ratio)-F(1, 2), F(1))      # varpi'^{1/5} varpi^{-1/2} <= varpi
    need("E# radius", (1-F(1, 40)-F(1, 8))/4, F(1, 12)); need("E# measure", d/12-14*e6, d0/20)
    # exceptional a0: C_2 with thickness varpi^{1/9}, theta=varpi^{6 e6}
    need("w<=c d^4 (C2)", F(1, 9), 48*e6/d); need("w d^-4 <= varpi^{1/12}", F(1, 9)-48*e6/d, F(1, 12))
    need("exceptional measure", d/48-14*e6, d0/80)
    # sum over classes: varpi^{-2 e6} (varpi^{6 e6})^{1/2} small
    need("sum over classes", 3*e6, 2*e6)
print("all inequalities hold; smallest relative margins:")
for k, v in worst.items(): print("  %-28s %.4f" % (k, float(v)))
