"""High-precision tests of Step 1 and Step 2 of the proof of Theorem 1 (D=1, explicit h),
with clusters of points y*omega that are extremely close to each other modulo 1.
"""
import random
from math import comb
from mpmath import mp, mpf, mpc, sqrt, pi, sin, cos, exp, asinh, sinh, log, fabs, nstr, floor

mp.dps = 160
random.seed(7)
gold = (sqrt(mpf(5)) - 1) / 2


def setup(g, eps):
    g, eps = mpf(g), mpf(eps)
    delta = asinh(g / (2 * abs(eps))) / (2 * pi)

    def root(v):  # sqrt(g^2+4eps^2 sin^2(pi v)), branch positive on R, analytic for |Im v|<2 delta
        s = sin(pi * v)
        # factor (g+2 i eps s)(g-2 i eps s): both factors have positive real part? use continuity by product of principal roots
        return sqrt(g + 2j * eps * s) * sqrt(g - 2j * eps * s)

    def h(v):
        return -cos(pi * v) / sin(pi * v) * root(v)

    def h0(v):
        return -cos(pi * v) * root(v)

    return g, eps, delta, h, h0


def frac_dist(x):
    x = x - floor(x)
    return min(x, 1 - x)


def test_h(g, eps):
    g, eps, delta, h, h0 = setup(g, eps)
    M = 400
    hm = mpf(0)
    for s in (delta / 2, 3 * delta / 2):
        for j in range(M):
            for sg in (1, -1):
                hm = max(hm, fabs(h(mpc(mpf(j) / M, sg * s))))
    # continuity of branch: compare with real axis values and with (7.1)
    for v in (mpf("0.13"), mpf("0.77"), mpf("0.5")):
        a = h(v)
        b = -cos(pi * v) / sin(pi * v) * sqrt(g * g + 4 * eps * eps * sin(pi * v) ** 2)
        assert fabs(a - b) < mpf(10) ** (-mp.dps + 20)
    # branch analytic in |Im|<2 delta: Re(g+2 i eps s) can be negative? check the winding numerically by continuity
    for s in (delta, mpf("1.9") * delta):
        prev = root0 = None
        for j in range(2001):
            v = mpc(mpf(j) / 1000, s)
            val = h0(v)
            if prev is not None:
                assert fabs(val - prev) < mpf("0.2") * (fabs(val) + fabs(prev)) + mpf("0.05"), (j, s)
            prev = val
        a, b = h0(mpc(0, s)), h0(mpc(1, s))
        assert fabs(a + b) < mpf(10) ** (-100)
    # Fourier coefficients h_n^{+-}
    worst = mpf(0)
    worstres = mpf(0)
    MM = 512
    for n in range(-12, 13):
        coeff = {}
        for sg in (1, -1):
            s = delta
            tot = mpc(0)
            for j in range(MM):
                v = mpc(mpf(j) / MM, sg * s)
                tot += h(v) * exp(-2j * pi * n * v)
            coeff[sg] = tot / MM
            bound = hm * exp(-pi * delta * abs(n))
            worst = max(worst, fabs(coeff[sg]) * exp(-sg * 2 * pi * n * delta) / bound)
        worstres = max(worstres, fabs(fabs(coeff[-1] - coeff[1]) - 2 * g))
        assert max(fabs(coeff[1]), fabs(coeff[-1])) >= g * (1 - mpf(10) ** -10)
    print(f"g={nstr(g,3)} eps={nstr(eps,3)} delta={nstr(delta,6)} h_max={nstr(hm,6)}: max |h_n^+-|e^(-+2pi n delta)/(h_max e^(-pi delta|n|)) = {nstr(worst,5)} (<=1 wanted); "
          f"max ||h_n^- - h_n^+| - 2g| = {nstr(worstres,3)}")
    return g, eps, delta, h, h0, hm


