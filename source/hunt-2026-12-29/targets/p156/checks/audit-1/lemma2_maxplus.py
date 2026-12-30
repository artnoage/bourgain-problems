"""Lemma 2, combinatorial part in the worst case: largest function u allowed by the recursive inequalities (max-plus longest path),
with arbitrary (adversarial/random) choice of the intervals Q(m).  Compares log_lam u(m) with the bound of the lemma."""
import random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
worst = -1e9
cnt = 0
for trial in range(6000):
    L = random.randint(5, 80)
    p = random.randint(0, 4)
    Vint = []
    for _ in range(p):
        a = random.randint(0, L - 1)
        Vint.append((a, min(L - 1, a + random.randint(0, 5))))
    V = {k for a, b in Vint for k in range(a, b + 1)}
    D = random.randint(1, 8)
    ell = random.randint(D + 1, 40)
    gp = random.uniform(0.05, 1)
    Tmax = gp * (ell - D) - 1
    if Tmax <= 1:
        continue
    T = random.uniform(1, Tmax * 0.999)
    tau = (T + 1) / (ell - D)
    if tau >= gp:
        continue
    dist = [min((abs(m - k) for k in V), default=10 ** 9) for m in range(L)]
    Vp = [dist[m] <= ell for m in range(L)]
    # intervals: free points get a random Q(m) of length <= D, others the component of V^+
    J = [None] * L
    for m in range(L):
        if dist[m] >= D:
            ln = random.randint(1, D)
            a = random.randint(max(0, m - ln + 1), min(m, max(0, L - ln)))
            a = max(0, min(a, L - 1))
            J[m] = (a, min(L - 1, a + ln - 1), 0)
        else:
            a = b = m
            while a > 0 and Vp[a - 1]:
                a -= 1
            while b < L - 1 and Vp[b + 1]:
                b += 1
            J[m] = (a, b, 1)
        assert J[m][0] <= m <= J[m][1]
    n = random.randint(0, L - 1)
    NEG = -1e18
    # value iteration for the largest solution: u(m) <= T always
    u = [T] * L
    for it in range(4 * L * 5):
        new = []
        for m in range(L):
            a, b, cr = J[m]
            if a <= n <= b:
                new.append(T)
                continue
            best = NEG
            for q1 in (a - 1, b + 1):
                if 0 <= q1 < L:
                    w = (T + 1) if cr else -gp * abs(m - q1)
                    best = max(best, w + u[q1])
            new.append(min(T, best))
        if new == u:
            break
        u = new
    cnt += 1
    nVp = sum(Vp)
    for m in range(L):
        if u[m] <= NEG / 2:
            continue
        bound = -(gp - tau) * abs(m - n) + 2 * nVp + D + p + 2 * T + 1
        worst = max(worst, u[m] - bound)
        if u[m] > bound + 1e-9:
            print("VIOLATION", L, V, D, ell, gp, T, m, n, u[m], bound)
print("max-plus instances:", cnt, " max(log u - bound) =", worst)
