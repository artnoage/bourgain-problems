"""Item (e): the measure estimate for explicit resonant k (k.n^2=0, |k|=6 or 8), step by step.

Exact rational arithmetic for everything algebraic; floats only for exp() in the last comparison and for the Monte-Carlo cross check.
"""
from fractions import Fraction as F
import math
import random

THETA = F(1, 100)


def ell(i, lam0):
    return F(101, 100) ** max(i, 0) * lam0


def B(i):
    return 2200 * (i + 1) * (i + 2)


def in_K(k, lam, i, lam0):
    """membership in K_i (i>=0); lam: dict mode -> lambda_n"""
    l1, l0 = ell(i + 1, lam0), ell(i, lam0)
    c1 = sum(abs(v) for n, v in k.items() if lam[n] >= l1) <= 5
    c2 = sum(abs(v) for n, v in k.items() if lam[n] >= F(11, 2) * l1) <= 3
    c3 = sum(abs(v) * min(lam[n], F(11, 2) * l0) for n, v in k.items()) <= B(i) * l0
    return c1, c2, c3


def phi(x):
    return min(F(2, 5) * x, F(11, 30) + x / 30, F(11, 20))


def eta(i, lam, lam0):
    s = F(1, 10 ** 5) * (2 - F(1, i + 1))
    l = ell(i, lam0)
    return l * phi(lam / l) + s * min(lam, F(11, 2) * l)


def report(name, k, lam0, lam):
    assert sum(k.values()) == 0 and sum(n * v for n, v in k.items()) == 0 and sum(n * n * v for n, v in k.items()) == 0
    size = sum(abs(v) for v in k.values())
    first = None
    for i in range(0, 2000):
        c = in_K(k, lam, i, lam0)
        if all(c):
            first = i
            break
        inc = sum(abs(v) * (eta(i + 1, lam[n], lam0) - eta(i, lam[n], lam0)) for n, v in k.items())
        assert inc >= F(22, 10) * (ell(i + 1, lam0) - ell(i, lam0)), (name, i)  # Lemma 4.1 for the steps before
    i = first
    l1 = ell(i + 1, lam0)
    low = {n: v for n, v in k.items() if lam[n] < l1}
    s = sum(low.values())
    e = dict(low)
    if s != 0:
        n0 = 1
        while n0 in k:
            n0 += 1
        assert lam0 + 0 < l1
        e[n0] = e.get(n0, 0) - s
    ke = sum(k.get(n, 0) * v for n, v in e.items())
    assert ke == sum(v * v for v in low.values()) and sum(e.values()) == 0
    # size of the monomial at step i in units of l_i:  sum |k_n| 2 eta_i(n) / l_i
    w = sum(abs(v) * 2 * eta(i, lam[n], lam0) for n, v in k.items()) / ell(i, lam0)
    lam_e = max(lam[n] for n in e if n in lam)
    # P <= diam * sup density: exponents in units of l_i
    expo = -F(206, 100) * ell(i, lam0) + 2 * lam_e
    print(f"{name}: |k|={size}, first i with k in K_i: i={i}, l_i={float(ell(i, lam0)):.4f}, k_low={low}, e={e}, k.e={ke}, "
          f"weight/l_i={float(w):.4f} (>=4.4: {w >= F(44, 10)}), exponent -2.06 l_i+2 lam_max(e)={float(expo):.2f} "
          f"(<= -0.04 l_i: {expo <= -F(4, 100) * ell(i, lam0)})")
    return i


def lam_float(n, lam0):
    return lam0 + (F(abs(n) ** float(THETA)).limit_denominator(10 ** 12) if n else 0)


print("=== explicit k, lambda_0=1000, theta=1/100 (membership, weights, exponents)")
L0 = 1000
tests = {
    "2e_-1+e_2-2e_1-e_-2": {-1: 2, 2: 1, 1: -2, -2: -1},
    "e_0+2e_3-2e_1-e_4": {0: 1, 3: 2, 1: -2, 4: -1},
    "2e_2+e_-1-2e_0-e_3": {2: 2, -1: 1, 0: -2, 3: -1},
    "e_0+e_4+e_5-e_1-e_2-e_6": {0: 1, 4: 1, 5: 1, 1: -1, 2: -1, 6: -1},
    "3e_0+e_2-3e_1-e_-1 (|k|=8)": {0: 3, 2: 1, 1: -3, -1: -1},
}
for name, k in tests.items():
    if sum(n * n * v for n, v in k.items()) != 0:
        print(name, ": k.n^2 =", sum(n * n * v for n, v in k.items()), "(not resonant, skipped)")
        continue
    report(name, k, L0, {n: lam_float(n, L0) for n in k})

print("=== same k scaled to high modes: lambda_m prescribed (m=(lambda_m-lambda_0)^100), lambda_{2m}=lambda_0+2^theta (lambda_m-lambda_0)")
two = F(2 ** 0.01).limit_denominator(10 ** 12)
for lm in (1009, 1011, 1050, 1500, 4000, 9000):
    x = F(lm - L0)
    m = 1  # labels only: n -> n*m with m huge
    k = {-1: 2, 2: 1, 1: -2, -2: -1}
    report(f"2e_-m+e_2m-2e_m-e_-2m, lambda_m={lm}", k, L0, {1: L0 + x, -1: L0 + x, 2: L0 + two * x, -2: L0 + two * x})

print("=== exact law: X=k.I=2(I_-m-I_m)+(I_2m-I_-2m), density at 0 is 1/(2(2a_m+a_2m)); Monte-Carlo with a_m=1, a_2m=r")
random.seed(5)
for r in (1.0, 0.5, 0.01):
    n, h, c = 400000, 0.02, 0
    for _ in range(n):
        X = 2 * (random.expovariate(1) - random.expovariate(1)) + r * (random.expovariate(1) - random.expovariate(1))
        c += abs(X) < h
    print(f"  a_2m/a_m={r}: MC density {c / n / (2 * h):.4f} +- {math.sqrt(c) / n / (2 * h):.4f}, exact {1 / (2 * (2 + r)):.4f}, bound 1/(4a_m)=0.25")
