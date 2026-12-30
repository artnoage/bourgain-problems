"""Random tests of the inequalities of Section C.4: (C.9), (C.10), the exponent E of Lemma C.4,
the weight inequality w <= 2 j beta_{0,j} V_j e^{|l|/2} in Prop. 5.2(b), and V_k >= (I_k/2I_j)^{1/2}.
50-digit arithmetic; everything in logarithms.
"""
import random
import mpmath as mp

mp.mp.dps = 50
L = mp.log
s = mp.mpf(1) / 1000
c2 = mp.mpf(1) / 2000
ell = 4 * L(2) / (15 * s * c2)


def ups(convex=False):
    out = []
    for a in ("0.001", "0.05", "1", "9", "300"):
        a = mp.mpf(a)
        out.append((f"lin{a}", lambda x, a=a: a * x))
        out.append((f"pow0.5*{a}", lambda x, a=a: a * mp.sqrt(x)))
        out.append((f"pow0.9*{a}", lambda x, a=a: a * mp.mpf(x) ** mp.mpf("0.9") if x > 0 else mp.mpf(0)))
        out.append((f"log*{a}", lambda x, a=a: a * L(1 + mp.mpf(x))))
        out.append((f"kink{a}", lambda x, a=a: min(a * x, 7 * a + a * mp.mpf(x - 7) / 50)))
    out.append(("zero", lambda x: mp.mpf(0)))
    if convex:
        out = [("square", lambda x: mp.mpf(x) ** 2)]
    return out


def run(convex, rounds):
    rng = random.Random(7)
    worst = {}

    def rec(n, v):
        worst[n] = max(worst.get(n, -(mp.mpf(10) ** 30)), v)

    for name, U in ups(convex):
        hat = lambda x: U(x) + L(1 + mp.mpf(x))
        for (r, M) in ((mp.mpf(10) ** 6, 2 * mp.mpf(10) ** 6), (3 * mp.mpf(10) ** 6, mp.mpf(10) ** 7), (mp.mpf(10) ** 6, mp.mpf(10) ** 8)):
            B = M / 2 - ell
            h = lambda x: r * U(x) + M / 2 * L(x)
            for J in ("0.3", "2.5", "40", "3000"):
                hJ = hat(mp.mpf(J))
                S0 = lambda x: ell * max(mp.mpf(0), hat(x) - hJ)
                u = lambda x: h(x) - S0(x)
                for _ in range(rounds):
                    q = rng.choice([4, 4, 6, 8, 12])
                    top = 10 ** rng.uniform(0, 4)
                    n = [max(1, int(top * rng.random() ** rng.choice([0, 1, 4]))) for _ in range(q)]
                    if rng.random() < 0.6:  # make p small: choose the first as the sum of the others
                        eps = [1] + [rng.choice([-1, 1, -1]) for _ in range(q - 1)]
                        t = -sum(e * x for e, x in zip(eps[1:], n[1:])) + rng.randint(-2, 2)
                        if t < 0:
                            eps = [1] + [-e for e in eps[1:]]
                            t = -t
                        n[0] = max(1, t)
                    else:
                        eps = [rng.choice([-1, 1]) for _ in range(q)]
                    p = abs(sum(e * x for e, x in zip(eps, n)))
                    n.sort(reverse=True)
                    k = rng.choice(n)
                    E = h(k) - sum(h(x) for x in n[1:]) + sum(S0(x) for x in n) - 2 * S0(k)
                    g = lambda x: h(x) - 2 * S0(x)
                    E2 = -(g(n[0]) - g(k)) + u(n[0]) - sum(u(x) for x in n[1:])
                    sc = 1 + h(n[0])
                    rec("identity for E", abs(E - E2) / sc)
                    bd = -(M / 2 - 2 * ell) * L(mp.mpf(n[0]) / k) + (r * U(1) + M / 2) * p + M / 2 * q - B * sum(L(x) for x in n[2:])
                    rec("E <= bound", (E - bd) / sc)
                    i, j = sorted((rng.choice(n), rng.choice(n)))
                    d = S0(j) - S0(i)
                    rec("(C.9)", max(-d, d - ell * (U(j) - U(i)) - ell * L(mp.mpf(j) / i)) / sc)
                    lI = -2 * h(j)
                    rec("(C.10)", (lI / 2 + S0(j) - (ell * L(2) - B * L(j) - r * U(j) / 2)) / sc)
                    # Prop 5.2(b): i=max supp, log(i) <= log(2 j) + S0(j) + log V_j
                    lam = [rng.choice(n) for _ in range(rng.randint(1, 3))]
                    lIr = {x: -2 * h(x) + L(mp.mpf(rng.uniform(0.5, 1))) for x in set(lam + [j, k])}
                    V = max([-S0(j)] + [(lIr[j] - lIr[x]) / 2 for x in lam])
                    rec("weight in (b)", (L(max(lam)) - L(2 * j) - S0(j) - V) / sc)
                    if max(lam) >= j:
                        Vk = max([-S0(k)] + [(lIr[k] - lIr[x]) / 2 for x in lam])
                        rec("V_k in (c)", ((lIr[k] - lIr[j] - L(2)) / 2 - Vk) / sc)
    for a, b in worst.items():
        print(f"  {a:18s} worst (<=0 up to 1e-40): {mp.nstr(b, 6):>14s} {'OK' if b < mp.mpf(10) ** -40 else 'VIOLATED'}")


print("concave functions"); run(False, 120)
print("Upsilon = x^2 (not concave, the bound must fail)"); run(True, 60)
