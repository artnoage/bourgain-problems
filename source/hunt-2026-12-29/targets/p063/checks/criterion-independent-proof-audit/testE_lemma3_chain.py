"""
Test E.  Lemma 3 end to end in the discrete model (Z, counting measure), exact.
For random E, beta, A, B, s let c* be the least c with  #{z : |m_{A-w'}(z,sigma) - m_{A-w'}(z,0)| > c} <= c |A|
for all w' in B and sigma in {s,-s}.  (In (G) the same c serves for all sets; here only the sets that occur are needed.)
Checked:   ||D_s T(1_A,1_B)||^2 <= 2c*|B|^2 + 2c*|E||A||B|      (line before the case distinction in (iii))
and, when c* <= 1,  ||D_s T(1_A,1_B)||^2 <= C_2 c*^(1/2) |A||B|,  C_2 = 2+2|E|+4C_1^2  (as squares of rationals).
Also the combinatorial part of Lemma 4 (iii) with random u_j, v_k:  the two sums and their constants.
"""
import random
from fractions import Fraction as Fr

random.seed(77)


def least_c(vals, nA):
    """least c >= 0 with #{|v| > c} <= c*nA, for a finite list of integers |v|"""
    v = sorted((abs(t) for t in vals if t), reverse=True)
    best = None
    cand = {Fr(0)} | {Fr(t) for t in v} | {Fr(k, nA) for k in range(len(v) + 1)}
    for c in sorted(cand):
        if sum(1 for t in v if t > c) <= c * nA:
            best = c
            break
    return best


def run(trials):
    n = n1 = 0
    for _ in range(trials):
        r = random.randint(1, 5)
        E = sorted(random.sample(range(-r, r + 1), random.randint(1, 2 * r + 1)))
        pool = [random.randint(-6, 6) for _ in range(random.randint(1, 9))]
        beta = {y: random.choice(pool) for y in E}
        Es = set(E)
        mult = {}
        for y in E:
            mult[y + beta[y]] = mult.get(y + beta[y], 0) + 1
        C0 = max(mult.values())
        C1sq = C0 * len(E)
        N = random.choice([3, 8, 15, 40])
        A = {u for u in range(-N, N + 1) if random.random() < random.choice([0.1, 0.5, 1.0])} or {0}
        B = {u for u in range(-N, N + 1) if random.random() < random.choice([0.05, 0.5, 1.0])} or {1}
        s = random.randint(1, 4)
        W = range(-N - 30, N + 31)
        TT = {x: sum(1 for y in E if (x + y + beta[y]) in A and (x + y) in B) for x in W}
        lhs = sum((TT.get(x - s, 0) - TT[x]) ** 2 for x in W)

        def m(S, z, t):
            return sum(1 for y in E if (y - z + t) in Es and beta[y] + z in S and beta[y - z + t] in S)
        c = Fr(0)
        for wp in B:
            S = {a - wp for a in A}
            for sg in (s, -s):
                c = max(c, least_c([m(S, z, sg) - m(S, z, 0) for z in range(-2 * r - 6, 2 * r + 7)], len(A)))
        a, b, e = len(A), len(B), len(E)
        assert lhs <= 2 * c * b * b + 2 * c * e * a * b
        n += 1
        if 0 < c <= 1:
            C2 = 2 + 2 * e + 4 * C1sq
            assert Fr(lhs) ** 2 <= C2 ** 2 * c * a * a * b * b
            n1 += 1
        elif c == 0:
            assert lhs == 0
    return n, n1


def combinatorics(trials):
    for _ in range(trials):
        J = range(-8, 9)
        u2 = {j: Fr(random.choice([0, 0, 1, 2, 5, 9])) for j in J}
        v2 = {j: Fr(random.choice([0, 0, 1, 3, 4, 7])) for j in J}
        su, sv = sum(u2.values()), sum(v2.values())
        if su == 0 or sv == 0:
            continue
        u2 = {j: 4 * t / su for j, t in u2.items()}
        v2 = {j: 4 * t / sv for j, t in v2.items()}
        M = random.randint(0, 5)
        far1 = sum(32 * Fr(1, 2 ** (j - k)) * u2[j] for j in J for k in J if j - k > M)
        far2 = sum(32 * Fr(1, 2 ** (k - j)) * v2[k] for j in J for k in J if k - j > M)
        assert far1 <= Fr(128, 2 ** M) and far2 <= Fr(128, 2 ** M)
        for d in range(-M, M + 1):
            near = sum((float(u2[j]) * float(v2[j - d])) ** 0.5 for j in J if j - d in v2)
            assert near <= 4 + 1e-12
    return trials


if __name__ == "__main__":
    print("Lemma 3 chain: instances, instances with 0 < c* <= 1:", run(4000))
    print("Lemma 4 (iii) sums:", combinatorics(20000))
