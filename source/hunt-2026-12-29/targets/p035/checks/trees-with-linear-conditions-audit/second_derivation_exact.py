"""Exact rational checks for the second derivation (AUDIT-TREES-WITH-LINEAR-CONDITIONS.md, Section 4).

(1) identity (star): for every forest, every positive nu on the nodes, every xi and every s > 0
      sum_{Q in T0} sum_{Q'} nu(Q') B_s(n(Q'), nhat(Q))
         = sum_b (|T_xi(b)| - s nu(b))^+ + sum_{Q in T0} [(|N(Q)| - s nu(Q))^+ - (|N(Q)| - s S(Q))^+]
    (the last bracket is int_{nu(Q)}^{S(Q)} s 1[|N(Q)| > s u] du);
(2) the table of the values of B_s(x, y) and B_s(x, y) >= max(B_s(|x|,|y|), 0),
    B_s(x, y) >= (|x| - s)^+ if xy < 0;
(3) Lemma 1, beta >= 0, (2.3) and the identity in the proof of Lemma 2, with a finite probability space
    in the place of the law of xi (weights 1/K).
All arithmetic is done with fractions.Fraction, so equality is tested exactly.
"""
import random, sys
from fractions import Fraction as Fr

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200
rnd = random.Random(seed)

pos = lambda z: z if z > 0 else Fr(0)
sgn = lambda z: (z > 0) - (z < 0)
q = lambda s, n: pos(abs(n) - s)
dq = lambda s, n: sgn(n) if abs(n) > s else 0


def B(s, x, y):
    return q(s, x) - q(s, y) - dq(s, y) * (x - y)


def table(s, x, y):
    if abs(y) <= s:
        return pos(abs(x) - s)
    if x * y >= 0:
        return Fr(0) if abs(x) >= s else s - abs(x)
    return s + abs(x) if abs(x) <= s else 2 * abs(x)


def rfrac(a=20, b=12):
    return Fr(rnd.randint(-a, a), rnd.randint(1, b))


def forest():
    """children lists, node 0..n-1; several roots, one-child nodes and roots that are leaves occur"""
    roots = rnd.randint(1, 3)
    ch, frontier, n = {}, [], 0
    for _ in range(roots):
        ch[n] = []
        frontier.append((n, 0))
        n += 1
    while frontier:
        v, d = frontier.pop()
        if d < 5 and n < 40 and rnd.random() < 0.8:
            for _ in range(rnd.choice([1, 1, 2, 2, 3, 4])):
                ch[n] = []
                ch[v].append(n)
                frontier.append((n, d + 1))
                n += 1
    return list(range(roots)), ch


bad = 0
count_star = count_tab = 0
for _ in range(20000):
    s = abs(rfrac()) + Fr(1, 13)
    x, y = rfrac(60), rfrac(60)
    if rnd.random() < 0.1:
        y = Fr(0)
    if rnd.random() < 0.1:
        x = Fr(0)
    if rnd.random() < 0.1:
        y = s * rnd.choice([1, -1])
    b = B(s, x, y)
    count_tab += 1
    ok = b == table(s, x, y) and b >= 0 and b >= B(s, abs(x), abs(y))
    if x * y < 0:
        ok = ok and b >= pos(abs(x) - s)
    if not ok:
        bad += 1
        print("table fails", s, x, y, b, table(s, x, y))

for tr in range(trials):
    roots, ch = forest()
    leaves = [v for v in ch if not ch[v]]
    order = []
    st = list(roots)
    while st:
        v = st.pop()
        order.append(v)
        st.extend(ch[v])

    def below(v):
        out, st = [], [v]
        while st:
            u = st.pop()
            if ch[u]:
                st.extend(ch[u])
            else:
                out.append(u)
        return out

    K = 4
    N = []
    for k in range(K):
        t = {b: (rfrac() if rnd.random() < 0.8 else Fr(0)) for b in leaves}
        for R in roots:                       # closedness: N(R) = 0
            L = below(R)
            t[L[0]] -= sum(t[b] for b in L)
        n = {}
        for v in reversed(order):
            n[v] = t[v] if not ch[v] else sum(n[c] for c in ch[v])
        assert all(n[R] == 0 for R in roots)
        N.append(n)
    kap = Fr(1, 1000)
    nL = {v: len(below(v)) for v in ch}
    nu = {v: sum(abs(N[k][v]) for k in range(K)) / K + kap * nL[v] for v in ch}
    inner = [v for v in ch if ch[v]]
    S = {v: sum(nu[c] for c in ch[v]) for v in inner}
    beta = {v: S[v] - nu[v] for v in inner}
    if min(beta.values(), default=Fr(0)) < 0:
        bad += 1
        print("beta < 0")
    if sum(beta.values()) != sum(nu[b] for b in leaves) - sum(nu[R] for R in roots):
        bad += 1
        print("(2.3) telescoping fails")
    for k in range(K):
        for _ in range(4):
            s = abs(rfrac(30, 6)) + Fr(1, 17)
            left = sum(nu[c] * B(s, N[k][c] / nu[c], N[k][v] / S[v]) for v in inner for c in ch[v])
            right = sum(pos(abs(N[k][b]) - s * nu[b]) for b in leaves) + sum(
                pos(abs(N[k][v]) - s * nu[v]) - pos(abs(N[k][v]) - s * S[v]) for v in inner)
            count_star += 1
            if left != right:
                bad += 1
                print("(star) fails", tr, k, s, left, right)
print("seed", seed, "table checks", count_tab, "identity checks", count_star, "failures", bad)
