#!/usr/bin/env python3
"""Driver for lemma213: computes for each B the minimal polynomial, a 61-bit prime with a root of it, runs the C++ program."""
import subprocess, sys, random, math
from sympy import Poly, symbols, factor_list, isprime, nextprime, ZZ
import mpmath as mp
x = symbols('x')
random.seed(7)

def polymulmod(a, b, f, P):
    n = len(f) - 1
    res = [0] * (2 * n - 1 if n > 0 else 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % P
    for i in range(len(res) - 1, n - 1, -1):
        c = res[i]
        if c:
            for j in range(n + 1):
                res[i - n + j] = (res[i - n + j] - c * f[j]) % P
    return (res + [0] * n)[:n]

def trim(a):
    while a and a[-1] == 0: a.pop()
    return a

def polygcd(a, b, P):
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = pow(b[-1], P - 2, P)
        while len(a) >= len(b):
            c = a[-1] * inv % P
            d = len(a) - len(b)
            for i in range(len(b)): a[i + d] = (a[i + d] - c * b[i]) % P
            trim(a)
            if not a: break
        a, b = b, a
    inv = pow(a[-1], P - 2, P)
    return [c * inv % P for c in a]

def root_mod(f, P):
    """a root of monic f (low to high coefficients) mod P or None"""
    n = len(f) - 1
    if n == 1: return (-f[0]) % P
    def xpow(e, base):
        r = [1] + [0] * (n - 1); b = base[:]
        while e:
            if e & 1: r = polymulmod(r, b, f, P)
            b = polymulmod(b, b, f, P); e >>= 1
        return r
    X = [0, 1] + [0] * (n - 2)
    h = xpow(P, X); h[1] = (h[1] - 1) % P
    if not any(h): g = f[:]
    else: g = polygcd(f, h, P)
    if len(g) <= 1: return None
    while len(g) > 2:
        ff = g; m = len(ff) - 1
        def mm(a, b):
            return polymulmod(a, b, ff, P)
        s = random.randrange(P)
        base = [s, 1] + [0] * (m - 2)
        r = [1] + [0] * (m - 1); b = base; e = (P - 1) // 2
        while e:
            if e & 1: r = mm(r, b)
            b = mm(b, b); e >>= 1
        r[0] = (r[0] - 1) % P
        if not any(r): continue
        d = polygcd(ff, r, P)
        if 1 < len(d) < len(ff): g = d
    return (-g[0]) % P

def setup(poly_or_none, B0):
    """poly: sympy expression whose real root near B0 is B; returns (B float, P, beta)"""
    if poly_or_none is None:
        P = nextprime(random.randrange(2**60, 2**61 - 1000))
        return B0, P, random.randrange(2, P - 1), None
    fl = factor_list(Poly(poly_or_none, x, domain=ZZ))[1]
    best = None
    for f, _ in fl:
        v = abs(mp.polyval([int(c) for c in f.all_coeffs()], mp.mpf(B0)))
        if best is None or v < best[0]: best = (v, f)
    f = best[1]
    B = float(mp.findroot(lambda t: mp.polyval([int(c) for c in f.all_coeffs()], t), B0))
    co = [int(c) for c in f.all_coeffs()][::-1]
    assert co[-1] == 1
    while True:
        P = nextprime(random.randrange(2**60, 2**61 - 1000))
        ff = [c % P for c in co]
        r = root_mod(ff, P)
        if r is not None:
            assert sum(c * pow(r, i, P) for i, c in enumerate(ff)) % P == 0
            return B, P, r, f.as_expr()

CASES = {
 # name: (poly, approx, violates(21.5)?)
 '2 (1,1)': (x - 2, 2.0, True),
 'golden (1,2)': (x**2 - x - 1, 1.618, True),
 '(1,3)': (x**3 - x**2 - 1, 1.4656, True),
 '(2,2) sqrt2': (x**2 - 2, 1.41421, True),
 '(1,4)': (x**4 - x**3 - 1, 1.3803, True),
 'plastic (2,3)': (x**3 - x - 1, 1.32472, True),
 'tribonacci (1=B^-1+B^-2+B^-3)': (x**3 - x**2 - x - 1, 1.8393, False),
 '3': (x - 3, 3.0, False),
 '1+sqrt2': (x**2 - 2*x - 1, 2.41421, False),
 'golden^2': (x**2 - 3*x + 1, 2.618, False),
 '4': (x - 4, 4.0, False),
 '5': (x - 5, 5.0, False),
 'pi': (None, math.pi, False),
 'e^0.9': (None, math.exp(0.9), False),
 'e^0.5': (None, math.exp(0.5), False),
 'e^0.3': (None, math.exp(0.3), False),
}
if __name__ == '__main__':
    R = int(sys.argv[1]); names = sys.argv[2].split(';') if len(sys.argv) > 2 and sys.argv[2] != 'all' else list(CASES)
    sides = [int(c) for c in sys.argv[3]] if len(sys.argv) > 3 else [0, 1]
    for nm in names:
        poly, b0, viol = CASES[nm]
        B, P, beta, f = setup(poly, b0)
        for one in sides:
            mu = 3.0 if one else (1.8 if viol else 2.0)
            print(f"### {nm}: min.poly {f}, (21.5) {'violated' if viol else 'true'}", flush=True)
            out = subprocess.run(['./lemma213', repr(B), str(P), str(beta), str(R), str(one), str(mu)], capture_output=True, text=True).stdout
            print(out, flush=True)
