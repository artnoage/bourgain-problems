"""Section 4 (i) of the report: waves that are products in the direction e_n.

If the labels of a wave form a product set {(g', g_n)}, then (S2), Be_n = e_n and w = 0 give (exact check below)
      F(x) = F'(x_1..x_{n-1}) * P(x_n, t),   t = v.x,     P = sum_g b_g e(x_n g - t g^2),
with the same variable t = v.x for all waves m.
We take the worst case for a sum over scales in the direction e_n: g = sum_j eps_j R_j, eps_j in {0,1}, R_j = 8^j (lacunary),
b_g = 2^(-J/2).  So the number of scales with an event in the direction e_n is J ~ log(1/rho), and |P|^2 has mean 1, mass 1.
W_R*|P|^2 at R ~ R_j is comparable with S_j = sum over the windows (digits >= j fixed) of |P_window|^2, and the event at R_j is
S_{j+1} - S_j.  Quantity in Proposition 7.1 (one-dimensional factor):  sum_j average of |S_{j+1}-S_j|^2 over {S_j, S_{j+1} in [1/K, K]}.
It must stay bounded when J grows (no log(1/rho)).
"""
from fractions import Fraction as Fr
import random

def check_product_formula(trials=200):
    """n = 4, rank 3, C = (1, 1, 1/3), B = 2 (Id - v v^T/|v|^2) on span(e1,e2,e3), Be4 = e4, gamma = 0, exact arithmetic."""
    random.seed(3)
    C = [Fr(1), Fr(1), Fr(1, 3)]
    v = C + [Fr(0)]
    vv = sum(c*c for c in C)
    B = [[2*((1 if i == j else 0) - v[i]*v[j]/vv) if i < 3 and j < 3 else Fr(int(i == j)) for j in range(4)] for i in range(4)]
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    mul = lambda A, x: [dot(r, x) for r in A]
    def z_of(m, g):                                  # the point z with Bz = g and w(z) = z_m/C_m + z.Bz = 0
        y = [g[0]/2, g[1]/2, g[2]/2, g[3]]
        tau = -(y[m]/C[m] + dot(y, mul(B, y)))
        z = [y[i] + tau*v[i] for i in range(4)]
        assert mul(B, z) == g and z[m]/C[m] + dot(z, mul(B, z)) == 0
        return z
    for _ in range(trials):
        m = random.randrange(3)
        a, b, gn = (Fr(random.randint(-9, 9), 10) for _ in range(3))
        gp = [a*C[1], -a*C[0] + b*C[2], -b*C[1]]     # g' orthogonal to v
        x = [Fr(random.randint(-99, 99), 7) for _ in range(4)]
        assert dot(gp, C) == 0
        assert dot(z_of(m, gp + [gn]), x) - dot(z_of(m, gp + [Fr(0)]), x) == gn*x[3] - gn*gn*dot(v, x)
    print("product formula F = F'(x_1..x_{n-1}) P(x_n, v.x): %d exact tests passed" % trials)

check_product_formula()
import numpy as np
rng = np.random.default_rng(1)

def levels(J, xn, tt):
    """S_1..S_{J+1} at the sample points; the phases are reduced mod 1 digit by digit (xn, tt are given as dyadic rationals)."""
    g = np.zeros(1, dtype=object)
    for j in range(J):
        g = np.concatenate([g, g + 8**j])           # digit j is the j-th bit of the index
    ph = np.empty((len(xn), len(g)))
    for a, (n1, n2) in enumerate(zip(xn, tt)):
        ph[a] = [float((n1*int(t) - n2*int(t)*int(t)) % DEN)/DEN for t in g]
    z = np.exp(2j*np.pi*ph)*2.0**(-J/2)
    S = [np.sum(np.abs(z)**2, axis=1)]
    cur = z
    for j in range(J):                               # sum over digit j: windows with digits > j fixed
        cur = cur[:, 0::2] + cur[:, 1::2]
        S.append(np.sum(np.abs(cur)**2, axis=1))
    return np.array(S)

DEN = 2**90
def rand_int(limit_bits, size):
    out = []
    for _ in range(size):
        v = 0
        for _ in range(4):
            v = (v << 30) | int(rng.integers(0, 2**30))
        out.append(v % (2**limit_bits))
    return out

K = 4.0
for name, bits in (("t = 0", None), ("t generic", 90), ("t up to 8^-J", "small")):
    print(name)
    for J in (2, 4, 6, 8, 10):
        N = 1500 if J <= 8 else 500
        xn = rand_int(90, N)
        if bits is None:
            tt = [0]*N
        elif bits == "small":
            tt = rand_int(90 - 3*J, N)
        else:
            tt = rand_int(bits, N)
        S = levels(J, xn, tt)
        ok = (S[1:] <= K) & (S[1:] >= 1/K) & (S[:-1] <= K) & (S[:-1] >= 1/K)
        ev = np.sum(np.abs(S[1:]-S[:-1])**2*ok, axis=0)
        allj = np.sum(np.abs(S[1:]-S[:-1])**2, axis=0)
        print("  J=%2d  mean |P|^2 = %.2f   sum of the events in Omega: %.3f   without the restriction: %.2f" % (J, S[-1].mean(), ev.mean(), allj.mean()))

# t = 0, many scales, no rounding of the phases; the average over x_n is taken over random points: |P|^2 = prod_j (1 + cos(2 pi 8^j x_n)) (Riesz product), S_{j+1} = S_j (1 + cos(2 pi 8^j x_n)).
# x_n is uniform in [0,1): its octal digits are independent, and 8^j x_n mod 1 is the shifted digit sequence (20 digits are used).
print("t = 0, Riesz products at random points, many scales")
N, Jmax, D = 200000, 200, 20
for K1 in (2.0, 4.0, 16.0):
    dig = rng.integers(0, 8, size=(N, D)).astype(float)
    wgt = 8.0**(-np.arange(1, D+1))
    S = np.ones(N); tot = np.zeros(N); out = []
    for j in range(1, Jmax+1):
        th = dig @ wgt
        T = S*(1 + np.cos(2*np.pi*th))
        ok = (S <= K1) & (S >= 1/K1) & (T <= K1) & (T >= 1/K1)
        tot += (T - S)**2*ok
        S = T
        dig = np.concatenate([dig[:, 1:], rng.integers(0, 8, size=(N, 1)).astype(float)], axis=1)
        if j in (2, 4, 6, 8, 10, 20, 50, 100, 200):
            out.append("J=%d: %.3f" % (j, tot.mean()))
    print("  K=%2d  " % K1 + "  ".join(out) + "  (+- %.3f)" % (tot.std()/N**0.5))

# t = 0 with independent phases (exact model of the lacunary product): S_{j+1} = S_j (1 + cos phi_j), a martingale.
# Expected number of visits of [1/K, K] is finite (log S_j has the drift -log 2), so the sum converges for J -> infinity.
print("independent phases")
N = 400000
S = np.ones(N)
tot = np.zeros(N)
for j in range(1, 201):
    T = S*(1 + np.cos(2*np.pi*rng.random(N)))
    ok = (S <= K) & (S >= 1/K) & (T <= K) & (T >= 1/K)
    tot += (T - S)**2*ok
    S = T
    if j in (2, 4, 6, 8, 10, 20, 50, 100, 200):
        print("  J=%3d  sum of the events in Omega: %.3f +- %.3f" % (j, tot.mean(), tot.std()/N**0.5))
