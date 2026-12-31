"""Corollary 3(b): for random quasi-independent Q in Gamma_b + sum <e_i> check that the components outside I_Q vanish on <Q>,
   r <= h_N(Q)/log 2, and log|W_Q| <= h_N(Q). Finite groups, brute force. mods[:b] = Gamma_b, mods[b:] = orders of the e_i."""
import random
from math import log
from common import *
from test_small import subgroup
random.seed(5)
n = 0; bad = 0; nontrivial = 0; bad_without_hyp = 0
for trial in range(1500):
    mods, b, N, hyp = random.choice([((2, 2, 4, 8, 4), 2, 2, True), ((2, 4, 4, 2), 1, 2, True), ((6, 4, 9, 2), 1, 6, True), ((3, 9, 9, 3), 1, 3, True), ((2, 3, 4), 1, 2, False), ((2, 5, 2, 3), 1, 2, False)])
    Q = []
    for _ in range(random.randint(1, 9)):
        x = tuple(random.randrange(m) if random.random() < .5 else 0 for m in mods)
        if any(x) and is_qi(mods, Q + [x]): Q.append(x)
    if not Q: continue
    n += 1
    W = subgroup(mods, Q)
    NW = {tuple(N * c % m for c, m in zip(w, mods)) for w in W}
    h = log(len(W) / len(NW))
    Q1 = []; H = set(NW)
    for a in Q:
        if a not in H:
            Q1.append(a); H = subgroup(mods, list(NW) + Q1)
    assert H == W
    I = {i for a in Q1 for i in range(b, len(mods)) if a[i]}
    ok = all(w[i] == 0 for w in W for i in range(b, len(mods)) if i not in I)
    WQ = {w[:b] for w in W}
    ok2 = len(Q1) <= h / log(2) + 1e-9 and log(len(WQ)) <= h + 1e-9
    if hyp:
        bad += not (ok and ok2); nontrivial += len(I) < len(mods) - b
    else:
        bad_without_hyp += not ok
print(f"Corollary 3(b): {n} quasi-independent sets, violations under the hypothesis on the orders: {bad} (I_Q proper in {nontrivial} cases); "
      f"without the hypothesis the statement on the components fails in {bad_without_hyp} cases, as it should be possible")
