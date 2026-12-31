"""Finite form (Remark 4 of Section 7) on random sets E in F_2^n, |E| = t n  (floating point LP; illustration, not a proof).
For p in C_E, ||p||<=1, and c = c_*:  delta(p) = min { max_{a in E} |nu^(a)| : nu probability on G, int p dnu >= c }.
The hypothesis of Remark 4 fails for every delta >= delta(p).  If E has Sidon constant S, then delta(p) >= c/S (Remark 4, converse).
Theorem 1 (finite form) says: S(E) large => inf_p delta(p) small.   We take p = P/||P||, P = sum eps_a a with good signs.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
rng = np.random.default_rng(11)
cstar = np.exp(-2)/(3*np.sqrt(2))
def walsh(n):
    H = np.array([[1.0]])
    for _ in range(n): H = np.block([[H, H], [H, -H]])
    return H
def good_signs(C, tries=200, sweeps=6):
    best = None
    for _ in range(tries):
        e = rng.choice([-1.0, 1.0], size=C.shape[0])
        s = np.abs(e@C).max()
        if best is None or s < best[0]: best = (s, e.copy())
    s, e = best
    for _ in range(sweeps):                      # greedy sign flips
        P = e@C; imp = False
        for i in rng.permutation(len(e)):
            Q = P-2*e[i]*C[i]; q = np.abs(Q).max()
            if q < s: s = q; e[i] = -e[i]; P = Q; imp = True
        if not imp: break
    return s, e
def rank2(vals, n):
    rows = [int(v) for v in vals]; r = 0
    for b in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> b & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> b & 1: rows[i] ^= rows[r]
        r += 1
    return r
print("c_* = %.5f" % cstar)
print("  n   |E|  t=|E|/n   ||P||/|E| (1/||P||/|E| <= S)   delta(p) for c=c_*   delta(p) for c=1/4   (1/4)/S-bound: delta>=c/S")
for n in [8, 10]:
    H = walsh(n); N = 2**n
    for t in [1, 2, 4, 8, 16, 25]:
        if t*n >= N: continue
        E = np.array([1 << i for i in range(n)]) if t == 1 else rng.choice(np.arange(1, N), size=t*n, replace=False)
        C = H[E]
        s, e = good_signs(C)
        p = (e@C)/s
        out = []
        for c in [cstar, 0.25]:
            # variables nu(x) >= 0, delta;  minimise delta
            A_ub = np.vstack([np.hstack([C, -np.ones((len(E), 1))]), np.hstack([-C, -np.ones((len(E), 1))]), np.hstack([-p[None, :], np.zeros((1, 1))])])
            b_ub = np.concatenate([np.zeros(2*len(E)), [-c]])
            A_eq = np.hstack([np.ones((1, N)), np.zeros((1, 1))])
            res = linprog(np.concatenate([np.zeros(N), [1.0]]), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=[(0, None)]*(N+1), method='highs')
            out.append(res.fun)
        print("%3d %5d %6d      %.4f  (S >= %.3f)          %.5f             %.4f            product delta*S_lower: %.3f" % (n, len(E), t, s/len(E), len(E)/s, out[0], out[1], out[1]*len(E)/s))
