#!/usr/bin/env python3
"""Step 6 of Section 50 for growing cells (r_j = 5,...,8), 80 digits.
Open gaps: the blocks 0,1 (258 modes) with actions 9 kappa rho_j; the modes of S = D_j are closed gaps, so
S.dV_3 = 16 sum_a tau_a (G o psi)(pi N + 2 pi a), exactly.  Data of the low gaps from low.txt (dump_low.cpp)."""
import subprocess
import sys
import mpmath as mp

mp.mp.dps = 80
subprocess.run("./dump_low 2 1e-3 > low.txt", shell=True, check=True)
rows = [[mp.mpf(x) for x in l.split()] for l in open("low.txt")]
S2 = [r[0] ** 2 for r in rows]
Wq = [r[1] for r in rows]
Wg = [r[2] for r in rows]
kappa = mp.mpf("1e-3")


def q(z):  # sum w (1/(s-z) + 1/(-s-z)) = sum w 2 z/(s^2-z^2)
    z2 = z * z
    return 2 * z * mp.fsum(w / (s2 - z2) for w, s2 in zip(Wq, S2))


def G(z):
    z2 = z * z
    return 2 * z * mp.fsum(w / (s2 - z2) for w, s2 in zip(Wg, S2))


def psi(x):
    z = x
    for _ in range(60):
        y = x - q(z)
        if abs(y - z) < mp.mpf(10) ** (-75) * abs(x):
            return y
        z = y
    raise RuntimeError


def r_of(j):
    e = ((j + 1).bit_length() - 1) // 2
    return max(5, e)


s = [0]
for j in range(65536):
    s.append(s[-1] + 2 * 2 ** (r_of(j) + 1) + 1)
tau = lambda a: -1 if bin(a).count("1") & 1 else 1
for j in (24, 100, 1000, 4094, 4095, 16383, 65535):
    r = r_of(j)
    be = 2 ** (r + 1)
    N = 2 * s[j] + 1
    lam = mp.log(j + 1, 2)
    thN = N / (4 * lam)
    S = 16 * mp.fsum(tau(a) * G(psi(mp.pi * (N + 2 * a))) for a in range(be))
    # derivative form: G ~ -A/z for large z, A = 2 sum Wg: 16*A*(r+1)!*2^{r(r+1)/2}(2 pi)^{r+1}/(pi N')^{r+2}
    A = 2 * mp.fsum(Wg)
    A3 = 2 * mp.fsum(w * s2 for w, s2 in zip(Wg, S2))
    Xi = mp.mpf(2) ** (r * (r + 1) // 2) * mp.factorial(r + 1) * (10 / thN) ** (r + 1)
    # sup of |G_<| over D' o psi: on the disc |z-pi N| <= 0.7 pi th N, |G| <= sum |Wg| 2|z|/dist^2 ; take the boundary numerically
    R = mp.mpf("0.7") * mp.pi * thN
    sup = max(abs(G(mp.pi * N + R * mp.expjpi(mp.mpf(k) / 12))) for k in range(24))
    rho = mp.mpf(2) ** (-lam ** 2 / 8)
    print("j=%6d r=%d beta=%4d N=%9d: S.dV_3 = %s | bound 16 sup|G| Xi_j = %s | quotient %s | S.dV_3/(beta kappa^(3/2) rho_j) = %s | Xi_j/rho_j = %s"
          % (j, r, be, N, mp.nstr(S, 6), mp.nstr(16 * sup * Xi, 4), mp.nstr(abs(S) / (16 * sup * Xi), 3),
             mp.nstr(abs(S) / (be * kappa ** 1.5 * rho), 3), mp.nstr(Xi / rho, 3)))
    sys.stdout.flush()
print("sum of the weights of Gamma (first moment, should be tiny compared with the third):", mp.nstr(A, 5), mp.nstr(A3, 5))
