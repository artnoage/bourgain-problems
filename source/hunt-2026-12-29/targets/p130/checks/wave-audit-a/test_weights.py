"""
Lemma 4.7: quotient of the weights, exact rational arithmetic.
Omega = phi(k)^2 prod_j phi(j)^(-d_j) (1+|p|/J_n)/(1+|p|/J_{n-1})   (4.7)
claims: Omega <= 3|mu| for every mu with k in supp mu;  Omega <= (J_n/J_{n-1})^{-(a-2)} if a>=3.
Lemma 4.8: beta_k^2 <= (2|mu|)^D (1+|p|/J)^D prod beta_j^{d_j}, i.e. b_k^2 <= 2|mu| (1+|p|/J) prod b_j^{d_j}, b_j = max(1,j/J).
Also class count nu_a(c) by enumeration.
"""
from fractions import Fraction as Fr
import random, itertools, sys

rng = random.Random(2)


def phi(j, J0, J1):
    return min(max(Fr(1), Fr(j) / J0), J1 / J0)


def omega(k, d, l, J0, J1):
    p = abs(sum(j * x for j, x in l.items()))
    r = phi(k, J0, J1) ** 2
    for j, e in d.items():
        r /= phi(j, J0, J1) ** e
    return r * (1 + Fr(p) / J1) / (1 + Fr(p) / J0), p


def check(k, l, m, J0, J1, st):
    d = {}
    for j, x in l.items():
        if x:
            d[j] = d.get(j, 0) + abs(x)
    for j, x in m.items():
        if x:
            d[j] = d.get(j, 0) + 2 * x
    if k not in d:
        return
    mu = sum(d.values())
    a = sum(e for j, e in d.items() if j > J1)
    om, p = omega(k, d, l, J0, J1)
    assert om <= 3 * mu, (k, l, m, J0, J1, float(om))
    r = om / (3 * mu)
    if r > st[0]:
        st[0] = r
        st[1] = (k, dict(l), dict(m), J0, J1, float(om), mu)
    if a >= 3:
        assert om <= (J1 / J0) ** (-(a - 2)), "a>=3"
        st[2] = max(st[2], om * (J1 / J0) ** (a - 2))
    # Lemma 4.8
    b = lambda j: max(Fr(1), Fr(j) / J0)
    rhs = 2 * mu * (1 + Fr(p) / J0)
    for j, e in d.items():
        rhs *= b(j) ** e
    assert b(k) ** 2 <= rhs, "4.8"
    st[3] = max(st[3], b(k) ** 2 / rhs)


def random_tests(trials):
    st = [Fr(0), None, Fr(0), Fr(0)]
    for _ in range(trials):
        J0 = Fr(rng.choice([1, 2, 5, 17, 1000, 10 ** 9]))* Fr(rng.randint(10,19),10)
        J1 = J0 * Fr(rng.choice([2, 3, 11, 100, 10 ** 6]))* Fr(rng.randint(10,19),10)
        scale = [int(J0) + 1, int(J1) + 1, int(J1 * J1 / J0) + 1, 10]
        nsites = rng.randint(1, 6)
        l, m = {}, {}
        for _ in range(nsites):
            j = max(1, int(rng.choice(scale) * Fr(rng.randint(1, 300), 100)))
            t = rng.random()
            if t < 0.7:
                l[j] = l.get(j, 0) + rng.choice([-1, 1, 1, -1, 2, -3])
            else:
                m[j] = m.get(j, 0) + 1
        # extreme: make momentum nearly zero by one compensating mode
        if rng.random() < 0.5:
            p = sum(j * x for j, x in l.items())
            if p != 0 and abs(p) > 1:
                q = abs(p) + rng.choice([-1, 0, 1, 0, 0])
                l[q] = l.get(q, 0) + (-1 if p > 0 else 1)
        # many small factors to compensate
        if rng.random() < 0.2:
            j = rng.randint(1, 5)
            p = sum(i * x for i, x in l.items())
            if abs(p) < 10 ** 5:
                l[j] = l.get(j, 0) - p // j
        for k in set(list(l) + list(m)):
            check(k, l, m, J0, J1, st)
    print("Omega<=3|mu|: worst ratio", float(st[0]), st[1])
    print("a>=3 worst ratio", float(st[2]), " Lemma 4.8 worst ratio", float(st[3]))


