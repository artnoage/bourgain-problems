"""
Test A.  Discrete model: Z with counting measure, E a finite set, beta: E -> Z arbitrary (atoms allowed),
alpha = y + beta.  Everything in exact integer / rational arithmetic, no floating point in any comparison.

Checked for random data:
 (1)   sum_{y in E} phi(x+alpha(y)) <= C0 * sum phi,  C0 = max(1, max multiplicity of alpha on E)
 (2)   squared form,  (3) squared form, (4) squared form
 (5)   T(1_A,g)(x) = sum_w F_w^A(x) g(w)
 (6)   sum_x F_w^A(x) F_w'^A(x-s) = m_{A-w'}(w-w', s)     (m_S from its definition, independent code)
 (7)   polarised version with D_s
 (9)   every link of the duality chain in Proposition 2, and the final form with ||D_s u|| for the actual u
 (10)  ||D_s T(1_A,1_B)||^2 = double sum <= sum_{w' in B} Phi(w'),  Phi(w') <= two signed sums over B - w'
"""
import random
from fractions import Fraction as Fr

random.seed(20261230)


def sgn(t):
    return (t > 0) - (t < 0)


def run(trials):
    cnt = dict.fromkeys(["1", "2", "3", "4", "5", "6", "7", "9", "10"], 0)
    for _ in range(trials):
        r = random.randint(1, 6)
        E = sorted(random.sample(range(-r, r + 1), random.randint(1, 2 * r + 1)))
        if random.random() < 0.35:
            vals = [random.randint(-4, 4) for _ in range(random.randint(1, 2))]
            beta = {y: random.choice(vals) for y in E}      # few atoms
        else:
            beta = {y: random.randint(-6, 6) for y in E}
        alpha = {y: y + beta[y] for y in E}
        mult = {}
        for y in E:
            mult[alpha[y]] = mult.get(alpha[y], 0) + 1
        C0 = max(1, max(mult.values()))
        Es = set(E)
        N = 14
        rng = range(-N, N + 1)
        A = {u for u in rng if random.random() < random.choice([0.2, 0.5, 0.8])}
        B = {u for u in rng if random.random() < random.choice([0.1, 0.4, 0.7])}
        if not A or not B:
            continue
        s = random.randint(-5, 5)
        W = range(-60, 61)          # all supports are inside

        def T(f, g, x):
            return sum(f.get(x + alpha[y], 0) * g.get(x + y, 0) for y in E)

        def F(Aset, w, x):
            y = w - x
            return 1 if (y in Es and (w + beta[y]) in Aset) else 0

        def m(S, z, t):
            return sum(1 for y in E if (y - z + t) in Es and (beta[y] + z) in S and beta[y - z + t] in S)

        f = {u: random.randint(-3, 3) for u in rng}
        g = {u: random.randint(-3, 3) for u in rng}
        nf = sum(v * v for v in f.values())
        ng = sum(v * v for v in g.values())

        # (1)
        for x in rng:
            assert sum(f.get(x + alpha[y], 0) ** 2 for y in E) <= C0 * nf
        cnt["1"] += 1
        # (2), (3)
        L2 = 0
        for x in W:
            a = sum(abs(f.get(x + alpha[y], 0) * g.get(x + y, 0)) for y in E)
            assert a * a <= C0 * nf * ng
            L2 += T(f, g, x) ** 2
        assert L2 <= C0 * len(E) * nf * ng
        cnt["2"] += 1
        cnt["3"] += 1
        # (4)
        iA = {u: 1 for u in A}
        iB = {u: 1 for u in B}
        TT = {x: T(iA, iB, x) for x in W}
        assert max(TT.values()) <= C0 * min(len(A), len(B))
        assert sum(TT.values()) <= len(E) * min(len(A), len(B))
        assert sum(v * v for v in TT.values()) <= C0 * len(E) * min(len(A), len(B)) ** 2
        cnt["4"] += 1
        # (5)
        for x in W:
            assert T(iA, g, x) == sum(F(A, w, x) * g[w] for w in rng)
        cnt["5"] += 1
        # (6), (7)
        for _k in range(12):
            w, wp, t = random.randint(-N, N), random.randint(-N, N), random.randint(-6, 6)
            S = {a - wp for a in A}
            z = w - wp
            lhs = sum(F(A, w, x) * F(A, wp, x - t) for x in W)
            assert lhs == m(S, z, t)
            D = sum((F(A, w, x - t) - F(A, w, x)) * (F(A, wp, x - t) - F(A, wp, x)) for x in W)
            assert D == (m(S, z, 0) - m(S, z, t)) + (m(S, z, 0) - m(S, z, -t))
        cnt["6"] += 1
        cnt["7"] += 1
        # (9)
        S = A
        for c in (Fr(1, 2), Fr(3, 2)):
            diff = {z: m(S, z, s) - m(S, z, 0) for z in W}
            Z = [z for z in W if abs(diff[z]) > c]
            assert sum(m(S, z, s) for z in W) <= C0 * len(E) * len(S)
            assert c * len(Z) <= 2 * C0 * len(E) * len(S)
            gz = {z: sgn(diff[z]) for z in Z}
            u = {x: T({a: 1 for a in S}, gz, x) for x in range(-80, 81)}
            X = range(-70, 71)
            I0 = sum(gz[z] * diff[z] for z in Z)
            I1 = sum(gz[z] * F(S, z, x) * (F(S, 0, x - s) - F(S, 0, x)) for z in Z for x in X)
            I2 = sum(u[x] * (F(S, 0, x - s) - F(S, 0, x)) for x in X)
            I3 = sum((u[x + s] - u[x]) * F(S, 0, x) for x in X)
            assert I0 == I1 == I2 == I3 and c * len(Z) <= I0
            n1 = sum((u[x - s] - u[x]) ** 2 for x in X)
            n2 = sum((u[x + s] - u[x]) ** 2 for x in X)
            assert n1 == n2
            nF = sum(F(S, 0, x) for x in X)
            assert nF <= len(E)
            assert I3 * I3 <= n2 * nF
        cnt["9"] += 1
        # (10)
        Bl = sorted(B)
        DF = {w: [F(A, w, x - s) - F(A, w, x) for x in W] for w in Bl}
        gram = {(w, wp): sum(p * q for p, q in zip(DF[w], DF[wp])) for w in Bl for wp in Bl}
        lhs = sum((TT.get(x - s, 0) - TT[x]) ** 2 for x in W)
        assert lhs == sum(gram.values())
        tot = 0
        for wp in Bl:
            Phi = sum(abs(gram[(w, wp)]) for w in Bl)
            S = {a - wp for a in A}
            assert Phi <= sum(abs(m(S, w - wp, sg) - m(S, w - wp, 0)) for sg in (s, -s) for w in Bl)
            tot += Phi
        assert lhs <= tot
        cnt["10"] += 1
    return cnt


if __name__ == "__main__":
    print("all assertions passed; number of random instances per item:", run(1500))
    # overlap count of the intervals J + n in Lemma 1, J = [-1-R, 2+R)
    for R in range(0, 6):
        for num in range(-200, 201):
            u = Fr(num, 37)
            k = sum(1 for n in range(-40, 41) if -1 - R <= u - n < 2 + R)
            assert k == 3 + 2 * R
        for u in range(-8, 9):
            assert sum(1 for n in range(-40, 41) if -1 - R <= u - n < 2 + R) == 3 + 2 * R
    print("overlap count 3+2R confirmed for R = 0..5")
