"""Tests for the text "Question Q has a positive answer" on the examples of the note on Z
(T_n = {-1,0,1}^n, Hadamard rows, dyadic sets, roots e_i-e_j, all of Z/p, F_2^n, F_3^n, mixed groups).
Finite group Gamma = prod Z/N_i; all sums have positive terms, so the relative error is about 1e-13.
Checked: (B.2) for all pairs with 2E(c)+2E(c')<600 (no underflow there), rho <= 1, the stopping rule rho >= 1/2 on T, m < 20q, a <= 5.25q, |T_0| <= 2e^a,
for every x in mT_0 the smallest E(x-2x') over x' in (m/2)T_0 (must be <= 2 log2 * m),
(B.1), and the bound 7a+88M of the covering proof. Numerical evidence, not a proof."""
import itertools, math, sys, time
import numpy as np
LOG2 = math.log(2)
theta = 1 + 2*sum(2.0**(-k*k) for k in range(1, 9))

def shift(f, t, k):
    return np.roll(f, [k*ti for ti in t], axis=tuple(range(f.ndim)))

def qi_max(T, shape):
    """largest quasi-independent subset, exact depth first search on sets of subset sums"""
    reps, seen = [], set()
    for t in T:
        n = tuple((-x) % N for x, N in zip(t, shape))
        if t in seen or n in seen or all(x == 0 for x in t): continue
        seen.add(t); reps.append(t)
    best = 0
    order = int(np.prod([int(N) for N in shape]))
    def add(s, t): return tuple((a+b) % N for a, b, N in zip(s, t, shape))
    def rec(i, sums, k):
        nonlocal best
        best = max(best, k)
        for j in range(i, len(reps)):
            if k + len(reps) - j <= best: return
            new = {add(s, reps[j]) for s in sums}
            if len(new & sums) == 0:
                rec(j+1, sums | new, k+1)
    rec(0, {tuple([0]*len(shape))}, 0)
    return best

def run(name, T, shape, q=None, Kmax=4, pairs=True):
    t0 = time.time()
    T = [tuple(x % N for x, N in zip(t, shape)) for t in T]
    if q is None: q = qi_max(T, shape)
    f = np.zeros(shape); f[(0,)*len(shape)] = 1.0
    m = 0
    while True:
        rho = f / f[(0,)*len(shape)]
        t = min(T, key=lambda s: rho[s])
        if rho[t] >= 0.5: break
        f = sum(2.0**(-k*k) * shift(f, t, k) for k in range(-31, 32))
        m += 1
    a = math.log(rho.sum())
    ok = [m < 20*q, a <= 5.25*q, rho.max() <= 1 + 1e-12]
    T0 = np.zeros(shape, bool); T0[(0,)*len(shape)] = True
    for t in T:
        T0[t] = True; T0[tuple((-x) % N for x, N in zip(t, shape))] = True
    ok.append(T0.sum() <= 2*math.exp(a)*(1+1e-12))
    worst = float('nan')
    if pairs:
        # (B.2): min over pairs of log[rho(c+c')rho(c-c')] - 2 log rho(c) - 2 log rho(c')
        with np.errstate(divide='ignore'):
            lr = np.log(rho)
        worst = np.inf
        for c in itertools.product(*[range(N) for N in shape]):
            if not np.isfinite(lr[c]): continue
            plus = np.roll(lr, [-x for x in c], axis=tuple(range(len(shape))))       # c' -> lr(c'+c)
            minus = np.roll(lr, [x for x in c], axis=tuple(range(len(shape))))       # c' -> lr(c'-c)=lr(c-c')
            fin = np.isfinite(lr) & (2*lr + 2*lr[c] > -600)   # far from the underflow; then |k|<=31 is enough
            if not fin.any(): continue
            d = plus[fin] + minus[fin] - 2*lr[fin] - 2*lr[c]
            worst = min(worst, d.min())
        ok.append(worst >= -1e-9)
    with np.errstate(divide='ignore'):
        E = -np.log(rho)
    # sumsets
    A = [T0]
    idx = list(zip(*np.nonzero(T0)))
    def sumset(B, C):
        x = np.fft.irfftn(np.fft.rfftn(B.astype(float)) * np.fft.rfftn(C.astype(float)), s=shape, axes=tuple(range(len(shape))))
        return x > 0.5
    res = []
    Mset = T0; M = 1
    for K in range(1, Kmax+1):
        N2 = sumset(Mset, Mset)            # 2M T_0 = MT_0 + MT_0
        # smallest E(x-2x')
        best = np.full(shape, np.inf)
        for xp in zip(*np.nonzero(Mset)):
            two = [2*x for x in xp]
            best = np.minimum(best, np.roll(E, two, axis=tuple(range(len(shape)))))  # E(x-2x')
        r = (best[N2] / (2*LOG2*2*M)).max()
        M *= 2; Mset = N2
        size = int(Mset.sum())
        b1 = 14*a + LOG2 + 16*LOG2*M; b2 = 7*a + 88*M
        res.append((M, size, r))
        ok += [r <= 1 + 1e-9, math.log(size) <= b1, math.log(size) <= b2]
    qT = None
    print(f"{name}: |T|={len(set(T))}, q={q}, m={m} (m/q={m/q:.2f}), a/q={a/q:.3f}, min of (B.2)={worst:.2e}, "
          + "; ".join(f"M={M}: |MT_0|={s}, log/q={math.log(s)/q:.2f}, max E(x-2x')/(2 log2 m)={r:.3f}" for M, s, r in res)
          + f"; ok={all(ok)}  [{time.time()-t0:.1f}s]", flush=True)
    return all(ok)

