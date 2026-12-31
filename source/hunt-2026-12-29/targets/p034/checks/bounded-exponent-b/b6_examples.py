"""Point (f): Theorem 3 of [M] with its literal constants on examples (N=2 unless said otherwise; logarithms in floating point, all margins are large)."""
import math
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 60
L2 = math.log(2)


def constants(N, Om, rho):
    H = 32 * Om * math.log(N) / rho
    r = math.ceil(8 * H / rho)
    c = rho / (16 * math.e * r * N)
    return H, r, c, H / (2 * c)


def logcosh(x):
    return abs(x) + math.log1p(math.exp(-2 * abs(x))) - L2


def F_two_level(s, m, q):
    """A={x_i+v} in F_2^{m+q}:  F = log(1-2^-q + 2^-q cosh(s(1+q/m)log 2)^m)"""
    e = m * logcosh(s * (1 + q / m) * L2) - q * L2
    # log(1 - 2^-q + e^e)
    a = math.log1p(-2.0 ** -q)
    M = max(a, e)
    return M + math.log(math.exp(a - M) + math.exp(e - M))


s0 = 1 / (64 * L2)
print("N=2: s_0 =", s0, " largest possible rho =", s0, " smallest possible K =", 1 / s0)
print("\n1. two levels, cosets x_i+V, |V|=2^q")
for m, q in ((10 ** 5, 13), (10 ** 6, 13), (10 ** 6, 60), (10 ** 7, 60), (10 ** 9, 60), (10 ** 9, 100)):
    d = (m + q) * L2
    K = m * 2.0 ** q / d
    F = F_two_level(s0, m, q)
    rho = F / d
    if rho * K < 1:
        print(f"  m={m:.0e} q={q}: F={F:.4g} rho={rho:.3g} K={K:.4g}: K>=1/rho fails")
        continue
    H, r, c, C = constants(2, 1, rho)
    # conclusion with a subspace V' of V of dimension q' (cosets x_i+V', i<=m): need 2^q' >= cK and q' log 2 <= C m
    qq = max(0, math.ceil(math.log2(c * K)))
    print(f"  m={m:.0e} q={q}: F={F:.4g} rho={rho:.3g} K={K:.4g} c={c:.3g} cK={c*K:.3g} C={C:.3g}; conclusion true with a subspace of dimension {qq} <= q: {qq <= q and qq*L2 <= C*m}")
print("\n2. random subset of F_2^n with Kn log 2 elements:  E exp F <= 2^-n e^{s d} + e^{s^2 d/(2K)}")
for n in (1000, 10 ** 5):
    for K in (44.4, 100, 1000):
        d = n * L2
        bound = max(-d + s0 * d, s0 ** 2 * d / (2 * K)) + L2
        print(f"  n={n} K={K}: log E exp F <= {bound:.4g}; rho d with rho=1/K: {d/K:.4g}")
print("\n3. nonzero elements of a group of order Q")
for lq in (6, 20, 100, 1000):
    d = lq * L2
    K = (2.0 ** lq - 1) / d
    F = math.log(2.0 ** -lq * math.exp(s0 * d) + (1 - 2.0 ** -lq) * math.exp(-s0 / K))
    print(f"  Q=2^{lq}: F/d={F/d:.3g}, 1/K={1/K:.3g}")
print("\n4. constants depend on N and rho only:")
for N, Om in ((2, 1), (3, 1), (4, 2), (6, 2), (8, 3), (12, 3)):
    s = 1 / (64 * Om * math.log(N))
    rho = s / 2
    print("  N=%d Omega=%d s_0=%.5f rho=%.5f  H=%.3g r=%.3g c=%.3g C=%.3g;  4s_0=%.4f<1,  32 log N=%.2f > 4/3" % ((N, Om, s, rho) + constants(N, Om, rho) + (4 * s, 32 * math.log(N))))
