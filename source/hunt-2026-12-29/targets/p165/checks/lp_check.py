# Check of the (explicitly unproved) remark in Section 7 of RESULT.md: with theta=L^-a, l=L^-b, K=L^k, n_*=L^nu, log D0=L^d (L=Lambda),
# in the limit delta->0, v1->1, the exponent conditions of Section 3 are a linear program; for which p is it feasible (max slack > 0)?
import numpy as np
from scipy.optimize import linprog

def slack(p, verbose=False):
    a1 = 1 / (p - 1); g = 2 * (p - 1) / (p + 3)
    # variables: a,b,k,nu,d,l1,s ; maximize s ; constraints written as  c.x + s <= rhs
    A, B, names = [], [], []
    def le(ca, cb, ck, cn, cd, cl, rhs, name, sl=1):
        A.append([ca, cb, ck, cn, cd, cl, sl]); B.append(rhs); names.append(name)
    le(0, -1, 1, 1, 0, 0, 1, 'K l n* < L')                       # Lemma 2, exponential moment
    le(0, 0, 0, 1, 1, 0, 1, 'n* log D0 < L')                     # Lemma 2, union bound over families
    le(-1, 0, 0, 0, -1, 0, -1, 'Gamma0 < log D0')                # 1-a < d (Gamma0 = L^{1-a-})
    le(1, 0, 0, 0, 0, 0, 1, 'theta L >> 1')                      # a<1
    le(0, 0, 0, 0, 1, 0, 1, 'log D0 < L')
    le(0, 1, -1, 0, 0, 0, 0, 'K l >> 1')
    le(0, 0, -.5, 0, 0, 0, a1 - .5, 'E1')
    le(0, 0, 1.5, 0, 0, -1, -.5, 'l1 >= 1/2+3k/2', 0)
    le(0, 0, 0, 0, 0, -1, -2 * p / (p + 3), 'l1 >= 2p/(p+3)', 0)
    le(-1, 0, 0, -1, 0, 1, (p + 5) / 2 * a1 - 1, 'E2')           # nu > -a+1+l1-(p+5)a1/2
    le(1, 0, 0, 0, 0, -1, -a1, 'E3')                             # tau <= theta/2
    le(0, 1, 0, 0, 0, 0, .5, 'E4')
    S = (9 - p) / 2 * a1                                         # sigma_* = 1 - a + S
    q = p + 1
    le(1, -3 * (p - 1) / (2 * q), 0, (p - 5) / (2 * q), 0, 0, 1 + S - (p + 7) / (2 * q), 'E5i')
    le(0, 2 / q, 0, 0, 0, 0, 1 + S - (p + 3) / q, 'E5ii')
    le(0, (p + 5) / q, 0, (p - 3) / q, 0, 0, 1 + S - 4 / q, 'E5iii')
    le(0, -(p - 1) / q, -1, 0, 0, 0, 1 + S - g - (p + 3) / q, 'E5iv')
    le(0, 4 / q, -1, (p - 3) / q, 0, 0, 1 + S - g - 4 / q, 'E5v')
    r = linprog([0, 0, 0, 0, 0, 0, -1], A_ub=A, b_ub=B, bounds=[(0, 1), (0, 1), (0, 3), (0, 1), (0, 1), (0, 6), (None, 1)], method='highs')
    if verbose:
        act = [nm for nm, row, b in zip(names, A, B) if abs(np.dot(row, r.x) - b) < 1e-9]
        print(f"p={p}: slack {r.x[-1]:.5f}  a={r.x[0]:.4f} b={r.x[1]:.4f} k={r.x[2]:.4f} nu={r.x[3]:.4f} d={r.x[4]:.4f} l1={r.x[5]:.4f}  active: {act}")
    return r.x[-1]

for p in (5, 5.1, 5.25, 5.3, 5.34, 5.35, 5.36, 5.4): slack(p, True)
lo, hi = 5.0, 6.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if slack(mid) > 0 else (lo, mid)
print("feasible for p <", lo)
