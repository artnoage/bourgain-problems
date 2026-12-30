"""Lemma 4.2(b) and my replacement of the layers by a Bellman induction (Section 4 of the report).

Random trees (depth up to 40), random masses and energies, the marked pair of children is random.
Checked: (b) per layer  sum m(A_-) <= m(root), sum e(A_-) <= e(root), sum x_A e(A_+) <= (log 2 + 1/2) e(root);
and      sum_A Q_A^eta (x_A e(A_+))^{1/q'} e(A_-)^{1/q} <= (2/eta) e(root).
"""
import numpy as np
from collections import defaultdict
rng = np.random.default_rng(3)


def run(depth, mode, q, eta):
    layers = defaultdict(lambda: [0., 0., 0.])
    bell = 0.0
    qp = q / (q - 1)
    # each node: (m, e, Q); follow all nodes with non negligible weight
    nodes = [(1.0, 1.0, 1.0)]
    for d in range(depth):
        new = []
        for (m, e, Q) in nodes:
            nb = rng.integers(2, 5)
            if mode == 'random':
                pm = rng.dirichlet(np.full(nb, rng.choice([.05, .3, 1, 5]))); pe = rng.dirichlet(np.full(nb, rng.choice([.05, .3, 1, 5])))
            elif mode == 'spine':     # a long chain on which x_A ~ 1/d, energies on the light side as large as possible
                x = 1 / (d + 2); pm = np.array([1 - x, x]); pe = np.array([1 - .9 / (d + 2), .9 / (d + 2)]); nb = 2
            elif mode == 'anti':      # energy sits on the child of small mass
                x = rng.uniform(0, .5); pm = np.array([1 - x, x]); pe = np.array([.3, .7]); nb = 2
            elif mode == 'uniform':
                nb = 2; pm = pe = np.array([.5, .5])
            carry = rng.random() < .8 or mode in ('spine', 'anti', 'uniform')
            idx = rng.permutation(nb)[:2] if mode == 'random' else np.array([0, 1])
            if pm[idx[0]] < pm[idx[1]]:
                idx = idx[::-1]
            ch = []
            if carry and pm[idx[0]] > 0:
                x = pm[idx[1]] / (pm[idx[0]] + pm[idx[1]])
                om = 2.0 ** np.ceil(np.log2(Q))      # omega/2 < Q <= omega
                L = layers[om]
                L[0] += m * pm[idx[1]]; L[1] += e * pe[idx[1]]; L[2] += x * e * pe[idx[0]]
                bell += Q ** eta * (x * e * pe[idx[0]]) ** (1 / qp) * (e * pe[idx[1]]) ** (1 / q)
            for j in range(nb):
                f = 1.0
                if carry and j == idx[0]: f = 1 - x
                if carry and j == idx[1]: f = x
                if m * pm[j] > 1e-300 and (e * pe[j] > 1e-7) and Q * f > 1e-300:
                    ch.append((m * pm[j], e * pe[j], Q * f))
            new += ch
        nodes = new
        if len(nodes) > 4000:
            nodes = sorted(nodes, key=lambda z: -z[1])[:4000]
        if not nodes:
            break
    a = max(v[0] for v in layers.values()); b = max(v[1] for v in layers.values()); c = max(v[2] for v in layers.values())
    return a, b, c, bell * eta / 2


for mode in ('random', 'spine', 'anti', 'uniform'):
    res = []
    for _ in range(60 if mode in ('random', 'anti') else 1):
        q = rng.uniform(1.05, 1.95); eta = rng.uniform(.05, 1) * (q - 1)
        depth = 14 if mode in ('random', 'anti') else (2000 if mode == 'spine' else 11)
        if mode == 'spine':
            # only the spine matters: treat as a chain
            Q = e = m = 1.0; L = defaultdict(lambda: [0., 0., 0.]); bell = 0; qp = q / (q - 1)
            for d in range(200000):
                x = 1 / (d + 3); y = .9 / (d + 3)
                om = 2.0 ** np.ceil(np.log2(Q)); l = L[om]
                l[0] += m * x; l[1] += e * y; l[2] += x * e * (1 - y)
                bell += Q ** eta * (x * e * (1 - y)) ** (1 / qp) * (e * y) ** (1 / q)
                Q *= 1 - x; m *= 1 - x; e *= 1 - y
            res.append((max(v[0] for v in L.values()), max(v[1] for v in L.values()), max(v[2] for v in L.values()), bell * eta / 2))
        else:
            res.append(run(depth, mode, q, eta))
    r = np.max(np.array(res), axis=0)
    print(f"{mode:8s} max over trees: sum m(A-)/m = {r[0]:.3f} (<=1)  sum e(A-)/e = {r[1]:.3f} (<=1)  "
          f"sum x e(A+)/e = {r[2]:.3f} (<={np.log(2) + .5:.3f})  Bellman sum*(eta/2) = {r[3]:.3f} (<=1)")

# one-step inequality of the Bellman induction on a fine grid
worst = -9
for q in np.linspace(1.01, 1.99, 50):
    for eta in np.linspace(.01, 1, 40):
        x = np.linspace(0, .5, 201)[:, None]; ep = np.logspace(-8, 8, 161)[None, :]
        lhs = (x * ep) ** ((q - 1) / q)      # e_- = 1
        rhs = 2 / eta * ((1 - (1 - x) ** eta) * ep + (1 - x ** eta))
        worst = max(worst, np.max(lhs / rhs))
print("one-step inequality: max lhs/rhs =", worst, "(must be <= 1)")

# grid claim: end points of 2^-k Z + i/5 for different i are at distance >= (1/5) 2^-k
mn = 9
for k in range(0, 40):
    for d in range(1, 5):
        fr = (pow(2, k, 5) * d % 5) / 5
        mn = min(mn, min(fr, 1 - fr))
print("grid claim: min distance / scale =", mn)
