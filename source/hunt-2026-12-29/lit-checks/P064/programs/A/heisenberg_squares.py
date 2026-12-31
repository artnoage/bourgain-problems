#!/usr/bin/env python3
"""Numerical experiment for Prop. 3.1 of hexagon:2612.12324v1 with P(n)=n^2 and step-2 (Heisenberg) nilsequences.

F(a,b,c) = e(c) * sum_m phi(b+m) e(m a),  phi(u)=exp(-pi u^2),  is a smooth function on G/Gamma,
G = Heisenberg group (a,b,c)(a',b',c') = (a+a', b+b', c+c'+a b'), Gamma = Z^3, with vertical frequency 1.
N(t) = F(a(t), b(t), c(t)).    S(x,I,theta) = | E_{n in I} N(x+n^2) e(theta n^2) |.

For several x in [-L,L] (L=N^2) and several intervals I we compute S on the grid theta = j/(4L) and count the
arcs [i/L,(i+1)/L) which contain a grid point with S >= tau for SOME x, I ("union"), and the largest number for a single (x,I).
Prop. 3.1 says: the union stays bounded when N grows, for every g.
All phases are computed with 64-bit fixed point numbers modulo 1 (exact wrap-around), only the final sums are floating point.
"""
import sys
import numpy as np
import scipy.fft as sfft

M64 = 1 << 64
MASK = M64 - 1


def fx(v):
    """real number given as a pair (numerator, denominator) or float -> 64 bit fraction (integer, sign kept, not reduced)"""
    if isinstance(v, tuple):
        return (v[0] * M64) // v[1]
    return int(v * (1 << 53)) << 11


def nil(ts, A, B, C):
    """A,B,C: lists of integer coefficients (units 2^-64) of 1,t,t^2,...; returns N(t)"""
    out = np.empty(len(ts), complex)
    ph0, fa, fb = [], [], []
    for t in ts:
        a = sum(c * t**i for i, c in enumerate(A))
        b = sum(c * t**i for i, c in enumerate(B))
        c = sum(c * t**i for i, c in enumerate(C))
        l = b >> 64
        # F(a,b,c) = e(c - a l) psi(a, b-l)  with l = floor(b);  a*l mod 1 only needs a mod 1
        ph0.append(((c - (a & MASK) * l) & MASK) / M64)
        fa.append((a & MASK) / M64)
        fb.append((b & MASK) / M64)
    ph0, fa, fb = map(np.array, (ph0, fa, fb))
    s = np.zeros(len(ts), complex)
    for m in range(-5, 5):
        s += np.exp(-np.pi * (fb + m) ** 2) * np.exp(2j * np.pi * m * fa)
    return np.exp(2j * np.pi * ph0) * s


