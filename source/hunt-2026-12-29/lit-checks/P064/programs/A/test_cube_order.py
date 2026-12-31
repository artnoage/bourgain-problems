"""Exact test for step S5 of reader-A.md (l. 299-312 of the paper).

Claim: if n and n+h_1,...,n+h_k are represented in [M0] = {1,...,M0} (so h_j is an
integer with |h_j| < M0) and every corner n+omega.h is congruent mod Lam to an element
of [M0], then for Lam >= 2*M0-1 every corner IS an element of [M0].
Proof (induction on |omega|): n+omega.h = (n+(omega-e_i).h)+h_i lies in
[2-M0, 2*M0-1]; its distance to any element of [M0] is at most 2*M0-2 < Lam.
The program enumerates all cubes and also shows that Lam = 2*M0-2 is not enough.
"""
from itertools import product

def count(M0, k, Lam):
    good = bad = 0
    res = {m % Lam: m for m in range(1, M0 + 1)}
    if len(res) < M0:
        return None
    for n in range(1, M0 + 1):
        steps = [m - n for m in range(1, M0 + 1)]
        for h in product(steps, repeat=k):
            ok = True
            inside = True
            for om in product((0, 1), repeat=k):
                c = n + sum(o * x for o, x in zip(om, h))
                if c % Lam not in res:
                    ok = False
                    break
                if not (1 <= c <= M0):
                    inside = False
            if ok:
                if inside:
                    good += 1
                else:
                    bad += 1
    return good, bad

for k in (2, 3, 4):
    for M0 in ((3, 4, 5, 6, 7) if k < 4 else (3, 4, 5)):
        for Lam in (2 * M0 - 2, 2 * M0 - 1, 2 * M0):
            r = count(M0, k, Lam)
            print(f"k={k} M0={M0} Lam={Lam}: cubes inside [M0] / cubes that wrap = {r}")
