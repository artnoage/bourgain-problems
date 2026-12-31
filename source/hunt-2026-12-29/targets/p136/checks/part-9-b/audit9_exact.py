#!/usr/bin/env python3
"""Audit of Part 9 (auditor 2): exact tests of 49.1, 49.2, (49.3), the monomials of P,
the numbers of 51.1-51.3 and the bracket of 51.5.
Integers and Fractions everywhere, except where a logarithm occurs: there mpmath with 60 digits is
used and the smallest margin is printed."""
from fractions import Fraction as Fr
from math import factorial
import mpmath as mp

mp.mp.dps = 60


def tau(a):
    return -1 if bin(a).count("1") & 1 else 1


def r_of(j):
    # floor(log2(j+1)/2) exactly: largest e with 4^e <= j+1
    e = ((j + 1).bit_length() - 1) // 2
    assert 4**e <= j + 1 < 4 ** (e + 1)
    return max(5, e)


JMAX = 1 << 17
r = [r_of(j) for j in range(JMAX + 3)]
beta = [2 ** (x + 1) for x in r]
L = [2 * b + 1 for b in beta]
s = [0]
for j in range(JMAX + 2):
    s.append(s[-1] + L[j])

print("== 49.1 ==")
assert all(r[j] == 5 and beta[j] == 64 and L[j] == 129 for j in range(4095)) and r[4095] == 6
print("r_j=5, beta_j=64, L_j=129, c_j=1 exactly for j<=4094; r_4095 =", r[4095], " L_4095 =", L[4095])
for j in range(JMAX + 1):
    assert j + 1 <= beta[j] ** 2 <= 64**2 * (j + 1)
    assert Fr(beta[j], 64) >= 1 and beta[j] ** 2 <= 64**2 * (j + 1)
    assert L[j + 1] <= 2 * L[j]
    assert 129 * j <= s[j] and s[j] ** 2 <= 129**2 * j**3
    if j >= 1:
        assert s[j] * (j + 1) <= s[j + 1] * j  # s_j/j nondecreasing, so s_i <= (i/j)s_j
        assert s[j + 2] <= 7 * s[j]
assert s[2] == 258
print("(N1) exact for j <= 2^17; also s_{j+2} <= 7 s_j (j>=1), s_2 = 258")

lam = [mp.log(j + 1, 2) for j in range(0, 70001)]
m2 = min((4 * j - lam[j] ** 2) / j for j in range(1, 70001))
print("(N2) min over 1<=j<=70000 of (4j-lambda_j^2)/j =", mp.nstr(m2, 6), "(>=0 needed; rho_j>=2^{-j/2})")

worst = (mp.mpf(0), None)
jp = 0
worst_all = []
for j in range(1, 70001):
    th = 1 / (4 * lam[j])
    bound = (1 - th) * s[j]
    # smallest j' with s_{j'+1} > (1-theta) s_j ; monotone in j
    while not (s[jp + 1] > bound):
        jp += 1
    # check minimality
    assert jp == 0 or not (s[jp] > bound)
    e = (lam[j] ** 2 - lam[jp] ** 2) / 8 if jp < j else mp.mpf(0)
    if e > worst[0]:
        worst = (e, (j, jp))
print("(N3) max over 1<=j<=70000 of log2(rho_j'/rho_j) =", mp.nstr(worst[0], 8), "at (j,j') =", worst[1],
      "; proved bound 5/8, needed 1")

print("== 49.2 ==")


def n_of(i):
    return 2 * i + 1


def D(j):
    return {n_of(s[j] + a): 2 * tau(a) for a in range(beta[j])}


def Y(j):
    return {n_of(s[j] + beta[j] + a): 2 * tau(a) for a in range(beta[j])}


def b(j):
    return n_of(s[j] + 2 * beta[j])


expect = 1
for j in range(6000):
    block = sorted(D(j)) + sorted(Y(j)) + [b(j)]
    assert block == list(range(expect, expect + 2 * L[j], 2)) and block[0] == 2 * s[j] + 1 and block[-1] == 2 * s[j + 1] - 1
    expect += 2 * L[j]
