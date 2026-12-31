"""
Numerical evidence only (no part of any proof).
Finite form of the mechanism of Lemma 8: let nu be a measure on T^m with nu^(e_j) = 1 (j <= m) and nu^ = 0 at all signed sums
eps_0 e_{j_0}+...+eps_{2s} e_{j_{2s}}, s >= 1, j_0 < ... < j_{2s}, with the sign patterns that occur in (G1):
   'alt'  = (1,-1,1,...,-1,1)          (Steps 4 and 6(-))
   'end'  = (-1,1,-1,1,...,-1,1,1)     (Steps 5 and 6(+))
By the moment argument of Lemma 8 the minimal norm N_m must tend to infinity with m.  Computed on the grid (Z/L)^(m-1)
(one variable is removed by homogeneity: the sum of the coefficients is 1):
  value on the grid = upper bound for N_m;  the dual polynomial, checked on a finer grid, gives a (numerical) lower bound.
"""
import itertools, sys, time
import numpy as np, scipy.sparse as sp, clarabel
def patterns(kind, s):
    return tuple((-1)**i for i in range(2*s+1)) if kind == 'alt' else (-1, 1)*s+(1,)
def freqs(kind, m):
    out = {}
    for j in range(m):
        v = [0]*m; v[j] = 1; out[tuple(v)] = 1.0
    for s in range(1, (m-1)//2+1):
        p = patterns(kind, s)
        for J in itertools.combinations(range(m), 2*s+1):
            v = [0]*m
            for e, j in zip(p, J): v[j] = e
            out[tuple(v)] = 0.0
    return list(out), np.array(list(out.values()))
def grid(L, dim, shift=0.0):
    return np.stack(np.meshgrid(*[2*np.pi*(np.arange(L)+shift)/L]*dim, indexing='ij'), -1).reshape(-1, dim)
def solve(A, F, X):
    """max Re sum c_a F_a, |sum c_a e^{i a.x}| <= 1 on X;  c real is no restriction (F real)."""
    ph = X@A.T; C, S = np.cos(ph), np.sin(ph); g, k = ph.shape
    G = np.zeros((3*g, k)); G[1::3] = -C; G[2::3] = -S
    b = np.zeros(3*g); b[0::3] = 1
    st = clarabel.DefaultSettings(); st.verbose = False
    sol = clarabel.DefaultSolver(sp.csc_matrix((k, k)), -F, sp.csc_matrix(G), b, [clarabel.SecondOrderConeT(3)]*g, st).solve()
    return np.array(sol.x), -sol.obj_val, str(sol.status)
if __name__ == "__main__":
    for kind in ('alt', 'end'):
        for m in range(3, 7):
            A, F = freqs(kind, m); A = np.array(A)[:, 1:]
            L = {3: 24, 4: 14, 5: 10, 6: 7}[m]; t0 = time.time()
            c, val, st = solve(A, F, grid(L, m-1))
            Lf = {3: 96, 4: 48, 5: 24, 6: 14}[m]; sup = 0
            for sh in (0, .5):
                X = grid(Lf, m-1, sh)
                for B in np.array_split(X, max(1, len(X)//200000)): sup = max(sup, abs(np.exp(1j*(B@A.T))@c).max())
            print(f"{kind} m={m}: frequencies {len(A)}, N_m <= {val:.4f}, numerically >= {val/sup:.4f}  ({st}, {time.time()-t0:.1f} s)", flush=True)
