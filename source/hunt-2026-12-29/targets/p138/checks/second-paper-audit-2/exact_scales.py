"""Exact rational check of Lemma 4.1, Lemma 5.1 and of every inequality between exponents.
Everything is piecewise linear, so it is enough to test at the break points (and beyond the last one).
l_0 = lambda_0 is normalised to 1 (all statements tested here are homogeneous of degree one)."""
from fractions import Fraction as Fr
from itertools import product

SS = Fr(1, 10**5)
q = Fr(101, 100)
def sg(i): return SS * (2 - Fr(1, i + 1))
def ell(i): return Fr(1) if i == -1 else q**i
def phi(x): return min(Fr(2, 5) * x, Fr(11, 30) + x / 30, Fr(11, 20))
def eta(i, la):
    l = ell(i)
    return l * phi(la / l) + sg(i) * min(la, Fr(11, 2) * l)
def inner(i, la): return i >= 0 and la <= Fr(46, 10) * ell(i)
def tau(i, la): return Fr(106, 100) * ell(i) - 2 * eta(i, la) if inner(i, la) else Fr(0)
def ups(i, la):
    if i == -1: return Fr(8, 10)
    return tau(i, la) + 2 * eta(i, la)

assert phi(Fr(46, 10)) == Fr(52, 100)
assert Fr(2, 5) == Fr(11, 30) + Fr(1, 30) and Fr(11, 30) + Fr(11, 2) / 30 == Fr(11, 20)

def points(*idx):
    """break points in lambda >= 1 for the steps idx, with midpoints and large values; also points just above 4.6 l"""
    s = {Fr(1)}
    for i in idx:
        l = ell(i)
        for c in (Fr(1), Fr(46, 10), Fr(11, 2)):
            s.add(c * l); s.add(c * l + Fr(1, 10**12)); s.add(c * l - Fr(1, 10**12))
    s = sorted(x for x in s if x >= 1)
    t = list(s) + [(a + b) / 2 for a, b in zip(s, s[1:])] + [s[-1] * 2, s[-1] * 1000]
    return sorted(t)

IM = 80
# (a)
for i in range(IM):
    for la in points(i, i + 1):
        assert eta(i, la) <= Fr(40002, 100000) * la
        assert eta(i, la) <= Fr(5502, 10000) * ell(i)
        assert eta(0, la) >= Fr(2, 5)
        assert eta(i, la) <= eta(i + 1, la)
# (b)
mn = min(tau(i, la) / ell(i) for i in range(IM) for la in points(i, i + 1) if inner(i, la))
print('min tau/l =', float(mn)); assert mn >= Fr(198, 10000)
for i in range(IM):
    for la in points(i, i + 1):
        if inner(i, la):
            assert inner(i + 1, la) and tau(i + 1, la) >= tau(i, la)
# (c)
lo = min(ups(i, la) / ell(i) for i in range(IM) for la in points(i))
hi = max(ups(i, la) / ell(i) for i in range(IM) for la in points(i))
print('upsilon/l between', float(lo), float(hi)); assert lo >= Fr(104, 100) and hi <= Fr(11004, 10000)
# (d) for all pairs
w = None
for i in range(-1, IM):
    for j in range(i + 1, i + 1 + 200):
        for la in points(max(i, 0), j):
            d = (ups(j, la) - ups(i, la)) / ell(i)
            if w is None or d < w[0]: w = (d, i, j, float(la / ell(j)))
print('min of (ups_{i\'}-ups_i)/l_i =', float(w[0]), 'at i,i\'=', w[1:3], 'lambda/l_i\' =', w[3]); assert w[0] >= Fr(7, 1000)
# (e)
for i in range(-1, IM):
    beta = (lambda la: la - 2 * eta(i, la)) if i >= 0 else (lambda la: la - Fr(8, 10))
    P = points(max(i, 0))
    for a, b in zip(P, P[1:]):
        s = (beta(b) - beta(a)) / (b - a)
        assert Fr(1999, 10000) <= s <= 1, (i, s)
    for la in P: assert beta(la) >= Fr(1999, 10000) * la
print('Lemma 4.1 (a)-(e) ok at all break points, i <', IM)

