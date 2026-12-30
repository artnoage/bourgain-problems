"""Item (h), high precision version (python-flint, 256 bits or more), independent of geo.cpp.

Hit-and-run by geodesics C exp(itH) of U(4) inside one component U_0 of (U cap M^0) minus H, until the first degeneration
of a shot is a fold.  All 16 levels are computed at every step, so nothing depends on root tracking in a cluster.
Events (first change along the shot):
   fold   r changes by +-2; at the merging pair g_2^3/Disc -> 1 at the midpoint (type II, cusp)
   xx     two real levels of the same letter cross (g_2^3/Disc -> infinity)
   pair   p and 1/conj p meet on the circle and separate again on the circle's other sides (wall H; g_2^3/Disc -> infinity)
   other  anything else (must not occur)
usage: geohp.py seed ncoins special eps maxshots prec [verbose]
"""
import sys, math, random, time, os
from collections import Counter
from flint import acb, arb, acb_mat, acb_poly, ctx

I = acb(0, 1)


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def herm(rng):
    """traceless Hermitian Gaussian matrix, Hilbert-Schmidt norm 1 (trace zero up to the working precision, det C = 1 is used in polys)"""
    a = [[None] * 4 for _ in range(4)]
    d = [arb(rng.gauss(0, 1)) for _ in range(4)]
    t = (d[0] + d[1] + d[2] + d[3]) / 4
    n = arb(0)
    for i in range(4):
        a[i][i] = acb(d[i] - t)
        n += (d[i] - t) ** 2
        for j in range(i + 1, 4):
            x, y = arb(rng.gauss(0, 1)), arb(rng.gauss(0, 1))
            a[i][j] = acb(x, y)
            a[j][i] = acb(x, -y)
            n += (x * x + y * y)
            a[i][j] /= arb(2).sqrt()
            a[j][i] /= arb(2).sqrt()
    n = n.sqrt()
    return acb_mat([[mid(x / n) for x in r] for r in a])


def midmat(M):
    return acb_mat([[mid(M[i, j]) for j in range(4)] for i in range(4)])


def expi(H, t):
    return (H * (I * arb(t))).exp()


def dagger(M):
    return acb_mat([[M[j, i].conjugate() for j in range(4)] for i in range(4)])


