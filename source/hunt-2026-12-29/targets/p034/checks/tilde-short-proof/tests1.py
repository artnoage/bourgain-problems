"""Tests for the audit of NOTE-TILDE-PROBLEM-SHORT-PROOF.md.

Test A is exact (sympy) or uses interval arithmetic (mpmath.iv); G is exact integer arithmetic;
the others are floating point.  Numerical evidence is not proof.
"""
import itertools, math, random, sys, time
from fractions import Fraction
import numpy as np
import sympy as sp
from mpmath import iv, mp
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, HalfspaceIntersection

rng = np.random.default_rng(20261231)
random.seed(20261231)


def head(s):
    print("\n== " + s)


# ---------------------------------------------------------------- A
def test_A():
    head("A. constants (exact)")
    d, k, t = sp.symbols("delta k t", positive=True)
    c1 = sp.exp(-2) / (10 * sp.sqrt(2))
    beta = 2 * sp.sqrt(2) * c1 / d
    print("k c1^2/(2 beta^2) - k d^2/16 =", sp.simplify(k * c1**2 / (2 * beta**2) - k * d**2 / 16))
    print("2 beta (d/6) / c1 =", sp.simplify(2 * beta * d / 6 / c1), "=", sp.N(2 * sp.sqrt(2) / 3, 8), "< 1")
    print("5 sqrt2 c1 - exp(-2)/2 =", sp.simplify(5 * sp.sqrt(2) * c1 - sp.exp(-2) / 2))
    print("1/((d/2)(1/8))^2 - 256/d^2 =", sp.simplify(1 / ((d / 2) * sp.Rational(1, 8)) ** 2 - 256 / d**2))
    # monotonicity of k log(e(1+4s/k)) in k: derivative 1 + log(1+u) - u/(1+u), u = 4s/k
    s = sp.symbols("s", positive=True)
    u = 4 * s / k
    der = sp.diff(k * (1 + sp.log(1 + u)), k)
    print("d/dk [k log(e(1+4s/k))] - (1/(1+u) + log(1+u)) =", sp.simplify(der - (1 / (1 + u) + sp.log(1 + u))))
    iv.dps = 40
    print("2 pi/26 <= 1/4:", (2 * iv.pi / 26).b < iv.mpf("0.25").a, "  log 26 < 4:", iv.log(26).b < 4, "  2 pi < 7:", (2 * iv.pi).b < 7)
    c = iv.exp(-2) / (10 * iv.sqrt(2))
    print("1/576 - c1^2/4 > 0:", (iv.mpf(1) / 576 - c**2 / 4).a > 0, "  c1 in", c)
    # exponent 1 in Remark 2: |A| >= 3C, D = 3C/2
    A, C = sp.symbols("A C", positive=True)
    print("|A|/C - 1 - 2|A|/(3C) at |A| = 3C + a:", sp.simplify((A / C - 1 - 2 * A / (3 * C)).subs(A, 3 * C + s)), ">= 0")
    print("2|A|/(3C) - 3|A|/(4D) with D = 3C/2:", sp.simplify(2 * A / (3 * C) - 3 * A / (4 * (3 * C / 2))), "> 0")


