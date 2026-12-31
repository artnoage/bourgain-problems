"""Section 9: (A) worst-case adversary for the trial procedure, against (9.4) prod (1-p_k)^{m_k}.
The adversary controls every increment of t inside the deterministic bounds (|dt|<=2 for a letter, |dt|<=eps_k for a trial).
Exact value iteration on a grid.   (B) linear program for (9.2): minimise sum_l w_l over all p_{n,i} with sum_i p_{n,i} >= 1/2."""
import numpy as np
from math import floor, log, ceil, e
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

rng = np.random.default_rng(3)


def worst_failure(phases, N, h=0.25, letter=2.0):
    """phases: list of (a, b, eps, p) from top to bottom. Returns sup over adversaries of P(failure)."""
    K = len(phases)
    tmin, tmax = phases[-1][0] - 60, N + 60
    grid = np.arange(tmin, tmax + h / 2, h)
    V = np.ones_like(grid)  # value after the last phase: failure
    for (a, b, eps, p) in reversed(phases):
        nxt = V.copy()
        U = np.zeros_like(grid)
        below = grid < a
        U[below] = nxt[below]
        wl, wt = int(round(letter / h)), int(round(eps / h))
        inside = (grid >= a) & (grid <= b)
        above = grid > b
        for it in range(100000):
            # sliding maxima
            def smax(w):
                m = U.copy()
                pad = np.pad(U, w, constant_values=0)
                from scipy.ndimage import maximum_filter1d
                return maximum_filter1d(pad, 2 * w + 1)[w:-w]
            Un = U.copy()
            Un[inside] = (1 - p) * smax(wt)[inside]
            Un[above] = smax(wl)[above]
            Un = np.maximum(Un, U)
            if np.max(np.abs(Un - U)) < 1e-15:
                break
            U = Un
        V = U
    i0 = int(round((N - tmin) / h))
    return V[i0]


print("(A) adversarial failure probability against the bound prod (1-p)^m, m = floor((|I|-2)/eps)")
for trial in range(6):
    phases, top = [], 400.0
    N = 480.0
    bound = 1.0
    for k in range(3):
        L = float(rng.integers(20, 60))
        eps = float(rng.choice([1.0, 1.5, 2.5, 4.0]))
        p = float(rng.uniform(0.02, 0.3))
        b = top
        a = b - L
        phases.append((a, b, eps, p))
        bound *= (1 - p) ** floor((L - 2) / eps)
        top = a - eps - float(rng.integers(5, 20))
    v = worst_failure(phases, N)
    print("   worst case %.6f   bound %.6f   %s" % (v, bound, "ok" if v <= bound + 1e-12 else "VIOLATION"))

print("(B) LP: min over p of the larger parity class of sum_l w_l, divided by #N  (c0/20 -> rho0, beta coarse)")
for (rho0, beta, gam) in [(0.05, 1.25, 1.0), (0.01, 1.25, 1.0), (0.05, 1.1, 1.0)]:
    for J in (4, 6, 8, 10, 12, 14):
        ns = [2.0 ** j for j in range(J, 2 * J + 1)]  # N^{1/6} ... N^{1/3}
        pairs = []
        for a, n in enumerate(ns):
            i = 0
            while rho0 * n * beta ** i < 2 * gam * n ** 3:
                s = rho0 * n * beta ** i
                pairs.append((a, floor(log(s)), s / n))
                i += 1
        ls = sorted(set(q[1] for q in pairs))
        idx = {l: k for k, l in enumerate(ls)}
        nv = len(pairs) + len(ls) + 1  # p's, w's, Z = max parity sum
        r, c, d, rhs = [], [], [], []
        row = 0
        for k, (a, l, rho) in enumerate(pairs):
            r += [row, row]; c += [k, len(pairs) + idx[l]]; d += [rho, -1.0]; rhs.append(0.0); row += 1
        for a in range(len(ns)):
            for k, q in enumerate(pairs):
                if q[0] == a:
                    r.append(row); c.append(k); d.append(-1.0)
            rhs.append(-0.5); row += 1
        for par in (0, 1):
            for l in ls:
                if l % 2 == par:
                    r.append(row); c.append(len(pairs) + idx[l]); d.append(1.0)
            r.append(row); c.append(nv - 1); d.append(-1.0); rhs.append(0.0); row += 1
        A = coo_matrix((d, (r, c)), shape=(row, nv)).tocsr()
        obj = np.zeros(nv); obj[-1] = 1
        res = linprog(obj, A_ub=A, b_ub=np.array(rhs), bounds=[(0, None)] * nv, method="highs")
        if res.fun is None:
            print("   (solver failed: scaling)", len(ns)); continue
        print("   rho0=%.3f beta=%.2f  #N=%2d  pairs=%5d  min = %.5f   min/#N = %.6f" % (rho0, beta, len(ns), len(pairs), res.fun, res.fun / len(ns)))
