"""Small exact examples quoted in AUDIT-NLS-INTERVAL-DIRICHLET-3.md (fractions only)."""
from fractions import Fraction as F
from math import isqrt

def quads(bmax):
    byS = {}
    for x in range(1, bmax+1):
        for y in range(x, bmax+1):
            byS.setdefault(x*x+y*y, []).append((x, y))
    for S, L in byS.items():
        L.sort()
        for i in range(len(L)):
            for j in range(i+1, len(L)):
                (a, b), (c, d) = L[i], L[j]
                if b <= bmax: yield a, b, c, d

# (1) d_kappa of g_1 = sum s_i/i and g_2 = sum s_i/i^2
mn = None; n = 0; grow = {}
for a, b, c, d in quads(400):
    n += 1
    kz = F(1, a*a)+F(1, b*b)-F(1, c*c)-F(1, d*d)
    g1 = (F(1, a)+F(1, b)-F(1, c)-F(1, d))/kz
    assert g1 >= F(3, 8)*a, (a, b, c, d)
    r = g1/a; mn = r if mn is None else min(mn, r)
    grow[a] = max(grow.get(a, F(0)), g1)
print("(1) %d quadruples: min d_kappa(sum s_i/i)/a(kappa) = %.4f (claim >= 3/8); d_kappa(sum s_i/i^2) = 1 exactly" % (n, float(mn)))
print("    largest d_kappa(sum s_i/i) for a = 1, 10, 50, 100:", [round(float(grow.get(a, 0)), 2) for a in (1, 10, 50, 100)])

# (2) a term of V^{(l)*}: {(h,+),(1,-),(-i,+),(i,-)}, i = (h-1)/2: (2.5) holds; after the replacement of the mirrored pair it fails
def mom(l): return (sum(1 if s < 0 else -1 for m, s in l), sum(m*(1 if s < 0 else -1) for m, s in l))
for h in (9, 101, 1001):
    i = (h-1)//2; lam = [(h, 1), (1, -1), (-i, 1), (i, -1)]
    assert mom(lam) == (0, 0) and mom(lam[:2]) == (0, 1-h)
    assert h*h-1 != 0
print("(2) lambda = {(h,+),(1,-),(-i,+),(i,-)}, i=(h-1)/2, satisfies (2.5); without the mirrored pair the momentum is 1-h != 0: rho = R_h^{1/2}")

# (3) two mirrored pairs of neighbouring modes
for j in (2, 10, 1000):
    lam = [(j+1, 1), (-j-1, -1), (-j, 1), (j, -1), (-1, 1), (1, -1)]
    assert mom(lam) == (0, 0)
    k = {}
    for m, s in lam: k[m] = k.get(m, 0)-s
    kap = {}
    for m, v in k.items(): kap[abs(m)] = kap.get(abs(m), 0)+v
    assert all(v == 0 for v in kap.values()) and any(k.values())
    simple = [m for m in k if lam.count((m, 1)) == 1 and lam.count((m, -1)) == 1]
    assert not simple
    w = sorted((abs(m) for m, _ in lam), reverse=True)
    assert F(j+1) <= (8*6*w[3])**2          # W = 1
print("(3) {(j+1,+),(-j-1,-),(-j,+),(j,-),(-1,+),(1,-)}: (2.5), kappa = 0, no simple pair, W = 1; d_{j+1,j} = 1")

# (4) (5.6) for all m_0: if S_{n'} \\ S_n is not empty then m_n >= q/3
q = 10**8
mn_ = F(q, 3)
print("(4) (5.6): m_n >= q/3 gives 2^{-4.97e-6 m_n} <= 2^{-%.1f}" % float(F(497, 10**8)*mn_))
