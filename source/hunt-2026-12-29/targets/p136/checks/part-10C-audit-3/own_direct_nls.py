# Task (g): potentials u with 2 or 3 open gaps; the actions I_n are computed from the discriminant Delta(lambda,u) of the potential
# (integration of f_x = U f), H_S = int |u_x|^2+|u|^4 from the potential; second differences of H_S as a function of these I_n are compared
# with the right side of (60.5).  Also: 4 e_k against first differences, and the edge formula of the second derivation.
from nlslib import *
import sys, time
from multiprocessing import Pool
f = lambda x, n=22: mp.nstr(mp.mpf(gmpy2.digits(x) if False else str(x)), n)
CASES = [
 ([-1, 0, 1], ['0.7', '1.3', '0.4'], ['0.9', '-0.5', '0.3']),
 ([-1, 0, 1], ['2.1', '0.35', '3.0'], ['0.2', '1', '0.6']),
 ([0, 1],     ['1.1', '0.8'],        ['1', '-1']),
 ([0, 3],     ['0.5', '2.5'],        ['0.7', '0.4']),
 ([-2, -1, 1],['0.9', '1.7', '0.6'], ['-0.3', '0.8', '0.5']),
]
def start(idx, I):
    N2 = sum(I); g = []
    for k, i in zip(idx, I):
        r = gmpy2.sqrt(i); c = PI * k + (N2 / (2 * PI * k) if k else 0); g += [c - r * mpfr('0.8'), c + r * mpfr('0.8')]
    for q in range(1, len(g)):
        if g[q] <= g[q - 1]: g[q] = g[q - 1] + mpfr('0.1')
    return g
def one(a):
    idx, e = a; pot = Potential(e); m, H = pot.integrals()
    ed = [edge_from_Delta(pot, idx[q // 2], e[q] + (mpfr('1e-9') if q % 2 else -mpfr('1e-9'))) for q in range(len(e))]
    I = [action_from_Delta(pot, k, ed[2 * j], ed[2 * j + 1]) for j, k in enumerate(idx)]
    return pot.period_defect(), max(abs(x - y) for x, y in zip(ed, e)), m, H, I
if __name__ == '__main__':
    with Pool(8) as pool:
        for idx, I0, h in CASES:
            t0 = time.time(); I0 = [mpfr(x) for x in I0]; h = [mpfr(x) for x in h]; s = mpfr('1e-5')
            e0 = newton_branch(start(idx, I0), idx, I0); es = []
            for r in (-2, -1, 0, 1, 2): es.append(e0 if r == 0 else newton_branch(e0, idx, [a + r * s * b for a, b in zip(I0, h)]))
            res = pool.map(one, [(idx, e) for e in es])
            print('gaps', idx, 'I', [f(x, 6) for x in I0], 'h', [f(x, 4) for x in h])
            print('  period defect of u           ', f(max(r[0] for r in res), 3), '  edges of Delta minus branch points', f(max(r[1] for r in res), 3))
            errI = max(abs(r[4][j] - (I0[j] + q * s * h[j])) for q, r in zip((-2, -1, 0, 1, 2), res) for j in range(len(idx)))
            print('  max |I_n(from Delta)-(I+sh)_n|', f(errI, 3), '  |int|u|^2 - sum I_n|', f(max(abs(r[2] - sum(r[4])) for r in res), 3))
            H = [r[3] for r in res]
            d1 = (H[0] - 8 * H[1] + 8 * H[3] - H[4]) / (12 * s); d2 = (-H[0] + 16 * H[1] - 30 * H[2] + 16 * H[3] - H[4]) / (12 * s * s)
            c = Curve(e0); w, E = c.wE(); v, rho, p = c.hess(h); v2 = c.hess_edges(h)
            print('  dH_S(h): difference', f(d1), '  4 sum e_k h_k', f(4 * sum(a * b for a, b in zip(E, h))))
            print('  D2H_S(h,h): second difference', f(d2), '  (60.5)', f(v), '  rel. diff', f(abs(d2 / v - 1), 3))
            print('  edge formula 16 sum_e Q p^2/(P R\')', f(v2), '  minus (60.5):', f(v2 - v, 3))
            print('  4(sum h)^2 =', f(4 * sum(h)**2, 8), '  D2H_S*(h,h) =', f(v - 4 * sum(h)**2, 12), '  rho_k', [f(r, 6) for r in rho], '  time', round(time.time() - t0, 1), flush=True)
