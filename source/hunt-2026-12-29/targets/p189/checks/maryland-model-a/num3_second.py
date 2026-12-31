"""Audit A of NOTE-MARYLAND-MODEL.md.  Checks of the SECOND derivation of (2.2) and of Step 3.

D = 1 with the explicit h of (7.1).  Not a proof, only a test of the inequalities.

A  growth of p_k by Newton interpolation:  |p_k(n)| <= sigma * sum_{i<N} C(n,i) 2^i
B  upper bound on |Im v| = delta:           |F_k| <= (2g+2 r_max) * N 2^{N-1} (1-q)^{-N} * sigma,  q = e^{-pi delta}
C  lower bound for EVERY n >= 0:            sup_{|Im v| = delta/2} |F_k| >= g |p_k(n)| / cosh(pi n delta)
D  number and total length of the components of {|G_k| <= kappa} on the circle, for clusters
E  extremal example for the exponent in Lemma 2
"""
from mpmath import mp, mpf, mpc, cot, sin, sqrt, exp, pi, asinh, binomial, cosh, tan, atanh, findroot, log
import random

mp.dps = 120
I = mpc(0, 1)


def h(v, g, e):
    return -cot(pi * v) * sqrt(g * g + 4 * e * e * sin(pi * v) ** 2)


def fmt(x):
    return mp.nstr(x, 4)


def check(g, e, pts, k, label):
    g, e = mpf(g), mpf(e)
    delta = asinh(g / (2 * abs(e))) / (2 * pi) * mpf("0.999")
    N = len(pts)
    q = exp(-pi * delta)
    p = lambda n: sum(kk * exp(2 * pi * I * n * a) for kk, a in zip(k, pts))
    sigma = max(abs(p(n)) for n in range(N))
    # A
    worstA = max(abs(p(n)) / (sigma * sum(binomial(n, i) * 2 ** i for i in range(N))) for n in range(0, 80))
    # r = h + g cot(pi v), maximum on |Im v| = 3 delta/2 (max principle)
    r = lambda v: h(v, g, e) + g * cot(pi * v)
    grid = [mpf(j) / 400 for j in range(400)]
    rmax = max(abs(r(t + I * 3 * delta / 2)) for t in grid) * mpf("1.01")
    F = lambda v: sum(kk * h(v + a, g, e) for kk, a in zip(k, pts))
    fine = [mpf(j) / 600 for j in range(600)]
    supdelta = max(max(abs(F(t + I * delta)), abs(F(t - I * delta))) for t in fine)
    boundB = (2 * g + 2 * rmax) * N * mpf(2) ** (N - 1) * (1 - q) ** (-N) * sigma
    suphalf = max(max(abs(F(t + I * delta / 2)), abs(F(t - I * delta / 2))) for t in fine)
    # C for all n < 60 (grid supremum is a lower bound of the true one, so ratio may exceed 1 only slightly)
    ratioC = max(g * abs(p(n)) / cosh(pi * n * delta) / suphalf for n in range(60))
    ok = worstA <= 1 + mpf(10) ** -30 and supdelta <= boundB and ratioC <= mpf("1.001")
    print(f"{label:34s} N={N} sigma={fmt(sigma):>10s}  A:{fmt(worstA):>8s}  B:{fmt(supdelta/boundB):>10s}  C:{fmt(ratioC):>8s}  {'OK' if ok else 'FAIL'}")
    return ok