# ---------------------------------------------------------------- B
def test_B():
    head("B. Step 1 of Lemma 2 (duality) on F_2^n, both sides by linear programming")
    worst = 0
    neg = 0
    for trial in range(40):
        n = 5
        N = 2**n
        W = np.array([[(-1) ** bin(a & x).count("1") for x in range(N)] for a in range(N)], float)
        chars = list(range(1, N))
        random.shuffle(chars)
        A = chars[: random.randint(1, 6)]
        S = random.sample(range(1, N), random.randint(0, 12))
        delta = random.choice([0.02, 0.1, 0.3])
        p = sum(rng.normal() * W[a] for a in A)
        p = p / np.abs(p).max()
        # primal: max sum p nu, nu >= 0, sum nu = 1, |sum chi nu| <= delta on S
        Aub = np.array([W[s] for s in S] + [-W[s] for s in S]).reshape(-1, N) if S else None
        bub = np.full(2 * len(S), delta) if S else None
        r1 = linprog(-p, A_ub=Aub, b_ub=bub, A_eq=np.ones((1, N)), b_eq=[1.0], bounds=[(0, None)] * N, method="highs")
        # dual: min m + delta sum(|a|) with p - g_a <= m
        q = len(S)
        c = np.concatenate([[1.0], np.full(2 * q, delta)])
        M = np.zeros((N, 1 + 2 * q))
        M[:, 0] = -1
        for i, s in enumerate(S):
            M[:, 1 + i] = -W[s]
            M[:, 1 + q + i] = W[s]
        r2 = linprog(c, A_ub=M, b_ub=-p, bounds=[(None, None)] + [(0, None)] * (2 * q), method="highs")
        worst = max(worst, abs(-r1.fun - r2.fun))
        neg += r2.x[0] < -1e-9
    print("40 random cases (n = 5): largest difference of the two values: %.1e; cases with max(Re p - Re g) < 0: %d" % (worst, neg))


# ---------------------------------------------------------------- C
def volume(ineq_a, ineq_b, dim):
    """volume of {h : ineq_a h <= ineq_b}; 0 if empty"""
    norms = np.linalg.norm(ineq_a, axis=1)
    c = np.zeros(dim + 1)
    c[-1] = -1
    res = linprog(c, A_ub=np.hstack([ineq_a, norms[:, None]]), b_ub=ineq_b, bounds=[(None, None)] * dim + [(0, None)], method="highs")
    if res.status != 0 or res.x[-1] < 1e-9:
        return 0.0
    hs = HalfspaceIntersection(np.hstack([ineq_a, -ineq_b[:, None]]), res.x[:-1])
    return ConvexHull(hs.intersections, qhull_options="QJ").volume


def test_C():
    head("C. inequality (3.7): vol K(g_0..g_3) <= vol K_0, exact polytopes, G = Z_N")
    for nA, N, trials in [(1, 24, 400), (2, 15, 150), (3, 8, 40)]:
        worst = 0.0
        empty = 0
        for _ in range(trials):
            x = np.arange(N)
            A = rng.choice(np.arange(1, N), nA, replace=False)
            m = rng.integers(1, min(N - 1, 6))
            Sp = rng.choice(np.arange(1, N), m, replace=False)
            V = rng.random(N) ** rng.integers(1, 6)
            V = V / V.mean()
            size = rng.choice([0.2, 0.5, 1.0, 2.0, 4.0])
            rows, rhs = [], []
            for j in range(4):
                coef = rng.normal(size=m) + 1j * rng.normal(size=m)
                coef *= size / np.abs(coef).sum()
                gj = sum(coef[i] * np.exp(-2j * np.pi * Sp[i] * x / N) for i in range(m))
                gV = np.array([np.mean(gj[(y - x) % N] * V) for y in range(N)])
                # Re(i^j h)(y), h = sum (u + i v) gamma
                E = np.array([np.exp(2j * np.pi * a * x / N) for a in A]) * (1j**j)
                rows.append(np.vstack([E.real, -E.imag]).T)
                rhs.append(1.0 + gV.real)
            a = np.vstack(rows)
            v = volume(a, np.concatenate(rhs), 2 * nA)
            v0 = volume(a, np.ones(4 * N), 2 * nA)
            if v == 0:
                empty += 1
            worst = max(worst, v / v0)
        print("|A| = %d, N = %d, %d cases (%d empty): largest vol K / vol K_0 = %.6f" % (nA, N, trials, empty, worst))


