"""Outlier of adv_3_1e-2_equal_one.log (d=100*1[alpha<1]): the same with backward Euler (positivity preserving) in every step."""

import sys
import numpy as np
from test_lacunary import *
from test_prop4 import prolong


def run(jbar, psi_log, vf, df, euler=True):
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
        al = R.al[j]; Lam = R.Lam[j]; first = euler or (j == jbar - 1)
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
for nm, df in (('d=100*1[alpha<1]', lambda al, e, V: 100.0 * (al < 1.0)), ('d=100*1[alpha<1-1e-9]', lambda al, e, V: 100.0 * (al < 1.0 - 1e-9))):
    for eu in (False, True):
        bst = None
        for nb in (0.0, -3.0):
            jb = int(round((nb - nmin) / dn))
            for wn, pl in weights(jb, 3.0)[:7]:
                res = run(jb, pl, zero, df, euler=eu)
                if bst is None or np.nanmax(res[:, 1]) > np.nanmax(bst[1][:, 1]):
                    bst = (f"{nm} {'Euler' if eu else 'BDF2'} nbar={nb:g}, {wn}", res)
        show(*bst)
