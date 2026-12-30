# Sanity checks for the two second derivations in AUDIT-SMALL-LOSS-A.md and for two elementary facts used in Sections 4 and 5.
# (a) Prop. 4.5, count of the steps by classes of heights: for i<j in the same class  y_i < z_j < z_i  and  z_j-y_j <= eta (z_i-y_i).
# (b) Prop. 6.1, pointwise inequality of the strong-type proof (high precision).
# (c) greedy choice of slabs: the classes Q^sigma have both properties in (T2) (exact rationals).
# (d) the sum over i in the proof of Prop. 5.1 is bounded by a constant depending on theta_* only.
import math, random
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 40

def seq(p, eta, C0):
    w = [p]
    while w[-1] > 0:
        g = w[-1]
        w.append(max(0, g - max(C0, C0 * math.floor(eta * (p - g) / C0 + 1e-12))))
    return w

def run(J, C0, eta, rho0, k0, err, d, rng):
    S = {J}; seqs = {J: seq(J, eta, C0)}; G = sorted(set(seqs[J]))
    best = {}                                   # for every level the largest height it had in an earlier tree (pairwise Lemma 4.4)
    def choose(G, fixed):
        k = {}
        for y in reversed(G):
            if y in fixed: k[y] = fixed[y]; continue
            up = min([k[z] + d * (z - y) for z in k] + [k0 * (1 + err)])
            lo = max(k[z] - err * k0 for z in k)
            for x in best:
                if x <= y: lo = max(lo, best[x] - err * k0 - d * (y - x))
            assert lo <= up + 1e-6
            lo = min(lo, up)
            m = rng.random()
            if m < .75: v = lo
            elif m < .85: v = up
            elif m < .95: v = min(max(2.05 * max(k.values()), rho0 * k0 * 1.01, lo), up)
            else: v = rng.uniform(lo, up)
            k[y] = v
        return k
    k = choose(G, {J: 0.0}); hist = []
    while True:
        def pplus(y): return min(p for p in S if p > y)
        def zz(y): return min(w for w in seqs[pplus(y)] if w > y)
        jumps = [(zz(y), y) for y in G if y < J and k[y] > max(2 * k[zz(y)], rho0 * k0)]
        if not jumps: break
        z, y = max(jumps, key=lambda t: t[0])
        assert z - y > C0 and z not in S
        hist.append((z, y, k[z] / k0))
        for x in G: best[x] = max(best.get(x, -1e18), k[x])
        S.add(z); seqs[z] = seq(z, eta, C0)
        Gn = sorted(set(G) | set(seqs[z]))
        k = choose(Gn, {x: k[x] for x in G if x >= z}); G = Gn
    def cls(K):
        return 0 if K < .75 * rho0 else 1 + int(math.floor(math.log(K / (.75 * rho0)) / math.log(5 / 3) + 1e-12))
    size = {}
    for j, (zj, yj, Kj) in enumerate(hist):
        size[cls(Kj)] = size.get(cls(Kj), 0) + 1
        for zi, yi, Ki in hist[:j]:
            assert zj < zi
            if cls(Ki) == cls(Kj):
                assert yi < zj and zj - yj <= eta * (zi - yi) + 1e-9
    for s in size.values(): assert s <= 1 + math.log(J / C0) / math.log(1 / eta) + 1e-9
    return len(hist), max(size.values(), default=0)

rng = random.Random(5); mx = (0, 0); runs = 0
while runs < 1500:
    C0 = rng.choice([1, 2, 4]); J = C0 * rng.choice([50, 200, 1000, 3000]); d = rng.choice([3, 4, 6])
    eta = rng.choice([.05, .1, .24]); rho0 = rng.choice([.05, .1, .24]); k0 = rng.uniform(.2, 1.) * d * J * .5
    if .5 * rho0 * k0 / d <= C0 + 1: continue
    runs += 1
    mx = max(mx, run(J, C0, eta, rho0, k0, rho0 / 60, d, rng))
print("(a)", runs, "runs; most steps / largest class:", mx)

# (a2) the same class property on the adversarial families of n2c_adversary.py, where many steps occur
from n2b_adversary import seq as seq2, check
def adversary(J, C0, eta, rho0, k0, d, frac):
    S = {J}; seqs = {J: seq2(J, eta, C0)}; G = sorted(seqs[J])
    def pplus(y): return min(p for p in S if p > y)
    def zz(y): return min(w for w in seqs[pplus(y)] if w > y)
    K = 1.0001 * rho0 * k0
    def gap_near(G, pos, hi, need):
        best = None
        for i in range(len(G) - 1):
            if G[i + 1] <= hi and G[i + 1] - G[i] >= need + 1e-9:
                c = abs(G[i] - pos)
                if best is None or c < best[0]: best = (c, G[i])
        return None if best is None else best[1]
    ys = gap_near(G, J * frac, J, K / d)
    if ys is None: return 0, 0
    k = {y: (K if y <= ys else 0.0) for y in G}; hist = []
    while True:
        check(G, k, d, k0)
        jumps = [(zz(y), y) for y in G if y < J and k[y] > max(2 * k[zz(y)], rho0 * k0)]
        if not jumps: break
        z, y = max(jumps); hist.append((z, y, k[z] / k0))
        S = S | {z}; seqs[z] = seq2(z, eta, C0); Gn = sorted(set(G) | set(seqs[z]))
        low = k[z]; Kc = k[y]; new = {x: k[x] for x in G if x >= z}; ys = None
        for i in range(len(Gn) - 1):
            if Gn[i] >= y and Gn[i + 1] <= z and Gn[i + 1] > y and Gn[i + 1] - Gn[i] >= (Kc - low) / d + 1e-9:
                if Gn[i] == y and Gn[i + 1] >= z: continue
                ys = Gn[i]; break
        if ys is not None:
            for x in Gn:
                if x < z: new[x] = max(k.get(x, 0.0), Kc) if x <= ys else low
        else:
            Kn = 2.0001 * Kc; ys2 = gap_near(Gn, y * frac, y, (Kn - Kc) / d) if Kn <= k0 else None
            for x in Gn:
                if x < z: new[x] = max(k.get(x, 0.0), min(Kc, low + d * (z - x)))
            if ys2 is not None:
                for x in Gn:
                    if x <= ys2: new[x] = max(new[x], Kn)
        k = new; G = Gn
    def cls(K):
        return 0 if K < .75 * rho0 else 1 + int(math.floor(math.log(K / (.75 * rho0)) / math.log(5 / 3) + 1e-12))
    size = {}
    for j, (zj, yj, Kj) in enumerate(hist):
        size[cls(Kj)] = size.get(cls(Kj), 0) + 1
        for zi, yi, Ki in hist[:j]:
            assert zj < zi
            if cls(Ki) == cls(Kj): assert yi < zj and zj - yj <= eta * (zi - yi) + 1e-9
    for s in size.values(): assert s <= 1 + math.log(J / C0) / math.log(1 / eta) + 1e-9
    return len(hist), max(size.values(), default=0)
