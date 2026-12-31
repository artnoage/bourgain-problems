#!/usr/bin/env python3
"""Cheap exact tests of Lemma 8, Lemma 11, (5.2), (5.3), Lemma 7(a) (norms of kernels), Prop. 4(b)."""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb
import numpy as np

random.seed(1)

def test_lemma8():
    # Gamma = Z^r, Gamma_+ = {l_i >= 0}; random linear forms; random monotone sequences
    worst = 0
    for trial in range(400):
        r = random.choice([1, 2, 3]); D = random.choice([0, 1, 2, 3])
        forms = [[random.randint(-3, 3) for _ in range(r)] for _ in range(D)]
        m = random.randint(1, 7)
        # look for a sequence in Gamma_+ that is monotone for each form
        for _ in range(3000):
            seq = [tuple(random.randint(-4, 6) for _ in range(r)) for _ in range(m)]
            vals = [[sum(f[k]*a[k] for k in range(r)) for a in seq] for f in forms]
            if any(min(v) < 0 for v in vals): continue
            if all(all(v[j] <= v[j+1] for j in range(m-1)) or all(v[j] >= v[j+1] for j in range(m-1)) for v in vals):
                break
        else:
            continue
        # formula of Lemma 8, exact integer coefficients of c^s
        def add(d, key, s, val):
            d[(key, s)] = d.get((key, s), 0) + val
        F = {}
        for s in range(1, m+1, 2):
            for J in itertools.combinations(range(m), s):
                key = tuple(sum((-1)**i*seq[j][k] for i, j in enumerate(J)) for k in range(r))
                assert all(sum(f[k]*key[k] for k in range(r)) >= 0 for f in forms), "alternating sum outside Gamma_+"
                add(F, key, s, (-1)**((s-1)//2))
        # recursion
        f = {}; g = {((0,)*r, 0): 1}
        for a in seq:
            nf = dict(f); ng = dict(g)
            for (k, s), v in g.items(): add(nf, tuple(x+y for x, y in zip(k, a)), s+1, v)
            for (k, s), v in f.items(): add(ng, tuple(x-y for x, y in zip(k, a)), s+1, -v)
            f, g = nf, ng
        clean = lambda d: {k: v for k, v in d.items() if v}
        assert clean(f) == clean(F), "recursion differs from formula"
        # sup norm
        c = random.uniform(0.1, 1.5)
        X = np.random.rand(4000, r)*2*np.pi
        val = np.zeros(4000, complex)
        for (k, s), v in F.items(): val += v*c**s*np.exp(1j*(X@np.array(k)))
        worst = max(worst, np.abs(val).max()/(1+c*c)**(m/2))
    print("Lemma 8: exact identity ok, frequencies in Gamma_+ ok, max |f|/(1+c^2)^(m/2) =", round(worst, 6))

def test_lemma11():
    for p in range(-6, 7):
        r = Fr(2)**(p-1); c = 3*r
        D = lambda rho, x: max(Fr(0), 1-abs(x)/rho)
        h = lambda x: 2*D(2*r, x-c)-D(r, x-c)
        for i in range(-400, 1200):
            x = Fr(i, 100)*r
            v = h(x)
            assert 0 <= v <= 1
            if 2*r <= x <= 4*r: assert v == 1
            if x <= r or x >= 5*r: assert v == 0
    print("Lemma 11: h_I ok (exact)")

def polypow(A, n):
    c = [1]
    for _ in range(n):
        d = [0]*(len(c)+2*A)
        for i, x in enumerate(c):
            for j in range(2*A+1): d[i+j] += x
        c = d
    return c

def test_52_53():
    for m in range(1, 5):
        cm = Fr(math.factorial(m-1), math.factorial(2*m-1)); Cm = Fr((4*m)**m)
        mn = None; mx = Fr(0); mi = Fr(0)
        for A in range(0, 16):
            coef = polypow(A, 2*m)
            psi = [Fr(coef[k], comb(k+m-1, m-1)*(A+1)**m) for k in range(len(coef))]
            for k in range(A, 2*A+1): mn = psi[k] if mn is None else min(mn, psi[k])
            mx = max(mx, max(psi))
            d = polypow(A, m)
            assert all(d[k] <= comb(k+m-1, m-1) for k in range(len(d)))
            I = sum(Fr(d[k]**2, comb(k+m-1, m-1)) for k in range(len(d)))/Fr((A+1)**m)
            mi = max(mi, I)
        assert mn >= cm and mx <= Cm and mi <= Fr((2*m)**m)
        print(f"m={m}: min psi on [A,2A] = {float(mn):.4f} >= c_m = {float(cm):.4f}; max psi = {float(mx):.3f} <= {float(Cm):.0f}; "
              f"int |h| = {float(mi):.3f} <= (2m)^m = {(2*m)**m}")

def test_moments():
    # int |<z,zeta>|^{2k} dsigma_m = 1/C(k+m-1,m-1): |zeta_1|^2 has the Beta(1,m-1) law
    for m in range(2, 6):
        for k in range(0, 12):
            # E t^k for Beta(1,m-1) = Gamma(1+k)Gamma(m)/(Gamma(1)Gamma(m+k)) exact
            e = Fr(math.factorial(k)*math.factorial(m-1), math.factorial(m+k-1))
            assert e == Fr(1, comb(k+m-1, m-1))
    print("moments of |<z,zeta>|^2k ok (exact)")

def test_lebesgue():
    for N in (1, 2, 5, 10, 100, 1000, 10000):
        M = 64*(N+1); s = (np.arange(M)+.5)*2*np.pi/M
        D = np.abs(np.sin((N+1)*s/2)/np.sin(s/2)); L = D.mean()
        print(f"  N={N}: ||sum_0^N e^(ijs)||_1 = {L:.4f}, ratio to log(N+1) = {L/math.log(N+1):.4f}")

if __name__ == "__main__":
    test_lemma8(); test_lemma11(); test_52_53(); test_moments(); test_lebesgue()
