"""Exact check (rational arithmetic) of Lemma 31.2:
for all linearly independent p,q in Z^d and all a in Z^d the octet
   n = (a, a+2q, a+p+q, a+p+q),   m = (a+q, a+q, a+p, a+p+2q)
is resonant for every G, and its coefficient in Z_8 (F=0, lambda=1) is
   8 D^2 (g11 g22+g12^2)/(g11 g12^2 g22 (g11^2-4 g12^2)(g12^2-4 g22^2)),   D = g11 g22-g12^2,
with g11=<Gp,p>, g12=<Gp,q>, g22=<Gq,q>  (Proposition 26.1(i) is the case a=0, p=e1, q=e2)."""
from fractions import Fraction as F
import random, sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from p5_order8 import setup, orders
random.seed(20261231); t0 = time.time(); count = {2: 0, 3: 0, 4: 0}
for d, runs in ((2, 60), (3, 40), (4, 20)):
    for _ in range(runs):
        while True:
            B0 = [[F(random.randint(-9, 9), random.randint(1, 7)) for _ in range(d)] for _ in range(d)]
            G = [[sum(B0[i][l] * B0[j][l] for l in range(d)) + (F(1, 3) if i == j else 0) for j in range(d)] for i in range(d)]
            p = tuple(random.randint(-4, 4) for _ in range(d)); q = tuple(random.randint(-4, 4) for _ in range(d)); a = tuple(random.randint(-6, 6) for _ in range(d))
            br = lambda u, v: sum(G[i][j] * u[i] * v[j] for i in range(d) for j in range(d))
            g11, g12, g22 = br(p, p), br(p, q), br(q, q); D = g11 * g22 - g12**2
            if D != 0 and g12 != 0 and g11**2 != 4 * g12**2 and g12**2 != 4 * g22**2: break
        L = lambda x, y: tuple(a[i] + x * p[i] + y * q[i] for i in range(d))
        n = tuple(sorted((L(0, 0), L(0, 2), L(1, 1), L(1, 1)))); m = tuple(sorted((L(0, 1), L(0, 1), L(1, 0), L(1, 2))))
        for i in range(d):
            assert sum(x[i] for x in n) == sum(x[i] for x in m)
            for j in range(d): assert sum(x[i] * x[j] for x in n) == sum(x[i] * x[j] for x in m)
        try: om, Om, H4, h0, chi, h1, A, B = setup(G); c = (A(n, m) * F(1, 3) + B(n, m) * F(1, 6)) * (orders(n) * orders(m))
        except ZeroDivisionError: continue
        assert Om(n, m) == 0 and c.b == 0
        assert c.a == 8 * D**2 * (g11 * g22 + g12**2) / (g11 * g12**2 * g22 * (g11**2 - 4 * g12**2) * (g12**2 - 4 * g22**2)), (G, p, q, a)
        assert c.a != 0; count[d] += 1
print("coefficient = formula and != 0 for random (G,a,p,q):", {f"d={k}": v for k, v in count.items()}, f"[{time.time()-t0:.1f} s]")