# ---------------------------------------------------------------- D, E
def test_DE():
    head("D. Lemma 3, upper bound: E sup Y / (2 t |A|)^(1/2) <= 1;  E. packing: log N (eta rho)^2 / t")
    N = 1024
    x = np.arange(N)
    res = []
    for name in ["interval", "random set", "Bohr set", "Riesz product", "point mass smoothed"]:
        for _ in range(4):
            if name == "interval":
                l = int(rng.integers(3, 300))
                V = (x < l).astype(float)
            elif name == "random set":
                V = (rng.random(N) < rng.random() * 0.5 + 0.01).astype(float)
            elif name == "Bohr set":
                f = rng.integers(1, N, 3)
                V = np.all([np.abs(np.exp(2j * np.pi * a * x / N) - 1) < 0.9 for a in f], axis=0).astype(float)
            elif name == "Riesz product":
                f = [3**i % N for i in range(7)]
                V = np.prod([1 + np.cos(2 * np.pi * a * x / N) for a in f], axis=0)
            else:
                V = np.maximum(0, 1 - np.minimum(x, N - x) / rng.integers(3, 60)) + 0.02
            V = V / V.mean()
            t = math.log(V.max())
            Vh = np.fft.fft(V) / N
            eta = float(rng.choice([0.05, 0.2, 0.5]))
            fam = np.where(np.abs(Vh) >= eta)[0]
            if len(fam) == 0 or t == 0:
                continue
            sup = []
            for _ in range(300):
                z = np.zeros(N, complex)
                z[fam] = rng.normal(size=len(fam)) + 1j * rng.normal(size=len(fam))
                Y = np.real(np.fft.ifft(z * np.conj(Vh)) * N)
                sup.append(Y.max())
            ratio = np.mean(sup) / math.sqrt(2 * t * len(fam))
            # greedy packing for rho = 1/4
            rho = 0.25
            D2 = np.zeros(N)
            for a in fam:
                D2 += np.abs(np.exp(2j * np.pi * a * x / N) - 1) ** 2
            dist = np.sqrt(D2 / len(fam))
            pts = []
            for y in range(N):
                if all(dist[(y - w) % N] > rho for w in pts):
                    pts.append(y)
            res.append((ratio, math.log(len(pts)) * (eta * rho) ** 2 / t, name, len(fam), t, len(pts)))
    print("number of cases: %d; largest ratio in D: %.3f (%s)" % (len(res), max(res)[0], max(res)[2]))
    print("largest value in E: %.4f" % max(r[1] for r in res))


# ---------------------------------------------------------------- F
def test_F():
    head("F. Step 2 of Proposition 4 (change of the level), G = Z_N, all x in U enumerated")
    N = 5040
    x = np.arange(N)
    bad = 0
    used = 0
    minfrac = 1.0
    maxmean = 0.0
    for _ in range(300):
        nL = int(rng.integers(1, 6))
        psi = int(rng.integers(0, N))
        if rng.random() < 0.5:
            L = rng.choice(np.arange(1, N), nL, replace=False)
        else:
            step = int(rng.integers(1, 40))
            L = (psi + step * np.arange(1, nL + 1)) % N
        fam = (L - psi) % N
        r2 = np.mean([np.abs(np.exp(2j * np.pi * a * x / N) - 1) ** 2 for a in fam], axis=0)
        U = (r2 <= 1 / 16) & (np.abs(np.exp(2j * np.pi * psi * x / N) - 1) <= 0.25)
        used += 1
        m = np.mean([np.abs(np.exp(2j * np.pi * (a * x[U] % N) / N) - 1) ** 2 for a in L], axis=0).max()
        maxmean = max(maxmean, m)
        Vh = np.array([abs(np.mean(np.exp(-2j * np.pi * (a * x[U] % N) / N))) for a in L])
        frac = np.mean(Vh >= 0.5)
        minfrac = min(minfrac, frac)
        bad += frac < 0.75
    print("%d cases: largest mean of |lambda(x)-1|^2 on U: %.4f (bound 0.25); smallest fraction of L with |V'^| >= 1/2: %.3f (bound 0.75); violations: %d" % (used, maxmean, minfrac, bad))


