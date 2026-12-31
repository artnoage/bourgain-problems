# Exact test of (5.2), Lemma 5.3 (change of frame), with a mode that becomes inner, coefficientwise in z of the new frame.
import random, itertools
from fractions import Fraction as F
from math import comb
from collections import defaultdict
random.seed(5)
def br(n): return 1+abs(n)
def test(modes, inner0, inner1, xi, eps0, eps1, zeta, P):
    d = len(modes)
    # P: dict (k,m)->coeff in old frame (J_n = I_n - xi_n for inner0, J_n = I_n otherwise)
    new = defaultdict(F)
    for (k, m), v in P.items():
        rngs = [range(m[n]+1) if (inner1[n] and not inner0[n]) else [m[n]] for n in range(d)]
        for mm in itertools.product(*rngs):
            w = v
            for n in range(d):
                if inner1[n] and not inner0[n]: w *= comb(m[n], mm[n])*xi[n]**(m[n]-mm[n])
            new[(k, mm)] += w
    def major(ex, eps, nu):
        out = defaultdict(F)
        for (k, m), v in ex.items():
            c = abs(v)*(br(modes[nu]) if nu is not None and (k[nu], m[nu]) == (0, 1) else 1)
            for n in range(d): c *= eps[n]**m[n]
            out[tuple(abs(k[n])+2*m[n] for n in range(d))] += c
        return out
    def toz(p):
        out = defaultdict(F)
        for a, v in p.items():
            rngs = [range(a[n]+1) if inner1[n] else [a[n]] for n in range(d)]
            for b in itertools.product(*rngs):
                w = v
                for n in range(d):
                    if inner1[n]: w *= comb(a[n], b[n])*zeta[n]**(a[n]-b[n])
                out[b] += w
        return out
    for nu in [None]+list(range(d)):
        L = toz(major(new, eps1, nu)); R = toz(major(P, eps0, nu))
        for key, v in L.items():
            if v > R.get(key, 0): return False
    return True
bad = 0; cnt = 0
# exhaustive in one mode, worst constants
for mode in (0, 1, 2, 10, 10**6):
    z = F(7, 5); xi = [z*z/(4*br(mode))]
    for k in range(-4, 5):
        for m in range(0, 7):
            cnt += 1
            if not test([mode], [False], [True], xi, [F(1)], [F(1, 4)], [z], {((k,), (m,)): F(-3)}): bad += 1
for trial in range(4000):
    d = random.choice([1, 2, 3]); modes = random.sample([0, 1, -1, 2, 5, -7, 30, 1000], d)
    st = [random.choice(['ii', 'oi', 'oo']) for _ in range(d)]
    inner0 = [s[0] == 'i' for s in st]; inner1 = [s[1] == 'i' for s in st]
    zeta = [F(random.randint(1, 30), random.randint(1, 30)) for _ in range(d)]
    xi = [zeta[n]**2/(4*br(modes[n]))*random.choice([1, 1, F(1, 2), 0]) for n in range(d)]
    eps0 = [F(1, random.randint(4, 9)) if inner0[n] else F(1) for n in range(d)]
    eps1 = [min(eps0[n], F(1, random.randint(4, 12))) if inner1[n] else F(1) for n in range(d)]
    P = {}
    for _ in range(random.randint(1, 4)):
        P[(tuple(random.randint(-2, 2) for _ in range(d)), tuple(random.randint(0, 3) for _ in range(d)))] = F(random.randint(-9, 9) or 2)
    cnt += 1
    if not test(modes, inner0, inner1, xi, eps0, eps1, zeta, P): bad += 1
print("Lemma 5.3: cases", cnt, "failures", bad)
