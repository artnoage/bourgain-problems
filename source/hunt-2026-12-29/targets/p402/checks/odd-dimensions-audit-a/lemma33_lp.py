# Discrete LP versions of Lemma 3.2 (constant 3) and Lemma 3.3(b) (constant 13; the text's own computation gives 7):
#  (L32) maximise g(x) subject to |g(x)+g(y)-g(x+y)|<=1 on a grid of [0,1], g(1)=0
#  (L33) maximise E(t), t<=t0^2, subject to |E(t)+E(t')-E(t+t')|<=1 and |tE(t')+t'E(t)-E(tt')|<=1 , t0=1/26.
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def lp32(N):
    rows, cols, vals, b = [], [], [], []; k = 0
    for i in range(N + 1):
        for j in range(i, N + 1 - i):
            for s in (1, -1):
                rows += [k] * 3; cols += [i, j, i + j]; vals += [s, s, -s]; b.append(1); k += 1
    A = coo_matrix((vals, (rows, cols)), shape=(k, N + 1)).tocsr()
    best = 0
    for x in range(N + 1):
        c = np.zeros(N + 1); c[x] = -1
        bd = [(None, None)] * N + [(0, 0)]
        r = linprog(c, A_ub=A, b_ub=b, bounds=bd, method="highs"); best = max(best, -r.fun)
    return best
def lp33(q, K=26):          # t0=1/K; coarse grid j/N, N=K*q, products lie on the fine grid i/N^2
    N = K * q; F = N * N // K                 # fine grid i/N^2, 0<=i<=F  (= t0)
    t = np.arange(F + 1) / N**2; rows, cols, vals, b = [], [], [], []; k = 0
    for i in range(F + 1):
        for j in range(i, F + 1 - i):
            for s in (1, -1):
                rows += [k] * 3; cols += [i, j, i + j]; vals += [s, s, -s]; b.append(1); k += 1
    for i in range(q + 1):
        for j in range(i, q + 1):
            for s in (1, -1):
                rows += [k] * 3; cols += [j * N, i * N, i * j]; vals += [s * i / N, s * j / N, -s]; b.append(1); k += 1
    A = coo_matrix((vals, (rows, cols)), shape=(k, F + 1)).tocsr()
    out = []
    lim = q * q                              # t0^2 = q^2/N^2
    for x in sorted(set([1, lim // 2, lim, F // 2, F])):
        c = np.zeros(F + 1); c[x] = -1
        r = linprog(c, A_ub=A, b_ub=b, bounds=[(-1e4, 1e4)] * (F + 1), method="highs"); out.append((t[x] * K * K, -r.fun))
    return out, k
if __name__ == "__main__":
    for N in (10, 20, 40, 60): print("Lemma 3.2, grid", N, ": sup|g| =", lp32(N), flush=True)
    for K, q in ((26, 1), (26, 2), (26, 3), (26, 4)):
        o, k = lp33(q, K); print(f"Lemma 3.3(b), t0=1/{K}, q={q}, {k} constraints: max E(t) at t/t0^2 =", ", ".join(f"{a:.2f}: {b:.3f}" for a, b in o), flush=True)
