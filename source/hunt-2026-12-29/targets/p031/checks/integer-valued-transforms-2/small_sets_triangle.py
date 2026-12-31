"""
Numerical evidence only.  P = {a in N^2 : a_1+a_2 <= n}.  For every orbit of nonempty subsets L of P under the six affine symmetries of
the triangle: the norm of 1_L in the quotient of B(Z^2) (upper bound = grid value, lower bound = dual polynomial on a finer grid) and the
smallest s with 1_L = sum of s signed traces of cosets on P (exact, combinatorial).  Output: smallest norm for every s.
"""
import itertools, sys, time
from multiprocessing import Pool
import numpy as np
from moment_mechanism import solve, grid
n = int(sys.argv[1]); L = int(sys.argv[2])
P = [(a, b) for a in range(n+1) for b in range(n+1-a)]; idx = {p: i for i, p in enumerate(P)}; N = len(P)
A = np.array(P, float); X = grid(L, 2); XF = np.concatenate([grid(48, 2), grid(48, 2, .5)])
def closure(mask):
    pts = [P[i] for i in range(N) if mask >> i & 1]; x0 = pts[0]
    a = b = c = 0                                   # lattice {(a,b),(0,c)} in Hermite form
    from math import gcd
    for p in pts[1:]:
        u, v = p[0]-x0[0], p[1]-x0[1]
        while u:
            if a == 0: a, b, u, v = u, v, 0, 0; break
            q = a//u; a, b, u, v = u, v, a-q*u, b-q*v
        c = gcd(c, abs(v))
    m = 0
    for i, p in enumerate(P):
        u, v = p[0]-x0[0], p[1]-x0[1]
        if a:
            if u % a: continue
            v -= (u//a)*b
        elif u: continue
        if (v % c == 0) if c else v == 0: m |= 1 << i
    return m
def syms():
    out = []
    for g in itertools.permutations(range(3)):
        out.append([idx[tuple((p[0], p[1], n-p[0]-p[1])[g[k]] for k in range(2))] for p in P])
    return out
def job(mask):
    F = np.array([float(mask >> i & 1) for i in range(N)])
    c, val, st = solve(A, F, X)
    sup = abs(np.exp(1j*(XF@A.T))@c).max()
    return mask, val, val/sup, st
if __name__ == "__main__":
    t0 = time.time(); S = syms(); reps = []
    seen = bytearray(1 << N)
    for m in range(1, 1 << N):
        if seen[m]: continue
        reps.append(m)
        for g in S: seen[sum(1 << g[i] for i in range(N) if m >> i & 1)] = 1
    traces = {closure(m) for m in range(1, 1 << N)}
    code = lambda m: sum(5**i for i in range(N) if m >> i & 1)
    T = np.array(sorted(code(t) for t in traces), dtype=np.int64); ST = np.concatenate([T, -T])
    two = np.unique((ST[:, None]+ST[None, :]).ravel())
    def member(v): 
        k = np.searchsorted(two, v); k[k == len(two)] = 0; return two[k] == v
    s = {}
    for m in reps:
        v = np.int64(code(m))
        if m in traces: s[m] = 1
        elif member(np.array([v]))[0]: s[m] = 2
        elif member(v-ST).any(): s[m] = 3
        else:
            s[m] = 4 if member(v-two).any() else 5   # 5 means >= 5
    print(f"n={n}: |P|={N}, orbits {len(reps)}, coset traces {len(traces)}, max s = {max(s.values())}  ({time.time()-t0:.0f} s)", flush=True)
    with Pool(8) as pool: res = pool.map(job, reps, chunksize=8)
    bad = [r for r in res if r[3] != 'Solved']
    for k in sorted(set(s.values())):
        R = [r for r in res if s[r[0]] == k]; lo = min(R, key=lambda r: r[2]); hi = max(R, key=lambda r: r[1])
        print(f"  s={k}: orbits {len(R)}; smallest norm in [{lo[2]:.4f}, {min(r[1] for r in R):.4f}] at {[P[i] for i in range(N) if lo[0]>>i&1]}; largest norm <= {hi[1]:.4f}")
    print(f"  solver warnings {len(bad)}; time {time.time()-t0:.0f} s")
