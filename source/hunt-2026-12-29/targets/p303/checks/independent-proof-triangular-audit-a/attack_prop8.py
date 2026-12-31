# Attack on Proposition 8: R along analytic paths C(t)=C0 exp(i t H), |t|<=T.
# (A) paths that stay outside N -> Chebyshev coefficients must decay geometrically.
# (B) paths that cross exactly one wall of N -> sensitivity control.
import numpy as np, sys
from coins import *
from rtest import Rcpp
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NP = int(sys.argv[2]) if len(sys.argv) > 2 else 32
want = int(sys.argv[3]) if len(sys.argv) > 3 else 4

def walls(C):
    d = inv_data(C); r = np.sort(d['r']); reg = region_data(r)
    f = [d['s'], r[0], r[1]-r[0], r[2]-r[1], 1/r[0]-1/r[1]-1/r[2]]
    lab = ['N1', 'N2', 'N2', 'N2', 'N3']
    if reg[0] == 'II':
        f.append(np.cos(d['beta'])-d['vM']); lab.append('N4')
        # N5 : S - (K-l)^3 (K+3l) = 8 g (cos beta - cos beta_1) etc., only if V<=1
        if reg[4] is not None:
            f += [np.cos(d['beta'])-np.cos(reg[4]), np.cos(d['beta'])-np.cos(reg[5])]; lab += ['N5a', 'N5b']
        else: f += [np.nan, np.nan]; lab += ['N5a', 'N5b']
    else: f += [np.nan]*3; lab += ['N4', 'N5a', 'N5b']
    order = tuple(np.argsort(d['r']))
    return np.array(f), lab, reg[0], order

def path(C0, H):
    w, v = np.linalg.eigh(H)
    return lambda t: C0@(v@np.diag(np.exp(1j*t*w))@v.conj().T)

def classify(P, T):
    ts = np.linspace(-T, T, 81); F = []; regs = set(); ords = set()
    for t in ts:
        f, lab, reg, o = walls(P(t)); F.append(f); regs.add(reg); ords.add(o)
    F = np.array(F); ch = []
    for j in range(F.shape[1]):
        c = F[:, j]
        if np.isnan(c).all(): continue
        if np.isnan(c).any(): ch.append(lab[j]+'?'); continue
        if (c > 0).any() and (c < 0).any(): ch.append(lab[j])
    mind = np.nanmin(np.abs(F), axis=0)
    return ch, regs, ords, mind

def cheb(P, T, n):
    x = np.cos(np.pi*(np.arange(n)+.5)/n)
    Rs = np.array(Rcpp([P(T*xx) for xx in x], ("10", "8", "36"))).reshape(n, 9)
    j = np.arange(n)[:, None]
    c = 2/n*np.cos(np.pi*j*(np.arange(n)+.5)[None]/n)@Rs
    c[0] /= 2
    return np.max(np.abs(c), axis=1)

done = {'A': 0, 'N4': 0, 'N5a': 0, 'N5b': 0, 'N3': 0}
T = 0.12; tries = 0
while tries < 20000 and any(v < want for v in done.values()):
    tries += 1
    C0 = haar(rng); H = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); H = (H+H.conj().T)/2; H /= np.linalg.norm(H, 2)
    P = path(C0, H); ch, regs, ords, mind = classify(P, T)
    if len(ords) > 1: continue
    if not ch:
        key = 'A'
        if np.nanmin(mind[:1]) < .06 or np.nanmin(mind[1:4]) < .03 or np.nanmin(mind[4:]) < .15: continue
    elif len(ch) == 1 and ch[0] in done: key = ch[0]
    else: continue
    if done[key] >= want: continue
    done[key] += 1
    c = cheb(P, T, NP)
    q = " ".join("%.0e" % x for x in c[[1, 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, NP-1]] if True)
    print("%-3s regions %s  Chebyshev |c_n|, n=1,2,4,6,8,10,12,16,20,24,28,%d: %s" % (key, "/".join(sorted(regs)), NP-1, q), flush=True)
