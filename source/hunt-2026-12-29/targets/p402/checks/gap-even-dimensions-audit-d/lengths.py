#!/usr/bin/env python3
"""Exact proof of all inequalities between lengths and positions in Section 6, for all integers k >= 1, K8 >= 1.

Every position is an affine function of parameters t in [0,1] (each parameter runs through an interval whose end
points are affine in the former ones), so every inequality is multi-affine in the parameters and it is enough to
check it at the vertices t in {0,1}.  At a vertex the difference is  c1(k)*K8 + c0(k)  with integer polynomials;
it is >= 0 for all K8 >= 1, k >= 1, if c1(1+s) and c1(1+s)+c0(1+s) have only coefficients >= 0.
(The only exception to the affine parametrisation, a product of two parameters, does not occur: intervals are nested.)
"""
from itertools import product
from math import comb

class P:                                   # polynomial in K8 (degree <= 1) and k: dict {(a,b): coefficient}
    __slots__ = ('c',)
    def __init__(s, c=None): s.c = {m: v for m, v in (c or {}).items() if v}
    @staticmethod
    def of(x): return x if isinstance(x, P) else P({(0, 0): x})
    def __add__(s, o):
        o = P.of(o); r = dict(s.c)
        for m, v in o.c.items(): r[m] = r.get(m, 0) + v
        return P(r)
    __radd__ = __add__
    def __neg__(s): return P({m: -v for m, v in s.c.items()})
    def __sub__(s, o): return s + (-P.of(o))
    def __rsub__(s, o): return P.of(o) - s
    def __mul__(s, o):
        o = P.of(o); r = {}
        for (a, b), v in s.c.items():
            for (a2, b2), v2 in o.c.items(): r[(a + a2, b + b2)] = r.get((a + a2, b + b2), 0) + v * v2
        return P(r)
    __rmul__ = __mul__
    def nonneg(s):
        """>= 0 for all K8 >= 1, k >= 1 (sufficient criterion by coefficients after the shifts)"""
        assert all(a <= 1 for a, _ in s.c), 'degree in K8'
        r = {}
        for (a, b), v in s.c.items():      # K8 = 1+q, k = 1+s
            for i in range(b + 1):
                w = v * comb(b, i)
                r[(0, i)] = r.get((0, i), 0) + w
                if a: r[(1, i)] = r.get((1, i), 0) + w
        return all(v >= 0 for v in r.values())
    def __repr__(s): return ' + '.join(f'{v}*K8^{a}k^{b}' for (a, b), v in sorted(s.c.items(), reverse=True)) or '0'