# ---------------------------------------------------------------- G
def test_G():
    head("G. growth for an independent set in F_2^n: V = normalised indicator of {r_1+..+r_n >= s} (exact integers)")
    for n in [40, 100, 400, 1000, 3000]:
        # P(R_minus <= j), coefficients E[r_1 | ...] = 1 - 2 E[R_minus]/n
        num = 0
        tot = 0
        best = None
        b = 1
        for j in range(n + 1):
            tot += b
            num += j * b
            if 2 * (n * tot - 2 * num) >= n * tot:  # mean >= 1/2
                best = tot
            else:
                break
            b = b * (n - j) // (j + 1)
        t = n * math.log(2) - (math.log(best >> max(0, best.bit_length() - 60)) + max(0, best.bit_length() - 60) * math.log(2))
        print("n = %5d: t = %.3f, n/t = %.4f" % (n, t, n / t))
    lim = 1 / (math.log(2) + 0.25 * math.log(0.25) + 0.75 * math.log(0.75))
    print("limit 1/(log 2 - H(1/4)) = %.4f; by superadditivity of the relative entropy no density does better for this set" % lim)
    print("Corollary 5 (b) for the same set: 1/n log(1/|{rho_A <= 1/2}|) -> log 2 - H(1/16) = %.4f >= 3/(4 D) = %.4f for D = %.3f"
          % (math.log(2) + (1 / 16) * math.log(1 / 16) + (15 / 16) * math.log(15 / 16), 0.75 / lim, lim))


# ---------------------------------------------------------------- H
def test_H():
    head("H. Section 6: choice of the levels, sum over the levels, choice of r")
    worst = 0.0
    for _ in range(3000):
        D = float(rng.choice([1, 1.5, 3, 8]))
        r = float(rng.choice([2, 3, 7.5, 20]))
        nl = int(rng.integers(1, 14))
        sizes = {int(l): int(math.floor(math.exp(rng.random() * 9))) for l in rng.choice(np.arange(-5, 40), nl, replace=False)}
        # worst case inside the level: all coefficients equal to 2^-l
        total = sum(2.0 ** (-l) * a for l, a in sizes.items())
        l0 = min(sizes)
        chosen = []
        for l in sorted(sizes):
            if not chosen:
                if sizes[l] >= 2 * D:
                    chosen.append(l)
            elif sizes[l] >= r * sizes[chosen[-1]]:
                chosen.append(l)
        bound = 4 * D * 2.0 ** (-l0) + (1 + r) * sum(2.0 ** (-l) * sizes[l] for l in chosen)
        worst = max(worst, total / bound)
        for i in range(len(chosen)):
            for j in range(i + 1, len(chosen)):
                assert sizes[chosen[i]] <= r ** (-(j - i)) * sizes[chosen[j]] * (1 + 1e-12)
    print("3000 random cases: largest (sum of c)/(4D 2^-l0 + (1+r) sum b_j n_j) = %.4f <= 1; n_i <= r^-(j-i) n_j always" % worst)
    for D, theta in [(1, 0.1), (8, 0.01), (100, 1e-3)]:
        eps = theta / 10
        f = lambda r: math.log(8 / eps) / (r - 1) + r / (r - 1) ** 2 - 3 / (8 * D)
        lo, hi = 1.0001, 1e9
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
        print("D = %g, theta = %g: the condition on r holds for r >= %.1f" % (D, theta, hi))


# ---------------------------------------------------------------- I
def test_I():
    head("I. Remark 5: number of subsets with at most tau n elements, exact integers")
    for alpha in [Fraction(1, 50), Fraction(1, 10), Fraction(1, 2), Fraction(2)]:
        # tau in (0,1/2] with binary entropy h(tau) <= alpha/4
        lo, hi = 0.0, 0.5
        for _ in range(100):
            mid = (lo + hi) / 2
            h = -(mid * math.log2(mid) + (1 - mid) * math.log2(1 - mid))
            lo, hi = (mid, hi) if h <= float(alpha) / 4 else (lo, mid)
        tau = Fraction(lo).limit_denominator(10**9)
        if tau > Fraction(lo):
            tau -= Fraction(1, 10**8)
        ok = True
        for n in range(1, 900):
            kmax = (tau.numerator * n) // tau.denominator
            cnt = sum(math.comb(n, j) for j in range(kmax + 1))
            # cnt <= 2^(alpha n/4)  <=>  cnt^(4 q) <= 2^(p n), alpha = p/q
            ok &= cnt ** (4 * alpha.denominator) <= 2 ** (alpha.numerator * n)
        print("alpha = %s: tau = %.6f, inequality for all n < 900: %s" % (alpha, float(tau), ok))