def components(g, e, pts, k, kappa, ngrid=4000):
    """components of {v in [0,1): |F_k(v)| <= kappa}: located from the real zeros of F_k and F_k'."""
    g, e = mpf(g), mpf(e)
    F = lambda v: sum(kk * h(v + a, g, e) for kk, a in zip(k, pts))
    poles = sorted((-a) % 1 for a in pts)
    # refined grid: uniform plus geometric refinement near the poles and between them
    G = set(mpf(j) / ngrid for j in range(ngrid))
    for a in poles:
        for s in range(1, 200):
            for sg in (1, -1):
                G.add((a + sg * mpf(10) ** (-mpf(s) / 5)) % 1)
    for a, b in zip(poles, poles[1:]):
        for j in range(1, 60):
            G.add(a + (b - a) * j / 60)
    # drop grid points that coincide with a pole up to rounding
    G = sorted(x for x in G if min(abs(x - a) for a in poles) > mpf(10) ** -60)
    vals = [F(x) for x in G]
    inter = []
    for x0, x1, f0, f1 in zip(G, G[1:], vals, vals[1:]):
        if any(x0 < a < x1 for a in poles):
            continue
        for lev in (kappa, -kappa):
            if (f0 - lev) * (f1 - lev) < 0:
                lo, hi, flo = x0, x1, f0 - lev
                for _ in range(300):
                    mid = (lo + hi) / 2
                    fm = F(mid) - lev
                    if flo * fm <= 0:
                        hi = mid
                    else:
                        lo, flo = mid, fm
                inter.append((lo + hi) / 2)
    inter.sort()
    comps, total = 0, mpf(0)
    i = 0
    while i + 1 < len(inter):
        m = (inter[i] + inter[i + 1]) / 2
        if abs(F(m)) <= kappa:
            comps += 1
            total += inter[i + 1] - inter[i]
            i += 2
        else:
            i += 1
    return comps, total, len(inter)


random.seed(5)
allok = True
for g, e in ((1, 1), ("0.7", 3), (2, "0.3"), ("0.2", 5)):
    allok &= check(g, e, [mpf("0.123456789"), mpf("0.6180339887498948482")], [1, -1], f"g={g} e={e} two far points")
    for eps in ("1e-3", "1e-9"):
        x = mpf(eps)
        allok &= check(g, e, [mpf("0.2") + j * x for j in range(4)], [1, -3, 3, -1], f"g={g} e={e} third diff {eps}")
        allok &= check(g, e, [mpf("0.2") + j * x for j in range(6)], [1, -5, 10, -10, 5, -1], f"g={g} e={e} fifth diff {eps}")
        allok &= check(g, e, [mpf("0.2"), mpf("0.2") + x, mpf("0.7"), mpf("0.7") + x, mpf("0.7") + 2 * x],
                       [1, -1, 2, -4, 2], f"g={g} e={e} two clusters {eps}")
    for _ in range(3):
        n = random.randint(2, 7)
        pts = [mpf(random.random()) for _ in range(n)]
        k = [random.choice([-3, -2, -1, 1, 2, 3]) for _ in range(n)]
        allok &= check(g, e, pts, k, f"g={g} e={e} random")
print("ALL OK" if allok else "SOME FAIL")

print()
print("D: components of {|F_k| <= kappa} on the circle (g=1, e=1)")
for lab, pts, k in (
    ("second difference, distance 1e-6", [mpf("0.2") + j * mpf("1e-6") for j in range(3)], [1, -2, 1]),
    ("third difference, distance 1e-6", [mpf("0.2") + j * mpf("1e-6") for j in range(4)], [1, -3, 3, -1]),
    ("1,-1 and 1,-1 at distance .37", [mpf("0.2"), mpf("0.2") + mpf("1e-6"), mpf("0.57"), mpf("0.57") + mpf("1e-6")], [1, -1, -1, 1]),
    ("5 generic points", [mpf("0.11"), mpf("0.23"), mpf("0.52"), mpf("0.71"), mpf("0.94")], [1, -1, 1, 1, -2]),
):
    for kap in ("1e-20", "1e-30", "1e-40"):
        c, t, ni = components(1, 1, pts, k, mpf(kap))
        print(f"  {lab:36s} kappa={kap}: components={c} (boundary points {ni}), total length={fmt(t)}")

print()
print("E: G(z) = tanh(pi z/(4 delta))^n: |G|<=1 for |Im z|<delta, |G(i delta/2)| = tan(pi/8)^n = a_0,")
print("   length of {|G|<=kappa} = (8 delta/pi) artanh(kappa^(1/n)), so kappa^(c/log(1/a_0)) with c = log cot(pi/8) is attained")
for n in (4, 16, 64):
    a0 = tan(pi / 8) ** n
    kap = a0 ** 6
    print(f"   n={n}: length/(8 delta/pi) = {fmt(atanh(kap ** (mpf(1) / n)))},  kappa^(log cot(pi/8)/log(1/a_0)) = {fmt(kap ** (log(1/tan(pi/8)) / log(1 / a0)))}")