def experiment(name, make, Ns, taus, nx=10, seed=1):
    print(name)
    for N in Ns:
        rng = np.random.default_rng(seed)
        L = N * N
        A, B, C = make(L)
        xs = [0, 1, L, -L] + [int(v) for v in rng.integers(-L, L, nx - 4)]
        Is = [(1, N), (N // 2, N), (-N // 3, N // 2)]
        union = {t: set() for t in taus}
        single = {t: 0 for t in taus}
        mx = 0.0
        for x in xs:
            for (u, v) in Is:
                ns = np.arange(u, v + 1)
                w = nil([x + int(n) * int(n) for n in ns], A, B, C) / len(ns)
                arr = np.zeros(4 * L, np.complex64)
                np.add.at(arr, (ns.astype(np.int64) ** 2) % (4 * L), w.astype(np.complex64))
                S = np.abs(sfft.ifft(arr, norm='forward', workers=8, overwrite_x=True))
                mx = max(mx, S.max())
                for t in taus:
                    arcs = set((np.nonzero(S >= t)[0] // 4).tolist())
                    union[t] |= arcs
                    single[t] = max(single[t], len(arcs))
        print(f"   N={N:5d}: max S = {mx:.3f};  " +
              ";  ".join(f"tau={t}: union {len(union[t])}, single {single[t]}" for t in taus), flush=True)


def irr(k):
    """fixed irrational-looking 64-bit fractions"""
    import math
    vals = [math.sqrt(2) - 1, math.sqrt(3) - 1, math.sqrt(5) - 2, math.pi - 3, math.e - 2, math.sqrt(7) - 2]
    return fx(vals[k])


if __name__ == "__main__":
    Ns = [int(v) for v in sys.argv[1].split(",")] if len(sys.argv) > 1 else [128, 256, 512]
    taus = (0.4, 0.25, 0.15)

    # E1 generic
    experiment("E1  generic: a=alpha t, b=beta t, c=gamma t + kappa t^2",
               lambda L: ([0, irr(0)], [0, irr(1)], [0, irr(2), irr(3)]), Ns, taus)

    # E2 a=b=alpha t and c = alpha^2 t^2/2 + lambda t  -> N(t) is a one-dimensional almost periodic function
    def e2(L):
        al = irr(0)
        half_sq = (al * al) >> 65  # alpha^2/2 in units 2^-64
        return [0, al], [0, al], [0, irr(3), half_sq]
    experiment("E2  a=b=alpha t, c=alpha^2 t^2/2+lambda t (H = kernel of a-b)", e2, Ns, taus)

    # E3  g = eps g_1:  eps = (0, rho t/L, sigma (t/L)^2),  g_1 = (alpha t, alpha t, alpha^2 t^2/2 + lambda t)
    def e3(L):
        al = irr(0)
        half_sq = (al * al) >> 65
        return [0, al], [0, al + fx((7, 10 * L))], [0, irr(3), half_sq + fx((6, 10 * L * L))]
    experiment("E3  g=eps g_1 with g_1 as in E2, eps=(0, 0.7 t/L, 0.6 (t/L)^2)", e3, Ns, taus)

    # E3' the same horizontal part as E3, but the central coefficient alpha*beta/2 instead of alpha^2/2
    def e3p(L):
        al = irr(0)
        be = al + fx((7, 10 * L))
        return [0, al], [0, be], [0, irr(3), (al * be) >> 65]
    experiment("E3' horizontal part of E3, central coefficient alpha*beta/2 (then the step 1 quotient has a bad t^2 term)", e3p, Ns, taus)

    # E4  g = g_1 gamma:  g_1 = exp(alpha t (3X+2Y) + lambda t Z) in H = ker(2a-3b),  gamma = (t/5, t/3, t^2/2)
    def e4(L):
        al = irr(4)
        sq3 = (3 * al * al) >> 64
        return [0, 3 * al + fx((1, 5))], [0, 2 * al + fx((1, 3))], [0, irr(3), sq3 + al + fx((1, 2))]
    experiment("E4  g=g_1 gamma, H = ker(2a-3b), gamma=(t/5,t/3,t^2/2)", e4, Ns, taus)

    # E5 generic horizontal part, but special quadratic coefficient: still no large theta expected
    def e5(L):
        al, be = irr(0), irr(1)
        return [0, al], [0, be], [0, irr(3), (al * be) >> 65]
    experiment("E5  alpha, beta independent, c=alpha beta t^2/2+lambda t", e5, Ns, taus)

    # E6 control in step 1 but quadratic: N(t)=e(kappa t^2), kappa=1/7+0.9/L^2: theta_x = -2 kappa x moves with x, but only through q=7 values
    def e6(L):
        return [0], [0], [0, irr(3), fx((1, 7)) + fx((9, 10 * L * L))]
    experiment("E6  abelian: e(kappa t^2+lambda t), kappa=1/7+0.9/L^2", e6, Ns, taus)

    # E7 abelian, kappa irrational: nothing
    experiment("E7  abelian: kappa irrational", lambda L: ([0], [0], [0, irr(3), irr(0)]), Ns, taus)
