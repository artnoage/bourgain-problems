#!/usr/bin/env python3
"""Leading (cubic) part of V_3, derived by hand from (44.8), (44.9), (W3), (W4):
   V_3^(3)(I) = -(3/pi^3) sum_{n != k} k I_n^2 I_k/(k^2-n^2)^2 + (3/(16 pi^3)) sum I_n^3/n^3 ,
   pi^3 dV_3^(3)/dI_n = -6 I_n sum_{k != n} k I_k/(k^2-n^2)^2 - 3 n sum_{k != n} I_k^2/(n^2-k^2)^2 + (9/16) I_n^2/n^3 .
1. comparison with the finite gap solver (out_chain1.txt, out_chain3.txt, kappa -> 0);
2. (50.1) for the cubic part, blocks with growing cells j = 4093..4096, 16383, 16384, all modes of E up to block j+2 (long double sums);
3. log2 of Xi_j / rho_j with the exact N up to lambda_j = 400."""
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 40
LD = np.longdouble


def r_of(j):
    return max(5, ((j + 1).bit_length() - 1) // 2)


def s_of(j):  # exact, closed form
    if j <= 4095:
        return 129 * j
    s, R, i = 129 * 4095, 6, 4095
    while True:
        e = 4 ** (R + 1) - 1  # r_i = R for 4^R - 1 <= i < e
        k = min(j, e) - i
        s += k * (2 ** (R + 2) + 1)
        i += k
        if i == j:
            return s
        R += 1


assert all(s_of(j + 1) - s_of(j) == 2 ** (r_of(j) + 2) + 1 for j in list(range(20000)) + [4 ** 9 - 2, 4 ** 9 - 1, 4 ** 9])
rho = lambda j: 2.0 ** (-math.log2(j + 1) ** 2 / 8)
tau = lambda a: -1 if bin(a).count("1") & 1 else 1


def chain(m, J):
    n, I, S = [], [], {}
    for j in range(m + 2):
        be = 2 ** (r_of(j) + 1)
        for t in range(2):
            if t == 0 and j > m:
                continue
            S[("DY"[t], j)] = (len(n), be)
            for a in range(be):
                n.append(2 * (s_of(j) + t * be + a) + 1)
                I.append(J(j, t, a, be))
        if j == m:
            n.append(2 * (s_of(j) + 2 * be) + 1)
            I.append(rho(j))
    return np.array(n, dtype=LD), np.array(I, dtype=LD), S


def freq3(n, I, idx):
    out = []
    pi3 = LD(mp.nstr(mp.pi ** 3, 25))
    for i in idx:
        d = (n - n[i]) * (n + n[i])
        d[i] = 1
        w = 1 / (d * d)
        w[i] = 0
        out.append((-6 * I[i] * np.sum(n * I * w) - 3 * n[i] * np.sum(I * I * w) + LD(9) / 16 * I[i] ** 2 / n[i] ** 3) / pi3)
    return np.array(out)


def sdv(n, I, S, key):
    b, be = S[key]
    f = freq3(n, I, range(b, b + be))
    return 2 * sum(tau(a) * f[a] for a in range(be)) / (LD(be) * LD(rho(key[1])))


th = [0.5]
for j in range(12):
    th.append(min(th[j], 2.0 ** (-j) - th[j]))
modes = {
    0: lambda j, t, a, be: 6 * rho(j) + 2 * tau(a) * 0.7 * (2.0 ** (-j) if t == 0 else th[j]),
    4: lambda j, t, a, be: 9 * rho(j) * (1 if tau(a) > 0 else 1e-9),
    5: lambda j, t, a, be: 9 * rho(j) * (1 if tau(a) < 0 else 1e-9),
    7: lambda j, t, a, be: 9 * rho(j) * (1 if a < be // 2 else 1e-9),
    8: lambda j, t, a, be: 9 * rho(j),
}
print("1. S.dV_3^(3)/(beta_j kappa^2 rho_j) for D_0, Y_0, D_1, ... (to be compared with the solver)")
for m, md in ((1, 0), (1, 4), (3, 4), (3, 5), (3, 7), (3, 8), (6, 8)):
    n, I, S = chain(m, modes[md])
    keys = [(c, j) for j in range(m + 2) for c in "DY" if (c, j) in S]
    print("   m=%d mode %d:" % (m, md), " ".join("%.4e" % float(sdv(n, I, S, k)) for k in keys))

print("2. the same for blocks with growing cells; E up to block j+2")
for j in (4093, 4094, 4095, 4096, 16383, 16384):
    for md in (8, 4, 5):
        n, I, S = chain(j + 2, modes[md])
        print("   j=%5d r=%d mode %d gaps %d: D_j %.3e  Y_j %.3e" % (j, r_of(j), md, len(n), float(sdv(n, I, S, ("D", j))), float(sdv(n, I, S, ("Y", j)))), flush=True)

print("3. Xi_j <= rho_j with the exact N = 2 s_j + 1, lambda_j up to 400")
worst = None
bad = []
for R in range(6, 201):
    for num in range(0, 64):
        j = 4 ** R - 1 + num * 3 * 4 ** R // 64
        r = r_of(j)
        assert r == R
        lam = mp.log(j + 1, 2)
        N = 2 * s_of(j) + 1
        x = mp.mpf(r * (r + 1)) / 2 + mp.log(mp.factorial(r + 1), 2) - (r + 1) * mp.log(N / (4 * lam) / 10, 2)
        d = (x + lam ** 2 / 8) / lam ** 2
        if x > -lam ** 2 / 8:
            bad.append(j)
        if worst is None or d > worst[0]:
            worst = (d, R, num, x, -lam ** 2 / 8)
print("   violations:", bad, "; largest (log2 Xi_j - log2 rho_j)/lambda_j^2 =", mp.nstr(worst[0], 6), "at r =", worst[1], "num =", worst[2])
for lam in (12, 20, 40, 46, 47, 60, 100, 200, 400):
    j = 2 ** lam - 1
    r = r_of(j)
    N = 2 * s_of(j) + 1
    x = mp.mpf(r * (r + 1)) / 2 + mp.log(mp.factorial(r + 1), 2) - (r + 1) * mp.log(N / mp.mpf(4 * lam) / 10, 2)
    print("   lambda_j=%4d r_j=%4d log2 Xi_j = %12s  -lambda^2/4 = %10s  log2 rho_j = %10s  log2 N^-3 = %s"
          % (lam, r, mp.nstr(x, 8), mp.nstr(-mp.mpf(lam) ** 2 / 4, 8), mp.nstr(-mp.mpf(lam) ** 2 / 8, 8), mp.nstr(-3 * mp.log(N, 2), 6)))