def step2(par, S, k, label, M=700):
    g, eps, delta, h, h0, hm = par
    om = gold
    N = len(S)
    m = sum(abs(a) for a in k)
    B2 = max(mpf(1), hm, 1 / g) * 4 * exp(pi * delta) / min(1 - exp(-pi * delta), sinh(pi * delta / 2))
    yo = [y * om for y in S]
    pk = lambda n: sum(kk * exp(2j * pi * n * w) for kk, w in zip(k, yo))
    sigma = max(fabs(pk(n)) for n in range(N))
    # (2.3)
    q = exp(-pi * delta)
    nmax = int(60 / float(pi * delta)) + 10
    lhs = fabs(pk(0)) + 2 * sum(fabs(pk(n)) * q ** n for n in range(1, nmax))
    rhs = 2 * N * mpf(2) ** N * (1 - q) ** (-N) * sigma

    def F(v):
        return sum(kk * h(v + w) for kk, w in zip(k, yo))

    def P(v):
        r = mpc(1)
        for w in yo:
            r *= sin(pi * (v + w))
        return r

    up = mpf(0)
    lo = mpf(0)
    for j in range(M):
        t = mpf(j) / M
        for sg in (1, -1):
            v = mpc(t, sg * delta)
            up = max(up, fabs(F(v) * P(v)))
            v = mpc(t, sg * delta / 2)
            lo = max(lo, fabs(F(v) * P(v)))
    # Step 1 values
    vals = []
    for i, y in enumerate(S):
        pr = g * abs(k[i])
        for j, z in enumerate(S):
            if j != i:
                pr *= fabs(sin(pi * (z - y) * om))
        vals.append(pr)
    mind = min((frac_dist((S[i] - S[j]) * om) for i in range(N) for j in range(i)), default=mpf(1))
    ok = up <= B2 ** N * sigma and lo >= B2 ** (-N) * sigma and lhs <= rhs and max(vals) <= up * (1 + mpf(10) ** -20)
    print(f"{label}: N={N} |k|_1={m} min dist={nstr(mind,3)} sigma={nstr(sigma,3)}; sup_delta|G|/sigma={nstr(up/sigma,4)} (<=B2^N={nstr(B2**N,3)}); "
          f"sup_(delta/2)|G|/sigma={nstr(lo/sigma,4)} (>=B2^-N={nstr(B2**-N,3)}); (2.3) lhs/rhs={nstr(lhs/rhs,3)}; ratio of sups={nstr(up/lo,4)}; pole value/sup={nstr(max(vals)/up,3)}  {'OK' if ok else '*** FAIL ***'}")
    return ok


fib = [1, 2]
while len(fib) < 90:
    fib.append(fib[-1] + fib[-2])

allok = True
for (g, eps) in [(1, 1), (0.7, 3), (2, 0.3), (0.2, 5)]:
    par = test_h(g, eps)
    for qi in (10, 30, 60):
        q = fib[qi]
        for N in (2, 3, 4, 5):
            S = [j * q for j in range(N)]
            k = [(-1) ** j * comb(N - 1, j) for j in range(N)]
            allok &= step2(par, S, k, f"  AP cluster q=F{qi}", M=240)
    # two clusters with different scales
    q1, q2 = fib[25], fib[55]
    S = [0, q1, q2, q1 + q2]
    allok &= step2(par, S, [1, -1, -1, 1], "  two-scale cluster", M=240)
    S = [0, q1, 2 * q1, q2, q2 + q1, q2 + 2 * q1]
    allok &= step2(par, S, [1, -2, 1, -1, 2, -1], "  two-scale cluster (6)", M=240)
    # random
    for _ in range(3):
        N = random.randint(2, 6)
        S = random.sample(range(-50, 51), N)
        k = [random.choice([-2, -1, 1, 2]) for _ in range(N)]
        allok &= step2(par, S, k, "  random", M=240)
print("ALL OK" if allok else "SOME FAIL")
