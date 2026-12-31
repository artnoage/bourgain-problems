"""(6.1) and the number of the exceptional scales of a strand point (NOTE-DUNFORD-PETTIS-PLANE, 6.1): exact integer test.
For random numbers T_1 > D_1 >= T_2 > D_2 >= ... > D_m = 0 with T_1 >= |A|/K0, D_i <= T_i/2, T_{i+1} >= D_i/K0 (extreme values are preferred):
(6.1) for all critical r, and #E(zeta) <= m (log2(4 K0/eps2) + 2) + m - 1."""
import random, math
from fractions import Fraction as F

def run(seed, n):
    rng = random.Random(seed)
    worst = 0.0
    for _ in range(n):
        K0 = rng.choice([4, 100, 10**4, 2**30]); ie2 = rng.choice([10, 10**3, 10**9, 2**40])
        m = rng.randrange(1, 8)
        L = F(2)**rng.randrange(0, 5)*F(rng.randrange(2**20, 2**21), 2**20)
        ext = lambda lo, hi: rng.choice([lo, hi, lo*(hi/lo)**0 if False else lo+(hi-lo)*F(rng.randrange(1, 2**20), 2**20), lo*2 if lo*2 <= hi else hi])
        T = [ext(L/K0, L)]; D = []
        for i in range(m-1):
            d = T[-1]/2 if rng.random() < 0.4 else T[-1]*F(1, 2**rng.randrange(1, 90))
            D.append(d); T.append(ext(d/K0, d))
        D.append(F(0))
        crit = [4*L]+[v*f for v in D+T for f in (1, F(1)+F(1, 2**30), F(1)-F(1, 2**30))]
        crit += [t*4*K0*f for t in T for f in (1, F(1)-F(1, 2**30), F(1)+F(1, 2**30))]
        for r in crit:
            if 0 < r <= 4*L:
                assert any(D[i] <= r and T[i] >= r/(4*K0) for i in range(m)), "(6.1)"
        cover = sorted((D[i], T[i]/ie2) for i in range(m) if D[i] <= T[i]/ie2)
        e = math.frexp(float(4*L))[1]+2
        cnt = 0
        low = T[-1]/ie2
        rho = F(2)**e
        while rho > low/4:
            lo, hi = rho/2, min(rho, 4*L)
            if lo < hi:
                c = lo; ok = False                        # is (lo,hi] covered by the closed intervals?
                for a, b in cover:
                    if a <= c and b > c or a <= c and b >= c and a > lo: c = max(c, b)
                    elif a > c: break
                ok = c >= hi
                if not ok: cnt += 1
            rho /= 2
        bound = m*(math.log2(4*K0*ie2)+2)+m-1
        cnt += m-1
        assert cnt <= bound, (cnt, bound, m)
        worst = max(worst, cnt/bound)
    print(f"scales: seed {seed}, {n} strand points, (6.1) holds, max #E / bound = {worst:.3f}")

for s in (1, 2, 3):
    run(s, 20000)
