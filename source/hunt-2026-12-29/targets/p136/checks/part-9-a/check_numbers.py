#!/usr/bin/env python3
"""Audit 1 of Part 9: tests of the numbers in 49.1, 49.2, 51.1 to 51.4 and of the monomials of (49.4) with blocks of DIFFERENT lengths.
Integer statements are tested with exact integers.  This is a check of the bookkeeping; it is not used as a proof."""
import math, random
from fractions import Fraction as Fr
import numpy as np

def rj(j): return max(5, ((j + 1).bit_length() - 1)//2)              # floor(floor(log2(j+1))/2) = floor(log2(j+1)/2)
def beta(j): return 2**(rj(j) + 1)
JM = 2_200_000
b = np.array([beta(j) for j in range(JM)], dtype=np.int64); L = 2*b + 1
s = np.concatenate([[0], np.cumsum(L)])                                # s[j] = sum_{i<j} L_i
j = np.arange(JM)
# --- (N1)
assert all(beta(x) == 64 for x in range(4095)) and beta(4095) == 128 and beta(2**14 - 2) == 128 and beta(2**14 - 1) == 256
assert np.all(b*b >= j + 1) and np.all(b*b <= 4096*(j + 1))
assert np.all(b % 64 == 0) and np.all((b//64)**2 <= j + 1)             # 1 <= c_j <= (j+1)^(1/2), exact
assert np.all(L[1:] <= 2*L[:-1])
assert np.all(s[:JM] >= 129*j) and np.all(s[:JM].astype(float) <= 129*j.astype(float)**1.5*(1 + 1e-12))
q = s[1:JM]/j[1:]; assert np.all(np.diff(q) >= -1e-9)                  # s_i/i does not decrease
print("(N1) ok for j <", JM, "; values of beta_j:", sorted(set(b.tolist())))
# --- (N2)
lam = np.log2(j + 1.0); lr = -lam**2/8                                 # log2 rho_j
assert np.all(lr >= -j - 1e-12) and np.all(np.diff(lr) < 0) and np.all(lam <= 2*np.sqrt(j) + 1e-12)
print("(N2) ok; min of (log2 rho_j + j) for j>=1:", (lr + j)[1:].min())
# --- (N3): the smallest admissible j' for each j
worst = -1
for J in list(range(1, 20000)) + list(range(20000, JM - 1, 997)):
    th = 1/(4*lam[J]); t = (1 - th)*s[J]
    jp = int(np.searchsorted(s[1:], t, side="right"))                  # smallest j' with s_{j'+1} > t
    assert s[jp + 1] > t and (jp == 0 or s[jp] <= t)
    worst = max(worst, lr[jp] - lr[J])
print("(N3) max of log2(rho_j'/rho_j) =", round(worst, 4), "<= 5/8")
assert worst <= 0.625

# --- (49.2), (49.3), exact
tau = lambda a: -1 if bin(a).count("1") & 1 else 1
n = lambda i: 2*i + 1
def D(x): return {n(int(s[x]) + a): 2*tau(a) for a in range(beta(x))}
def Y(x): return {n(int(s[x]) + beta(x) + a): 2*tau(a) for a in range(beta(x))}
def bm(x): return n(int(s[x]) + 2*beta(x))
prev_end = 0
for x in (0, 1, 2, 4093, 4094, 4095, 4096, 16382, 16383, 16384, 65535, 1048575, 1048576):
    dx, yx = D(x), Y(x)
    block = sorted(list(dx) + list(yx) + [bm(x)])
    assert block == [n(i) for i in range(int(s[x]), int(s[x + 1]))] and block[0] == 2*s[x] + 1 and block[-1] == 2*s[x + 1] - 1
    for v in (dx, yx):
        assert all(sum(c*m**k for m, c in v.items()) == 0 for k in range(rj(x) + 1)) and rj(x) >= 5
        assert sum(c*m**(rj(x) + 1) for m, c in v.items()) != 0
        assert sum(c*c for c in v.values()) == 4*beta(x) == 256*Fr(beta(x), 64)
assert sorted(Y(0)) == list(range(129, 256, 2)) and bm(0) == 257
print("(49.2),(49.3): blocks, vanishing moments up to exactly r_j, |D_j|^2 = |Y_j|^2 = 256 c_j ok, also for j with r_j = 6, 7, 8, 10; S(Y_0) = 129,131,...,255")

# --- the exponents of (49.4) and (35.4) at a change of the length (j = 4094 | 4095): exact sums, equal moduli
def comb(*t):
    r = {}
    for c, v in t:
        for m, x in v.items(): r[m] = r.get(m, 0) + c*x
    return {m: x for m, x in r.items() if x}
ind = lambda S, e: {m: e for m in S}
for x in (4094, 16382):
    D0, D1, Y0, Y1 = D(x), D(x + 1), Y(x), Y(x + 1)
    ks = {"D-2D'": comb((1, D0), (-2, D1)), "Y'": Y1, "Y'-Y": comb((1, Y1), (-1, Y0)), "Y'+Y-D": comb((1, Y1), (1, Y0), (-1, D0)),
          "2Y'-D": comb((2, Y1), (-1, D0)), "D-2Y": comb((1, D0), (-2, Y0))}
    for k in ks.values(): assert all(sum(c*m**r for m, c in k.items()) == 0 for r in range(6))      # in particular r = 0, 1, 3
    # modulus: exponent of I_n in |zeta^k| is |k_n|/2, plus the prefactors of (35.4)
    mod = lambda k, *pre: {m: Fr(abs(k.get(m, 0)), 2) + sum(p.get(m, 0) for p in pre) for m in set(k) | set().union(*[set(p) for p in pre] or [set()])}
    target = {**ind(D0, 1), **ind(Y0, 2), **ind(Y1, 2)}
    assert mod(ks["Y'-Y"], ind(D0, 1), ind(Y0, 1), ind(Y1, 1)) == target and mod(ks["Y'+Y-D"], ind(Y0, 1), ind(Y1, 1)) == target
    assert mod(ks["2Y'-D"], ind(Y0, 2)) == target and mod(ks["D-2Y"], ind(Y1, 2)) == target
    assert mod(ks["D-2D'"]) == {**ind(D0, 1), **ind(D1, 2)}
    # degrees in v and exponents of kappa in (51.4)
    bj, bn = beta(x), beta(x + 1)
    assert sum(mod(ks["D-2D'"]).values()) == bj + 2*bn and sum(target.values()) == 3*bj + 2*bn
print("exponents at the change of the length (j = 4094, 16382): sum k_n n^r = 0 for r <= 5; the four monomials of R_j have the same modulus; powers beta_j+2beta_{j+1}, 3beta_j+2beta_{j+1} ok")

# --- (43.6)/(35.5): Re-parts with random phases
random.seed(1)
for _ in range(1000):
    A, B = random.uniform(-9, 9), random.uniform(-9, 9)
    assert abs(math.cos(A) + math.cos(B) - .5*math.cos(A + B) - .5*math.cos(A - B) - 1 + (1 - math.cos(A))*(1 - math.cos(B))) < 1e-13
    # the phase of zeta^{2Y'-D} is A+B, that of zeta^{D-2Y} is A-B
    d, y, yp = [random.uniform(-9, 9) for _ in range(3)]; AA, BB = yp - y, yp + y - d
    assert abs(2*yp - d - (AA + BB)) < 1e-12 and abs(d - 2*y - (AA - BB)) < 1e-12
print("(35.5) and the phases ok")

# --- the vectors v_i, (D1)-(D3), with weights: |v_i|_{c*} in [1, 1.385] and |v_i - v_{i-1}|_{c*} <= K^{1/2} 2^{-m}
def theta(x, m):
    t = [x]
    for q_ in range(m + 1): t.append(min(t[-1], Fr(1, 2**q_) - t[-1]))
    return t
for m in (1, 2, 5, 9, 12):
    K = m + 2; N = 2**(m - 1)
    for cw in ([Fr(1)]*(m + 2), [Fr(1)] + [Fr(random.randint(1, 50), 1) for _ in range(m + 1)], [1 + Fr(q_, 3) for q_ in range(m + 2)]):
        old = None
        for i in range(N + 1):
            x = Fr(i, 2**m); th = theta(x, m); d = [Fr(1, 2**q_) for q_ in range(m + 1)]
            assert th[m + 1] == 0 and all(0 <= th[q_] <= Fr(1, 2**q_) for q_ in range(m + 1))
            for q_ in range(m + 1): assert th[q_ + 1] - th[q_] == 0 or th[q_ + 1] + th[q_] - d[q_] == 0
            n2 = sum(d[q_]**2/cw[q_] for q_ in range(m + 1)) + sum(th[q_]**2/cw[q_] for q_ in range(m + 2))
            assert 1 <= n2 <= Fr(23, 12) and n2 <= Fr(1385, 1000)**2
            assert all((2**m*z).denominator == 1 for z in d + th)
            if old: assert sum((th[q_] - old[q_])**2/cw[q_] for q_ in range(m + 2)) <= Fr(K, 4**m)
            old = th
        assert old[0] == Fr(1, 2)
print("(D1)-(D3) with weights ok (m = 1, 2, 5, 9, 12; three kinds of weights with c_0 = 1), (v_N)_{y_0} = 1/2")
