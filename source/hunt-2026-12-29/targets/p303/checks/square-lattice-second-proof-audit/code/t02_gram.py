"""Independent check of (3.2), (3.7), (3.8), (3.9), (3.10): V from V_-(b2), V_-(b1 via (3.7)), V_+(b2), V_+(b1); integer vector delta of norm -2."""
import numpy as np, sys, itertools
from pairings import *
from flint import fmpz_mat, fmpz

def relation(vals, scale=10**12):
    """small integer relation sum k_i vals_i = 0 by LLL; returns the shortest candidate and its residual"""
    n = len(vals)
    M = fmpz_mat(n, n+1, [0]*(n*(n+1)))
    for i in range(n):
        M[i, i] = fmpz(1); M[i, n] = fmpz(int(round(vals[i]*scale)))
    L = M.lll()
    rows = [[int(L[i, j]) for j in range(n)] for i in range(n)]
    best = rows[0]
    return best, sum(a*b for a, b in zip(best, vals)), rows

def delta_check(R):
    """(M, m_b, mu_1, m_1..m_4) with M(X^2+|t|^2)/2 + m_b + M - 2 t0 mu_1 - (1/2) sum t_i m_i = 0"""
    t0, t, X2 = R['t0'], R['t'], R['X2']
    al = (X2+2*t0**2+0.5*sum(x*x for x in t))/2
    vals = [al+1, 1.0, -2*t0]+[-x/2 for x in t]
    k, res, rows = relation(vals)
    if k[0] < 0 or (k[0] == 0 and [a for a in k if a][0] < 0): k = [-a for a in k]
    M, mb, mu, m = k[0], k[1], k[2], k[3:]
    lhs = 4*mu*mu+sum(a*a for a in m); rhs = 4*M*M+4*M*mb+4
    return k, res, lhs == rhs, lhs, rhs

if __name__ == '__main__':
    seed = int(sys.argv[1]); nc = int(sys.argv[2]); want = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    area = len(sys.argv) > 4
    rng = np.random.default_rng(seed); done = 0; cnt = {}
    while done < nc:
        C = haar(rng); q = qcoef(C)
        real, ins, D = levels(q, C=C)
        if want and len(real) not in want: continue
        if want and cnt.get(len(real), 0) >= nc//len(want)+1: continue
        Pd = Periods(C); done += 1; cnt[Pd.r] = cnt.get(Pd.r, 0)+1
        A = gram_check(Pd.minus, Pd.P); B = gram_check(Pd.plus, Pd.P)
        out = 'r %2d %-34s empty %d ' % (Pd.r, Pd.K.word(), A['empty'])
        if A['V'] is not None:
            rel = abs(A['V']-B['V'])/A['V']
            out += 'V- %.10f relerr(V-,V+) %.1e ' % (A['V'], rel)
            if A['e37'] is not None: out += '(3.7) %.1e %.1e ' % (A['e37'], B['e37'])
            out += '(3.3) %.1e %.1e ' % (A['e_n'], B['e_n'])
            for T, nm in ((A, '-'), (B, '+')):
                k, res, ok, l, rr = delta_check(T)
                out += '| delta%s %s res %.0e norm(3.9) %s ' % (nm, k, res, ok)
        if area: out += '| area V %.6f' % area_V(q, ins, real, 60)
        print(out, flush=True)