def extreme_tests():
    """k high, single charge; others: r factors at site i with r*i ~ k (compensation), p in {0,...,2k}"""
    st = [Fr(0), None, Fr(0), Fr(0)]
    for J0 in [Fr(3, 2), Fr(7), Fr(101, 2)]:
        for J1 in [2 * J0, 10 * J0, 1000 * J0]:
            for k in [int(J0) + 1, int((J0 + J1) / 2), int(J1), int(J1) + 1, 2 * int(J1), 10 * int(J1)]:
                for i in sorted(set([1, 2, int(J0), int(J0) + 1, max(1, k // 3), max(1, k // 2), max(1, k - 1), k + 1])):
                    if i < 1 or i == k:
                        continue
                    for r in sorted(set([0, 1, 2, 3, k // (2 * i), k // (2 * i) + 1, k // i, k // i + 1, 2 * (k // i)])):
                        if r > 5000:
                            continue
                        for sg in (1, -1):
                            l = {k: 1}
                            if r:
                                l[i] = sg * r
                            check(k, l, {}, J0, J1, st)
                            check(k, l, {i: 1}, J0, J1, st)
                            check(k, l, {k + 5: 1}, J0, J1, st)
    print("extreme: worst ratio", float(st[0]), st[1], float(st[2]), float(st[3]))


# ---- class count ---------------------------------------------------------------------------------

def cls(l, J):
    low = tuple(sorted((j, x) for j, x in l.items() if j <= J and x))
    return low, sum(x for j, x in l.items() if j > J), sum(j * x for j, x in l.items() if j > J)


def class_count(J1, J2, N, amax=4):
    """high vectors: all l supported in (J1, N], |l|_1 <= a. count for each class of level n the number of classes of level n+1"""
    sites = list(range(J1 + 1, N + 1))
    vecs = {0: {(): {}}}
    allv = {(): {}}
    cur = {(): {}}
    res = {}
    for a in range(1, amax + 1):
        new = {}
        for key, l in cur.items():
            for j in sites:
                for sg in (1, -1):
                    ll = dict(l)
                    ll[j] = ll.get(j, 0) + sg
                    if ll[j] == 0:
                        del ll[j]
                    kk = tuple(sorted(ll.items()))
                    if sum(abs(x) for x in ll.values()) == a:
                        new[kk] = ll
        cur = new
        allv.update(new)
        # E_a: monomials with a_n(mu) = a : |l_high| in {a, a-2, ...} (the rest from y-factors)
        cnt = {}
        for kk, l in allv.items():
            nn = sum(abs(x) for x in l.values())
            if (a - nn) % 2 == 0:
                cnt.setdefault(cls(l, J1), set()).add(cls(l, J2))
        res[a] = max(len(v) for v in cnt.values())
    return res


if __name__ == "__main__":
    random_tests(int(sys.argv[1]) if len(sys.argv) > 1 else 40000)
    extreme_tests()
    for (J1, J2, N, am) in [(2, 5, 14, 4), (3, 8, 20, 3), (2, 10, 30, 3), (4, 30, 90, 2), (1, 6, 12, 4)]:
        r = class_count(J1, J2, N, am)
        bd = {a: (J2 + 1 if a <= 2 else (2 * J2 + 1) ** a) for a in r}
        print("classes J1,J2,N", J1, J2, N, "max nu_a", r, "bounds", bd)
        assert all(r[a] <= bd[a] for a in r)
