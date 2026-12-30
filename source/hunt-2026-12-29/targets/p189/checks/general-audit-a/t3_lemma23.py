r"""Tests of Lemma 2 and Lemma 3. Any spectral data (lambda_l, c_l) with sum c_l <= 2D can be realised by the
arrowhead matrix H' = diag(lambda), Gamma = (sqrt c_l). mpmath, 60 digits."""
import random
import mpmath as mp

mp.mp.dps = 60
random.seed(5)
R = lambda a, b: mp.mpf(random.uniform(a, b))


def data(D, gamma, sigma1, extreme):
    n = random.randint(3, 7)
    lam = [mp.mpf(0)]
    for _ in range(n - 1):
        if extreme:
            lam.append(random.choice([-1, 1]) * gamma)      # at distance exactly gamma (multiplicities among the others allowed)
        else:
            lam.append(random.choice([-1, 1]) * (gamma + R(0, 3)))
    w = [R(0, 1) for _ in range(n - 1)]
    s = sum(w)
    cmax = sigma1 ** 2 * gamma ** 2 / (40 * D)
    cj = cmax * random.choice([mp.mpf(1), mp.mpf(random.random()), mp.mpf(10) ** (-random.randint(1, 20)), mp.mpf(0)])
    c = [cj] + [(2 * D - cj) * x / s for x in w]
    shift = R(-1, 1)
    return [l + shift for l in lam], c


def eig(lam, c, v):
    n = len(lam)
    M = mp.zeros(n + 1)
    for i in range(n):
        M[i, i] = lam[i]
        M[i, n] = M[n, i] = mp.sqrt(c[i])
    M[n, n] = v
    E, Q = mp.eigsy(M)
    return [E[i] for i in range(n + 1)], Q


viol = []
cnt = 0
ratio1 = ratio2 = ratio3 = 0
for trial in range(400):
    D = random.choice([1, 2, 3])
    gamma = mp.mpf(10) ** (-random.uniform(0, 3))
    sigma1 = mp.mpf(10) ** (-random.uniform(0, 3))
    lam, c = data(D, gamma, sigma1, random.random() < 0.5)
    lj, cj = lam[0], c[0]
    vj = lj - sum(c[l] / (lj - lam[l]) for l in range(1, len(lam)))
    tau = lambda e: e + sum(c[l] * e / ((lj - lam[l]) * (lj - lam[l] + e)) for l in range(1, len(lam)))
    dtau = lambda e: 1 + sum(c[l] / (lj - lam[l] + e) ** 2 for l in range(1, len(lam)))
    es = sigma1 * gamma ** 2 / (20 * D)
    # (4.2)
    for e in [gamma / 2, -gamma / 2, es, -es, gamma / 7]:
        if abs(tau(e)) > 5 * D / gamma ** 2 * abs(e) or dtau(e) > 9 * D / gamma ** 2:
            viol.append(('4.2', trial))
    # (i), (ii): v outside
    v = vj + random.choice([-1, 1]) * sigma1 * (1 + random.choice([mp.mpf(0), R(0, 5), R(0, 1000)]))
    g = lambda e: e * (vj - v + tau(e)) - cj
    # count sign changes on a fine grid and use monotonicity
    grid = [-es + 2 * es * mp.mpf(i) / 400 for i in range(401)]
    vals = [g(e) for e in grid]
    mono = all(vals[i + 1] > vals[i] for i in range(400)) or all(vals[i + 1] < vals[i] for i in range(400))
    if not mono or vals[0] * vals[-1] >= 0:
        viol.append(('i-mono', trial))
    lo, hi = -es, es
    glo = g(lo)
    for _ in range(190):
        mid = (lo + hi) / 2
        if g(mid) * glo > 0:
            lo = mid
        else:
            hi = mid
    ej = (lo + hi) / 2
    tol = mp.mpf(10) ** (-45)
    if abs(ej) > 4 * cj / (3 * abs(v - vj)) + tol:
        viol.append(('4.4a', trial))
    if abs(ej - cj / (vj - v)) > 9 * D * cj ** 2 / (gamma ** 2 * abs(v - vj) ** 3) + tol:
        viol.append(('4.4b', trial))
    if cj > mp.mpf(10) ** (-12):
        ratio1 = max(ratio1, abs(ej) / (4 * cj / (3 * abs(v - vj))))
        ratio2 = max(ratio2, abs(ej - cj / (vj - v)) / (9 * D * cj ** 2 / (gamma ** 2 * abs(v - vj) ** 3)))
    E, Q = eig(lam, c, v)
    n = len(lam)
    for i in range(n + 1):
        if abs(E[i] - lj) <= es:
            cnt += 1
            if abs(E[i] - lj - ej) > mp.mpf(10) ** (-40):
                viol.append(('ii', trial, mp.nstr(E[i] - lj, 8), mp.nstr(ej, 8), mp.nstr(cj, 5)))
            ph = Q[n, i]
            if cj > 0 and cj < mp.mpf(9) / 16 * sigma1 ** 2 * ph ** 2 * (1 - mp.mpf(10) ** -30):
                viol.append(('ii-c', trial))
            if cj > 0:
                ratio3 = max(ratio3, mp.mpf(9) / 16 * sigma1 ** 2 * ph ** 2 / cj)
    # (iii): v inside
    v = vj + sigma1 * R(-1, 1) * random.choice([mp.mpf(1), mp.mpf(0)])
    cj2 = cj if random.random() < 0.5 else R(0, 2 * D)      # (iii) has no smallness hypothesis on c_j
    c2 = [cj2] + c[1:]
    delta = 2 * (sigma1 + mp.sqrt(cj2))
    E, Q = eig(lam, c2, v)
    if sum(1 for e in E if abs(e - lj) <= delta) < 2:
        viol.append(('iii', trial))
