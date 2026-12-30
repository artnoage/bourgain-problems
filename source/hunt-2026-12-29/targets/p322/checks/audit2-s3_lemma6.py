"""Second object, Lemma 6 and Corollary 7: random search plus hill climbing for a violation. Evidence only.
Angles are computed with the lifts of Section 1.1 (common.F)."""
import numpy as np
from common import F, PI
rng = np.random.default_rng(20261230)

def th(V, E):
    t = np.zeros(V.shape[0])
    for j in range(V.shape[1]):
        t = F(V[:, j], E, t)
    return t

def quotient(V, a1, a, b, b1):
    t1, t2, t3, t4 = th(V, a1), th(V, a), th(V, b), th(V, b1)
    ok = (t1 - t4 < PI - 1e-9)
    Q = (b - a) * (b1 - a1) / ((a - a1) * (b1 - b))
    r = np.sin(t2 - t3) * np.sin(t1 - t4) / Q
    return np.where(ok, r, -1.0), t1, t2, t3, t4

best = 0.0
cases = 0
for rep in range(60):
    m = 20000
    j = int(rng.integers(1, 30))
    lam = 10 ** rng.uniform(-2, 0.7)
    V = lam * rng.standard_normal((m, j)) if rep % 2 else lam * rng.choice([-1.0, 1.0], size=(m, j))
    c = rng.uniform(-3, 3, m)
    s = 10 ** rng.uniform(-6, 0.5, m)
    d1, d2, d3 = 10 ** rng.uniform(-3, 1, (3, m))
    a1 = c; a = a1 + s * d1; b = a + s * d2; b1 = b + s * d3
    r, *_ = quotient(V, a1, a, b, b1)
    cases += int((r >= 0).sum())
    best = max(best, r.max())
    # hill climbing from the best 200
    idx = np.argsort(-r)[:200]
    P = np.column_stack([V[idx], a1[idx], np.log(a - a1)[idx], np.log(b - a)[idx], np.log(b1 - b)[idx]])
    val = r[idx]
    for it in range(400):
        st = 10 ** rng.uniform(-5, -0.3, (200, 1))
        Pn = P + st * rng.standard_normal(P.shape)
        A1 = Pn[:, j]; A = A1 + np.exp(Pn[:, j + 1]); B = A + np.exp(Pn[:, j + 2]); B1 = B + np.exp(Pn[:, j + 3])
        rn, *_ = quotient(Pn[:, :j], A1, A, B, B1)
        cases += int((rn >= 0).sum())
        up = rn > val
        P[up] = Pn[up]; val[up] = rn[up]
    best = max(best, val.max())
print(f"Lemma 6: {cases} cases with theta_j(a')-theta_j(b')<pi, largest quotient lhs/rhs = {best:.6f}")

# Corollary 7, C1 >= 80
viol = 0; n7 = 0; worst = 1e9; below = 0
for rep in range(120):
    m = 20000
    j = int(rng.integers(1, 40))
    lam = 10 ** rng.uniform(-2, 0.5)
    V = lam * rng.choice([-1.0, 1.0], size=(m, j)) if rep % 3 else lam * rng.standard_normal((m, j))
    a = rng.uniform(-3, 3, m); de = 10 ** rng.uniform(-7, 0, m); b = a + de
    C1 = float(rng.choice([80, 100, 300, 1000]))
    ta, tb = th(V, a), th(V, b)
    sel = ta - tb >= 0.25
    if not sel.any():
        continue
    D = th(V[sel], a[sel] - C1 * de[sel]) - th(V[sel], b[sel] + C1 * de[sel])
    n7 += int(sel.sum())
    viol += int((D < PI - 20 / C1).sum())
    below += int((D < PI).sum())
    worst = min(worst, float((C1 * (D - PI)).min()))
print(f"Corollary 7: {n7} cases with gap >= 1/4 ({below} of them with enlarged gap < pi), violations {viol}, min of C1*(Delta'-pi) = {worst:.3f} (allowed: -20)")
