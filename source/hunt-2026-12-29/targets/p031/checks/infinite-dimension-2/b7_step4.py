"""Lemma 4, Step 4 (exact integer test): if N k' = k + l c with k in C_lambda, |l| < n and N > n lambda_i(c), then k' is in C_lambda.
Cones in Z^3 with four inequalities (among them the cone of the space Y: lambda(x) = (x1, x2, x3, x1+x2-x3)) and random fat cones.
Also: S_j e_k for k in C_lambda, |k| <= j: only l with k + l c = 0 can occur."""
import itertools
import random

random.seed(3)
cones = [[(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, -1)]]
while len(cones) < 40:
    cones.append([tuple(random.randint(-2, 2) for _ in range(3)) for _ in range(4)])
used = small_fail = 0
for lam in cones:
    I = [r for r in lam if any(r)]
    ev = lambda r, x: sum(a * b for a, b in zip(r, x))
    cand = [c for c in itertools.product(range(-4, 5), repeat=3) if all(ev(r, c) > 0 for r in I)]
    # injective: rank 3
    det = lambda a, b, c: a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    if not cand or all(det(*t) == 0 for t in itertools.combinations(lam, 3)):
        continue
    c = min(cand, key=lambda x: sum(map(abs, x)))
    used += 1
    for n in (2, 3, 5):
        m = max(ev(r, c) for r in I)
        for N, must in ((n * m + 1, True), (max(1, (n - 1) * m), False)):
            R = 3
            ok = True
            for kp in itertools.product(range(-R, R + 1), repeat=3):
                if all(ev(r, kp) >= 0 for r in I):
                    continue
                for l in range(-n + 1, n):
                    k = tuple(N * a - l * b for a, b in zip(kp, c))
                    if all(ev(r, k) >= 0 for r in I):
                        ok = False
            if must:
                assert ok, (lam, c, n, N)
            elif not ok:
                small_fail += 1
    # S_j e_k
    n, j = 4, 3
    N = max(n * m, j + n * max(map(abs, c))) + 1
    for k in itertools.product(range(-j, j + 1), repeat=3):
        for l in range(-n + 1, n):
            x = tuple(a + l * b for a, b in zip(k, c))
            if all(a % N == 0 for a in x):
                assert x == (0, 0, 0)
print("cones used:", used, "(first one: the cone of Y): the claim of Step 4 holds for N = n max lambda_i(c) + 1;")
print("with N = (n-1) max lambda_i(c) it fails in", small_fail, "of", 3 * used, "cases, so a condition of this size is needed")