k = P({(0, 1): 1}); K8 = P({(1, 0): 1}); K = 1000 * K8
K3 = 100 * k * K; K4 = 100 * K3; KS = 1000 * K4; N0 = 10**4 * k * KS
half = lambda x: P({m: v // 2 for m, v in x.c.items()}) if all(v % 2 == 0 for v in x.c.values()) else None
quarter = lambda x: half(half(x))

checked = failed = 0
def branch(name, params, ineqs):
    """params: list of (name, lo(env), hi(env)); ineqs: list of (text, fun(env)) meaning fun >= 0"""
    global checked, failed
    bad, vertices, empty = set(), 0, 0
    for bits in product((0, 1), repeat=len(params)):
        env = {}
        ok = True
        for b, (n, lo, hi) in zip(bits, params):
            L, H = P.of(lo(env)), P.of(hi(env))
            if not (H - L).nonneg(): ok = False
            env[n] = H if b else L
        if not ok: empty += 1               # the interval may be empty at this vertex: then a finer range is needed
        vertices += 1
        for text, f in ineqs:
            checked += 1
            if not P.of(f(env)).nonneg(): bad.add(text)
    failed += len(bad)
    print(f'{name}: {len(ineqs)} inequalities at {vertices} vertices' + (f' ({empty} with an empty interval: checked all the same)' if empty else '')
          + (': all correct' if not bad else f': FAILED {sorted(bad)}'))
    for text, _ in ineqs: print(f"      {'BAD' if text in bad else 'ok '}  {text}")

const = lambda x: (lambda e: x)
print('Scale K, statements for all k >= 1, K8 >= 1')
branch('capacity of the regions', [], [
    ('(2k-1)*18K <= K3-40K (6.1, 6.2, 3.2.2)', lambda e: K3 - 40 * K - (2 * k - 1) * 18 * K),
    ('(2k-1)*18K_S <= v1-u1-40K_S, v1-u1 >= N0-3K_S', lambda e: N0 - 3 * KS - 40 * KS - (2 * k - 1) * 18 * KS),
    ('(2k+1)*12K <= N0-2K (Case 1)', lambda e: N0 - 2 * K - (2 * k + 1) * 12 * K),
    ('(2k+1)*12K_S <= N0-2K_S (small after the w_S-functions)', lambda e: N0 - 2 * KS - (2 * k + 1) * 12 * KS),
    ('N0-3K_S >= N0/2 (window length)', lambda e: half(N0) - 3 * KS)])

P61 = [('z', const(0), const(3 * N0)), ('a', lambda e: e['z'], lambda e: e['z'] + 3 * K8),
       ('v', lambda e: e['z'] + N0 - 2 * K, lambda e: e['z'] + N0 - K)]
def fit61(u, v):
    return [(f'K <= K\' ({u},{v})', lambda e: N0 - (e['V'] if v == 'V' else e['v']) + U61[u](e) - K),
            (f'K\' <= 3K ({u},{v})', lambda e: 3 * K - N0 + (e['V'] if v == 'V' else e['v']) - U61[u](e)),
            (f'u+18K <= alpha+20K ({u})', lambda e: e['a'] + 20 * K - U61[u](e) - 18 * K),
            (f'(alpha+K3-20K)+18K <= v', lambda e: e['v'] - e['a'] - K3 + 2 * K),
            (f'u <= alpha+19K ({u})', lambda e: e['a'] + 19 * K - U61[u](e)),
            (f'v <= 4N0', lambda e: 4 * N0 - e['v'])]
U61 = {'z': lambda e: e['z'], 'z+': lambda e: e['a'] + K8}
branch('6.1 windows (z,v), (z+,v), v in J', P61, fit61('z', 'v') + fit61('z+', 'v')
       + [('alpha+19K <= v: earlier ranges do not meet (v,oo)', lambda e: e['v'] - e['a'] - 19 * K)])
branch('6.1 ranges of a, b, c', P61[:2] + [('w', lambda e: e['a'] + K3, const(5 * N0 + K3))], [
    ('omega_g-1-K >= alpha+K3-20K', lambda e: e['w'] - 1 - K - e['a'] - K3 + 20 * K),
    ('omega_g >= z+K8 (omega_g in I)', lambda e: e['w'] - e['z'] - K8),
    ('z+ = alpha+K8 < omega_g', lambda e: e['w'] - 1 - e['a'] - K8),
    ('i_c-z >= omega_g-z >= K3 >= K/4', lambda e: e['w'] - e['z'] - quarter(K))])
branch('6.1 (A)', [('z', const(0), const(3 * N0)), ('v1', lambda e: e['z'] + N0 - 2 * K, lambda e: e['z'] + N0 - K - half(K)),
                   ('v0', lambda e: e['v1'] + half(K), lambda e: e['z'] + N0 - K)], [
    ('v1 <= v0-K8', lambda e: e['v0'] - K8 - e['v1']), ('v1 >= z+K8', lambda e: e['v1'] - e['z'] - K8),
    ('v1 > alpha (alpha <= z+3K8)', lambda e: e['v1'] - e['z'] - 3 * K8 - 1)])
branch('6.1 (B1)-(B3), i0 and i_c', [('z', const(0), const(3 * N0)), ('v', lambda e: e['z'] + N0 - 2 * K, lambda e: e['z'] + N0 - K),
       ('ic', lambda e: e['z'] + K3, lambda e: e['v'] - quarter(K)), ('i0', lambda e: e['z'] + K3, lambda e: e['ic'])], [
    ('v-i_c >= K/4', lambda e: e['v'] - e['ic'] - quarter(K)), ('i_c-z >= K/4', lambda e: e['ic'] - e['z'] - quarter(K)),
    ('i0 >= z+K8 (5.5(c), left function)', lambda e: e['i0'] - e['z'] - K8), ('i0 <= v', lambda e: e['v'] - e['i0']),
    ('v-i0 >= K/4 (r^{v-i0} <= rho^{1/4})', lambda e: e['v'] - e['i0'] - quarter(K)),
    ('i_c-K8 >= z+K8 (I not empty)', lambda e: e['ic'] - e['z'] - 2 * K8)])

P62 = [('z', const(N0), const(4 * N0)), ('w', lambda e: e['z'] - 3 * K8, lambda e: e['z']),
       ('u', lambda e: e['z'] - N0 + K, lambda e: e['z'] - N0 + 2 * K)]
branch('6.2 windows (u,z), (u,z-), u in J-', P62, [
    ('K <= K\' (u,z)', lambda e: N0 - e['z'] + e['u'] - K), ('K\' <= 3K (u,z)', lambda e: 3 * K - N0 + e['z'] - e['u']),
    ('K <= K\' (u,z-)', lambda e: N0 - e['w'] + K8 + e['u'] - K), ('K\' <= 3K (u,z-)', lambda e: 3 * K - N0 + e['w'] - K8 - e['u']),
    ('u+18K <= omega_g-K3+20K', lambda e: e['w'] - K3 + 20 * K - e['u'] - 18 * K),
    ('(omega_g-20K)+18K <= z- = omega_g-K8', lambda e: 2 * K - K8), ('z- <= z', lambda e: e['z'] - e['w'] + K8),
    ('u >= 0', lambda e: e['u']), ('v <= 4N0', lambda e: 4 * N0 - e['z']),
    ('other functions: omega_g-19K >= omega_g-20K and >= u', lambda e: e['w'] - 19 * K - e['u'])])
branch('6.2 ranges and hypotheses', [('z', const(N0), const(4 * N0)), ('w', lambda e: e['z'] - 3 * K8, lambda e: e['z']),
       ('a', const(0), lambda e: e['w'] - K3)], [
    ('alpha+1+K <= omega_g-K3+20K', lambda e: e['w'] - K3 + 20 * K - e['a'] - 1 - K),
    ('alpha <= z-K8 (i0 <= alpha: 5.5(c), right function; alpha in I)', lambda e: e['z'] - K8 - e['a']),
    ('alpha < z- = omega_g-K8', lambda e: e['w'] - K8 - e['a'] - 1),
    ('z-omega_c >= omega_g-alpha >= K/4', lambda e: e['z'] - e['a'] - quarter(K))])
branch('6.2 (A-)', [('z', const(N0), const(4 * N0)), ('u0', lambda e: e['z'] - N0 + K, lambda e: e['z'] - N0 + 2 * K - half(K)),
                    ('u1', lambda e: e['u0'] + half(K), lambda e: e['z'] - N0 + 2 * K)], [
    ('u1 >= u0+K8', lambda e: e['u1'] - e['u0'] - K8), ('u1 < omega_g (omega_g >= z-3K8), so u1 <= alpha', lambda e: e['z'] - 3 * K8 - 1 - e['u1'])])

branch('Case 3 / 3.1 (6.2 at z\', omega_g = t, g = j)', [('z', const(0), const(2 * N0 - 1)), ('t', lambda e: e['z'] + K4, lambda e: e['z'] + N0 - K),
       ('ic', lambda e: e['t'], lambda e: e['t'] + 3 * K8), ('y', lambda e: e['t'], lambda e: e['ic'])], [
    ("z'-3K8 <= t", lambda e: e['t'] - e['y'] + 3 * K8), ("t <= z'", lambda e: e['y'] - e['t']),
    ("i_c+1 <= z'+4K8 (5.11(a))", lambda e: e['y'] + 4 * K8 - e['ic'] - 1), ("i_c+1 > z'", lambda e: e['ic'] + 1 - e['y'] - 1),
    ('ranges of b, c start at t-1-K >= t-19K', lambda e: 18 * K - 1),
    ("z' <= 4N0", lambda e: 4 * N0 - e['y']), ("t-1 < z'", lambda e: e['y'] - e['t']),
    ('|j| >= K4 >= K3', lambda e: e['t'] - e['z'] - K3)])
branch('Case 3.2 (x1)/(x2)', [('t', const(N0), const(3 * N0)), ('ic', lambda e: e['t'] + 3 * K8 + 1, const(4 * N0)),
       ('i', lambda e: e['ic'] - 2 * K8, lambda e: e['ic'] - K8), ('i5', lambda e: e['ic'] - K8 + 1, lambda e: e['ic']), ('zt', lambda e: e['i5'], lambda e: e['ic'])], [
    ('(x1): i > t', lambda e: e['i'] - e['t'] - 1), ('(x1): i in [t+K8,..] (3.2.2)', lambda e: e['i'] - e['t'] - K8),
    ('(x2): t < i_c-2K8', lambda e: e['ic'] - 2 * K8 - 1 - e['t']), ('(x2): i5 >= t+K8 (3.2.2)', lambda e: e['i5'] - e['t'] - K8),
    ('i_c >= t+K8 (3.2.2: i_c in I)', lambda e: e['ic'] - e['t'] - K8),
    ('3.2.1 (x1): i_c-i <= 3K8', lambda e: 3 * K8 - e['ic'] + e['i']), ('3.2.1 (x2): i_c-z~ <= 3K8', lambda e: 3 * K8 - e['ic'] + e['zt']),
    ('3.2.1 (x2): i5-1 >= z~-4K8 (5.11(b))', lambda e: e['i5'] - 1 - e['zt'] + 4 * K8), ('3.2.1 (x2): i5-1 < z~', lambda e: e['zt'] - e['i5']),
    ('ranges of b, c end at i_c+1+K <= i_c+19K', lambda e: 18 * K - 1), ('i5-i1 >= 2 (i1 < i_c-2K8)', lambda e: e['i5'] - e['ic'] + 2 * K8 - 1)])
branch('Case 3.2.2, window (z#, omega_c)', [('z', const(0), const(2 * N0)), ('v', lambda e: e['z'] + N0 - 2 * K, lambda e: e['z'] + N0 - K),
       ('wc', lambda e: e['v'] + 1, lambda e: e['v'] + K3 - 1), ('t', lambda e: e['z'] + K4, lambda e: e['v'] - quarter(K) - 3 * K8 - 1),
       ('ic', lambda e: e['t'] + 3 * K8 + 1, lambda e: e['v'] - quarter(K))], [
    ('z# > z', lambda e: e['wc'] - N0 + 3 * K - e['z'] - 1), ('z# >= z+K', lambda e: e['wc'] - N0 + 3 * K - e['z'] - K),
    ('z# <= z+2K+K3', lambda e: e['z'] + 2 * K + K3 - e['wc'] + N0 - 3 * K),
    ('z#+2K3 < t', lambda e: e['t'] - 1 - 2 * K3 - e['wc'] + N0 - 3 * K), ('t-z# >= K/4', lambda e: e['t'] - quarter(K) - e['wc'] + N0 - 3 * K),
    ('t-1-K >= z#+K3-20K', lambda e: e['t'] - 1 - K - (e['wc'] - N0 + 3 * K) - K3 + 20 * K),
    ('(z#+K3-20K)+18K <= omega_c', lambda e: N0 - 3 * K - K3 + 2 * K), ('z#+18K <= z#+20K', lambda e: 2 * K),
    ('omega_c-t >= K/4', lambda e: e['wc'] - e['t'] - quarter(K)), ('i_c <= omega_c-K8', lambda e: e['wc'] - K8 - e['ic']),
    ('omega_c <= 4N0', lambda e: 4 * N0 - e['wc']), ('omega_c-i_c >= 2', lambda e: e['wc'] - e['ic'] - 2), ('z# >= 0', lambda e: e['wc'] - N0 + 3 * K)])

print('Scale K_S (Case 2), K8(K_S) = K4')
branch('Case 2', [('u0', const(N0), const(N0 + K4 - 1)), ('u1', lambda e: e['u0'] + half(KS), lambda e: e['u0'] + half(KS) + K4 - 1),
       ('v0', lambda e: e['u0'] + N0 - KS - K4 + 1, lambda e: e['u0'] + N0 - KS), ('v1', lambda e: e['v0'] - half(KS) - K4 + 1, lambda e: e['v0'] - half(KS))], [
    ('v0 <= 2N0', lambda e: 2 * N0 - e['v0']), ("K_S <= K'(u0,v0)", lambda e: N0 - e['v0'] + e['u0'] - KS),
    ("K'(u0,v0) <= 3K_S", lambda e: 3 * KS - N0 + e['v0'] - e['u0']), ("2K_S <= K'(u1,v1)", lambda e: N0 - e['v1'] + e['u1'] - 2 * KS),
    ("K'(u1,v1) <= 2K_S+3K4", lambda e: 2 * KS + 3 * K4 - N0 + e['v1'] - e['u1']), ("K'(u1,v1) <= 3K_S", lambda e: 3 * KS - N0 + e['v1'] - e['u1']),
    ('v1-u1 >= N0-3K_S', lambda e: e['v1'] - e['u1'] - N0 + 3 * KS),
    ('u1 >= u0+K4', lambda e: e['u1'] - e['u0'] - K4), ('v1 <= v0-K4', lambda e: e['v0'] - K4 - e['v1']),
    ("u0,u1 +18K_S <= u1+20K_S", lambda e: e['u1'] + 2 * KS - e['u1']), ("(v1-20K_S)+18K_S <= v1", lambda e: 2 * KS),
    ('range of d: 2K_S+K4 <= 3K_S <= 6K\'', lambda e: KS - K4), ('range of the w_S-functions 2K_S <= 6K\'', lambda e: 6 * KS - 2 * KS)])
print(f'{checked} comparisons, failures: {failed}')