def unitarise(M):
    for _ in range(12):
        N = (M + dagger(M).inv()) * acb(0.5)
        N = midmat(N)
        e = max(abs((N[i, j] - M[i, j])).mid() for i in range(4) for j in range(4))
        M = N
        if e < arb(2) ** (-ctx.prec // 2 - 20):
            break
    return M


def normalise(M):
    d = mid(M.det())
    if d.real < 0:      # keep away from the cut of the logarithm
        f = acb(0.5).sqrt() * (1 + I) * (-((-d).log()) / 4).exp()
    else:
        f = (-(d.log()) / 4).exp()
    M = midmat(M * f)
    assert abs(M.det() - 1) < arb(2) ** (-ctx.prec // 2)
    return M


def haar(rng):
    M = acb_mat([[acb(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(4)] for _ in range(4)])
    # Gram-Schmidt on the columns
    cols = [[M[i, j] for i in range(4)] for j in range(4)]
    out = []
    for c in cols:
        for _ in range(2):
            for u in out:
                s = sum((u[i].conjugate() * c[i] for i in range(4)), acb(0))
                c = [mid(c[i] - s * u[i]) for i in range(4)]
        n = sum((abs(x) ** 2 for x in c), arb(0)).sqrt()
        out.append([mid(x / n) for x in c])
    return normalise(unitarise(acb_mat([[out[j][i] for j in range(4)] for i in range(4)])))


def special(k):
    s = arb(0.5).sqrt()
    h = arb(0.5)
    if k == 1:  # Grover
        C = [[h - (1 if i == j else 0) for j in range(4)] for i in range(4)]
    elif k == 2:  # Hadamard x Hadamard
        H = [[s, s], [s, -s]]
        C = [[H[i // 2][j // 2] * H[i % 2][j % 2] for j in range(4)] for i in range(4)]
    elif k == 3:  # Fourier
        p = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
        C = [[p[(i * j) % 4] / 2 for j in range(4)] for i in range(4)]
    elif k == 4:  # identity
        C = [[acb(1 if i == j else 0) for j in range(4)] for i in range(4)]
    elif k == 5:  # reflection E<->W, N<->S
        C = [[acb(1 if (i ^ 1) == j else 0) for j in range(4)] for i in range(4)]
    elif k == 6:  # Hadamard + Hadamard on (E,W) and (N,S)
        H = [[s, s], [s, -s]]
        C = [[(H[i % 2][j % 2] if i // 2 == j // 2 else arb(0)) for j in range(4)] for i in range(4)]
    elif k == 7:  # Hadamard blocks off-diagonal
        H = [[s, s], [s, -s]]
        C = [[(H[i % 2][j % 2] if i // 2 != j // 2 else arb(0)) for j in range(4)] for i in range(4)]
    elif k == 8:  # a four-cycle
        nz = {(0, 2), (2, 1), (1, 3), (3, 0)}
        C = [[acb(1 if (i, j) in nz else 0) for j in range(4)] for i in range(4)]
    else:
        raise ValueError(k)
    return acb_mat([[acb(x) for x in r] for r in C])


def polys(C):
    c = [[C[i, j] for j in range(4)] for i in range(4)]
    m = {0: acb(1), 15: acb(1)}
    for i in range(4):
        m[1 << i] = c[i][i]
        m[15 ^ (1 << i)] = c[i][i].conjugate()
    for i in range(4):
        for j in range(i + 1, 4):
            m[(1 << i) | (1 << j)] = c[i][i] * c[j][j] - c[i][j] * c[j][i]
    q = [[[acb(0)] * 3 for _ in range(3)] for _ in range(3)]
    for S in range(16):
        b = [(S >> i) & 1 for i in range(4)]
        n = sum(b)
        A, B, k = 1 + b[0] - b[1], 1 + b[2] - b[3], b[1] + b[3]
        q[A][B][k] += m[S] * (-1 if n % 2 else 1)
    P = [[acb_poly(q[i][j]) for j in range(3)] for i in range(3)]
    F = [acb_poly([0]) for _ in range(5)]
    for i in range(3):
        for j in range(3):
            F[i + j] += P[i][1] * P[j][1] - 4 * P[i][2] * P[j][0]
    e, d, cc, b, a = F[0], F[1] * acb(0.25), F[2] * (acb(1) / 6), F[3] * acb(0.25), F[4]
    g2 = a * e - 4 * b * d + 3 * cc * cc
    g3 = a * cc * e + 2 * b * cc * d - a * d * d - b * b * e - cc * cc * cc
    D = g2 * g2 * g2 - 27 * g3 * g3
    return g2, g3, D


class Pt:
    """levels of one coin"""
    __slots__ = ("C", "g2", "g3", "D", "z", "kind", "r", "ok")

    def __init__(self, C, start=None):
        self.C = C
        self.g2, self.g3, self.D = polys(C)
        co = [mid(self.D[k]) for k in range(4, 21)]
        E = acb_poly(co)
        self.ok = True
        z = None
        if start is not None:
            z = newton(E, start)
        if z is None:
            try:
                z = [mid(x) for x in E.roots(tol=arb(2) ** (-(ctx.prec * 3) // 4))]
            except Exception:
                self.ok = False
                return
        if len(z) != 16:
            self.ok = False
            return
        self.z = z
        eps = arb(2) ** (-ctx.prec // 3)
        self.kind = []
        for x in z:
            a = abs(x)
            if abs(a - 1) < eps:
                u = x / a
                g = (self.g3(u) * u ** (-6)).real
                self.kind.append("s" if g < 0 else "e")
            elif a < 1:
                self.kind.append("i")
            else:
                self.kind.append("o")
        self.r = sum(1 for k in self.kind if k in "se")
        if self.kind.count("i") != self.kind.count("o"):
            self.ok = False


def newton(E, start):
    """simultaneous (Aberth) iteration from good starting values"""
    z = list(start)
    dE = E.derivative()
    tol = arb(2) ** (-(ctx.prec * 2) // 3)
    for it in range(40):
        mx = arb(0)
        for i in range(16):
            f = E(z[i])
            g = dE(z[i])
            if not (abs(g).mid() > 0):
                return None
            w = mid(f) / mid(g)
            s = acb(0)
            for j in range(16):
                if j != i:
                    u = z[i] - z[j]
                    if not (abs(u).mid() > 0):
                        return None
                    s += 1 / u
            st = mid(w / (1 - w * mid(s)))
            z[i] = mid(z[i] - st)
            a = abs(st).mid()
            if a > mx:
                mx = a
        if mx < tol:
            return z
    return None


def fl(x):
    return complex(float(x.real.mid()), float(x.imag.mid()))


def relgap(z):
    """pair with the smallest gap relative to the distance of the pair to the other levels"""
    n = len(z)
    d = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = float(abs(z[i] - z[j]).mid())
            d[i][j] = d[j][i] = v
    best = (1e9, None, None, None)
    for i in range(n):
        for j in range(i + 1, n):
            o = min(min(d[i][k], d[j][k]) for k in range(n) if k != i and k != j)
            q = d[i][j] / o
            if q < best[0]:
                best = (q, i, j, d[i][j])
    return best


def order(P):
    """cyclic order of the labels of the real levels"""
    L = sorted((math.atan2(*(lambda c: (c.imag, c.real))(fl(P.z[i]))), i) for i in range(16) if P.kind[i] in "se")
    return [i for _, i in L]


def cyc(a):
    k = a.index(min(a))
    return a[k:] + a[:k]


def realorder(P):
    """cyclic order by exact comparison of angles (arb)"""
    L = [(P.z[i].arg().mid(), i) for i in range(16) if P.kind[i] in "se"]
    import functools
    L.sort(key=functools.cmp_to_key(lambda a, b: -1 if a[0] < b[0] else 1))
    return cyc([i for _, i in L]) if L else []


def ratio(P, i, j):
    """g_2^3/Disc at the midpoint of two levels"""
    w = (P.z[i] + P.z[j]) / 2
    a = P.g2(w) ** 3
    return float(abs(a / P.D(w)).mid())


THROUGH = os.environ.get("THROUGH") == "1"   # do not stop at walls H (then the shots stay in one component of G, not of U_0)


def jump(P0, H, P, t, i, j, stat):
    """pass a wall H: the pair i, j = (p, 1/conj p) of non-real levels is about to meet on the circle; the real levels must continue"""
    re = [k for k in range(16) if P.kind[k] in "se"]
    st = arb(2) ** (-60)
    for _ in range(50):
        tn = (t + st).mid()
        N = Pt(midmat(P0.C * expi(H, tn)))
        if stat is not None:
            stat["evals"] += 1
        if N.ok and N.r == P0.r:
            z, kd, used = [None] * 16, [None] * 16, set()
            good = True
            for k in range(16):
                b = min((m for m in range(16) if m not in used), key=lambda m: float(abs(N.z[m] - P.z[k]).mid()))
                used.add(b)
                z[k], kd[k] = N.z[b], N.kind[b]
            for k in re:
                m = min(float(abs(P.z[k] - P.z[l]).mid()) for l in range(16) if l != k)
                if not (float(abs(z[k] - P.z[k]).mid()) < 0.05 * m) or kd[k] != P.kind[k]:
                    good = False
            if not good:
                return None
            o = min(float(abs(P.z[k] - P.z[l]).mid()) for k in (i, j) for l in range(16) if l not in (i, j))
            if float(abs(z[i] - z[j]).mid()) > 1e-7 * o and sorted(kd[i] + kd[j]) == ["i", "o"]:
                N.z, N.kind = z, kd
                return tn, N
        st *= 2
    return None


def shoot(P0, H, tmax=4.0, gtol=1e-9, stat=None):
    """first event along C exp(itH); returns (kind, t, relative gap, ratio, pair of kinds)"""
    t = arb(0)
    tmax = arb(tmax)
    dt = float(tmax) / 400
    P = P0
    prev = None
    lab0 = realorder(P0)
    kind0 = list(P0.kind)
    n = 0
    while t < tmax and n < (6000 if THROUGH else 1500):
        n += 1
        g, i, j, gab = relgap(P.z)
        if g < gtol:
            if THROUGH and P.kind[i] + P.kind[j] in ("io", "oi") and ratio(P, i, j) > 1e6:
                J = jump(P0, H, P, t, i, j, stat)
                if J is not None:
                    t, P = J
                    kind0 = list(P.kind)
                    prev = None
                    dt = 1e-6
                    if stat is not None:
                        stat["walls"] += 1
                    continue
            break
        tn = (t + arb(dt)).mid()
        if tn > tmax:
            tn = tmax
        ok = True
        if prev is not None:
            f = ((tn - t) / (t - prev[0])).mid()
            y = [mid(P.z[k] + (P.z[k] - prev[1][k]) * f) for k in range(16)]
        else:
            y = list(P.z)
        N = Pt(midmat(P0.C * expi(H, tn)))
        if stat is not None:
            stat["evals"] += 1
        if not N.ok:
            ok = False
        if ok and N.r != P0.r:
            ok = False
        if ok:
            # match the roots of N to the predicted positions
            zz = [fl(x) for x in N.z]
            used = [False] * 16
            perm = [-1] * 16
            for k in range(16):
                b, bd = -1, None
                for m in range(16):
                    if not used[m]:
                        v = abs(N.z[m] - y[k]).mid()
                        if bd is None or v < bd:
                            b, bd = m, v
                used[b] = True
                perm[k] = b
            z = [N.z[perm[k]] for k in range(16)]
            kd = [N.kind[perm[k]] for k in range(16)]
            for k in range(16):
                m = min(abs(z[k] - z[l]).mid() for l in range(16) if l != k)
                if not (abs(z[k] - y[k]).mid() < 0.25 * m):
                    ok = False
                    break
            if ok:
                N.z = z
                N.kind = kd
                if kd != kind0 or realorder(N) != lab0:
                    ok = False      # an event lies between t and tn
        if ok:
            prev = (t, P.z)
            t = tn
            P = N
            dt *= 1.7
        else:
            dt /= 2.3
            if dt < 1e-60:
                break
    if t >= tmax:
        return ("none", t, None, None, None, n)
    t = t.mid()
    g, i, j, gab = relgap(P.z)
    R = ratio(P, i, j)
    ks = "".join(sorted(P.kind[i] + P.kind[j]))
    if ks == "io" and float(abs(P.z[i] * P.z[j].conjugate() - 1).mid()) > 1e-3 * gab:
        ks = "io?"
    if g >= gtol:
        kd = "unresolved"
    elif abs(R - 1) < 0.05:
        kd = "fold(" + ks + ")"
    elif R > 100:
        kd = {"ss": "xxs", "ee": "xxe", "io": "pair"}.get(ks, "other(" + ks + ")")
    else:
        kd = "between(" + ks + ")"
    return (kd, t, g, R, ks, n)


def word(P):
    L = [(float(P.z[i].arg().mid()), P.kind[i]) for i in range(16) if P.kind[i] in "se"]
    L.sort()
    return "".join(k for _, k in L)


def main():
    seed, nc, sp, eps, maxs, prec = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    verbose = len(sys.argv) > 7
    ctx.prec = prec
    first, allk, hist, byr = Counter(), Counter(), Counter(), {}
    done = bad = nofold = 0
    maxdev = 0.0
    for c in range(nc):
        rng = random.Random(1000003 * seed + 7919 * sp + 104729 * c + 11)
        t0 = time.time()
        C = haar(rng) if sp == 0 else normalise(unitarise(midmat(special(sp) * expi(herm(rng), eps))))
        P = Pt(C)
        if not P.ok or P.r < 8:
            bad += 1
            print("BAD coin", c, "ok", P.ok, "r", getattr(P, "r", None), flush=True)
            continue
        done += 1
        r0, w0 = P.r, word(P)
        stat = Counter()
        res = None
        seq = []
        for sh in range(1, maxs + 1):
            H = herm(rng)
            e = shoot(P, H, stat=stat)
            allk[e[0]] += 1
            if sh == 1:
                first[e[0]] += 1
            seq.append(e[0])
            if e[0].startswith("fold"):
                res = e
                maxdev = max(maxdev, abs(e[3] - 1))
                break
            if verbose or not (e[0] in ("xxs", "xxe", "pair")):
                print("   shot", sh, e[0], "t %.4e" % float(e[1]), e[2:], flush=True)
            t = (e[1] * arb(rng.random() * 0.98)).mid()
            Q = Pt(midmat(P.C * expi(H, t)))
            if Q.ok and Q.r == r0:
                P = Q
            else:
                print("   restart point not usable", Q.ok, flush=True)
            if sh % 8 == 0:
                P = Pt(normalise(unitarise(P.C)))
        a = byr.setdefault(r0, [0, 0])
        a[1] += 1
        if res:
            a[0] += 1
            hist[1 if sh <= 1 else 2 if sh <= 2 else 4 if sh <= 4 else 8 if sh <= 8 else 16 if sh <= 16 else 32 if sh <= 32 else 64 if sh <= 64 else 999] += 1
            print("coin %d r %d %s shots %d %s t %.3e relgap %.1e ratio-1 %.1e evals %d walls %d %.1fs" % (c, r0, w0, sh, res[0], float(res[1]), res[2], res[3] - 1, stat["evals"], stat["walls"], time.time() - t0), flush=True)
        else:
            nofold += 1
            print("NOFOLD coin %d r %d %s after %d shots: %s" % (c, r0, w0, maxs, dict(Counter(seq))), flush=True)
    print("SUM seed %d special %d eps %g prec %d: coins %d bad %d nofold %d | by r %s | first %s | all %s | shots<= %s | max |ratio-1| at folds %.1e" % (seed, sp, eps, prec, done, bad, nofold, {k: tuple(v) for k, v in sorted(byr.items())}, dict(first), dict(allk), dict(sorted(hist.items())), maxdev), flush=True)


if __name__ == "__main__":
    main()
