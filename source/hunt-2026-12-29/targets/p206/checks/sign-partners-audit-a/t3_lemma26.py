"""Exhaustive check of the sign patterns and of Lemma 2.6 for e = 7, 8, 9 (all residues mod 3P)."""
import numpy as np
from math import gcd
from fractions import Fraction as Fr

def dist(n, P):           # |n|_P
    r = np.mod(n, P); return np.minimum(r, P-r)

def patterns(e):
    P = 3**e; s = P//16
    def g(n):  return np.where(8*dist(n, P) <= P, -1, 1)
    def p0(n): return np.where(dist(n, P) <= s, -1, 1)
    tab = np.zeros(P, bool); tab[np.mod(2*np.arange(-s, s+1), P)] = True
    def p1(n): return np.where(tab[np.mod(n, P)], -1, 1)
    def p2(n): d = dist(n, P); return np.where((d > 0) & (d <= 2*s), -1, 1)
    return P, s, g, p0, p1, p2

def is_progression(Rset, Q, r0, d):
    L = len(Rset)
    return gcd(d, Q) == 1 and L <= Q and set((r0+i*d) % Q for i in range(L)) == set(Rset)

for e in (7, 8, 9):
    P, s, g, p0, p1, p2 = patterns(e)
    P3, s3, g3, *_ = patterns(e+1)
    n = np.arange(-3*P, 3*P)          # two full periods mod 3P (covers g_{e+1})
    pats = {'g_e': g(n), 'pi0': p0(n), 'pi1': p1(n), 'pi2': p2(n), 'g_{e+1}': g3(n)}
    neg = {k: np.array_equal(v, v[::-1][np.r_[-1:0:1]] if False else v) for k, v in pats.items()}
    # evenness and period P
    for k, f in (('g_e', g), ('pi0', p0), ('pi1', p1), ('pi2', p2)):
        assert np.array_equal(f(n), f(-n)) and np.array_equal(f(n), f(n+P))
    assert np.array_equal(g3(n), g3(-n)) and np.array_equal(g3(n), g3(n+3*P))
    Rm = [r for r in range(P) if 3*P < 8*r < 5*P]
    Rp = [2*i for i in range(1, s//2+1)]
    R0 = [r for r in range(P) if 8*min(r, P-r) <= P]
    # progressions and lengths
    assert is_progression(Rm, P, Rm[0], 1) and Fr(len(Rm)) >= Fr(P, 5)
    assert is_progression(Rp, 3*P, 2, 2) and Fr(len(Rp)) >= Fr(3*P, 100)
    assert is_progression(R0, P, -(P//8), 1) and Fr(len(R0)) >= Fr(P, 5)
    inRm = np.isin(np.mod(n, P), Rm); inRp = np.isin(np.mod(n, 3*P), Rp); inR0 = np.isin(np.mod(n, P), R0)
    for k, v in pats.items():
        assert not np.any((v == -1) & inRm), ('(i)', e, k)
        assert not np.any((v == 1) & inRp), ('(ii)', e, k)
    assert not np.any((pats['g_e'] == 1) & inR0)
    # zeros allowed by (S5): P/400 (modulus P), 3P/400 (modulus 3P); 2nu <= |R| as required by Lemma 2.3
    nu_P = P//400; nu_3P = 3*P//400
    assert 2*nu_P <= len(Rm) and 2*nu_P <= len(R0) and 2*nu_3P <= len(Rp)
    # 5.8: nu <= 1.7e-3 P , 5.7(6): nu <= P/400 + 6e-4 P ; Lemma 3.4: nu <= 2s
    assert 2*1.7e-3*P <= P/5 and P/400+6e-4*P <= min(len(Rm), len(R0)) and 1.7e-3*P <= 2*s and P/400 <= 2*s
    print(f'e={e} P={P} s={s}: |R-|={len(Rm)} (P/5={P/5:.1f}), |R+|={len(Rp)} (3P/100={3*P/100:.1f}), |R0|={len(R0)}; nu(3P)<={nu_3P}: OK')
    # does the statement (ii) need "mod 3P"?  is it true for g_{e+1} mod P ? (information only)
    bad = np.any((g3(n) == 1) & np.isin(np.mod(n, P), Rp))
    print('   with R+ read mod P instead of 3P, (ii) would fail for g_{e+1}:', bool(bad))
