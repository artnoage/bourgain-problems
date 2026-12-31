"""Exponent counts of Sections 3 and 5 of NOTE-BEYOND-THE-ENERGY-EXPONENT.md (exact, sympy / rationals).

Part 1: algebra of Lemma 5.2 (Case 2 of Prop. 3.3) and of the proof without heat flow in Section 5 of the report (called LP variant here).
Part 2: model examples. alpha^2 labels, all caps with equal coefficients, focused at one point; the labels fill a
        k-dimensional plane between the scales r_1 = alpha^{-l1} and r_2 = alpha^{-l1-2/k} (one cluster of diameter r_1).
        ell = log_alpha(1/r).
          x(ell)  = k (ell-l1)_+                         mean of |F|^2 at scale r is alpha^{2-x}
          c(ell)  = k (ell-l1)_+ + (ell-2 l1)_+          density of the level set at scale r is alpha^{-c}
          M_D(ell)= (ell-l1)_+  for D not orthogonal to the plane, 0 for D orthogonal to it
          E = alpha^e |U|,  e = 2(k+2)/k
        (l1 = 0: "all caps equal coefficients focused at one point"; k < n-1 : "caps in one slab").
        We test the general forms (with the exponent e in place of 2 q_0)
          (4.3a)   c <= q x + (e - 2q)
          (F2)     max( e - q(2-xb) , e - q(2-xb) + (2-q)(xb-xa) - (q-1) Ma ) >= 2(xb-xa) + ca          [Case 2]
          (LP)     xb <= xa   or   e - (q-1)(q/2) Ma >= q(2-xa) + ca                                      [LP variant]
          (F1)     max( cb , min_j-type event exponent ) >= w sum (xb-xa) + ca                            [Case 1]
"""
from fractions import Fraction as Fr
import sympy as sp

q, xa, xb, ca, cb, Kp, q0, e = sp.symbols("q x_a x_b c_a c_b K_plus q_0 e")
print('--- Part 1')
# (3.10) in Case 2: Pi_i * closed-direction cost * E/|U| <= alpha^{2(xb-xa)+ca}
lhs = (2 - q) * (xb - xa) - q * (2 - xb) - (q - 1) * Kp + 2 * q0
rhs = 2 * (xb - xa) + ca
print('(3.10): lhs-rhs =', sp.expand(lhs - rhs), '  = q x_a - c_a - (q-1)K^+ + 2(q_0-q):',
      sp.simplify(lhs - rhs - (q * xa - ca - (q - 1) * Kp + 2 * (q0 - q))) == 0)
# conclusion (3.11) Case 2 at equality: q xb - ca = 2(xb-xa)
sol = sp.solve(sp.Eq(q * xb - ca, 2 * (xb - xa)), xb)[0]
print('(3.11) Case 2 at equality: x_b =', sp.simplify(sol))
C6, c3, d0, K = sp.symbols('C_6 c_3 d_0 K')
print('   with x_a = (c_a + C_6 c_3)/q + d_0 K :', sp.simplify(sol.subs(xa, (ca + C6 * c3) / q + d0 * K) - ca / q))
# LP variant
z = q * (2 - xa) + ca - (2 * q0 - (q - 1) * q / 2 * Kp)
print('LP variant: q(2-x_a)+c_a <= 2q_0-(q-1)(q/2)K^+  <=>  (q-1)(q/2)K^+ <= q x_a - c_a + 2(q_0-q):',
      sp.simplify(z - ((q - 1) * q / 2 * Kp - (q * xa - ca) - 2 * (q0 - q))) == 0)

print('--- Part 2')
pos = lambda t: t if t > 0 else Fr(0)
stat = dict(n43=0, F2=0, LP=0, F1=0)
mins = {}
bad = []


def upd(key, val, tag):
    if key not in mins or val < mins[key][0]:
        mins[key] = (val, tag)
    if val < 0:
        bad.append((key, val, tag))


for n in range(4, 9):
    Q0 = Fr(n - 1, n - 2)
    for k in range(1, n):
        eexp = Fr(2 * (k + 2), k)
        for l1 in [Fr(0), Fr(1, 10), Fr(1, 4), Fr(1, 2), Fr(1)]:
            L2 = l1 + Fr(2, k)
            grid = [L2 * Fr(i, 24) for i in range(25)]
            X = lambda l: k * pos(l - l1)
            Cc = lambda l: k * pos(l - l1) + pos(l - 2 * l1)
            M = lambda l: pos(l - l1)
            # (H) for the example itself needs 2q <= e, i.e. q <= (k+2)/k; for all k <= n-1: q <= (n+1)/(n-1)
            qcrit = Fr(n + 1, n - 1)
            for qq in [Q0 - Fr(1, 100), Q0, min(Q0 + Fr(1, 20), qcrit), qcrit]:
                for l in grid:
                    upd('4.3a', qq * X(l) + eexp - 2 * qq - Cc(l), (n, k, l1, qq, l))
                for i, la in enumerate(grid):
                    for lb in grid[i:]:
                        a, b, c_a, c_b, Ma = X(la), X(lb), Cc(la), Cc(lb), M(la)
                        r = 2 * (b - a) + c_a
                        f2 = max(eexp - qq * (2 - b), eexp - qq * (2 - b) + (2 - qq) * (b - a) - (qq - 1) * Ma)
                        upd('F2', f2 - r, (n, k, l1, qq, la, lb))
                        if b > a:
                            upd('LP', eexp - (qq - 1) * qq / 2 * Ma - qq * (2 - a) - c_a, (n, k, l1, qq, la, lb))
                        # Case 1: n-1 waves with the same exponents, w = 1/(n-2) (limit eps_w -> 0), kappa_m = 0.
                        # If the direction e_l is orthogonal to the plane there are no events (M = 0 and no frequency).
                        w = Fr(1, n - 2)
                        ev = eexp - qq * (2 - b) - (qq - 1) * Ma
                        r1 = w * (n - 1) * (b - a) + c_a
                        if qq <= Q0:
                            upd('F1', max(c_b, ev) - r1, (n, k, l1, qq, la, lb))
for key, v in mins.items():
    print(key, ': min of (right side - left side) =', v[0], ' at (n,k,l1,q,la[,lb]) =', tuple(str(t) for t in v[1]))
print('violations:', len(bad))
for b in bad[:10]:
    print('   ', b[0], b[1], tuple(str(t) for t in b[2]))

print('--- the two extremal examples at q = q_0, l1 = 0')
for n in range(4, 9):
    Q0 = Fr(n - 1, n - 2)
    for k in (n - 1, n - 2):
        eexp = Fr(2 * (k + 2), k)
        print(f'n={n} k={k}: c/x = {Fr(k + 1, k)}, q_0 = {Q0}, e - 2q_0 = {eexp - 2 * Q0}'
              f'  (hypothesis (4.5a) needs e <= 2q_0)', ' (5.1) with equality' if Fr(k + 1, k) == Q0 else '')
