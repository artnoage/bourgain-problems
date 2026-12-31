#!/usr/bin/env python3
"""Special care (h): four resonant indices of length 6 followed through the scheme with explicit numbers.

M = 10^15, q = 10^8, m_0 = 10^28, A = 2^(-0.99 m_0 - 2.5), |b| = 1.   All numbers are log2; exact Fractions, except log2 of modes.

(L)  {0,4,5 | 1,2,6}                                   low modes
(H1) {L,L+4,L+5 | L+1,L+2,L+6}                         all six modes high, log2 L = log2 Y_1 - 1
(H2) {h, x+1, -x | h+1, 0, 0},  h = x^2 + x            two high, two medium (~ h^(1/2)), mode 0 twice
(H3) {h, (h+3)/2, 0 | h+1, (h-1)/2, 1}, h odd          four high, modes 0 and 1 with opposite signs
"""
from fractions import Fraction as Fr
import math

M = 10**15
q = 10**8
mu = Fr(1, 1000)
g = Fr(1, 10**4)
m0 = 10**28
lA = -Fr(99, 100)*m0-Fr(5, 2)

# ----- arithmetic of the indices -------------------------------------------------------------------------------------


def check(plus, minus):
    return (sum(plus)-sum(minus), sum(p*p for p in plus)-sum(p*p for p in minus))


assert check([0, 4, 5], [1, 2, 6]) == (0, 0)
for L in (10, 1001, 10**9):
    assert check([L, L+4, L+5], [L+1, L+2, L+6]) == (0, 0)
for x in (1, 2, 5, 1000):
    h = x*x+x
    assert check([h, x+1, -x], [h+1, 0, 0]) == (0, 0)