top = (0,)
for eta in (.05, .1, .24):
    for rho0 in (.05, .2):
        for J in (10 ** 4, 10 ** 6, 10 ** 8, 10 ** 10):
            for f in (.3, .5, .7, .9):
                r = adversary(J, 1, eta, rho0, 40 / rho0, 3, f)
                if r[0] > top[0]: top = (r[0], r[1], eta, rho0, J)
print("(a2) adversary: most steps, largest class, eta, rho0, J:", top)

worst = mpf(0)
for _ in range(20000):
    q = mpf(1) + mpf(rng.randint(1, 999)) / 1000
    N = rng.choice([1, 2, 3, 8, 50])
    M = [mpf(10) ** rng.uniform(-6, 6) for _ in range(N)]
    s = sum(M); a = sum(x ** (2 * q - 2) for x in M); b = sum(x ** (2 * q) for x in M)
    F = s * mpf(rng.random())
    if F == 0: continue
    if q >= mpf(3) / 2: rhs = mpf(N) ** (2 * q - 3) * F ** 2 * a
    else:
        t = q - mpf(1) / 2; rhs = (F ** 2 * a) ** t * b ** (1 - t)
    worst = max(worst, F ** (2 * q) / rhs)
print("(b) max of |F|^{2q'}/(right-hand side):", mp.nstr(worst, 12)); assert worst <= 1 + mpf(10) ** -30

for _ in range(300):
    j = rng.choice([2, 3, 4]); w = Fr(3, 2 ** j)        # any finite family of slabs is allowed in the greedy argument
    pts = [(Fr(2 * a + 1, 2 ** (j + 1)), Fr(2 * b + 1, 2 ** (j + 1))) for a in range(2 ** j) for b in range(2 ** j)]
    pts = rng.sample(pts, rng.randint(1, len(pts)))
    raw = [rng.choice([1, 1, 2, 5, 40, 1000]) for _ in pts]; tot = Fr(sum(raw)); m = {p: r / tot for p, r in zip(pts, raw)}
    dirs = [(1, 0), (0, 1), (Fr(3, 5), Fr(4, 5)), (Fr(4, 5), Fr(3, 5)), (Fr(3, 5), Fr(-4, 5)), (Fr(-4, 5), Fr(3, 5)), (Fr(5, 13), Fr(12, 13)), (Fr(12, 13), Fr(-5, 13))]
    slabs = []
    for e in dirs:
        for p in pts:
            s = p[0] * e[0] + p[1] * e[1] + w
            slabs.append(frozenset(x for x in pts if abs(x[0] * e[0] + x[1] * e[1] - s) <= w))
    left = set(pts); chosen = []
    while left:
        V = max(slabs, key=lambda sl: sum(m[x] for x in sl & left)) & left
        chosen.append(V); left -= V
    mu = [sum(m[x] for x in V) for V in chosen]
    assert all(mu[i] >= mu[i + 1] for i in range(len(mu) - 1))
    sig = 0
    while Fr(1, 2 ** sig) >= min(mu):
        cl = [V for V, u in zip(chosen, mu) if Fr(1, 2 ** (sig + 1)) < u <= Fr(1, 2 ** sig)]
        U = set().union(*cl) if cl else set()
        assert len(cl) <= 2 ** (sig + 1)
        assert all(sum(m[x] for x in sl & U) <= Fr(1, 2 ** sig) for sl in slabs)
        sig += 1
print("(c) 300 random configurations: both properties in (T2) hold")

for th in (Fr(1, 100), Fr(1, 24), Fr(1, 8), Fr(1, 6)):
    t = float(th); top = 0
    for i10 in range(-30, 20000, 7):
        s = i10 / 10; I = max(0, math.ceil(s))
        top = max(top, sum(2 ** (-2 * t * max(s - i, 0) - t * i + t * s) for i in range(max(0, I - 4000), I + 1)))
    print("(d) theta_* =", th, " sup of the sum times 2^{theta s}: %.3f" % top, "; bound 1+1/(1-2^{-theta}) = %.3f" % (1 + 1 / (1 - 2 ** -t)))
    assert top <= 1 + 1 / (1 - 2 ** -t) + 1e-9
print("all assertions passed")
