"""Tests of the ingredients of Lemma 4 in small finite groups (all of the dual group is enumerated).

group = product of cyclic groups; characters and points are integer vectors.
 (A) best shattering margin w'(J,u) by search over h, best l1 constant K^-1 = min ||sum a_i r_i||_inf / sum|a_i| (LP);
     check K^-1 >= w'   [inequality of part (a)]
 (B) R_l = number of relations of length l (n and -n counted separately): l! R_l <= int Q^l
 (C) sum_{relations} theta^{|n|} = int prod (1+theta(chi_i+conj chi_i)) dx <= 2 exp(8 K^2 theta^2 v), K=1/w'
 (D) moment inequality of part (b) with p=l, a_i=1 : ||Q||_l <= 2 (B0/w') sqrt(l v), B0=1 tested
 (E) q(J) by brute force
"""
import itertools
import math
import random

import numpy as np
from scipy.optimize import linprog

rng = random.Random(11)


def group_points(mods):
    return np.array(list(itertools.product(*[range(m) for m in mods])))


def char_values(chi, pts, mods):
    ph = sum(np.array(pts[:, k], dtype=float) * chi[k] / mods[k] for k in range(len(mods)))
    return np.exp(2j * np.pi * ph)


def is_qi(sub, mods):
    v = len(sub)
    arr = np.array(sub)
    for n in itertools.product((-1, 0, 1), repeat=v):
        if any(n):
            s = np.array(n) @ arr % np.array(mods)
            if not s.any():
                return False
    return True


def qnum(fam, mods):
    S = sorted(set(map(tuple, fam)))
    for r in range(len(S), 0, -1):
        for sub in itertools.combinations(S, r):
            if is_qi(sub, mods):
                return r
    return 0


def margin(r, iters=400):
    """max over h of min_eps max_x min_i eps_i (r_i(x)-h_i): alternating search / random search; returns lower bound"""
    v, M = r.shape
    eps = np.array(list(itertools.product((-1, 1), repeat=v)))
    best = -1
    besth = None

    def val(h):
        d = r - h[:, None]                      # v x M
        # for each eps: max_x min_i eps_i d_i(x)
        t = np.min(eps[:, :, None] * d[None, :, :], axis=1)
        return np.min(np.max(t, axis=1))
    h = (r.max(1) + r.min(1)) / 2
    cand = [h] + [np.array([rng.uniform(r[i].min(), r[i].max()) for i in range(v)]) for _ in range(60)]
    for h in cand:
        cur = val(h)
        step = .3
        for _ in range(iters):
            h2 = h + np.array([rng.gauss(0, step) for _ in range(v)])
            c2 = val(h2)
            if c2 >= cur:
                cur, h = c2, h2
            else:
                step = max(.002, step * .985)
        if cur > best:
            best, besth = cur, h
    return best, besth


def l1const(r):
    """min over a, sum|a_i|=1, of || sum a_i r_i ||_inf : one LP for every sign pattern of a"""
    v, M = r.shape
    best = 9
    for eps in itertools.product((-1, 1), repeat=v):
        if eps[0] < 0:
            continue
        # a_i = eps_i b_i, b>=0, sum b=1, minimise t : +-sum a_i r_i(x) <= t
        A = np.vstack([np.hstack([(r.T * np.array(eps)), -np.ones((M, 1))]),
                       np.hstack([-(r.T * np.array(eps)), -np.ones((M, 1))])])
        res = linprog(c=[0] * v + [1], A_ub=A, b_ub=np.zeros(2 * M), A_eq=[[1] * v + [0]], b_eq=[1],
                      bounds=[(0, None)] * v + [(None, None)], method="highs")
        best = min(best, res.fun)
    return best


worst_ratio_c = 0
worst_ratio_d = 0
nontriv = 0
allcases = 0
viol = []
for trial in range(260):
    mods = rng.choice([(60,), (97,), (2, 2, 2, 2, 2), (3, 3, 3), (2, 3, 8), (4, 4, 4), (2, 2, 25), (128,), (5, 5, 5), (6, 6)])
    pts = group_points(mods)
    v = rng.choice([1, 2, 3, 3, 4])
    fam = [tuple(rng.randrange(m) for m in mods) for _ in range(v)]
    if rng.random() < .15 and v >= 2:
        fam[1] = fam[0]                                        # repetition
    if rng.random() < .15 and v >= 2:
        fam[1] = tuple((-c) % m for c, m in zip(fam[0], mods))  # chi, -chi
    if rng.random() < .1:
        fam[0] = tuple(0 for _ in mods)                        # trivial character
    X = np.array([char_values(c, pts, mods) for c in fam])
    q = qnum(fam, mods)
    # relations
    R = [0] * (v + 1)
    arr = np.array(fam)
    for n in itertools.product((-1, 0, 1), repeat=v):
        if not ((np.array(n) @ arr) % np.array(mods)).any():
            R[sum(map(abs, n))] += 1
    Q = 2 * X.real.sum(0)
    for l in range(1, v + 1):
        lhs = math.factorial(l) * R[l]
        rhs = (Q ** l).mean()
        if lhs > rhs + 1e-9:
            viol.append(("B", mods, fam, l, lhs, rhs))
    for th in (.05, .2, .35, .5):
        gen = sum(R[l] * th ** l for l in range(v + 1))
        integ = np.prod(1 + th * 2 * X.real, axis=0).mean()
        if abs(gen - integ) > 1e-9:
            viol.append(("Cid", mods, fam, th, gen, integ))
    allcases += 1
    for u, r in (("1", X.real), ("-i", X.imag)):
        w, h = margin(r)
        if w <= 1e-6:
            continue
        nontriv += 1
        kinv = l1const(r)
        if kinv < w - 1e-9:
            viol.append(("A", mods, fam, u, w, kinv))
        K = 1 / w
        for th in (.05, .2, .35, .5):
            gen = sum(R[l] * th ** l for l in range(v + 1))
            worst_ratio_c = max(worst_ratio_c, gen / (2 * math.exp(8 * K * K * th * th * v)))
        for l in range(1, 9):
            nl = (np.abs(Q) ** l).mean() ** (1 / l)
            worst_ratio_d = max(worst_ratio_d, nl / (2 * K * math.sqrt(l * v)))
        # shattered => members pairwise different, different from 0 (for u='-i': 2chi != 0), not chi,-chi
        S = set(fam)
        if len(S) < v or tuple(0 for _ in mods) in S:
            viol.append(("shattered family with repetition or 0", mods, fam, u, w))
        for a in fam:
            na = tuple((-c) % m for c, m in zip(a, mods))
            if na in S and na != a:
                viol.append(("shattered family with chi,-chi", mods, fam, u, w))
            if u == "-i" and na == a:
                viol.append(("order two, u=-i", mods, fam, u, w))
        if q < 1:
            viol.append(("q=0", mods, fam))
print("families:", allcases, " shattered (margin>0):", nontriv, " violations:", len(viol))
for z in viol[:10]:
    print(z)
print("(C) largest ratio generating function / bound:", worst_ratio_c)
print("(D) largest ratio ||Q||_l / (2K sqrt(l v)) with B0=1:", worst_ratio_d)