for h in (7, 9, 1001):
    assert check([h, (h+3)//2, 0], [h+1, (h-1)//2, 1]) == (0, 0)
print("arithmetic of the four indices: sum k = sum j k = sum j^2 k = 0  OK")

# ----- the sequence of generations -----------------------------------------------------------------------------------
ms = [m0]
while len(ms) < 18000:
    m = ms[-1]
    ms.append(-((-(m*1001))//1000))


def lY(n):
    return Fr(3*ms[n], q)


def lchi(n):
    return -(1-mu/8)*ms[n]


def la(lj):
    """log2 a_j, lj = log2 <j>"""
    return lA-M*Fr(lj)


def status(lj, n):
    """'S' spectator, 'F' far, 'C' close (not active), 'A' active"""
    m = ms[n]
    if lj > lY(n):
        return 'S'
    if la(lj) >= -Fr(99, 100)*m:
        return 'A'
    if la(lj) >= -(Fr(12, 10)+g)*m-q*Fr(lj):
        return 'C'
    return 'F'


def lunit(lj, n):
    m = ms[n]
    st = status(lj, n)
    if st in 'AC':
        return -(Fr(12, 10)+2*g)*m-q*Fr(lj)
    return max(-Fr(12, 10)*m-q*Fr(lj), -Fr(24, 10)*m)


def lamp2(lj, n):
    """log2 of the square of the amplitude of a letter in S_n (far: unit, close: a_j)"""
    return la(lj) if status(lj, n) in 'AC' else lunit(lj, n)


def size(letters, n):
    """log2 (product of the six amplitudes / minimal unit of the support) in S_n"""
    tot = sum(lamp2(lj, n) for lj in letters)/2
    return tot-min(lunit(lj, n) for lj in letters)


def f(x, m):
    return "%.6f" % float(Fr(x)/m)


def first(cond, lo=0):
    """smallest n >= lo with cond(n), cond monotone"""
    hi = len(ms)-1
    if not cond(hi):
        return None
    a, b_ = lo, hi
    while a < b_:
        c = (a+b_)//2
        if cond(c):
            b_ = c
        else:
            a = c+1
    return a


# log2 of the modes 0..6 rounded to 1/1024 (irrelevant: M log2 6 = 2.6e15 << m_0)
lg = lambda j: Fr(round(1024*math.log2(max(1, j))), 1024)

print("\nm_0 = 1e28, log2 A = -0.99 m_0 - 2.5;  Y_0 = 2^%s, Y_1 = 2^%s, K_1 = 2^%s" % (float(lY(0)), float(lY(1)), float(Fr(ms[1], 2*M))))
w1 = (Fr(99, 100)*(ms[1]-m0)-Fr(5, 2))/M
print("modes active at n = 1: <j> <= 2^%.4g ;  K_2 = 2^%.4g  (so w_1 < 32 K_2: case (3) of Lemma 7.1)" % (float(w1), float(Fr(ms[2], 2*M))))
n3 = first(lambda n: (Fr(99, 100)*(ms[n]-m0)-Fr(5, 2))/M >= 5+Fr(ms[n+1], 2*M) if n+1 < len(ms) else True)
print("case (3) of Lemma 7.1 can occur only for n < %d (m_n/m_0 = %.4f)" % (n3, float(Fr(ms[n3], m0))))

print("\n(L) low index {0,4,5|1,2,6}")
let = [lg(0), lg(4), lg(5), lg(1), lg(2), lg(6)]
for n in range(0, 18):
    m = ms[n]
    st = ''.join(status(l, n) for l in let)
    sz = size(let, n)
    ldiv = lA-2           # typical |v_0 - v_1| ~ A/4
    prob_uncond = lchi(n+1)-(lA-1)
    print("  n=%2d status(0,4,5|1,2,6)=%s  size/unit = 2^(%s m_n) [good bound -1.725]  typical divisor 2^(%s m_n)  chi_{n+1} = 2^(%s m_n)  P(|k.Om|<chi) ~ 2^(%s m_0)  Lemma 7.1: 2^(%s Delta_n)"
          % (n, st, f(sz, m), f(ldiv, m), f(lchi(n+1), m), f(prob_uncond, m0), f(5+m+lchi(n+1), ms[n+1]-m)))
nbad = first(lambda n: size(let, n) > -Fr(1725, 1000)*ms[n], 1)
print("  the size reaches the good bound 2^(-1.725 m_n) at n = %d; P(still resonant at n-1) ~ 2^(%s m_0), allowed total A^0.002 = 2^(-0.00198 m_0)"
      % (nbad, f(lchi(nbad)-(lA-1), m0)))

print("\n(H1) all high: log2 L = log2 Y_1 - 1 = %.6g" % float(lY(1)-1))
lL = lY(1)-1
let = [lL]*6
l = 1
print("  V^(1) in S_{0,1}: six letters 2^(-1.2 m_1): coefficient of the monomial 2^(-7.2 m_1); flat quotient 2^(-4.8 m_1) <= 2^(-2.39 m_1)")
nC = first(lambda n: status(lL, n) in 'CA', 1)
nA = first(lambda n: status(lL, n) == 'A', 1)
for n in (1, 2, 100, 1000, nC-1, nC, nA-1, nA, nA+1, nA+10):
    m = ms[n]
    print("  n=%5d m_n/m_1 = %.4e status %s size/unit = 2^(%s m_n)  [weak bound -1.752, good bound -1.725]" % (n, float(Fr(m, ms[1])), status(lL, n), f(size(let, n), m)))
m = ms[nA]
print("  strong from n = %d on; |b| a_L = 2^(%s m_n), chi_{n+1} = 2^(%s m_n); F_n: size/unit/divisor = 2^(%s m_n) [(6.11): -0.724]" % (nA, f(la(lL), m), f(lchi(nA+1), m), f(size(let, nA)-la(lL)+2, m)))
nb = first(lambda n: size(let, n) > -Fr(1725, 1000)*ms[n], nA)
print("  good bound reached at n = %d, if it stays resonant; P ~ chi_n/a_L = 2^(%s m_n)" % (nb, f(lchi(nb)-la(lL), ms[nb])))

print("\n(H2) {h,x+1,-x|h+1,0,0}, h = x^2+x, log2 h = log2 Y_1 - 1")
lh = lY(1)-1
lx = lh/2
let = [lh, lx, lx, lh, Fr(0), Fr(0)]
print("  V^(1) in S_{0,1}: 2^(-2.4 m_1) (h,h+1) * 2^(-2.4 m_1) (x,x+1; x >= Y_1^0.4) * A (0,0) = 2^(%s m_1); flat quotient 2^(%s m_1)"
      % (f(-Fr(48, 10)*ms[1]+lA, ms[1]), f(-Fr(24, 10)*ms[1]+lA, ms[1])))
for n in (1, 2, 3):
    m = ms[n]
    print("  n=%d status %s size/unit = 2^(%s m_n); divisor ~ 2|b| v_0 >= |b| A = 2^(%s m_n) > chi_{n+1} = 2^(%s m_n): removed at n = 1 for every v"
          % (n, ''.join(status(x, n) for x in let), f(size(let, n), m), f(lA, m), f(lchi(n+1), m)))

print("\n(H3) {h,(h+3)/2,0|h+1,(h-1)/2,1}, log2 h = log2 Y_1 - 1")
let = [lh, lh-1, Fr(0), lh, lh-1, Fr(0)]
for n in (1, 2, 3, 1000, 1500, 1800, 1900, 2000, 2100):
    m = ms[n]
    print("  n=%5d m_n/m_1=%.3f status %s size/unit = 2^(%s m_n); divisor ~ |b||v_0 - v_1| ~ 2^(%s m_n), chi_{n+1} = 2^(%s m_n)"
          % (n, float(Fr(m, ms[1])), ''.join(status(x, n) for x in let), f(size(let, n), m), f(lA-2, m), f(lchi(n+1), m)))
nb = first(lambda n: size(let, n) > -Fr(1725, 1000)*ms[n], 1)
print("  if it stays resonant, the good bound is violated at n = %d (m_n/m_1 = %.3f); P(|v_0-v_1| < chi_n) ~ 2^(%s m_0)" % (nb, float(Fr(ms[nb], ms[1])), f(lchi(nb)-lA+1, m0)))
