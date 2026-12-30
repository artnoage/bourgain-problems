"""Checks of the second proof of Lemma 8.1 (queue + layer cake).
alpha = zeros of g, beta = zeros of f in [-us,us]; xi(t)=max(0,xi(t-)+a_t-b_t) (Lindley recursion).
(1) 0<=xi<=n where n is the smallest number with (8.1);  (2) selected zeros <= beta (as multisets);
(3) log|Q(u)| = -xi_inf log|u-us| + PV int xi(t)/(t-u) dt, Q = prod_sel (u-zeta)/prod(u-pi);
(4) Boole/Stein-Weiss: |{u: |PV int_E dt/(t-u)|>L}| = 2|E|/sinh L."""
import numpy as np
rng = np.random.default_rng(5)
us = 1.0
worst3 = 0.0; ok1 = ok2 = True; worst4 = 0.0
for trial in range(2000):
    P = rng.integers(1, 12); Z = rng.integers(0, 14)
    grid = np.linspace(-us, us, 25)          # coarse grid => many coinciding and multiple zeros
    al = rng.choice(grid, P); be = rng.choice(grid, Z)
    a = np.array([(al == t).sum() for t in grid]); b = np.array([(be == t).sum() for t in grid])
    c = np.concatenate([[0], np.cumsum(a - b)])
    n = max(0, max(c[j] - c[i] for i in range(26) for j in range(i + 1, 26)))
    xi = np.zeros(25, int); x = 0; sel = np.zeros(25, int)
    for i in range(25):
        y = max(0, x + a[i] - b[i]); sel[i] = x + a[i] - y; x = y; xi[i] = y
    ok1 &= xi.max() <= n and xi.min() >= 0 and xi.max() == n
    ok2 &= bool(np.all(sel >= 0) and np.all(sel <= b))
    for u in rng.uniform(-3, 3, 4):
        if np.abs(u - grid).min() < 1e-3: continue
        lhs = (sel * np.log(abs(u - grid))).sum() - (a * np.log(abs(u - grid))).sum()
        pv = sum(xi[i] * np.log(abs((grid[i + 1] - u) / (grid[i] - u))) for i in range(24))
        rhs = -xi[-1] * np.log(abs(u - us)) + pv
        worst3 = max(worst3, abs(lhs - rhs))
for trial in range(6):
    e = np.sort(rng.uniform(-1, 1, 8)); E = list(zip(e[::2], e[1::2])); m = sum(q - p for p, q in E)
    u = np.linspace(-40, 40, 8_000_001)
    h = sum(np.log(np.abs((q - u) / (p - u)) + 1e-300) for p, q in E)
    for Lm in (0.5, 1.0, 2.0, 3.0):
        meas = (np.abs(h) > Lm).mean() * 80
        worst4 = max(worst4, abs(meas - 2 * m / np.sinh(Lm)) / (2 * m / np.sinh(Lm)))
print('0<=xi<=n and max xi = n:', ok1, '; selected zeros form a sub-multiset of the zeros of f:', ok2)
print('max |log|Q| - formula| =', worst3, '; max rel. error of the Boole/Stein-Weiss measure on a grid =', worst4)
