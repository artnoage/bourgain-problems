# Attempt to break the uniformity in Prop. 60.3 / 60.5: actions I_n = a q^|n|, |n| <= m (quantized curves, w = pi n in the gap n), m = 0..4.
# Smallest and largest eigenvalue of -D2H_S^* ; also with the additions 2^-|n|/m of 60.5 for a potential with closed gaps.
from nlslib import *
import nlslib, numpy as np, time
f = lambda x, n=8: mp.nstr(mp.mpf(str(x)), n)
nlslib.NGL = 200
def start(idx, I):
    N2 = sum(I); g = []
    for k, i in zip(idx, I):
        r = gmpy2.sqrt(i); c = PI * k + (N2 / (2 * PI * k) if k else 0); g += [c - r * mpfr('0.8'), c + r * mpfr('0.8')]
    for q in range(1, len(g)):
        if g[q] <= g[q - 1]: g[q] = g[q - 1] + mpfr('0.1')
    return g
def curve(idx, I, M=300):
    # continuation in the size of the actions, so that Newton starts close to the solution
    e = None
    for s in ('0.05', '0.2', '0.5', '1'):
        J = [i * mpfr(s) for i in I]
        e = newton_branch(start(idx, J) if e is None else e, idx, J, M=M, tol=mpfr('1e-30'))
    return Curve(e, M)
def spec(c):
    N = c.N; ps = [c.p_of([mpfr(1 if i == j else 0) for i in range(N)]) for j in range(N)]; mus = c.crit(); dP = polyder(c.P)
    rho = [polyval(c.Q, m) / polyval(dP, m) for m in mus]; aR = [abs(polyval(c.R, m)) for m in mus]
    H = np.array([[float(16 * sum(rho[k] * polyval(ps[i], mus[k]) * polyval(ps[j], mus[k]) / aR[k] for k in range(N))) for j in range(N)] for i in range(N)])
    ev = np.linalg.eigvalsh(-H); return ev[0], ev[-1]
for a, q in (('2', '0.3333333333333333'), ('8', '0.5'), ('30', '0.4')):
    a = mpfr(a); q = mpfr(q)
    for m in range(0, 5):
        idx = list(range(-m, m + 1)); I = [a * q**abs(n) for n in idx]
        try: c = curve(idx, I); w, _ = c.wE(); print('a', f(a, 3), 'q', f(q, 3), 'm', m, ' eigenvalues of -D2H_S^* between', *(round(float(v), 6) for v in spec(c)), ' quantization error', f(max(abs(x / PI - n) for x, n in zip(w, idx)), 2), flush=True)
        except Exception as ex: print('a', f(a, 3), 'q', f(q, 3), 'm', m, 'no convergence', ex, flush=True)
# 60.5: I = (only I_0 = 1.5 open), I^(m)_n = I_n + 2^-|n|/m
for m in range(1, 5):
    idx = list(range(-m, m + 1)); I = [(mpfr('1.5') if n == 0 else 0) + mpfr(2)**(-abs(n)) / m for n in idx]
    c = curve(idx, I); print('60.5, I_0=1.5 only, m', m, ' eigenvalues of -D2H_S^* between', *(round(float(v), 6) for v in spec(c)), flush=True)
