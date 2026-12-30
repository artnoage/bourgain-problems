"""Exact rational tests of the algebraic identities used in Sections 2-5.

 (2.2)      g-g' = B(z-z'),  (e_i + C_i(g+g')).(z-z') = C_i (w-w')
 gradient   grad w = e_i/C_i + 2 g
 3.5        z_i-z_i' = -C_i (g+g').(z-z') + C_i (w-w')
 5.4        n_A.zeta = C_i[(2g_A-g-g').zeta + w-w'],  zeta = z-z'
 5.4        n_A.(z-z0)/(C_i R^2) = 2 (g_A-g0)/R . y - y^T B y + (w-w0)/R^2,  y=(z-z0)/R
 2.5(b)     tau C_i/|v| + (e_i + C_i(g+g')).y = C_i (w-w')  for z-z' = y + tau v/|v|, y _|_ v
 2.5(a)     C_i |x_i| <= sum_{j != i} |x_j|   for x _|_ v
 2.5(c)     D.BD' >= b/4,  |D-e_l|,|D'-e_l| <= b^2/16
"""
import random
from fractions import Fraction as Fr
import numpy as np

random.seed(1)

def rf(den=97, num=300):
    return Fr(random.randint(-num, num), random.randint(1, den))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def matvec(B, z):
    return [dot(row, z) for row in B]

def add(a, b, s=1):
    return [x+s*y for x, y in zip(a, b)]

bad = 0
for trial in range(4000):
    n = random.choice([3, 4, 5])
    i = random.randrange(n)
    B = [[Fr(0)]*n for _ in range(n)]
    for a in range(n):
        for c in range(a, n):
            B[a][c] = B[c][a] = rf()
    gam = [rf() for _ in range(n)]
    cst = rf()
    Ci = Fr(random.randint(1, 50), 50)
    g = lambda z: add(matvec(B, z), gam)
    w = lambda z: z[i]/Ci + 2*dot(gam, z) + dot(z, matvec(B, z)) + cst
    z, zz = [rf() for _ in range(n)], [rf() for _ in range(n)]
    G, GG, W, WW = g(z), g(zz), w(z), w(zz)
    dz = add(z, zz, -1)
    ei = [Fr(int(k == i)) for k in range(n)]
    ok = add(G, GG, -1) == matvec(B, dz)
    ok &= dot(add(ei, [Ci*t for t in add(G, GG)]), dz) == Ci*(W-WW)
    ok &= dz[i] == -Ci*dot(add(G, GG), dz) + Ci*(W-WW)
    # n_A
    gA = [rf() for _ in range(n)]
    R = Fr(random.randint(1, 40), 40)
    nA = add(ei, [2*Ci*t for t in gA])
    ok &= dot(nA, dz) == Ci*(dot(add(add([2*t for t in gA], G, -1), GG, -1), dz) + W - WW)
    y = [t/R for t in dz]              # z0 := zz
    lhs = dot(nA, dz)/(Ci*R*R)
    rhs = 2*dot([(a-b)/R for a, b in zip(gA, GG)], y) - dot(y, matvec(B, y)) + (W-WW)/R**2
    ok &= lhs == rhs
    bad += not ok
print("identities (2.2), 3.5, 5.4: failures", bad, "of 4000 (exact rational arithmetic)")

# Lemma 2.5 on random admissible (v,B)
rng = np.random.default_rng(0)
worst_c, worst_b, worst_a = 1e9, 0, -1e9
for trial in range(20000):
    n = rng.integers(3, 6); r = rng.integers(2, n+1)
    C = rng.random(r)**rng.integers(1, 6)
    idx = rng.permutation(r)[:2]; C[idx] = 1.0
    v = np.zeros(n); v[:r] = C
    b = 10**(-2*rng.random())
    # B on v^perp within span(e_1..e_r), identity on V
    Q, _ = np.linalg.qr(np.column_stack([v[:r], rng.normal(size=(r, r-1))]))
    P = Q[:, 1:]
    ev = np.exp(rng.uniform(np.log(b), np.log(1/b), r-1)); ev[0] = b
    O, _ = np.linalg.qr(rng.normal(size=(r-1, r-1)))
    B = np.eye(n); B[:r, :r] = P@O@np.diag(ev)@O.T@P.T
    k1 = b*b/16
    l = rng.integers(0, n); D = np.eye(n)[l].copy(); DD = D.copy()
    a1 = rng.normal(size=n); a2 = rng.normal(size=n)
    D += k1*a1/np.linalg.norm(a1); DD += k1*a2/np.linalg.norm(a2)
    worst_c = min(worst_c, D@B@DD/(b/4))
    x = rng.normal(size=n); x -= (x@v)/(v@v)*v
    i = rng.integers(0, r)
    worst_a = max(worst_a, C[i]*abs(x[i]) - (np.abs(x[:r]).sum()-abs(x[i])))
    # (b)
    gam = rng.normal(size=n)*0.1; gam -= (gam@v)/(v@v)*v
    z = rng.normal(size=n)*0.1*10**(-2*rng.random()); zz = rng.normal(size=n)*0.1*10**(-2*rng.random())
    # shift along v so that w-w' may be small
    if rng.random() < .7:
        i0 = i
        f = lambda s: ((z+s*v-zz)[i0]/C[i0] + 2*gam@(z+s*v-zz) + (z+s*v)@B@(z+s*v) - zz@B@zz)
        # linear in s because Bv=0 and gam.v=0
        s0 = -f(0)/(f(1)-f(0)); z = z+s0*v
    g, gg = B@z+gam, B@zz+gam
    if max(np.linalg.norm(g), np.linalg.norm(gg)) > 1: continue
    w = z[i]/C[i]+2*gam@z+z@B@z; ww = zz[i]/C[i]+2*gam@zz+zz@B@zz
    rhs = abs(w-ww)+np.linalg.norm(g-gg)/(C[i]*b)
    worst_b = max(worst_b, np.linalg.norm(z-zz)/rhs)
print("Lemma 2.5(a): max of C_i|x_i|-sum|x_j| =", worst_a, "(must be <= 0)")
print("Lemma 2.5(b): max |z-z'|/(|w-w'|+|g-g'|/(C_i b)) =", worst_b, "(must be bounded)")
print("Lemma 2.5(c): min of D.BD'/(b/4) =", worst_c, "(must be >= 1)")
