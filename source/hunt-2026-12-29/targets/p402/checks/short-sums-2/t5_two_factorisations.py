"""End-to-end check in exact rational arithmetic (only the final cos/sin of T*log are taken with mpmath, 40 digits):
the sums of Corollaries 1 and 2 (sharp cut-off) are equal to the double sums over pairs (v,g)
 (R) with the factorisation of the text (shortest suffix g with gamma_g'(y0)<=tau, resp. height of gamma_g(o) <= tau),
 (L) with the factorisation of the second derivation (v = the prefix in Z(tau), g != empty).
For small X some words have no such factorisation with v, g != empty ("leftover"); their number is printed. It has to be 0 for
large X/tau, as the text says ("T large").
All words up to a length L are used; "missing" = number of words of the maximal length whose value lies in the window (must be 0,
otherwise the list of words is not complete)."""
from fractions import Fraction as F
import mpmath as mp
from schottky import *

mp.mp.dps = 40


def coshd(z, w):
    return ((z[0]-w[0])**2+z[1]**2+w[1]**2)/(2*z[1]*w[1])


def osc(vals, T):
    s = mp.mpc(0)
    for v in vals:
        s += mp.expjpi(T*mp.log(mp.mpf(v.numerator)/v.denominator)/mp.pi)
    return s


for which, L in ((0, 6), (1, 6), (2, 5)):
    G = example(which)
    W = list(G.words(L))
    M = {w: G.mat(w) for w in W}
    b = 1
    y0 = G.I[b][0]+F(37, 100)*(G.I[b][1]-G.I[b][0])
    o = (F(1, 3), F(9))
    lamv = {w: lam(M[w]) for w in W}
    xv = {w: pole(M[w]) for w in W}
    adm = {w for w in W if w[-1] != G.bar(b)}
    d = {w: der(M[w], y0) for w in adm}
    z = {w: act(M[w], y0) for w in adm}
    p = {w: act_c(M[w], o) for w in W}
    wv = {w: act_c(inv(M[w]), o) for w in W}
    ln = {w: (lambda i: i[1]-i[0])(G.interval(w)) for w in W}
    ch = {w: coshd(o, p[w]) for w in W}
    lo, hi = F(1, 2), F(8)
    for X in (F(3000), F(30000)):
        for tau in (F(1, 5), F(1, 40)):
            T = mp.mpf(73000)
            # ---- Corollary 1
            sel = [w for w in adm if lo <= X*d[w] <= hi]
            miss = sum(1 for w in sel if len(w) == L)
            S = osc([d[w] for w in sel], T)
            Q = {w for w in adm if d[w] <= tau and all(d[w[i:]] > tau for i in range(1, len(w)))}
            R = []
            for g in Q:
                for v in W:
                    if len(v)+len(g) <= L and v[-1] != G.bar(g[0]):
                        val = lamv[v]*d[g]/(z[g]-xv[v])**2
                        if lo <= X*val <= hi:
                            R.append(val)
            left = [w for w in sel if d[w] > tau or w in Q]
            Z = {w for w in W if ln[w] <= tau and (len(w) == 1 or ln[w[:-1]] > tau)}
            LL = []
            for v in Z:
                for g in adm:
                    if len(v)+len(g) <= L and v[-1] != G.bar(g[0]):
                        val = lamv[v]*d[g]/(z[g]-xv[v])**2
                        if lo <= X*val <= hi:
                            LL.append(val)
            leftL = [w for w in sel if ln[w] > tau or w in Z]
            okR = sorted(R+[d[w] for w in left]) == sorted(d[w] for w in sel)
            okL = sorted(LL+[d[w] for w in leftL]) == sorted(d[w] for w in sel)
            eR = abs(S-osc(R, T)-osc([d[w] for w in left], T))
            eL = abs(S-osc(LL, T)-osc([d[w] for w in leftL], T))
            print("Cor1 group %d X=%6d tau=1/%-3d terms %3d missing %d | text: leftover %2d exact equality %s |diff| %s | second: leftover %2d exact equality %s |diff| %s"
                  % (which, X, 1/tau, len(sel), miss, len(left), okR, mp.nstr(eR, 2), len(leftL), okL, mp.nstr(eL, 2)))
            # ---- Corollary 2
            X2 = X
            sel = [w for w in W if lo <= ch[w]/X2 <= hi]
            miss = sum(1 for w in sel if len(w) == L)
            tq = tau/3
            Qh = {w for w in W if p[w][1] <= tq and all(p[w[i:]][1] > tq for i in range(1, len(w)))}
            R = []
            for g in Qh:
                for v in W:
                    if len(v)+len(g) <= L and v[-1] != G.bar(g[0]):
                        a, e = p[g]
                        val = ((a-wv[v][0])**2+wv[v][1]**2+e*e)/(2*e*wv[v][1])
                        if lo <= val/X2 <= hi:
                            R.append(val)
            left = [w for w in sel if all(p[w[i:]][1] > tq for i in range(len(w))) or w in Qh]
            okR = sorted(R+[ch[w] for w in left]) == sorted(ch[w] for w in sel)
            print("Cor2 group %d X=%6d tau=1/%-3d terms %3d missing %d | text: leftover %2d exact equality %s" % (which, X2, 1/tq, len(sel), miss, len(left), okR))
