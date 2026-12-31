"""
Hostile tests of Proposition 4 in its full generality (numerical evidence only):
  d is allowed to be ANY rate 0 <= d <= K_0 without derivative bound, v any function with v+|Dv| <= K_0 e.
Attack 1: d = K_0 * 1[alpha < eta]            - the survivors are forced to stay where alpha is large
Attack 2: d = K_0 * 1[alpha < eta * e]        - the survivors avoid the places which are paid for by e
Attack 3: v = delta V, d = 0 (mass increasing) - H is dominated by the mass at the end time
Attack 4: v = delta V together with attack 1
ratio = A / (sup_n int rho + E),  A = int int rho alpha,  E = int int rho (e+d),  for all Dirac starts (y,n_0) at once.
sup_n int rho >= max(int rho(n_0), int rho(nbar)) =: S is used, so the printed ratio is an UPPER bound for the true one.
usage: like test_lacunary.py
"""
import sys
import numpy as np
from test_lacunary import *
from test_prop4 import prolong


def run(jbar, psi_log, vf, df):
    yc = R.y0[R.idx[jbar]]
    lj = psi_log - psi_log.max()
    J = np.exp(lj); Jo = J.copy(); B = J.copy(); Bo = J.copy()
    A = np.zeros_like(J); Ao = A.copy(); E = A.copy(); Eo = A.copy()
    out = []
    for j in range(jbar - 1, 5, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            J, Jo, B, Bo = (np.exp(prolong(yc, np.log(np.maximum(f, 1e-290)), yf)) for f in (J, Jo, B, Bo))
            A, Ao, E, Eo = (np.maximum(prolong(yc, f, yf), 0) for f in (A, Ao, E, Eo))
            yc = yf
        yy, l, a, k, e, p = R.geom(j)
        e = np.maximum(e, 0.0); V = np.maximum(0.5 * (e + p), 0.0)
        al = R.al[j]; Lam = R.Lam[j]; first = (j == jbar - 1)
        v = vf(al, e, V); d = df(al, e, V)
        z = np.zeros_like(V)
        Jn = step_back(yy, Lam, v, z, J, Jo, dn, first)
        Bn = step_back(yy, Lam, d, z, B, Bo, dn, first)
        An = step_back(yy, Lam, d, al * Jn, A, Ao, dn, first)
        En = step_back(yy, Lam, d, (e + d) * Jn, E, Eo, dn, first)
        Jo, J = J, Jn; Bo, B = B, Bn; Ao, A = A, An; Eo, E = E, En
        rat = A / (np.maximum(J, B) + E)
        i = int(np.argmax(rat))
        out.append((R.n[j], rat[i], yy[i]))
        sc = J.max()
        if sc < 1e-60:
            for f in (J, Jo, B, Bo, A, Ao, E, Eo):
                f /= sc
    return np.array(out)


zero = lambda al, e, V: 0 * V
tests = []
for K0 in (1.0, 10.0, 100.0):
    for eta in (1.0, 0.1, 0.01):
        tests.append((f'1: d={K0:g}*1[alpha<{eta:g}]', zero, lambda al, e, V, K0=K0, eta=eta: K0 * (al < eta)))
    for eta in (1.0, 0.1):
        tests.append((f'2: d={K0:g}*1[alpha<{eta:g}e]', zero, lambda al, e, V, K0=K0, eta=eta: K0 * (al < eta * e)))
for dl in (0.1, 1.0, 3.0):
    tests.append((f'3: v={dl:g}V, d=0', lambda al, e, V, dl=dl: dl * V, zero))
for dl in (0.3, 3.0):
    tests.append((f'4: v={dl:g}V, d=10*1[alpha<0.1]', lambda al, e, V, dl=dl: dl * V, lambda al, e, V: 10.0 * (al < 0.1)))
for nm, vf, df in tests:
    bst = None
    for nb in (0.0, -3.0):
        jb = int(round((nb - nmin) / dn))
        for wn, pl in weights(jb, 3.0)[:7]:
            res = run(jb, pl, vf, df)
            if bst is None or np.nanmax(res[:, 1]) > np.nanmax(bst[1][:, 1]):
                bst = (f'{nm}, nbar={nb:g}, {wn}', res)
    show(bst[0], bst[1])
print(f'  [{time.time() - t0:.0f}s]')
