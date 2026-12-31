"""Test D: small exact facts used in Section 6 of hexagon:2612.12324v1.
D1 |Gamma_P(a/q)| <= C q^{-c}, c = 1/(8(d-1)), all reduced a/q with q <= Q (floating point)
D2 integrality of P(D(m-1)+r) for integer-valued P (exact)
D3 separation and cutoffs: at most one centre of order in [R,2R) is active (exact)
D4 step 11: the sums int W_D and sum_D W_D (numerical constants)
D5 set versus sequence: counting distinct values up to X (exact)
"""
import numpy as np
from fractions import Fraction as Fr
from math import gcd, comb

def D1():
    polys = {'n^2': (lambda n, q: n * n % q, 2), 'n^3': (lambda n, q: n ** 3 % q, 3), 'n^3+n': (lambda n, q: (n ** 3 + n) % q, 3),
             '2n^4-n^2': (lambda n, q: (2 * n ** 4 - n * n) % q, 4), '6n^2+3n': (lambda n, q: (6 * n * n + 3 * n) % q, 2),
             'n^5+5n': (lambda n, q: (n ** 5 + 5 * n) % q, 5)}
    for name, (P, d) in polys.items():
        c = 1 / (8 * (d - 1)); worst = (0, 0); worst2 = (0, 0)
        for q in range(2, 700):
            cnt = np.bincount([P(n, q) for n in range(q)], minlength=q)
            g = np.abs(np.fft.fft(cnt)) / q
            m = max(g[a] for a in range(1, q) if gcd(a, q) == 1)
            worst = max(worst, (m * q ** c, q)); worst2 = max(worst2, (m * q ** (1 / d), q))
        print('D1 %-9s max |Gamma| q^c = %.3f at q=%d ;  max |Gamma| q^(1/d) = %.3f at q=%d' % (name, *worst, *worst2))

def D2():
    # integer-valued polynomials in the binomial basis, exact coefficients
    def expand(bc):                                  # sum bc_j binom(t,j) -> coefficients in t
        out = [Fr(0)] * len(bc)
        for j, b in enumerate(bc):
            pol = [Fr(1)]
            for i in range(j):
                pol = [(pol[s - 1] if s else 0) - i * (pol[s] if s < len(pol) else 0) for s in range(len(pol) + 1)]
            f = 1
            for i in range(2, j + 1): f *= i
            for s, x in enumerate(pol): out[s] += Fr(b) * x / f
        return out
    rng = np.random.default_rng(1); bad = tests = 0
    for _ in range(400):
        bc = [int(v) for v in rng.integers(-9, 10, size=int(rng.integers(2, 7)))]
        c = expand(bc); D = 1
        for x in c: D = D * x.denominator // gcd(D, x.denominator)
        for r in range(1, D + 1):
            s = r - D
            for i in range(len(c)):
                v = sum(c[j] * comb(j, i) * Fr(D) ** i * Fr(s) ** (j - i) for j in range(i, len(c)))
                tests += 1; bad += (v.denominator != 1)
    print('D2 coefficients tested', tests, 'non-integral', bad)

def D3():
    ok = True
    for R in (1, 2, 4, 8, 16, 32):
        fr = sorted({Fr(a, q) for q in range(R, 2 * R) for a in range(q) if gcd(a, q) == 1 or q == 1})
        gap = min([b - a for a, b in zip(fr, fr[1:])] + [1 - fr[-1] + fr[0]])
        ok &= gap > 2 * Fr(1, 100 * R * R)
        print('D3 R=%d centres %d min gap*R^2=%.3f, support diameter*R^2=0.02' % (R, len(fr), float(gap) * R * R))
    print('D3 disjoint supports:', ok)

def D4():
    for L in (256, 1024, 4096):
        for R in (1, 2, 4, 8):
            cen = [a / q for q in range(R, 2 * R) for a in range(q) if gcd(a, q) == 1 or q == 1]
            xi = (np.arange(16 * L) + .5) / (16 * L)
            dist = lambda v: np.abs(v - np.round(v))
            W0 = sum((1 + L * dist(xi - e)) ** -3.0 for e in cen)
            xs = np.random.default_rng(0).random(40)
            tot = max(sum(((1 + L * dist(x + (np.arange(L) + .5) / L - e)) ** -3.0).sum() for e in cen) for x in xs)
            print('D4 L=%d R=%d  int W_D * L/R^2=%.3f   sup_xi sum_D W_D /R^2=%.3f' % (L, R, W0.mean() * L / R ** 2, tot / R ** 2))

def D5():
    P = lambda n: n * n - 6 * n + 4                  # not injective at the start, some values negative
    for X in (100, 10 ** 4, 10 ** 6):
        N = max(n for n in range(1, 3000) if P(n) <= X)
        vals = {P(n) for n in range(1, N + 1) if P(n) > 0}
        print('D5 X=%d  N=%d  distinct positive values=%d  difference=%d' % (X, N, len(vals), N - len(vals)))

if __name__ == '__main__':
    D1(); D2(); D3(); D4(); D5()