# Lemma 5.1: worst value of  sum |k_n| (eta_{i+1}-eta_i)  under each of the three alternatives.
for i in range(IM):
    D = ell(i + 1) - ell(i)
    inc = lambda la: eta(i + 1, la) - eta(i, la)
    P = points(i, i + 1)
    m1 = min(inc(la) for la in P if la >= ell(i + 1))
    m2 = min(inc(la) for la in P if la >= Fr(11, 2) * ell(i + 1))
    B = 2200 * (i + 1) * (i + 2)
    # third alternative: increment per unit of weight min(la, 5.5 l_i)
    m3 = min(inc(la) / min(la, Fr(11, 2) * ell(i)) for la in P)
    assert 6 * m1 >= Fr(22, 10) * D and 4 * m2 >= Fr(22, 10) * D and m3 * B * ell(i) >= Fr(22, 10) * D
print('Lemma 5.1 ok')

# exponents
def lt(a, b, name):
    a, b = Fr(a), Fr(b); assert a < b, name; print(f'{name:58s} {float(a):10.5f} < {float(b):9.5f}  gap {float(b-a):.5f}')
S = SS
lt(Fr('1.06') * 2, Fr('2.2'), '2 tau_i <= 2.12 l_i < 2.2 l_J (Step 1)')
lt(-Fr('4.53') + Fr('2.2008'), -Fr('2.32'), '(8.11) i\'>=0')
lt(-Fr('4.7') + Fr('1.6'), -Fr('2.32'), '(8.11) i\'=-1')
lt(-Fr('4.53') + 2 * Fr('2.2008'), -Fr('0.12'), '(8.13) i\'>=0')
lt(-Fr('4.7') + Fr('3.2'), -Fr('0.12'), '(8.13) i\'=-1')
lt(-Fr('2.08'), -Fr('2.07'), '(8.14)')
lt(-Fr('2.07'), -Fr('2.06'), '(8.14) against the divisor')
lt(Fr('2.06') - Fr('4.4'), -Fr('2.339'), '(8.20)')
lt(-Fr('2.339'), -Fr('2.12'), 'Section 8.7 inner modes')
lt(Fr('2.2008') - Fr('2.339'), 0, 'Section 8.7 outer modes')
lt(Fr('2.2008') - Fr('2.339'), -Fr('0.138'), 'chi_i')
lt(-Fr('4.4') - Fr('0.138'), -Fr('4.53'), '(8.21)')
lt(-Fr('4.53'), -Fr('0.08') - Fr('4.4') * Fr('1.01'), '(B) for i+1')
lt(-Fr('4.8'), -Fr('4.7'), '(C) i\'=-1')
lt(-Fr('4.8'), -Fr('4.4'), '(B) i=0, P_0\'')
lt(-4 * (Fr('1.1') + 11 * S), -Fr('4.4'), '(B) i=0, Q_4')
lt(-Fr('0.12'), -Fr('0.11'), '(9.1) case a')
lt(Fr('2.12') - Fr('2.32'), -Fr('0.11'), '(9.1) case b')
lt(2 * Fr('1.01') - Fr('2.06'), -Fr('0.038'), 'Lemma 9.2, one k')
lt(-Fr('0.038') + Fr('0.006'), -Fr('0.03'), 'Lemma 9.2, all k')
lt(Fr('2.12') + Fr('2.06') - Fr('4.4'), -Fr('0.2'), 'Lemma 10.2 inner')
lt(Fr('2.2008') + Fr('2.06') - Fr('4.4'), -Fr('0.1'), 'Lemma 10.2 outer, E small w')
lt(Fr('2.2008') - Fr('4.4'), -Fr('2.199'), 'Lemma 10.2 E large w')
lt(Fr('1.6') - Fr('3.2'), -Fr('0.1'), 'Lemma 10.2 i=-1')
lt(-Fr('2.2'), -Fr('2.12'), 'Step 1: v in U_J(xi)')
lt(-Fr('4.4'), -Fr('2.2'), '(11.2)')
lt(-Fr('1.06'), -Fr('0.8'), '(8.3) i=-1')
lt(Fr(1, 100) + Fr(1, 32) + Fr(1, 4), Fr(1, 2), '(8.2)')
lt(Fr(1, 32) + Fr(1, 100) + Fr(1, 32), Fr(1, 8), '(8.3) i>=0')
lt(Fr(3, 4) + Fr(1, 100), 1 - Fr(1, 16), '(C) i\'=i')
import math
print('2^0.01-1 =', 2**0.01 - 1, ' exp(-0.1)*(1-1/8-1/100) =', math.exp(-0.1) * (1 - 1 / 8 - 1 / 100), ' 8e/3 =', 8 * math.e / 3)