# ---------------------------------------------------------------- J
def test_J():
    head("J. Remark 2, second paragraph, in a small group: W = F_2^m, A = W\\{0}, condition (2) of the LIMIT note holds for m >= 7")
    for m in [7, 8]:
        N = 2**m
        W = np.array([[(-1) ** bin(a & x).count("1") for x in range(N)] for a in range(N)], float)
        out = []
        for kind in ["random half, +", "random half, random signs", "coset of index 2, +"]:
            if kind.startswith("random"):
                A1 = rng.choice(np.arange(1, N), N // 2, replace=False)
            else:
                A1 = np.arange(1, N, 2)
            sg = np.ones(len(A1)) if kind.endswith("+") else rng.choice([-1.0, 1.0], len(A1))
            # V = density w.r.t. normalised counting measure; variables V(x), M ; minimise M
            c = np.zeros(N + 1)
            c[-1] = 1
            Aub = np.zeros((len(A1) + N, N + 1))
            bub = np.zeros(len(A1) + N)
            Aub[: len(A1), :N] = -(sg[:, None] * W[A1]) / N
            bub[: len(A1)] = -0.5
            Aub[len(A1):, :N] = np.eye(N)
            Aub[len(A1):, -1] = -1
            Aeq = np.zeros((1, N + 1))
            Aeq[0, :N] = 1.0 / N
            r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (N + 1), method="highs")
            if r.status == 0:
                Vh = W @ r.x[:N] / N
                cnt = int(np.sum(np.abs(Vh[1:]) > 0.004))
                out.append("%s: min sup V = %.2f, characters != 0 with |V^| > 0.004: %d" % (kind, r.x[-1], cnt))
            else:
                out.append("%s: no such density" % kind)
        print("m = %d: bounds 2^m/192 = %.2f and (1/576 - d^2/4) 2^m - 1 = %.2f; " % (m, N / 192, N / 576 - 1) + "; ".join(out))


# ---------------------------------------------------------------- K
def test_K():
    head("K. Step 3 of Proposition 4: largest solution of z_i <= C2 log(e(1+4P(4/3 a z_{i+1}+F+1))), z_i <= C4 a^i t0 (z_i = F(a^i t0)/(a^i t0))")
    for C2, a, P, F, C4 in [(10.0, 6.0, 1, 0, 30.0), (1e3, 1e4, 7, 50, 1e4), (1e6, 1e7, 100, 1e6, 1e7)]:
        phi = lambda z, A: C2 * (1 + math.log(1 + 4 * P * (4 / 3 * A * z + F + 1)))
        # D from (4.3): largest fixed point with a^3
        z = 1e30
        for _ in range(500):
            z = phi(z, a**3)
        D = z
        z = 1e30
        for _ in range(500):
            z = phi(z, a)
        zstar = z
        best = []
        for t0 in [1.0, 1e6, 1e40]:
            I = 200
            la = math.log(C4) + I * math.log(a) + math.log(t0)
            # start: z_I = C4 a^I t0 (may overflow: use logarithms once)
            z = C2 * (1 + math.log(4 * P * 4 / 3 * a) + la)
            for _ in range(I - 1):
                z = phi(z, a)
            best.append(z)
        print("C2 = %g, a = %g: values at i = 0 from i = 200: %s; fixed point with a: %.6g; D of (4.3): %.6g" % (C2, a, ["%.6g" % b for b in best], zstar, D))


if __name__ == "__main__":
    t0 = time.time()
    for f in [test_A, test_B, test_C, test_DE, test_F, test_G, test_H, test_I, test_J, test_K]:
        f()
        sys.stdout.flush()
    print("\ntime: %.0f s" % (time.time() - t0))
