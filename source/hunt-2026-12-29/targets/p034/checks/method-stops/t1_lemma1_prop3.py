"""Lemma 1 (subset sums) and the procedure of Proposition 3, brute force in small groups.
Exact integer arithmetic. Group = Z^a x Z/m_1 x ...; modulus 0 stands for a factor Z."""
import itertools, math, random, sys, time

random.seed(20261231)

def red(v, mods):
    return tuple((x % m) if m else x for x, m in zip(v, mods))

def add(u, v, mods):
    return red([a + b for a, b in zip(u, v)], mods)

def quasi_independent(ys, mods):
    """no nontrivial relation with coefficients -1,0,1 (family, repetitions count)"""
    zero = tuple(0 for _ in mods)
    half = len(ys) // 2
    def sums(part):
        d = {zero: 1}
        for y in part:
            n = {}
            ny = red([-t for t in y], mods)
            for z, c in d.items():
                for w in (z, add(z, y, mods), add(z, ny, mods)):
                    n[w] = n.get(w, 0) + c
            d = n
        return d
    a, b = sums(ys[:half]), sums(ys[half:])
    cnt = 0
    for z, c in a.items():
        cnt += c * b.get(red([-t for t in z], mods), 0)
        if cnt > 1:
            return False
    return cnt == 1

def qmax(ys, mods):
    """largest size of a subfamily without relations"""
    best = 0
    n = len(ys)
    # quasi-independence is hereditary: depth first search
    def rec(i, cur):
        nonlocal best
        best = max(best, len(cur))
        if i == n or len(cur) + n - i <= best:
            return
        new = cur + [ys[i]]
        if quasi_independent(new, mods):
            rec(i + 1, new)
        rec(i + 1, cur)
    rec(0, [])
    return best

def lemma1(trials):
    groups = [(0,), (0, 0), (5,), (7,), (12,), (2, 2, 2), (3, 3), (0, 2), (4, 4), (0, 0, 0)]
    worst = 0.0
    equal = 0
    for _ in range(trials):
        mods = random.choice(groups)
        J = random.randint(1, 9)
        rng = random.choice([1, 2, 5])
        ys = [red([random.randint(-rng, rng) for _ in mods], mods) for _ in range(J)]
        q = qmax(ys, mods)
        S = {tuple(0 for _ in mods)}
        for y in ys:
            S |= {add(s, y, mods) for s in S}
        bound = sum(math.comb(J, j) for j in range(q + 1))
        assert len(S) <= bound, (mods, ys, q, len(S), bound)
        worst = max(worst, len(S) / bound)
        equal += len(S) == bound
    print(f"Lemma 1: {trials} random families, no violation; largest quotient {worst:.3f}, equality {equal} times")

def prop3(T, mods, eta, label):
    c = eta * eta / 2
    q = qmax([t for t in T], mods)
    U = 16 / c * math.log(2 / c)
    S = {tuple(0 for _ in mods)}
    J = 0
    order = list(T)
    while True:
        for y in order:
            Sy = {add(s, y, mods) for s in S}
            if len(S | Sy) >= (1 + c) * len(S):
                S = S | Sy
                J += 1
                break
        else:
            break
        if len(S) > 400000:
            print("  too large, stopped", label)
            return
    ok = all(len(S & {add(s, y, mods) for s in S}) >= (1 - c) * len(S) for y in T)
    assert ok
    assert J <= max(q, U * q) and math.log(len(S)) <= q * math.log(math.e * U)
    print(f"Prop. 3 {label}: eta={eta}, q={q}, steps J={J} (bound {U*q:.0f}), |S|={len(S)}, "
          f"log|S|/(q log(2/eta))={math.log(len(S))/(q*math.log(2/eta)):.2f}, all intersections >= 1-eta^2/2: {ok}")

t0 = time.time()
lemma1(4000)
T2 = [k for k in itertools.product((-1, 0, 1), repeat=2) if any(k)]
for eta in (1.0, 0.7, 0.5):
    prop3(T2, (0, 0), eta, "T_2 in Z^2")
T3 = [k for k in itertools.product((-1, 0, 1), repeat=3) if any(k)]
prop3(T3, (0, 0, 0), 1.0, "T_3 in Z^3")
for eta in (1.0, 0.5, 0.25):
    prop3([(1,), (2,), (3,), (5,), (8,)], (0,), eta, "{1,2,3,5,8} in Z")
    prop3([(1,), (10,), (100,)], (1009,), eta, "{1,10,100} in Z/1009")
prop3([(1, 0), (0, 1), (1, 1), (2, 1)], (0, 7), 0.5, "4 elements of Z x Z/7")
print(f"time {time.time()-t0:.1f} s")
