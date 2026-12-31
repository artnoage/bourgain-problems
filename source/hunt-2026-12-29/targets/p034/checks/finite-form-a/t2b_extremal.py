r"""
T2b. The constant in (3.2) cannot be 1, even in F_2-spaces: F_1 = F_2 = F_2^n \ {0}, phi = 1 on F_1, -1 on F_2.
Each block has quotient norm 1 (unit mass at 0), the union has quotient norm 2 - 2^{1-n}.
Also: complex example for Lemma 3.3 inside (3.2): M blocks Z_q\{0}, phi_m = exp(2 pi i m/M) (unit masses at 0 with rotated phases): ratio tends to pi/... (LP not available, computed by the primal problem on a grid of phases).
"""
import itertools, numpy as np
from scipy.optimize import linprog
def chars2(n):
    N = 2**n
    return np.array([[1 - 2*(bin(g & x).count('1') & 1) for x in range(N)] for g in range(N)], dtype=float)
def qn(phi, A):
    N = A.shape[1]
    r = linprog(np.ones(2*N)/N, A_eq=np.hstack([A, -A])/N, b_eq=phi, bounds=(0, None), method='highs')
    return r.fun
for n in (1, 2, 3):
    M = chars2(n); N = 2**n
    pts = list(itertools.product(range(N), range(N)))
    A1 = np.array([[M[g, x] for x, y in pts] for g in range(1, N)])
    A2 = np.array([[M[g, y] for x, y in pts] for g in range(1, N)])
    phi = np.concatenate([np.ones(N-1), -np.ones(N-1)])
    print(n, 'block norms', round(qn(np.ones(N-1), M[1:]), 6), 'union', round(qn(phi, np.vstack([A1, A2])), 6), 'expected', 2-2.0**(1-n))
# complex: p_m(x) = conj(phase_m) * (q*1_{x=0} - 1)/q ; value sum_m (q-1)/q ; sup norm = max over subsets J of | sum_{m in J} conj(ph_m)(q-1)/q - sum_{m notin J} conj(ph_m)/q |
for Mb, q in ((3, 50), (6, 200), (12, 2000), (200, 10**6)):
    ph = np.exp(2j*np.pi*np.arange(Mb)/Mb)
    big = (q-1)/q; small = 1/q
    th = np.linspace(0, 2*np.pi, 20001)
    sup = max(np.maximum((np.exp(-1j*t)*np.conj(ph)).real*big, -(np.exp(-1j*t)*np.conj(ph)).real*small).sum() for t in th)
    print('complex blocks', Mb, 'Z_%d' % q, 'lower bound for the ratio', Mb*big/sup)
