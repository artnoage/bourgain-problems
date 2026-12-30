# A test at LARGE depth. T = regular tree of depth g, every inner node has 2^n children numbered by the signs, W = span of the
# coordinate functions (the example of Remark 4 repeated on g levels). In L_1/Y = X_*(T,W) take y_0 = c_0*1 and y_{k,i} = c_k r_i^{(k)} + Y
# (r_i^{(k)} = i-th sign of the k-th level). By the sign symmetries of the tree E||sum xi_j y_j|| = ||sum y_j|| = V(c), and
#    V(c) = max { c_0 x(root) + sum_k c_k sum_i E a_i(Q_{k-1}) : x in X(T,W), ||x|| <= 1 },   Q_{k-1} the random node of level k-1.
# Dynamic programming: U_{g+1} = 0, U_k(x) = max { c_k s + E U_{k+1}(x + (s/n)(eps_1+...+eps_n)) : 0 <= s <= 1-|x| }.
# (U_k is concave; by symmetry and concavity the optimal a_i are equal.) V = max_x (c_0 x + U_1(x)).
# Linear interpolation of a concave function lies below it, so the computed V is a lower bound and the quotient
#    q(c) = (c_0^2 + n sum c_k^2)^{1/2} / V(c)   (a lower bound of the cotype 2 constant for signs)  is computed from above.
import numpy as np, sys
from math import comb
from scipy.optimize import minimize

def make(n, NX, NS):
    x = np.linspace(-1, 1, 2 * NX + 1)
    pr = np.array([comb(n, l) for l in range(n + 1)], float) / 2 ** n
    st = np.array([(n - 2 * l) / n for l in range(n + 1)])
    xp = x[NX:]                                    # x >= 0 (U_k is even)
    fr = np.linspace(0, 1, NS + 1)
    S = (1 - xp)[:, None] * fr[None, :]            # controls
    P = np.abs(xp[:, None, None] + S[:, :, None] * st[None, None, :])
    pos = np.minimum(P * NX, NX); i0 = np.minimum(pos.astype(int), NX - 1); w = pos - i0
    return xp, S, pr, i0, w

def V(c0, c, n, tab):
    xp, S, pr, i0, w = tab
    U = np.zeros(len(xp))
    for ck in reversed(c):
        E = ((1 - w) * U[i0] + w * U[i0 + 1]) @ pr
        U = np.max(ck * S + E, axis=1)
    return np.max(c0 * xp + U)

print('constant profile c_1 = ... = c_g = 1, c_0 = 0: q = sqrt(n g)/V')
gs = [1, 2, 3, 5, 10, 30, 100, 300, 1000]
print('%3s ' % 'n' + ' '.join('g=%-6d' % g for g in gs))
for n in [1, 2, 3, 4, 6, 8]:
    tab = make(n, 400, 200); out = []
    U = np.zeros(401); xp, S, pr, i0, w = tab; g = 0
    for g in range(1, 1001):
        E = ((1 - w) * U[i0] + w * U[i0 + 1]) @ pr
        U = np.max(S + E, axis=1)
        if g in gs: out.append(np.sqrt(n * g) / U[0])
    print('%3d ' % n + ' '.join('%8.4f' % o for o in out), flush=True)

print('\nlargest q(c) found over all profiles (c_0, c_1, ..., c_g) (local maximisation, 30 random starts)')
rng = np.random.default_rng(1)
GS = [1, 2, 3, 4, 6, 8, 12]
print('%3s %9s ' % ('n', 'sqrt(n+1)') + ' '.join('g=%-6d' % g for g in GS) + '   best profile for the largest g')
for n in [1, 2, 3, 4, 6]:
    tab = make(n, 60, 40); fine = make(n, 400, 200); out = []; warm = None
    for g in GS:
        def q(c, tab=tab):
            c = np.abs(c); v = V(c[0], c[1:], n, tab)
            return -np.sqrt(c[0] ** 2 + n * np.sum(c[1:] ** 2)) / v if v > 0 else 0
        best = None
        starts = [np.exp(rng.normal(size=g + 1) * rng.choice([.3, 1, 2])) for _ in range(30)]
        starts += [np.r_[1., 1., np.full(g - 1, 1e-3)]]
        if warm is not None:
            starts += [np.r_[warm, np.full(g + 1 - len(warm), 1e-2)], np.r_[warm[0], np.full(g + 1 - len(warm), 1e-2), warm[1:]]]
        for c in starts:
            r = minimize(q, c, method='Nelder-Mead', options=dict(maxiter=400 * (g + 1), xatol=1e-4, fatol=1e-6, adaptive=True))
            if best is None or r.fun < best.fun: best = r
        warm = np.abs(best.x); out.append(-q(best.x, fine))
    print('%3d %9.4f ' % (n, np.sqrt(n + 1)) + ' '.join('%8.4f' % o for o in out) + '   ' + ' '.join('%.3f' % t for t in warm / warm.max()), flush=True)
