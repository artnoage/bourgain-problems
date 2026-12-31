"""Exact check for Corollary 26.3 (d = 2, rational arithmetic, all inner indices).
Second obstruction, independent of the monomial of Proposition 26.1(i): if formal Birkhoff coordinates (commuting with
translations and gauge) exist, then Z_8 + {Z_4,G_6'} = K_8 on the resonant monomials, and {Z_4,G_6'} contains M_kappa |z_l|^2
only with a factor kappa_l.  So the coefficient of M_kappa |z_l|^2 in Z_8 must be 0 for every l outside of supp(kappa).
kappa = the sextuple (26.6) of the text, resonant for every G."""
from fractions import Fraction as F
import random, sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from p5_order8 import setup, orders
t0 = time.time()
n = ((3, 1), (-1, 2), (-2, -3)); m = ((-2, 1), (-1, -3), (3, 2))
S = lambda t: tuple(sum(x[a] * x[b] for x in t) for a, b in ((0, 0), (0, 1), (1, 1)))
assert S(n) == S(m) and tuple(map(sum, zip(*n))) == tuple(map(sum, zip(*m)))
random.seed(11)
for trial in range(3):
    g11, g12, g22 = F(random.randint(100, 300), 101), F(random.randint(-60, 60), 103), F(random.randint(100, 300), 107)
    om, Om, H4, h0, chi, h1, A, B = setup([[g11, g12], [g12, g22]])
    six = h1(n, m) * F(1, 2) * (orders(n) * orders(m)); assert six.zero()
    res = []
    for l in [(0, 0), (1, 0), (0, 1), (1, 1), (5, 4), (-7, 9)] + list(n) + list(m):
        N, M = tuple(sorted(n + (l,))), tuple(sorted(m + (l,)))
        c = (A(N, M) * F(1, 3) + B(N, M) * F(1, 6)) * (orders(N) * orders(M)); assert c.b == 0 and Om(N, M) == 0
        res.append((l, (l in n) - (l in m), f"{float(c.a):.6g}", c.a == 0))
    print(f"G=({g11},{g12},{g22}): sextic coefficient 0; (l, kappa_l, coefficient of M_kappa|z_l|^2, is zero):")
    for r in res: print("    ", r)
    print(f"  [{time.time()-t0:.1f} s]", flush=True)
