"""Second derivation of Lemma 5.2(c): 1/a_n = g(n^2), g(s) = exp(2 lam0 + 2 s^{theta/2}).
(i)  |1/a_p - 1/a_m| <= theta X^{theta-2} |p^2-m^2| / a_X   for |p|,|m| <= X, X >= X_0(theta)
(ii) sum over the pairs |p_j^2-m_j^2| <= 8 |k.n^2|   for k with at most three far legs, X >= 12 q^2 Q^2
(iii) |sum k_n/a_n| <= 8 theta X^{theta-2} |k.n^2| / a_X
theta = 1/100 with integers of up to 10^4 digits, and theta = 1/3."""
import random
from mpmath import mp, mpf, exp, log
random.seed(17)

def far_near(theta_inv, trials, xdig, Qdig):
    th = mpf(1) / theta_inv
    G = lambda n: (mpf(abs(n)) ** th) * 2 if n else mpf(0)                 # log g
    w1 = mpf(0); w2 = mpf(0); w3 = mpf(0); cnt = [0, 0, 0]; done = 0
    while done < trials:
        Q = random.randrange(10 ** (Qdig - 1), 10 ** Qdig)
        q = random.choice([4, 6, 8, 10])
        mode = random.randrange(3); cnt_far = 2 if mode == 1 else random.choice([2, 3]) if mode == 0 else 3
        Xmin = 12 * q * q * Q * Q
        big = lambda: random.choice([-1, 1]) * random.randrange(Xmin, Xmin * 10 ** random.randint(1, xdig))
        half = q // 2
        if mode == 0:                       # equal signs
            plus = [big() for _ in range(cnt_far)]
            if cnt_far > half: continue
            plus += [random.randrange(-Q + 1, Q) for _ in range(half - cnt_far)]; minus = [random.randrange(-Q + 1, Q) for _ in range(half)]
            # momentum: correct the second far leg
            plus[1] += sum(minus) - sum(plus)
        elif mode == 1:
            f = big(); plus = [f] + [random.randrange(-Q + 1, Q) for _ in range(half - 1)]; near = [random.randrange(-Q + 1, Q) for _ in range(half - 1)]
            minus = [sum(plus) - sum(near)] + near
        else:
            g1 = big(); kind = random.randrange(4)
            g2 = big() if kind == 0 else random.choice([-1, 1]) * random.randrange(Q, Q * 10 ** random.randint(1, 8)) if kind == 1 else random.choice([-1, 1]) * random.randrange(max(Q, abs(g1) // 10 ** random.randint(1, 60)), abs(g1) + Q + 1) if kind == 2 else -g1 + random.choice([-1, 1]) * random.randrange(Q, 3 * Q)
            plus = [g1, g2] + [random.randrange(-Q + 1, Q) for _ in range(half - 2)]; near = [random.randrange(-Q + 1, Q) for _ in range(half - 1)]
            minus = [sum(plus) - sum(near)] + near
        if set(plus) & set(minus): continue
        legs = [(p, 1) for p in plus] + [(m, -1) for m in minus]
        X = max(abs(n) for n, _ in legs)
        far = [(n, s) for n, s in legs if abs(n) >= Q]
        if X < Xmin or len(far) not in (2, 3): continue
        assert sum(n * s for n, s in legs) == 0 and sum(s for n, s in legs) == 0
        T = abs(sum(s * n * n for n, s in legs)); assert T >= X, (T, X)
        # pairing
        nearp = [n for n, s in legs if s == 1 and abs(n) < Q]; nearm = [n for n, s in legs if s == -1 and abs(n) < Q]
        farp = [n for n, s in far if s == 1]; farm = [n for n, s in far if s == -1]
        if len(farm) > len(farp): farp, farm, nearp, nearm = farm, farp, nearm, nearp
        if farm:
            g3 = farm[0]; farp.sort(key=lambda g: abs(g3 - g)); pairs = [(farp[0], g3)]; rest = farp[1:]
        else: pairs = []; rest = farp
        for g in rest: pairs.append((g, nearm.pop()))
        pairs += list(zip(nearp, nearm)); assert len(nearp) == len(nearm)
        w2 = max(w2, mpf(sum(abs(p * p - m * m) for p, m in pairs)) / T)
        LX = G(X)
        for p, m in pairs:
            if p * p != m * m: w1 = max(w1, abs(exp(G(p) - LX) - exp(G(m) - LX)) / (th * mpf(X) ** (th - 2) * abs(p * p - m * m)))
        S = sum(s * exp(G(n) - LX) for n, s in legs)
        w3 = max(w3, abs(S) / (th * mpf(X) ** (th - 2) * T)); cnt[mode] += 1; done += 1
    return [mp.nstr(x, 6) for x in (w1, w2, w3)], cnt
mp.dps = 9000
print('theta=1/100: worst (i) quotient (<=1), (ii) (<=8), (iii) in units theta (<=8):', *far_near(100, 400, 1500, 400), flush=True)
mp.dps = 400
print('theta=1/3  : worst (i), (ii), (iii):', *far_near(3, 4000, 40, 4), flush=True)