print("Lemma 2: violations:", viol, " eigenvalues tested in (ii):", cnt)
print("  largest ratios (lhs/bound): (4.4a) %s, (4.4b) %s, (ii) %s" % tuple(mp.nstr(x, 5) for x in (ratio1, ratio2, ratio3)))

# Lemma 3: lower bound for |a0 + r| at v_+ or v_-, and distance of v_+- from all the poles
worst = mp.mpf(10)
bad = 0
for trial in range(20000):
    m = random.randint(2, 12)
    s1 = mp.mpf(1)
    sig = 2 * mp.sqrt(m) * s1
    q = random.randint(1, m)
    k = [1] * q
    for _ in range(random.randint(0, m - q)):
        k[random.randrange(q)] += 1
    k = [x * random.choice([-1, 1]) for x in k]
    # poles: separated by exactly sigma or more
    pos = [mp.mpf(0)]
    for _ in range(q - 1):
        pos.append(pos[-1] + sig * (1 + random.choice([0, 0, random.random()])))
    random.shuffle(pos)
    c = [mp.mpf(random.choice([1, 1, random.random()])) for _ in range(q)]
    c[random.randrange(q)] = mp.mpf(1)
    j0 = max(range(q), key=lambda j: c[j])
    r = lambda v: sum(k[j] * c[j] / (pos[j] - v) for j in range(q))
    vp, vm = pos[j0] + s1, pos[j0] - s1
    a0 = -(r(vp) + r(vm)) / 2         # worst case for a0
    val = max(abs(a0 + r(vp)), abs(a0 + r(vm)))
    worst = min(worst, val)
    if min(abs(p - x) for p in pos for x in (vp, vm)) < s1 * (1 - mp.mpf(10) ** -30):
        bad += 1
print("Lemma 3: min over tests of max_{+-}|a0+r|*sigma1/c_* =", mp.nstr(worst, 8), "(claimed >= 1/2; proof gives 2/3);  pole too close:", bad)
