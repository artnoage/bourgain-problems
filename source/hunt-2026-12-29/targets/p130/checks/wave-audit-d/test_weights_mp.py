"""Random tests of the algebraic inequalities of Appendix C.2 (C.3, C.4, C.5, Lemma C.1, Lemma C.2).

Everything is done with logarithms (natural), so that no overflow occurs. Tolerance 1e-9 relative.
"""
import random
import mpmath as mp
mp.mp.dps=60
class math:
    log=staticmethod(lambda x: mp.log(x))
    log1p=staticmethod(lambda x: mp.log(1+mp.mpf(x)))
    sqrt=staticmethod(lambda x: mp.sqrt(x))


s = mp.mpf(1)/1000
c2 = mp.mpf(1)/2000
ell = 4 * math.log(2) / (15 * s * c2)
L2 = math.log(2)
TOL = mp.mpf(10)**(-30)


def upsilons():
    """a list of (name, Upsilon) continuous, nondecreasing, concave, Upsilon(0)=0"""
    out = []
    for a in (1e-3, 0.03, 1.0, 17.0, 400.0):
        out.append((f"lin{a}", lambda x, a=a: a * x))
        out.append((f"sqrt{a}", lambda x, a=a: a * math.sqrt(x)))
        out.append((f"log{a}", lambda x, a=a: a * math.log1p(x)))
        out.append((f"minlin{a}", lambda x, a=a: min(a * x, 5 * a + 0.1 * a * max(0, x - 5))))
    out.append(("zero", lambda x: 0.0))
    out.append(("cap", lambda x: min(3 * x, 40.0)))
    return out


def solveJ(U, target):
    hat = lambda x: U(x) + math.log1p(x)
    lo, hi = mp.mpf(0), mp.mpf(1)
    while hat(hi) < target:
        hi *= 2
    for _ in range(260):
        mid = (lo + hi)/2
        if hat(mid) < target:
            lo = mid
        else:
            hi = mid
    return hi


def rnd_index(rng, J, Jp, Jm):
    c = rng.random()
    if c < 0.25:
        return max(1, int(rng.uniform(0, 2 * Jm + 2)))
    if c < 0.5:
        return max(1, int(rng.uniform(0, 2 * J + 2)))
    if c < 0.75:
        return max(1, int(rng.uniform(0, 1.2 * Jp + 3)))
    return max(1, int(10 ** rng.uniform(0, 7)))


def main():
    rng = random.Random(12345)
    print("ell =", ell, " < 4e5:", ell < 4e5)
    worst = {}

    def rec(name, val):
        worst[name] = max(worst.get(name, -1e300), val)

    for name, U in upsilons():
        hat = lambda x: U(x) + math.log1p(x)
        for m0 in (300, 3000, 18000):
            m = [mp.mpf(m0) / 4] + [m0 * 4 ** n for n in range(0, 4)]
            J = [solveJ(U, c2 * mm) for mm in m]  # J[0] = J_{-1}
            for n in range(0, 3):
                mn = m[n + 1]
                Jm, Jn, Jp = J[n], J[n + 1], J[n + 2]
                Sn = lambda j: ell * max(0.0, hat(j) - hat(Jm))
                Sn1 = lambda j: ell * max(0.0, hat(j) - hat(Jn))
                S0 = lambda j: ell * max(0.0, hat(j) - hat(J[0]))
                dbar = L2 / (5 * s) * mn
                # J_n <= 2^{m_n/1000}, 1+J_n <= e^{c2 m_n}
                rec("J_n<=2^(m/1000)", math.log(Jn) - mn / 1000 * L2)
                for _ in range(30):
                    j = rnd_index(rng, Jn, Jp, Jm)
                    d = Sn(j) - Sn1(j)
                    rec("0<=d", -d / dbar)
                    rec("d<=dbar", (d - dbar) / dbar)
                    rec("d=min(S,dbar)", abs(d - min(Sn(j), dbar)) / dbar)
                    if j >= Jn:
                        rec("d=dbar for j>=J_n", abs(d - dbar) / dbar)
                    # Lemma C.1: quotient, random monomial
                    q = rng.randint(1, 7)
                    modes = [rnd_index(rng, Jn, Jp, Jm) for _ in range(q)]
                    mult = {}
                    for x in modes:
                        mult[x] = mult.get(x, 0) + rng.randint(1, 2)
                    k = rng.choice(list(mult))
                    dn = lambda x: Sn(x) - Sn1(x)
                    ex = 2 * dn(k) - sum(mu * dn(x) for x, mu in mult.items())
                    rec("quot<=dbar", (ex - dbar) / dbar)
                    a = sum(mu for x, mu in mult.items() if x > Jn)
                    if a >= 3:
                        rec("quot<=-(a-2)dbar", (ex + (a - 2) * dbar) / dbar)
                    if mult[k] >= 2:
                        rec("quot<=0 if d_k>=2", ex / dbar)
                # Lemma C.2 with actions (C.1)
                for (r, M) in ((1e6, 2e6), (3e6, 2.5e6)):
                    h = lambda x: r * U(x) + M / 2 * math.log(x)
                    act = {}

                    def lI(j):  # log I_j
                        if j not in act:
                            act[j] = -2 * h(j) + math.log(rng.uniform(0.5, 1.0))
                        return act[j]

                    for _ in range(12):
                        k = rnd_index(rng, Jn, Jp, Jm)
                        mu = {rnd_index(rng, Jn, Jp, Jm): rng.randint(1, 3) for _ in range(rng.randint(1, 4))}
                        nu = {rnd_index(rng, Jn, Jp, Jm): rng.randint(1, 3) for _ in range(rng.randint(1, 4))}
                        i = rng.choice(list(mu))
                        scale = 1 + abs(h(k))
                        # (C.5)
                        x, y = sorted((k, i))
                        rec("(C.5)", (mp.mpf(1)/2 * lI(y) + Sn(y) - (mp.mpf(1)/2 * lI(x) + Sn(x)) - L2/2) / scale)
                        V = lambda kk, mm, S: max([-S0(kk)] + [mp.mpf(1)/2 * lI(kk) - mp.mpf(1)/2 * lI(jj) - S(jj) for jj in mm])
                        W = lambda kk, mm: max([0.0] + [mp.mpf(1)/2 * (lI(kk) - lI(jj)) for jj in mm])
                        rec("C.2(a)", (V(k, mu, Sn) - (L2/2 - Sn(k) + W(k, mu))) / scale)
                        j = rng.choice(list(nu))
                        rec("C.2(b)", (mp.mpf(1)/2 * lI(k) - mp.mpf(1)/2 * lI(j) - Sn(j) - (L2/2 + V(k, mu, Sn) + W(i, nu))) / scale)
                        w = lambda S: sum(dd * S(jj) for jj, dd in mu.items())
                        rec("C.2(c)", (V(k, mu, Sn1) + w(Sn1) - V(k, mu, Sn) - w(Sn)) / scale)
    for k, v in worst.items():
        print(f"{k:22s} worst (must be <= ~0): {mp.nstr(v,5)}  {'OK' if v <= TOL else 'FAIL'}")


main()
