#!/usr/bin/env python3
"""Walk-through of single quadruples through the scheme with exact thresholds (integers / Fractions for all exponents).
M = 10^15, m_0 = M^2 = 10^30, log2 A = -(0.99 m_0 + 2.5).  L_j = log2 j is an exact rational for the long quadruples."""
from fractions import Fraction as F
from math import log2
q, M = 10**8, 10**15
m0 = 10**30
mu, g = F(1, 1000), F(1, 10**4)
lA = -(F(99, 100)*m0 + F(5, 2))
ms = [m0]
while ms[-1] < 8*m0: ms.append(-((-ms[-1]*1001)//1000))          # ceil(1.001 m)
n2 = next(n for n, m in enumerate(ms) if 10*m >= 21*m0)
r = lambda x: float(F(x)/m0)
print(f"n_2 = {n2},  m_(n_2)/m_0 = {r(ms[n2]):.6f},  m_(n_2-1)/m_0 = {r(ms[n2-1]):.6f}")
def la(L): return lA - M*L                       # log2 a_j
def first(cond):
    return next((n for n, m in enumerate(ms) if cond(n, m)), None)
def events(name, Ls):
    print(f"\n{name}")
    out = {}
    for nm, L in Ls:
        a = la(L)
        dyn = first(lambda n, m: L <= F(3*m, q))
        close = first(lambda n, m: a >= -(F(101, 100)+g)*m - q*L)
        act1 = first(lambda n, m: a >= 1-m)
        act = first(lambda n, m: a >= -F(99, 100)*m)
        out[nm] = (dyn, close, act1, act)
        f = lambda n: "-" if n is None else f"{n} ({r(ms[n]):.4f})"
        print(f"  mode {nm}: log2 j = {float(L):.6g}, log2 a_j = {r(a):.6f} m_0; dynamic from n = {f(dyn)}, close from {f(close)}, in A'_n from {f(act1)}, active from {f(act)}")
    return out
def quad(name, Ls, lkz):
    """lkz = log2 kappa.z (float or Fraction)"""
    out = events(name, Ls)
    acts = [out[nm][3] for nm, _ in Ls]
    n_act = min(x for x in acts if x is not None)
    n_dyn = max(out[nm][0] for nm, _ in Ls)
    weak_to = min(n_act, n2) - 1
    print(f"  all four modes dynamic from n = {n_dyn}; weak for {n_dyn} <= n <= {weak_to}, strong from n = {max(n_dyn, weak_to+1)}")
    n = max(n_dyn, weak_to+1); m = ms[n]
    div = 2*lA + F(lkz) - log2(25)                # b = 1: (b^2/25) A^2 kappa.z
    chi = -(1-mu/8)*ms[n+1]
    tw = max(la(L) for _, L in Ls)
    print(f"  generation of removal n = {n} (m_n = {r(m):.4f} m_0): log2 of (b^2/25)A^2 kappa.z = {r(div):.6f} m_0, log2 a_a (size of the twist term) = {r(tw):.6f} m_0, log2 chi_(n+1) = {r(chi):.6f} m_0")
    if n >= n2 and n < n_act:
        print(f"     no mode active: Lemma 6.5 applies, margin (divisor / 2 chi) = 2^({r(div-chi-1):.4f} m_0); twist/divisor = 2^({r(tw-div):.4f} m_0)")
        k = n_act
        dv = min(div+(1-mu/8)*ms[t+1]-1 for t in range(n, k))
        print(f"     smallest margin for n = {n}..{k-1}: 2^({r(dv):.4f} m_0); from n = {k} on a mode is active: Lemma 7.1, P(|div| <= chi) <= 32 * 2^(m_n) chi_(n+1) = 2^({r(ms[k]-(1-mu/8)*ms[k+1]+5):.6f} m_0)")
    else:
        print(f"     a mode is active: Lemma 7.1, probability of |divisor| <= chi_(n+1) is <= 32*2^(m_n) chi_(n+1) = 2^({r(m-(1-mu/8)*ms[n+1]+5):.6f} m_0)")
    return out
# (1,8;4,7): kappa.z = 46800/50176
quad("quadruple (1,8;4,7)", [("1", F(0)), ("8", F(3)), ("4", F(2)), ("7", F(log2(7)))], log2(46800/50176))
# a, 3a+5, a+3, 3a+4   (log2 of the modes up to an error 2^-L_a)
for La in (F(11, 10)*10**15, F(15, 10)*10**15):
    l3 = F(log2(3))
    quad(f"quadruple (a,3a+5;a+3,3a+4), log2 a = {float(La):.3g}", [("a", La), ("b=3a+5", La+l3), ("c=a+3", La), ("d=3a+4", La+l3)], F(log2(160/27))-3*La)
# b >> a: a = 2^x, c = 2^(2x) (c-a even or odd as needed), b ~ d ~ c^2/2
La = F(11, 10)*10**15
quad("quadruple with b >> a: log2 a = 1.1e15, c ~ a^2, b ~ d ~ c^2/2 = a^4/2", [("a", La), ("b", 4*La-1), ("c", 2*La), ("d", 4*La-1)], -2*La)
# monomial |q_1|^2 q_a q_b conj(q_c q_d) and target
for La in (F(11, 10)*10**15,):
    m = ms[n2]
    sz = lA + (la(La)+la(La+F(log2(3)))*1)
    print(f"\nlong quadruple, log2 a = 1.1e15: size of |q_1|^2 q_a q_b conj(q_c q_d) = 2^({r(sz):.4f} m_0);  divided by the smallest unit of its modes (2^(-1.01..m) close or 2^(-1.6 m)): at n_2 >= {r(sz+F(101,100)*m):.4f}, <= {r(sz+F(16,10)*m):.4f};  target -S_*(m_n2) = -{r(max(F(6,10)*m0+F(11,10)*m, F(14,10)*m)):.4f}")
