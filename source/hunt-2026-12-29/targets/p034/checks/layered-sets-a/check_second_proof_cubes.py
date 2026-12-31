"""second proof on Hamming cubes H = [t]^D in the span of a free set H' (H is not free, only |H| = |H'| is needed), k = 2, 3"""
import itertools, random
from fractions import Fraction as Fr
from check_second_proof import second_proof
from check_33 import basis, add, comb
random.seed(5)
tot = good = y = n = 0
for q in (2, 3, 4, 6, None):
    for t, D, k in ((2, 4, 2), (3, 3, 2), (2, 5, 2), (4, 2, 2), (5, 2, 2), (6, 2, 2), (2, 3, 3), (3, 2, 3), (4, 2, 3)):
        d = t ** D; dim = d + 2; mods = [q or 0] * dim; Hp = basis(dim, d)
        # letters: D groups of t elements of H'
        L = [Hp[i * t:(i + 1) * t] for i in range(D)] if D * t <= d else None
        if L is None: continue
        H = [comb([1] * D, list(w), mods) for w in itertools.product(*L)]
        if len(set(H)) < d: continue
        for c, cp in (([1, -1, 1][:k], [1, -1, 1][:k]), ([1, -1, 1][:k], [-1, 1, -1][:k]), ([1] * k, [-1] * k)):
            us = {comb(c + cp, [H[i] for i in random.sample(range(d), k)] + [Hp[j] for j in random.sample(range(d), k)], mods) for _ in range(3)}
            us.add(tuple([0] * dim))
            for u in sorted(us):
                for kappa in (Fr(1, 10), Fr(1, 4)):
                    r = second_proof(H, Hp, q, mods, c, cp, u, kappa, cubes=1500)
                    if r is None: continue
                    tot += 1; good += r['good'] > 0; y += r['yes']; n += r['no']
                    if r['eta1'] > .05 and kappa == Fr(1, 10): print(f"type {q} [{t}]^{D} d={d} k={k} c={c}: {r}", flush=True)
print("runs:", tot, " with good cubes:", good, " yes steps:", y, " no steps:", n, "- all assertions hold")