print("blocks 0..5999: consecutive, disjoint, cover all odd n; first 2s_j+1, last 2s_{j+1}-1 = b_j")
for j in [0, 1, 2, 17, 4094, 4095, 4096, 16382, 16383, 16384, 65534, 65535, 65536]:
    for S in (D(j), Y(j)):
        assert all(sum(n**k * c for n, c in S.items()) == 0 for k in range(r[j] + 1))
        assert sum(n ** (r[j] + 1) * c for n, c in S.items()) != 0
        assert sum(c * c for c in S.values()) == 4 * beta[j] == 256 * Fr(beta[j], 64)
print("(49.3) exact for j in {0,1,2,17,4094..4096,16382..16384,65534..65536}; the moment r_j+1 is not 0")


# monomials of the j-th term of P: exponents (z-exponent, zbar-exponent) for every mode
def add(u, v, cu=1, cv=1):
    w = {}
    for d, c in ((u, cu), (v, cv)):
        for n, x in d.items():
            w[n] = w.get(n, 0) + c * x
    return w


def monomials(j):
    d0, d1, y0, y1 = D(j), D(j + 1), Y(j), Y(j + 1)
    out = []
    k = add(d0, d1, 1, -2)
    out.append(("cos(d_j-2d_j+1)", k, {n: abs(x) for n, x in k.items()}))
    deg = {n: 2 for n in y1}
    deg[b(j)] = 2
    out.append(("I_b cos(y_j+1)", dict(y1), deg))
    base = {n: 2 for n in d0}
    base.update({n: 4 for n in y0})
    base.update({n: 4 for n in y1})
    A = add(y1, y0, 1, -1)
    B = add(add(y1, y0), d0, 1, -1)
    for name, k in (("A", A), ("B", B), ("A+B", add(A, B)), ("A-B", add(A, B, 1, -1))):
        out.append((name, k, base))
    return out


for j in (0, 4093, 4094, 4095, 16382):
    ms = monomials(j)
    for name, k, deg in ms:
        for n, x in k.items():
            assert abs(x) <= deg[n] and (deg[n] - x) % 2 == 0, (name, n)  # a monomial in z, zbar
        assert all(q in (2, 4) for q in deg.values())
        assert all(sum(n**q * x for n, x in k.items()) == 0 for q in range(6))
        assert sum(deg.values()) >= 2 * beta[j + 1] + 2 >= 130
        assert min(deg) >= 2 * s[j] + 1 and max(deg) <= 2 * s[j + 2] - 1
    print("j=%5d degrees of the 6 cosine terms (12 monomials): %s ; every mode 2 or 4 times; moments k=0..5 of all exponents are 0"
          % (j, [sum(d.values()) for _, _, d in ms]))

print("invariance of h_E: factors outside E of the monomials which are not supported in E")
for m in (1, 2, 3, 4094):
    E = set()
    for j in range(m + 1):
        E |= set(D(j))
    for j in range(m + 2):
        E |= set(Y(j))
    E.add(b(m))
    least = 10**9
    inside = []
    for j in ([0, 1, 2, 3, 4, 5, 6] if m < 10 else [m - 1, m, m + 1, m + 2]):
        for name, k, deg in monomials(j):
            o = sum(q for n, q in deg.items() if n not in E)
            if o == 0:
                inside.append((j, name))
            else:
                least = min(least, o)
    print("  m =", m, " least number of factors outside E:", least, "(>=2 needed); inside:", inside if m < 3 else len(inside))

print("== 51.1-51.3 ==")
for j in range(0, 70000):
    assert (3 * beta[j] + 2 * beta[j + 1]) ** 2 <= (5 * 64) ** 2 * (j + 2)
    assert (beta[j] + 2 * beta[j + 1]) ** 2 <= (3 * 64) ** 2 * (j + 2)
    assert beta[j + 1] + 1 <= 3 * beta[j + 1]
