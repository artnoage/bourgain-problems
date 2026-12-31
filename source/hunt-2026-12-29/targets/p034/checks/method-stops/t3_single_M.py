"""Maximisers nu^M for special M (Findings on Remark 1, Example 1 and (2.1)).
 (A) M = lambda*(1,...,1) on Gamma minus {0}: nu^M = (1-delta)dx + delta*(unit mass at 0) for large lambda.
 (B) G = (Z/m)^2, T = {-1,0,1}^2 minus 0: M from the density of (1-delta)dx + delta nu_1 + correction; and M = lambda*1_T.
 (C) G = {-1,1}^{n+1}: eps_0 uniform, given eps_0 the eps_j are independent with mean delta + eps_0/sqrt(n)."""
import numpy as np, itertools, time
from maximiser import *

t0 = time.time()
# (A)
for p in (7, 31, 101):
    delta = 0.2
    lam = 1.05 / p * np.log((1 + delta * (p - 1)) / (1 - delta))
    M = {(a,): lam for a in range(1, p)}
    g, kh, V, viol, gap, it = solve(function_of(M, (p,)), delta)
    act, D = info(g, delta)
    target = np.full(p, 1 - delta); target[0] += delta * p
    print(f"(A) Z/{p}: |Act|={len(act)}, D={D:.4f}, delta*log p={delta*np.log(p):.4f}, |g-target|={np.abs(g-target).max():.1e}")

# (B)
delta = 0.2
for m in (5, 9, 25):
    shape = (m, m)
    T = [(a % m, b % m) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
    # explicit measure: nu_1 = unit mass at 0 smeared over |theta_j| <= r0
    n = 2
    r0 = np.sqrt((1 - delta) / (delta * n * 3 ** n))
    th = 2 * np.pi * np.minimum(np.arange(m), m - np.arange(m)) / m
    one = (th <= r0).astype(float); one /= one.mean()
    nu1 = np.outer(one, one)
    c = ft(nu1)
    corr = np.zeros(shape, dtype=complex)
    for k in T:
        corr[k] = delta * (1 - c[k].real)
    dens = (1 - delta) + delta * nu1 + ift(corr).real
    fh = ft(np.log(dens)); fh[0, 0] = 0
    g, kh, V, viol, gap, it = solve(ift(fh).real, delta)
    act, D = info(g, delta)
    print(f"(B1) (Z/{m})^2, A = all: min density {dens.min():.3f}, |Act|={len(act)}, contains T: {set(T) <= set(act)}, D={D:.4f}, |g-dens|={np.abs(g-dens).max():.1e}")
    for lam in (0.05, 0.2, 1.0, 5.0):
        g, kh, V, viol, gap, it = solve(function_of({k: lam for k in T}, shape), delta)
        act, D = info(g, delta)
        print(f"(B2) (Z/{m})^2, M={lam}*1_T: |Act|={len(act)}, contains T: {set(T) <= set(act)}, D={D:.5f}, min density {g.min():.3f} (viol {viol:.0e}, gap {gap:.0e})")

# (C)
delta = 0.3
for n in (4, 9, 14):
    rho = min(1 / np.sqrt(n), 0.9 * delta, 0.9 * (np.sqrt(delta) - delta))
    shape = (2,) * (n + 1)
    pts = np.array(list(itertools.product((1, -1), repeat=n + 1)))
    a, e = pts[:, 0], pts[:, 1:]
    dens = np.prod(1 + (delta + rho * a)[:, None] * e, axis=1).reshape(shape)
    lg = np.log(dens); fh = ft(lg); fh[(0,) * (n + 1)] = 0
    supp = [k for k in np.ndindex(*shape) if abs(fh[k]) > 1e-12]
    A0 = {(1,) + (0,) * n} | {tuple(int(i == j) for i in range(n + 1)) for j in range(1, n + 1)} | \
         {tuple(int(i == j or i == 0) for i in range(n + 1)) for j in range(1, n + 1)}
    gh = ft(dens)
    big = [k for k in np.ndindex(*shape) if any(k) and abs(gh[k]) > delta - 1e-9]
    # raise the coefficient of the eps_j a little: then the constraint is really needed
    fh2 = fh.copy()
    for j in range(1, n + 1):
        fh2[tuple(int(i == j) for i in range(n + 1))] += 0.05
    g, kh, V, viol, gap, it = solve(ift(fh2).real, delta)
    act, D = info(g, delta)
    chi = characters(shape)
    p, c = projection(chi((1,) + (0,) * n).real, act, g, chi)
    formula = n * rho / (1 - delta ** 2 + (n - 1) * rho ** 2)
    print(f"(C) n={n}, rho={rho:.3f}: spectrum of log-density inside A_0: {set(supp) <= A0}, characters with |coefficient|>=delta: {len(big)}, "
          f"|Act|={len(act)}, |g-dens|={np.abs(g-dens).max():.1e}, sum |c|={np.abs(c[1:]).sum():.4f}, formula {formula:.4f}, sum |c|^2={(np.abs(c[1:])**2).sum():.4f}")
for n in (100, 10**4, 10**6):
    rho = n ** -0.5
    print(f"    formula for n={n}, rho=n^(-1/2): sum |c| = {n*rho/(1-delta**2+(n-1)*rho**2):.2f}, sqrt(n)/2 = {np.sqrt(n)/2:.2f}")
print(f"time {time.time()-t0:.1f} s")