import os
ONLY = None
JOBS = []
def job(*a, **k): JOBS.append((a, k))
# T_n (for T_4 the lower bound 6 = q(T_3)+1 is used in place of q; this makes the tests stricter)
job("T_1 in Z/64", [(-1,), (1,)], (64,), Kmax=4)
job("T_2 in (Z/40)^2", [t for t in itertools.product((-1,0,1), repeat=2) if any(t)], (40,40), Kmax=3)
job("T_3 in (Z/16)^3", [t for t in itertools.product((-1,0,1), repeat=3) if any(t)], (16,)*3, Kmax=2)
job("T_4 in (Z/9)^4", [t for t in itertools.product((-1,0,1), repeat=4) if any(t)], (9,)*4, q=6, Kmax=2)
# Hadamard rows
H2 = np.array([[1,1],[1,-1]]); H4 = np.kron(H2,H2)
I = lambda n: [tuple(int(i==j) for j in range(n)) for i in range(n)]
job("Hadamard n=2 in (Z/40)^2", I(2)+[tuple(map(int,r)) for r in H2], (40,40), Kmax=3)
job("Hadamard n=4 in (Z/9)^4", I(4)+[tuple(map(int,r)) for r in H4], (9,)*4, Kmax=2)
# dyadic sets
for n in (4,6,8,10):
    job(f"dyadic n={n} in Z/4096", [(2**i,) for i in range(n)], (4096,), Kmax=3)
# intervals
for N in (5,20,60):   # for N=60 the lower bound 6 (dyadic numbers) is used in place of q; this makes the tests stricter
    job(f"[1,{N}] in Z/2048", [(i,) for i in range(1,N+1)], (2048,), Kmax=3, q=None if N<=20 else 6)
# roots e_i - e_j
job("roots A_3 in (Z/12)^3", [tuple(int(k==i)-int(k==j) for k in range(3)) for i in range(4) for j in range(4) if i<j], (12,)*3, Kmax=2)
# whole groups
for p in (7, 31, 101):   # q(Z/101)=6 was computed exactly in an earlier run (111 s)
    job(f"all of Z/{p}", [(i,) for i in range(p)], (p,), Kmax=2, q=None if p<100 else 6)
job("all of F_2^6", list(itertools.product((0,1), repeat=6)), (2,)*6, Kmax=2, q=6)   # in F_2^n quasi-independent = linearly independent
job("all of F_3^4", list(itertools.product((0,1,2), repeat=4)), (3,)*4, Kmax=2)
job("basis of F_2^8", I(8), (2,)*8, Kmax=3)
job("Z/4 x Z/2 x Z/8, all", list(itertools.product(range(4), range(2), range(8))), (4,2,8), Kmax=2)
from multiprocessing import Pool
def go(j):
    a, k = j
    return run(*a, **k)
if __name__ == "__main__":
    with Pool(8) as p:
        r = p.map(go, JOBS, chunksize=1)
    print("all tests ok:", all(r), "number of examples:", len(r))
