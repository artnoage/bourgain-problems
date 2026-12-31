#!/usr/bin/env python3
"""Audit of Part 9 (auditor 2): the number Xi_j, the inequality Xi_j <= rho_j, the conditions on j_1,
and the influence of low modes on a far vector S (Step 6 of Section 50), high precision."""
import mpmath as mp

mp.mp.dps = 50


def r_of(j):
    e = ((j + 1).bit_length() - 1) // 2
    return max(5, e)


def lam(j):
    return mp.log(j + 1, 2)


print("== conditions on j_1 (all are conditions on absolute numbers) ==")
# s_j exactly for j up to 2^22
J = 1 << 22
s = [0] * (J + 2)
for j in range(J + 1):
    s[j + 1] = s[j] + 2 * 2 ** (r_of(j) + 1) + 1


def conds(j, N):
    th = 1 / (4 * lam(j))
    be = 2 ** (r_of(j) + 1)
    return th * N >= 10, 2 * be <= mp.mpf("0.4") * th * N


bad1 = [j for j in range(1, 3000) if not conds(j, 2 * s[j] + 1)[0]]
bad2 = [j for j in range(1, 3000) if not conds(j, 2 * s[j] + 1)[1]]
print("theta N >= 10 fails (N = 2s_j+1) for j in", bad1, "; 2 beta_j <= 0.4 theta N fails for j in", bad2)


def log2Xi(r, thN):
    return mp.mpf(r * (r + 1)) / 2 + mp.log(mp.factorial(r + 1), 2) + (r + 1) * mp.log(10 / thN, 2)


print("== Xi_j against rho_j with the true N = 2 s_j + 1 ==")
last_bad = None
for j in list(range(1, 5000)) + [4 ** k - 2 + d for k in range(6, 12) for d in (0, 1, 2)]:
    if j > J:
        continue
    N = 2 * s[j] + 1
    thN = N / (4 * lam(j))
    if log2Xi(r_of(j), thN) > -lam(j) ** 2 / 8:
        last_bad = j
print("Xi_j <= rho_j fails only for j <=", last_bad)
for j in (5, 10, 20, 100, 1000, 4094, 4095, 16383, 65535, 4 ** 10 - 1, 4 ** 11 - 1):
    N = 2 * s[j] + 1
    thN = N / (4 * lam(j))
    print("  j=%8d r=%2d N=%11d theta N=%12.1f  log2 Xi_j = %9.2f   -lambda^2/4 = %8.2f   log2 rho_j = %8.2f"
          % (j, r_of(j), N, thN, log2Xi(r_of(j), thN), -lam(j) ** 2 / 4, -lam(j) ** 2 / 8))

print("== the chain of inequalities of the text (only N >= 258 j is used there) ==")
f = lambda x: x / 4 - mp.mpf(1) / 2 - 2 * mp.log(x, 2)
root = mp.findroot(f, 46)
print("lambda/4 >= 1/2 + 2 log2 lambda  <=>  lambda >=", mp.nstr(root, 8), "(derivative of the left minus right > 0 for lambda > 8/ln 2 =", mp.nstr(8 / mp.log(2), 5), ")")
print("so j_1 ~ 2^%.2f, 1/rho_{j_1} ~ 2^%.1f" % (root, root ** 2 / 8))
ok = True
for k in range(2 * 47 * 4, 2 * 400):
    la = mp.mpf(k) / 8 if k >= 47 * 8 else mp.mpf(47)
    for x in (la, la + mp.mpf("0.0625")):
        r = max(5, int(mp.floor(x / 2)))
        R = r + 1
        lj = mp.log(mp.mpf(2) ** x - 1, 2)  # log2 j
        a0 = log2Xi(r, 258 * mp.mpf(2) ** lj / (4 * x))
        a1 = mp.mpf(R * R) / 2 + R * mp.log(R, 2) + R * mp.log(x, 2) - R * x
        a2 = -R * (3 * x / 4 - mp.mpf(1) / 2 - 2 * mp.log(x, 2))
        a3 = -R * x / 2
        a4 = -x * x / 4
        ok = ok and a0 <= a1 <= a2 <= a3 <= a4
print("log2 Xi_j <= R^2/2 + R log2 R + R log2 la - R la <= -R(3la/4-1/2-2log2 la) <= -R la/2 <= -la^2/4 for sampled la in [47,100]:", ok)
# without the (1-theta) division, i.e. with a cut at N/2: rho_{j'}/rho_j for j' ~ j/2 is not bounded
for j in (10, 1000, 10 ** 6, 2 ** 47):
    print("  cut at N/2 (Part 8) would give rho_{j/2}/rho_j = 2^%.2f at j = %d" % ((lam(j) ** 2 - lam(j // 2) ** 2) / 8, j))
