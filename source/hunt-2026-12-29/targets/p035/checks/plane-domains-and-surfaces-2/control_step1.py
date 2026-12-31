"""Negative control: with Lambda*rho >= t (instead of 2t) the bound ||beta|| <= 2 must fail."""
import random
from fractions import Fraction as Fr
import check_step1_7_3 as c

class Bad(c.GT):
    def __init__(self, rho, t, z, order):
        self.rho, self.t, self.z = rho, t, z
        m = min(rho[i][j] for i in range(t) for j in range(i))
        self.lam = max(Fr(1), Fr(t) / m)
        self.adj, self.k = {}, {}
        for x in range(t):
            verts = [('p', x, y) for y in order[x]]
            for v in verts: self.adj[v] = set()
            for a, b in zip(verts, verts[1:]): self.join(a, b)
        for x in range(t):
            for y in range(x + 1, t):
                k = c.fceil(self.lam * rho[x][y]); self.k[(x, y)] = k
                prev = ('p', x, y)
                for i in range(1, k):
                    v = ('q', x, y, i); self.adj[v] = set(); self.join(prev, v); prev = v
                self.join(prev, ('p', y, x))
        self.o = ('p', z, z)

rng = random.Random(5); worst = Fr(0)
for _ in range(300):
    t = rng.choice([3, 4, 5, 6]); rho, _k = c.random_metric(t, rng)
    order = []
    for x in range(t):
        o = list(range(t)); rng.shuffle(o); order.append(o)
    g = Bad(rho, t, 0, order)
    for x in range(t):
        d = g.bfs(('p', x, x))
        for y in range(x):
            worst = max(worst, Fr(d[('p', y, y)]) / (g.lam * rho[x][y]))
print('control: max ||beta|| with Lambda*rho >= t only:', worst, '~', float(worst))
