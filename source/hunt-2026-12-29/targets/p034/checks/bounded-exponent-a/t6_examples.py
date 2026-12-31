# Exact examples for Theorem 2 (closed formulas for F_A, high precision).
# Trivial bounds: N_delta(A) >= min(delta, 1/2) for every nonempty A (measure (1 + 2 delta Re a)dx, or (1 + delta a)dx if 2a = 0);
# N_delta(A) <= S(A) delta; N_delta(A) <= 1.  So Theorem 2 says something new only if kappa/16 > delta.
import itertools
from mpmath import mp, mpf, log, exp, cosh, cos, pi, besseli, sqrt, log1p, expm1

mp.dps = 60


def L(delta, N):
    return 1 + 4 * mpf(delta) ** -4 * log(N)


def logsum(terms):
    m = max(t[1] for t in terms)
    return m + log(sum(c * exp(e - m) for c, e in terms))


print('0. closed formulas against direct summation')
def F_direct(orders, A, s):
    G = list(itertools.product(*[range(n) for n in orders]))
    d = log(len(G))
    K = len(A) / d
    tot = mpf(0)
    for x in G:
        X = sum(cos(2 * pi * sum(mpf(a * b) / n for a, b, n in zip(al, x, orders))) for al in A) / K
        tot += exp(s * X)
    return log(tot / len(G))

def F_basis(N, n, s):
    return n * log(sum(exp(s * log(N) * cos(2 * pi * j / N)) for j in range(N)) / N)

def F_all(m, s):
    # relative accuracy also when F_A is as small as exp(-L_delta): no cancellation against 1
    d = log(m)
    return log1p(expm1(s * d) / m + (1 - mpf(1) / m) * expm1(-s * d / (m - 1)))

def F_mixed(n, k, s):       # e_{k+1},...,e_n and all nonzero elements of the span H of e_1,...,e_k in F_2^n
    K = (n - k + mpf(2) ** k - 1) / (n * log(2))
    return (n - k) * log(cosh(s / K)) + logsum([(mpf(2) ** -k, s * (mpf(2) ** k - 1) / K), (1 - mpf(2) ** -k, -s / K)])

unit = lambda n: [tuple(int(i == j) for j in range(n)) for i in range(n)]
s = mpf('0.7')
print('  basis Z_3^3   ', abs(F_direct((3, 3, 3), unit(3), s) - F_basis(3, 3, s)) < mpf(10) ** -50)
nz = lambda o: [a for a in itertools.product(*[range(n) for n in o]) if any(a)]
print('  all, Z_4 x Z_2', abs(F_direct((4, 2), nz((4, 2)), s) - F_all(8, s)) < mpf(10) ** -50)
mix = [a for a in nz((2,) * 5) if a[2:] == (0, 0, 0)] + unit(5)[2:]
print('  mixed n=5,k=2 ', abs(F_direct((2,) * 5, mix, s) - F_mixed(5, 2, s)) < mpf(10) ** -50)

print('1. A = basis of (Z/N)^n: K = 1/log N. Largest kappa^2 with F_A(3k^2) <= k^2 e^{-L} d (independent of n);')
print('   true value: min(delta,1/2) <= N_delta(A) <= (pi/2) delta')
for N in (2, 3, 4, 12):
    for delta in ('0.9', '0.5', '0.2', '0.1'):
        h = lambda k2: F_basis(N, 1, 3 * k2) - k2 * exp(-L(delta, N)) * log(N)
        lo, hi = mpf(10) ** -30000, mpf(1)
        if h(hi) <= 0:
            k2 = hi
        else:                                   # h < 0 near 0, F convex: one change of sign; bisection in log scale
            a, b = log(lo), log(hi)
            mp.dps = 60
            # for small k2 use the expansion F(s) = s^2 log(N)^2 <cos^2>/2, <cos^2> = 1 (N = 2) or 1/2
            c2 = 1 if N == 2 else mpf(1) / 2
            k2 = 2 * exp(-L(delta, N)) / (9 * log(N) * c2)
        print(f'   N={N:2d} delta={delta}: kappa_max/16 ~ {mp.nstr(sqrt(k2)/16, 5):>14}   (pi/2) delta = {mp.nstr(pi/2*mpf(delta), 4)}')

print('2. A = all nonzero elements of a group with m = N^n elements: hypothesis at kappa = 1/2 and 0.55; N_delta(A) -> 1')
for N in (2, 3):
    for delta in ('0.01', '0.02', '0.03', '0.1', '0.5'):
        for kap in ('0.5', '0.55'):
            kap = mpf(kap)
            def ok(n):
                d = n * log(N)
                Fv = F_all(mpf(N) ** n, 3 * kap ** 2)
                assert Fv > 0
                return Fv <= kap ** 2 * exp(-L(delta, N)) * d
            a, b = 1, 1
            while not ok(b):
                b *= 2
            while b - a > 1:
                c = (a + b) // 2
                a, b = (a, c) if ok(c) else (c, b)
            lead = (L(delta, N) - log(kap ** 2 * b * log(N))) / ((1 - 3 * kap ** 2) * log(N))
            assert ok(b) and not ok(b - 1) and abs(lead - b) <= 2
            print(f'   N={N} delta={delta} kappa={mp.nstr(kap,3)}: hypothesis holds from n = {b} (leading order {mp.nstr(lead,8)})'
                  f'; claim N_delta >= {mp.nstr(kap/16,3)}, trivial lower bound {mp.nstr(min(mpf(delta), mpf(1)/2),3)}')

print('3. every A: F_A(s) >= |A| log I_0(s/K) (nonnegative coefficients), so the hypothesis forces K >= (9 log2/4) kappa^2 e^L')
import random
random.seed(1)
bad = 0
for orders in ((2, 2, 2, 2), (3, 3), (4, 2), (6,), (5,), (8,)):
    for _ in range(25):
        A = random.sample(nz(orders), random.randint(1, len(nz(orders))))
        s = mpf(random.choice(['0.3', '1', '3']))
        m = 1
        for o in orders:
            m *= o
        K = len(A) / log(m)
        bad += F_direct(orders, A, s) < len(A) * log(besseli(0, s / K)) - mpf(10) ** -40
print('   violations of F_A(s) >= |A| log I_0(s/K):', bad)

print('4. quasi-independent plus others: e_{k+1..n} and H minus 0, dim H = k, in F_2^n; kappa^2 = 0.02, delta = 0.9')
for n, k in ((100, 5), (100, 10), (100, 15), (100, 20), (400, 20), (1000, 20)):
    kap2 = mpf('0.02')
    K = (n - k + mpf(2) ** k - 1) / (n * log(2))
    lhs, rhs = F_mixed(n, k, 3 * kap2), kap2 * exp(-L('0.9', 2)) * n * log(2)
    lowH = 3 * kap2 * (mpf(2) ** k - 1) / K - k * log(2)
    print(f'   n={n:5d} k={k:3d} K={mp.nstr(K,5):>9}: F_A(3k^2) = {mp.nstr(lhs,5):>12}, bound {mp.nstr(rhs,5):>10}, hypothesis {"holds" if lhs <= rhs else "fails"}'
          f'; necessary K >= {mp.nstr(9*log(2)/4*kap2*exp(L("0.9",2)),4)}; F >= s|A n H|/K - log|H| = {mp.nstr(lowH,4)}')
