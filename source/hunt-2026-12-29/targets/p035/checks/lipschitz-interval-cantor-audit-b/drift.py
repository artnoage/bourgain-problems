"""
Structured test of the main inequality (auditor B): nested generations of start windows.

Model: N=1 or 2 late nodes (a subtree of the model of the text: ranks shifted by `off`), so the time interval is long compared with r(beta).
f on the strand 0: generation i consists of windows of length L_i (atoms), alternately with increment +2k L_i and -2k L_i (a bump of slope <=1 at the centre),
placed only where the parent window does not see an earlier bump.  The other strands: factor sg[c] times the same function.
Lost labels: one label for every start window; start value: label 0 if the increment is positive, label 1 if it is negative; then coordinate descent.
Expected: |S|=2 : the drifts of all generations add up, c decreases with the number of generations.
          |S|>=3: the lost sets have probability <1/2, the weights can be balanced, c does not decrease.
"""
import sys, time
import numpy as np
from model import *
import adv
from lp import status, served

def late(m, R, N, Np, off):
    M = Model(m, R, N, Np)
    assert Np >= N+off+1
    for b in M.nodes: b['rk'] += off
    M.rk = M.rk+off; M.r = np.array([float(R)**(-b['rk']) for b in M.nodes])
    M.dist = M.dist*float(R)**(-off)
    return M

def bumps(A, gens, k):
    """slopes on the atoms 0..A-1"""
    s = np.zeros(A); used = np.zeros(A, bool)
    for L in gens:
        inc = 2*k*L; w = max(1, int(np.ceil(inc-1e-12))); sl = inc/w
        new = np.zeros(A); sign = 1
        for a in range(A//L):
            p = a//2; lo, hi = 2*L*(p-1), 2*L*(p+2)
            if used[max(lo, 0):min(hi, A)].any(): continue
            j0 = a*L+(L-w)//2; new[j0:j0+w] = sign*sl; sign = -sign
        s += new; used |= new != 0
    return s

def run(M, S, f, kap, mu, lam, ns, eta, err, K1, rounds, rng, verbose=True, fopt=False, sgn=None):
    adv.K1 = K1
    p = np.full(S, 1.0/S); st = status(M, f, kap, mu, lam, ns); K0, busyk, active, W1, units = st
    starts = sorted(set(W1.values())); L = {}
    cl = lambda t: min(max(t, 0), M.A)
    for V in starts:
        lo, hi = K0.iv(V); b = V[2]; d = f[cl(hi), M.lo[b]:M.hi[b]]-f[cl(lo), M.lo[b]:M.hi[b]]
        x = d[np.abs(d).argmax()]*(1 if sgn is None else sgn[M.lo[b]+int(np.abs(d).argmax())])
        L[('s', V)] = (0 if x > 0 else 1) if abs(x) > 0 else int(rng.integers(S))
    for b, us in units.items():
        for u in us: L[('u', b)+u] = int(rng.integers(S))
    hist = []; t0 = time.time()
    for it in range(rounds):
        eye = np.eye(S, dtype=bool)
        us_, ws_ = served(M, S, lam, busyk, W1, units, lambda e: eye[L[e]])
        r = adv.solveF(M, f, p, us_, ws_, eta, err); hist.append(r['c'])
        if len(hist) > 3 and hist[-3]-hist[-1] < 1e-4: break
        L, g0, g1, nev = adv.Lstep(M, S, st, lam, L, r['phi'], r['D'], r['ch'], rng)
        if fopt:
            q, ina = adv.quiet_flags(M, st, lam, ns)
            s_, f2, val = adv.solvef(M, r['v'], r['g'], q, ina, kap, mu)
            if val > 1+1e-7:
                st2 = status(M, f2, kap, mu, lam, ns); L = adv.inherit(M, st, L, st2, rng, S)
                f, st = f2, st2; K0, busyk, active, W1, units = st
    lens = {}
    for V in set(W1.values()): lens[V[0]] = lens.get(V[0], 0)+1
    return hist, r, lens, sum(len(u) for u in units.values()), time.time()-t0, f

if __name__ == '__main__':
    N, Np, off, S, lam = map(int, sys.argv[1:6]); gens = [int(x) for x in sys.argv[6].split(',')] if sys.argv[6] != '-' else []
    kap, mu, eta, err, K1 = map(float, sys.argv[7:12]); rounds = int(sys.argv[12]); sg = [float(x) for x in sys.argv[13].split(',')]
    fopt = len(sys.argv) > 14 and sys.argv[14] == 'f'; seed = int(sys.argv[15]) if len(sys.argv) > 15 else 0; kf = float(sys.argv[16]) if len(sys.argv) > 16 else 0.93
    M = late(2, 2, N, Np, off); rng = np.random.default_rng(seed)
    s = bumps(M.A, gens, kap*kf); g = np.concatenate([[0], np.cumsum(s)])*M.h
    f = np.stack([g*sg[c] for c in range(M.nc)], axis=1)
    ns = lam+1
    while 4*2.0**(-ns) >= kap: ns += 1
    triv = (K1*(S-1)+eta)/S+err
    hist, r, lens, nu, tm, f1 = run(M, S, f, kap, mu, lam, ns, eta, err, K1, rounds, rng, fopt=fopt, sgn=np.sign(sg))
    # drift of the busy increments (|S|=2): mean over time of |f'| on busy points
    print('N %d Np %d off %d S %d lam %d gens %s kap %g mu %g eta %g err %g K1 %g sg %s %s| norm %.3f busy time %.3f | c: %s (single point bound %.4f, quiet bound %.3f) start windows by index %s units %d N(y) %.2f status %s time %.0f' % (
        N, Np, off, S, lam, gens, kap, mu, eta, err, K1, sys.argv[13], 'fopt ' if fopt else '', M.dnorm(f1), (np.abs(s) >= kap).mean(), ' '.join('%.4f' % x for x in hist), triv, (eta+err)/kap, dict(sorted(lens.items())), nu, r['N'], r['status'], tm), flush=True)
