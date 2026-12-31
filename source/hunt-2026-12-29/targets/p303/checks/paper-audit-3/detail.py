"""Detailed look at one cascade of flow3.py (audit 3): python detail.py SEED INDEX
prints along the last stage: V, G-side values y_b/sqrt V (must be constant), gaps and |dk| of the G-phases, min eigenvalue gap over the torus."""
import sys, time
import numpy as np
import flow3
from flow3 import *
from scipy.optimize import minimize


def mingap(C):
    def gp(k):
        dd = np.exp(1j * np.array([k[0], -k[0], k[1], -k[1]])); e = np.linalg.eigvals(dd[:, None] * C)
        return min(abs(e[i] - e[j]) for i in range(4) for j in range(i))
    g = np.linspace(0, 2 * np.pi, 41)[:-1]
    vals = sorted((gp((a, b)), a, b) for a in g for b in g)[:30:3]
    best = min((minimize(lambda k: gp(k), v[1:], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-11)) for v in vals), key=lambda s: s.fun)
    return best.fun, best.x


def show(d, tag):
    nm = names_of(d['ym']); np_ = names_of(d['yp']); Gp0 = np.linalg.pinv(gram0(nm), rcond=1e-9)
    x, V = evalnorm(d, nm, np_, Gp0)
    gp = {n: v for n, v in zip(np_, x[8:])}
    s = ' '.join('%s %.4f' % (n, gp[n]) for n in np_)
    print('%s V %.1f | G side: %s | G gaps %s |dk| %s | N gaps %s | conical gap %.2e at %s' % (
        tag, V, s, np.array2string(d['gaps'][d['Gs']], precision=5), np.array2string(d['dk'][d['Gs']], precision=4),
        np.array2string(d['gaps'][d['Ns']], precision=5), *mingap(d['C'])), flush=True)


seed, index = int(sys.argv[1]), int(sys.argv[2])
orig = flow3.analyse
rng = np.random.default_rng(seed); done = 0
while done <= index:
    C = normdet(haar(rng))
    try:
        w, re, cr = word(C)
    except AssertionError:
        continue
    if len(w) == 16:
        continue
    try:
        d = analyse(C)
    except Exception as ex:
        continue
    done += 1
print(d['word'], d['types'])
show(d, 'start')
# monkey patch evalnorm-based progress: print after every accepted step
import types as _t
src = open('flow3.py').read().replace("        V = evalnorm(d, nm, np_, Gp0)[1]; Vmax = max(V, Vmax)", "        V = evalnorm(d, nm, np_, Gp0)[1]; Vmax = max(V, Vmax); SHOW(d, '  J=%s step %d tau %.4f' % (J, steps, tau))")
ns = {'__name__': 'x', 'SHOW': show}
exec(compile(src, 'flow3v', 'exec'), ns)
J = []
for st in range(4):
    d, end, info = ns['stage'](d, J, tlimit=900)
    print(info, '=>', end)
    if end.startswith('wall'):
        J = sorted(J + [int(end[-1])])
    else:
        break
np.save('detail_%d_%d.npy' % (seed, index), d['C'])
