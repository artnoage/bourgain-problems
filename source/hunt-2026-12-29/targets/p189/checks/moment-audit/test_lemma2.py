"""D=2: first-passage distance T_0, T of Section 3 with a finite-range dependent bad set.
Checks (3.1), (3.2), (3.3), (3.4) on a finite box, and the size of X_* (observation, not proof)."""
from collections import deque
import numpy as np

rng = np.random.default_rng(5)


def dist(cost, L):
    """0-1 BFS from the origin; cost[x] is paid when the path enters x."""
    n = 2 * L + 1
    T = np.full((n, n), 10 ** 9)
    T[L, L] = 0
    dq = deque([(L, L)])
    while dq:
        i, j = dq.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n:
                c = T[i, j] + cost[a, b]
                if c < T[a, b]:
                    T[a, b] = c
                    (dq.append if cost[a, b] else dq.appendleft)((a, b))
    return T


def run(L, R, dens, d0):
    n = 2 * L + 1
    seeds = rng.uniform(size=(n + 2 * R, n + 2 * R)) < dens
    bad = np.zeros((n, n), bool)
    for di in range(2 * R + 1):
        for dj in range(2 * R + 1):
            bad |= seeds[di:di + n, dj:dj + n]
    g = np.arange(n) - L
    X, Y = np.meshgrid(g, g, indexing="ij")
    m = np.maximum(abs(X), abs(Y))
    good = ~bad
    active = good & (m >= d0 + R + 1)
    T0, T = dist(good.astype(int), L), dist(active.astype(int), L)
    D = 2
    ok33 = np.all(T0 <= T + D * (d0 + R + 1))
    ok_le = np.all(T <= T0) and np.all(T0 <= abs(X) + abs(Y))
    ok31 = True
    for ax in (0, 1):
        for s in (1, -1):
            Tn = np.roll(T, s, ax)
            act_n = np.roll(active, s, ax)
            mask = np.ones((n, n), bool)
            if ax == 0:
                mask[0 if s == 1 else -1, :] = False
            else:
                mask[:, 0 if s == 1 else -1] = False
            # neighbour y = x shifted: T(y) <= T(x) + 1{y active}
            ok31 &= np.all((Tn <= T + act_n)[mask])
    Xs = max(0, int(np.max(m - 2 * 25 * T0)))
    CD = 2 * D * 25
    ok34 = np.all(m <= 2 * 25 * T + CD * (d0 + R + 1) + Xs)
    ratio = np.min((T0 / np.maximum(m, 1))[m >= L // 2])
    print(f"L={L} R={R} bad fraction={bad.mean():.3f} d0={d0}: (3.1),(3.2) {ok31}; T<=T0<=|x|_1 {ok_le}; (3.3) {ok33}; "
          f"(3.4) {ok34}; X_*={Xs}; min T_0(x)/|x| for |x|>=L/2: {ratio:.3f}  (needed 1/50)")


for R, dens in ((1, 0.002), (1, 0.02), (1, 0.05), (2, 0.001), (2, 0.01), (2, 0.02), (1, 0.08), (2, 0.04)):
    run(150, R, dens, 0)
    run(150, R, dens, 20)
