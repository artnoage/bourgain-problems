#!/usr/bin/env python3
"""t4: exact check (rational arithmetic) of the exponent bookkeeping in Section 4.

Everything is a power of R; a number R^x is represented by x.  Notation: E=eps_E in (0,1), k>=1, c7=1/(100k), h/s >= R^(40(k+1)).
For fixed k all conditions are, after inserting the extreme values of e, monotone or linear in E and y, so the end points are checked
(E=0 is included as a limit, E=1 as the other one, and some values in between; k=1..200).
"strict" = there has to be room for a constant factor C (R large).
"""
from fractions import Fraction as Q
bad = []; slack = {}
def need(name, lhs, rhs, strict):
    """lhs <= rhs, with strict: lhs < rhs"""
    d = rhs-lhs
    if d < 0 or (strict and d == 0): bad.append((name, k, E, d))
    if name not in slack or d < slack[name][0]: slack[name] = (d, k, E)

for k in range(1, 201):
    c7 = Q(1, 100*k); hs = Q(40*(k+1))
    for E in [Q(0), Q(1, 1000), Q(1, 10), Q(1, 2), Q(9, 10), Q(1)]:
        # ---- Case 1: r'=R^-5, y in [c7/2, 21/20], |y-e/4| <= (E/8)(e/4)
        for y in (c7/2, Q(21, 20)):
            for q in (y/(1+E/8), y/(1-E/8)):         # q=e/4, M=R^q
                e = 4*q; s1 = -hs+5+2*k*e
                need("1: e<=5", e, Q(5), False)
                need("1: M>=R^(c7/3)", c7/3, q, True)
                need("1: s1<=c6 tau", s1, -e, True)
                need("1: s1<=R^-30", s1, Q(-30), False)
                need("1: R r' <= M^-2", 1-5, -2*q, True)
                need("1: M2 tau <= M^-2", (1+E/8)*q-e, -2*q, True)
                need("1: M^(1-E/8) c >= M^(1-E/2)", (1-E/2)*q, (1-E/8)*q, E > 0)
        need("1: r'<=eps in (4.2), eps=R_ver^(-1/2)>=R^(-1/2)", Q(-5), Q(-1, 2), True)
        # ---- Case 2: r'=R^(-2/3), y in [1/5,2/5], |y-(2k+1/4)e| <= (E/16)(e/4)
        need("2: y>=1/5", Q(1, 5), Q(9, 10)-Q(2, 3), True); need("2: y<=2/5", 1-Q(2, 3), Q(2, 5), True)
        for y in (Q(1, 5), Q(2, 5)):
            for e in (y/(2*k+Q(1, 4)+E/64), y/(2*k+Q(1, 4)-E/64)):
                q = e/4; s1 = -hs+Q(2, 3)+2*k*e; Yt = y-2*k*e
                need("2: e>=2/(25k)", Q(2, 25*k), e, False); need("2: e<=1/(4k)", e, Q(1, 4*k), False)
                need("2: M>=R^(2 c7)", 2*c7, q, False)
                need("2: r'<=tau", Q(-2, 3), -e, True)
                need("2: s1<=c6 tau", s1, -e, True); need("2: s1<=R^-30", s1, Q(-30), False)
                need("2: |Y tau^2k| <= M^(1+E/16)", Yt, (1+E/16)*q, False); need("2: |Y tau^2k| >= M^(1-E/16)", (1-E/16)*q, Yt, False)
                need("2: R^c7 tau <= M^(1/2-4)", c7-e, (Q(1, 2)-4)*q, False)
                need("2: |d| sigma tau <= M^-2", Yt-e, -2*q, True)
                need("2: |N| >= M^(1-E/2) for |Z-Z'|>=M^(-E/4)", (1-E/2)*q, Yt-E*q/4, E > 0)
                need("2: |N| <= M^(1+E/2)", Yt, (1+E/2)*q, E > 0)
                need("2: |c_j-c_j'| <= M^(1+E/2)", c7, (1+E/2)*q, True)
                need("2: (1.2) for close pairs: s1 <= M^(-E/4)", s1, -E*q/4, True)
                need("2: R s1^2 <= R^(-1/3)", 1+2*s1, Q(-1, 3), True)
        need("2: r'<=eps=R^(-1/10)", Q(-2, 3), Q(-1, 10), True)
print("violations:", bad if bad else "none")
for n, (d, kk, EE) in slack.items(): print(f"  {n:58s} least slack (exponent of R) = {str(d):>14s} = {float(d):.5f}  at k={kk}, eps_E={EE}")