print("numbers of factors in U_j, W_j: <= 3 beta, 5 beta with beta >= 64(m+2)^{1/2}: exact")
print("K_c^15 = K^{15*5/4}: exponent", Fr(15 * 5, 4), "<= 20;  1536 =", 24 * 64, "; 8*64 =", 8 * 64)

print("== 51.5 ==")


def Nsum(S):
    return sum(n * n for n in S)


Q = 129**2 * 64
NY0, NY1 = Nsum(Y(0)), Nsum(Y(1))
ND = [Nsum(D(j)) for j in range(0, 200)]
ser = sum(Fr(ND[j], 4**j) for j in range(200))
assert all(ND[j] <= (2 * j + 1) ** 2 * Q for j in range(200))
for j in range(0, 60000, 7):
    top = beta[j] * (2 * s[j + 1]) ** 2
    assert top**2 <= (4300000) ** 2 * (j + 1) ** 7
print("Q =", Q, " N(Y_0) =", NY0, " N(Y_1) =", NY1, " N(Y_0)+N(Y_1) >= 14Q:", NY0 + NY1 >= 14 * Q)
print("sum 4^-j N(D_j), j<200 =", float(ser), " bound (164/27)Q =", float(Fr(164, 27) * Q))
br = Fr(6, 44) * (NY0 + NY1) - Fr(9, 44) * ser
print("limit bracket at Theta=4/3:", float(br), " (2/3)Q =", float(Fr(2, 3) * Q), " ok:", br >= Fr(2, 3) * Q)
assert Fr(84, 44) - Fr(9, 44) * Fr(164, 27) == Fr(2, 3)
assert Fr(1, 4) / (Fr(4, 3) + Fr(1, 2)) == Fr(6, 44)
assert Fr(3, 4) - 1 / (Fr(4, 3) + Fr(1, 2)) == Fr(9, 44)
print("160*9*(2Q/3-1) - 1000Q =", 160 * 9 * (Fr(2, 3) * Q - 1) - 1000 * Q, "(with pi^2 replaced by 9!)")
print("160*pi^2*(2Q/3-1)/Q =", mp.nstr(160 * mp.pi**2 * (mp.mpf(2) * Q / 3 - 1) / Q, 8), ">= 1000")
# N(D_j) <= beta_j (2 s_{j+1})^2 <= 64*(2*129)^2 (j+1)^{7/2}
print("constant in N(D_j) <= C (j+1)^{7/2}:", 64 * (2 * 129) ** 2)
# blocks >= 4095: sum_{j>=4095} 4^-j 10^7 (j+1)^{7/2} <= sum 4^-j 10^7 4^{j/2}
print("log2 of the bound for the blocks j>=4095:", mp.nstr(mp.log(mp.mpf(10) ** 7 * mp.nsum(lambda q: mp.mpf(4) ** (-(4095 + q)) * (4096 + q) ** 3.5, [0, 200]), 2), 8))
print("(j+1)^{7/2} <= 2^j for j >= 4095:", all((j + 1) ** 7 <= 4**j for j in range(4095, 4200)))
# Theta
print("Theta: 4/3 - Theta <= sum_{j>=4095}4^-j = (4/3)4^-4095 <= 4^-4000:", Fr(4, 3) * Fr(1, 4**4095) <= Fr(1, 4**4000))
# theta_j(1/2) = 1/2, 1/2, 0, 0
t = Fr(1, 2)
th = [t]
for j in range(12):
    t = min(t, Fr(1, 2**j) - t)
    th.append(t)
print("y-components of v_N:", [str(x) for x in th[:6]])
print("(ii): S(Y_0) = {%d,...,%d}, |S(Y_0)| = %d, change >= 2*(0.70*0.5-0.02-0.02) = %.2f" % (min(Y(0)), max(Y(0)), len(Y(0)), 2 * (0.35 - 0.04)))
print("b_m <= 258 K^{3/2}: ", all(b(m) ** 2 <= 258**2 * (m + 2) ** 3 for m in range(1, 60000)))
print("J_n <= (6+2*1.04) rho_j = 8.08 rho_j <= 9 rho_j")
