"""The stochastic domination in the proof of [M] Lemma 3.1 and [S] Lemma 3, exactly (rational arithmetic):
 Q(S) = pi(S) w(S)/R_0;   P(b in S | S minus b) <= 2t_b/(1+t_b);   Q(U) <= P_{2t}(U) for increasing events U
 (all principal up-sets, random unions of up to 4 of them, and all events {c in <S>}, c in the group).
 Also the identity R(t) = sum_S pi(S) w(S) = int prod (1+t_b Re b), and R'(t)/R(t) <= E_{2t}|A cap (V+<S>)| ([S], equal t)."""
import math
import random
from fractions import Fraction as Fr
from abgroup import Group, SMALL
from b3_lib import w_table, spans

random.seed(8)
st = {"cases": 0, "events": 0, "maxratio": 0.0, "S": 0, "maxS": 0.0}
for mods in SMALL:
    G = Group(mods)
    if G.n > 36:
        continue
    subs = G.subgroups()
    for trial in range(12):
        V = random.choice([U for U in subs if U != G.full]) if trial % 2 else 1
        pool = [a for a in range(1, G.n) if not V >> a & 1]
        A = random.sample(pool, random.randrange(1, min(7, len(pool)) + 1))
        if trial % 3 == 0:
            A = sorted(set(A) | {G.neg[a] for a in A})[:7]
        n = len(A)
        w = w_table(G, A, V)
        sp = spans(G, A, V)
        t = [Fr(random.randrange(0, 13), 24) for _ in A] if trial % 4 else [Fr(1, 2)] * n
        pi, pr = [], []
        for S in range(1 << n):
            x, y = Fr(1), Fr(1)
            for k in range(n):
                x *= t[k] if S >> k & 1 else 1 - t[k]
                y *= 2 * t[k] if S >> k & 1 else 1 - 2 * t[k]
            pi.append(x)
            pr.append(y)
        R0 = sum(x * y for x, y in zip(pi, w))
        # direct check of the integral, floating point
        ann = [x for x in range(G.n) if all(abs(G.char(v, x) - round(G.char(v, x))) < 1e-9 for v in G.members(V))]
        direct = sum(math.prod(1 + float(t[k]) * math.cos(2 * math.pi * G.char(A[k], x)) for k in range(n)) for x in ann) / len(ann)
        assert abs(direct - float(R0)) < 1e-9
        Q = [x * y / R0 for x, y in zip(pi, w)]
        for S in range(1 << n):
            for k in range(n):
                if not S >> k & 1:
                    a, b = Q[S], Q[S | 1 << k]
                    if a + b:
                        assert b / (a + b) <= 2 * t[k] / (1 + t[k])
        events = [[S & T == T for S in range(1 << n)] for T in range(1 << n)]
        for _ in range(60):
            gens = [random.randrange(1 << n) for _ in range(random.randrange(2, 5))]
            events.append([any(S & T == T for T in gens) for S in range(1 << n)])
        for c in range(G.n):
            events.append([bool(sp[S] >> c & 1) for S in range(1 << n)])
        for ev in events:
            q = sum(x for x, e in zip(Q, ev) if e)
            p = sum(x for x, e in zip(pr, ev) if e)
            assert q <= p
            if p:
                st["maxratio"] = max(st["maxratio"], float(q / p))
            st["events"] += 1
        # [S] Lemma 3: equal t
        for tt in (Fr(1, 20), Fr(1, 5), Fr(1, 2)):
            R = dR = EC = Fr(0)
            for S in range(1 << n):
                c = bin(S).count("1")
                R += tt ** c * (1 - tt) ** (n - c) * w[S]
                EC += (2 * tt) ** c * (1 - 2 * tt) ** (n - c) * sum(1 for a in A if sp[S] >> a & 1)
                for k in range(n):
                    if not S >> k & 1:
                        dR += tt ** c * (1 - tt) ** (n - 1 - c) * (w[S | 1 << k] - w[S])
            assert dR <= R * EC
            if EC:
                st["maxS"] = max(st["maxS"], float(dR / (R * EC)))
            st["S"] += 1
        st["cases"] += 1
print(st)
