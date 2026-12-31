"""Sanity check of Theorem 6 and of the measures in the proof of Theorem 7(i) (auditor 4).
Gamma = Z/3 x Z/101, Gamma_0 = Z/3 x 0, a free system which is NOT split along the product.
Gamma' = Gamma_0 + (Z/3)^5 and Gamma~ = Gamma_0 + Z^5 as in the proof.
Floating point; this is a check of the formulas, not a proof.
"""
import itertools, numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(1)

M = 101
# generators x (one of each pair +-x), as elements of Z/3 x Z/101
Bplus = [[(1, 1), (2, 2)], [(0, 5), (1, 10)], [(2, 25)]]
gens = [(i, x) for i, B in enumerate(Bplus) for x in B]
b = max(2*len(B)+1 for B in Bplus)
nI = len(Bplus)

# the set cD in Gamma~ = Z/3 x Z^5
choices = []
for i, B in enumerate(Bplus):
    c = [None]
    for x in B:
        c += [(gens.index((i, x)), 1), (gens.index((i, x)), -1)]
    choices.append(c)
D = []
for g0 in range(3):
    for ch in itertools.product(*choices):
        v = [0]*len(gens)
        for c in ch:
            if c: v[c[0]] = c[1]
        D.append((g0, tuple(v)))
def phi1(k):
    g0, v = k
    return ((g0+sum(n*x[0] for n, (i, x) in zip(v, gens))) % 3, sum(n*x[1] for n, (i, x) in zip(v, gens)) % M)
def phi2(k):
    return (k[0],)+tuple(n % 3 for n in k[1])
def J(k): return sum(1 for n in k[1] if n)
assert len({phi1(k) for k in D}) == len(D) and len({phi2(k) for k in D}) == len(D)
print("cD has", len(D), "elements; phi_1 and phi_2 are injective on it; b =", b)

w3 = np.exp(2j*np.pi/3); wM = np.exp(2j*np.pi/M)
G = [(x, y) for x in range(3) for y in range(M)]
Gp = list(itertools.product(range(3), repeat=1+len(gens)))
C1 = np.array([[w3**(g[0]*x)*wM**(g[1]*y) for (x, y) in G] for g in map(phi1, D)])       # characters phi1(k) on G
C2 = np.array([[w3**(sum(a*c for a, c in zip(g, y))) for y in Gp] for g in map(phi2, D)])   # characters phi2(k) on G'
Js = np.array([J(k) for k in D])

def sig(t): return t**Js
t0 = 1.0/b
s = sig(t0)
# 1. T_2 V_1 applied to unit masses: density on G' of the image of delta_x
K = (np.conj(C1).T*(s*s)) @ C2           # rows x in G, columns y in G'
print("1. kernel of T2 V1: min real part %.3e, max |imag| %.1e, mean over G' in [%.6f, %.6f]" %
      (K.real.min(), abs(K.imag).max(), K.real.mean(axis=1).min(), K.real.mean(axis=1).max()))
# 2. tau from the Vandermonde system, r = number of blocks
r = nI
ts = np.array([t0*(j+1)/(r+1) for j in range(r+1)])
lam = np.linalg.solve(np.array([[t**e for t in ts] for e in range(r+1)]), np.array([float(b)**e for e in range(r+1)]))
tau = sum(l*sig(t) for l, t in zip(lam, ts))
print("2. max |tau^ sigma^ - 1| on cD: %.2e ; bound for |tau|: %.1f" % (abs(tau*s-1).max(), abs(lam).sum()))
# 3. norms of p = sum a_k phi2(k) and q = sum a_k phi1(k): both are comparable to the norm on G~
normtau = abs(lam).sum()
bad = 0; lo = 9e9; hi = 0
for trial in range(4000):
    n = rng.integers(1, 12)
    idx = rng.choice(len(D), n, replace=False)
    a = rng.normal(size=n)+1j*rng.normal(size=n)
    p = abs(a @ C2[idx]).max(); q = abs(a @ C1[idx]).max()
    lo = min(lo, q/p); hi = max(hi, q/p)
    if q > normtau*p*(1+1e-9) or p > normtau*q*(1+1e-9): bad += 1
print("3. ratios |q|/|p| in [%.3f, %.3f], allowed [1/|tau|, |tau|], violations: %d" % (lo, hi, bad))

# 4. (c): value max over P_delta of Re int p dnu, by linear programming (|nu^| <= delta with a 16-gon inside the disc)
def allchars(kind):
    if kind == 1:
        E = [(g, h) for g in range(3) for h in range(M)]
        return np.array([[w3**(g*x)*wM**(h*y) for (x, y) in G] for (g, h) in E if (g, h) != (0, 0)])
    E = [g for g in Gp if any(g)]
    return np.array([[w3**(sum(a*c for a, c in zip(g, y))) for y in Gp] for g in E])
A1, A2 = allchars(1), allchars(2)
def half(A):
    # one of each pair chi, -chi suffices
    keep = []; seen = []
    for i, row in enumerate(A):
        key = tuple(np.round(np.conj(row[:40]), 6)); k2 = tuple(np.round(row[:40], 6))
        keep.append(i)
    return A
def value(h, A, delta, inside=True):
    n = A.shape[1]
    m = 16
    ang = np.exp(-2j*np.pi*np.arange(m)/m)
    rows = np.concatenate([(a*A).real for a in ang])/n
    rad = delta*np.cos(np.pi/m) if inside else delta
    res = linprog(-h.real/n, A_ub=rows, b_ub=np.full(rows.shape[0], rad), A_eq=np.ones((1, n))/n, b_eq=[1.0], bounds=(0, None), method="highs")
    return -res.fun
delta = 0.15
print("4. transfer of test values, delta =", delta)
for trial in range(3):
    idx = [i for i in rng.choice(len(D), 7, replace=False) if any(D[i][1]) or D[i][0]]
    a = rng.normal(size=len(idx))+1j*rng.normal(size=len(idx))
    p = a @ C2[idx]; p1 = a @ C1[idx]
    # inner approximation on the left, outer on the right: a true inequality must survive this
    f = (a*tau[idx]) @ C1[idx]
    v2 = value(p, A2, delta, True); v1 = value((a*tau[idx]*tau[idx]) @ C1[idx], A1, delta, False)
    w1 = value(p1, A1, delta, True); w2 = value((a*tau[idx]*tau[idx]) @ C2[idx], A2, delta, False)
    print("   G' -> G: %.4f <= %.4f : %s ;  G -> G': %.4f <= %.4f : %s" % (v2, v1, v2 <= v1+1e-7, w1, w2, w1 <= w2+1e-7))
