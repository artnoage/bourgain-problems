"""Exact (rational) check of the inequalities used in the second derivation of Lemma 8.1.

Notation (log2, x = m_n = 1 after scaling):  xm = m_{n-1}, xp = m_{n'}, lam = q*log2 w in [0, 3 xp].
   up(lam)  = max(-1.2 xp - lam, -2.4 xp)            = log2 u_{n'}(w)
   un(lam)  = max(-1.2 - lam, -2.4)                  = log2 u_n(w)
   bn(lam)  = max(-aa*xm + tau - lam, -2.4)          upper bound of log2 max(unit, a_j) at n, for j not active at n-1
   Phi = up - bn,   phi = up - un.
Claims:  (P1) Phi is nondecreasing in lam with slope <= 1,  Phi(0) = aa*xm - tau - 1.2 xp;
         (P2) phi <= Phi + 1.2 - aa*xm + tau;
         (P3) -2.385 xp - 2 max(0, aa*xm - 1.2 xp) <= -2*(aa) * ... (value at the kink xp = aa*xm/1.2).
All functions are piecewise linear in (lam) and (xm, xp); we check them at all break points for a fine rational grid of
(xm,xp), and the final maximum at the vertices of the linear pieces, where it is attained.
"""
from fractions import Fraction as F
import itertools

g = F(1, 10**4)
mu = F(1, 1000)
q, M = 10**8, 10**15
tau = F(2, 10**7)          # log2 <j>^q <= 2e-7 m_n for close modes (5.3)


def run(aa, label):
    def up(l, xp): return max(-F(6, 5) * xp - l, -F(12, 5) * xp)
    def un(l): return max(-F(6, 5) - l, -F(12, 5))
    def bn(l, xm): return max(-aa * xm + tau - l, -F(12, 5))
    ok1 = ok2 = ok0 = True
    grid = [F(i, 60) for i in range(0, 61)]
    for t in grid:
        xm = F(999, 1000)
        xp = t * xm
        brk = sorted({F(0), F(6, 5) * xp, F(6, 5), F(12, 5) - aa * xm + tau, 3 * xp})
        brk = [b for b in brk if 0 <= b <= 3 * xp]
        Phi = [up(l, xp) - bn(l, xm) for l in brk]
        phi = [up(l, xp) - un(l) for l in brk]
        ok0 &= (Phi[0] == aa * xm - tau - F(6, 5) * xp)
        for a, b, fa, fb in zip(brk, brk[1:], Phi, Phi[1:]):
            ok1 &= (0 <= fb - fa <= b - a)
        for fa, fb in zip(phi, Phi):
            ok2 &= (fa <= fb + F(6, 5) - aa * xm + tau)
    # final exponents: vertices of  xp in [0, xm]  with kink xp = aa*xm/1.2
    xm = F(999, 1000)
    verts = [F(0), aa * xm / F(6, 5), xm]
    base = max(-F(2385, 1000) * xp - 2 * max(F(0), aa * xm - F(6, 5) * xp) for xp in verts)   # four letters
    small = 2 * g + 6 * g + 6 * tau                       # 2 g x (unit of h) + 6 g x' (six letters) + tau terms
    E_supp = F(6, 5) - aa * xm + base + small             # h in supp k  (second derivation)
    base6 = max(-F(2385, 1000) * xp - 3 * max(F(0), aa * xm - F(6, 5) * xp) for xp in verts)  # six letters, no unit lost
    E_free = base6 + small
    print(label)
    print('  (P1) monotone, slope<=1:', ok1, '  Phi(0):', ok0, '  (P2):', ok2)
    print('  h in supp k     : E/x <= %.7f   ->  s*E/x = %.8f' % (float(E_supp), float(E_supp) / 10))
    print('  h not in supp k : E/x <= %.7f' % float(E_free))
    margin = -F(1753, 10000) - E_supp / 10
    print('  margin to 0.1753: %.3e (needed: factors <= 2^{1e-5 x}) ok: %s' % (float(margin), margin > F(1, 10**5)))


run(F(99, 100), 'Theorem 1 (a_j < 2^{-0.99 m_{n-1}}):')
run(F(98999, 100000), 'Theorem 2 (a_j <= 2^{-0.98999 m_{n-1}}, (13.6)):')

# text's own numbers
xm = F(999, 1000)
t = F(825, 1000)
print('text: -2.385x\'-4G at x\'=0.825x^- : %.6f x^-;  -3.585x\'-6G : %.6f x^-' % (float(-F(2385, 1000) * t), float(-F(3585, 1000) * t)))
print('text: 1.20021+0.0006-2.9576*0.999 = %.6f ; -1.9676*0.999+0.0006 = %.6f' % (float(F(120021, 100000) + F(6, 10**4) - F(29576, 10**4) * xm), float(-F(19676, 10**4) * xm + F(6, 10**4))))
