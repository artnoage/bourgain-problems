"""(D) slice example for (2.2) (exact rational arithmetic); Example 2; Example 3 constants; Question 1 (4), (5) constants; Z/p example."""
import math, itertools, random, time
from fractions import Fraction as Fr
from math import comb
import mpmath as mp

t0 = time.time()
# (D) eps_0 = a uniform; given a, eps uniform on the slice sum eps_j = k + a or k + 3a (probability 1/2 each), k = delta n
def kappa(n, sigma):
    """normalised Krawtchouk values E eps_S, |S| = s, on the slice sum = sigma"""
    ks = [Fr(1), Fr(sigma, n)]
    for s in range(1, n):
        ks.append((sigma * ks[s] - s * ks[s - 1]) / (n - s))
    return ks
for n, k in ((41, 12), (101, 30), (201, 60), (401, 120)):
    v = {sg: kappa(n, k + sg) for sg in (1, 3, -1, -3)}
    delta = Fr(k, n)
    even = [sum(v[sg][s] for sg in v) / 4 for s in range(n + 1)]
    odd = [(v[1][s] + v[3][s] - v[-1][s] - v[-3][s]) / 4 for s in range(n + 1)]
    assert even[1] == delta
    m1 = max(abs(even[s]) for s in range(2, n + 1))
    m2 = max(abs(odd[s]) for s in range(0, n + 1))
    print(f"(D) n={n}, delta={float(delta):.4f}: max |E eps_S| for |S|>=2: {float(m1):.4f}; max |E eps_0 eps_S|: {float(m2):.4f}; "
          f"both < delta: {m1 < delta and m2 < delta}; coefficients of Pi eps_0: 2/5 each, sum of squares {0.16*n:.1f}")

# Example 2: tilted laws on cubes
mp.mp.dps = 40
def tilt(m, eps):
    """lambda with mean m of the law ~ exp(lambda tau) on [-eps/2, eps/2]; returns (lambda, relative entropy, E exp(i tau))"""
    if m == 0:
        return mp.mpf(0), mp.mpf(0), mp.sin(eps / 2) / (eps / 2)
    f = lambda y: mp.coth(y / 2) / 2 - 1 / y - m / eps          # y = lambda*eps
    y = mp.findroot(f, 12 * m / eps)
    logZ = mp.log(mp.sinh(y / 2) / (y / 2))
    ent = y * m / eps - logZ
    lam = y / eps
    char = (lam / (lam + 1j)) * mp.sinh((lam + 1j) * eps / 2) / mp.sinh(lam * eps / 2)
    return lam, ent, char
random.seed(5)
for eta in (1.0, 0.5, 0.2):
    n = math.ceil(64 * math.pi ** 2 / eta ** 2)
    N = math.ceil(2 * math.pi * math.sqrt(n) / eta)
    eps = 2 * mp.pi / N
    assert eta / (2 * math.sqrt(n)) <= eps <= eta / math.sqrt(n)
    worstcos, worstent = 2, 0
    for _ in range(12):
        # centre of a cube: c_j = eps*(l_j+1/2), k in {-1,1}^n; only <k,c> mod 2 pi matters
        phase = mp.mpf(0)
        for j in range(n):
            phase += random.choice((-1, 1)) * eps * (random.randrange(N) + mp.mpf(1) / 2)
        s = -((phase + mp.pi) % (2 * mp.pi) - mp.pi)
        lam, ent, ch = tilt(s / n, eps)
        val = mp.re(mp.e ** (1j * phase) * ch ** n)
        worstcos = min(worstcos, val); worstent = max(worstent, n * ent)
    lam, ent, ch = tilt(mp.pi / n, eps)
    print(f"Example 2: eta={eta}, n={n}, eps={float(eps):.5f}: min of mean cosine {float(worstcos):.6f} >= 1-eta^2/8={1-eta**2/8:.6f}; "
          f"entropy per cell: max seen {float(worstent):.2f}, extreme case s=pi: {float(n*ent):.2f}, times eta^2: {float(n*ent)*eta**2:.2f}")

# Example 3
g = min((2 * math.sin(2.5 * e) / e, e) for e in [i / 1000 for i in range(1, 1001)])
h = min((2 * math.sin(1.25 * e) / e, e) for e in [i / 1000 for i in range(1, 1001)])
print(f"Example 3: min 2 sin(5 eta/2)/eta = {g[0]:.4f} at eta={g[1]}; with eta/20: min 2 sin(5 eta/4)/eta = {h[0]:.4f}")

# Question 1 (4)
bad = [l for l in range(2, 4001, 2) if not Fr(comb(l, l // 2), 2 ** l) ** 2 * l <= 1 or not Fr(comb(l, l // 2), 2 ** l) <= Fr(1, 2)]
print("Question 1 (4): p_l <= min(1/2, l^(-1/2)) for even l <= 4000:", not bad)
for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    c = 0.1
    s = math.ceil(c * n * math.log(n))
    r = math.sqrt(n)
    print(f"   n={n}, c=0.1: log of the two expected numbers <= {0.5*math.log(n)+r*math.log(2*s)-n*math.log(2):.0f}, {s*math.log(3)-n/4*math.log(n):.0f}")

# Question 1 (5): number of components
for n in (2 ** 10, 2 ** 14):
    for eta in (1.0, 0.1):
        logball = n / 2 * math.log(math.pi) - math.lgamma(n / 2 + 1) + n * math.log(4 * eta / (2 * math.pi))
        print(f"Question 1 (5): n={n}, eta={eta}: log lower bound of the set {2*n*math.log(eta/8):.0f}, log upper bound of one component {logball:.0f}, "
              f"log number of components >= {2*n*math.log(eta/8)-logball:.0f}; (n/2) log n = {n/2*math.log(n):.0f}")

# Section 3 (d)
for m, r in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 1)):
    b = 4 * r
    L = m + r
    p = b ** L + 1
    while any(p % q == 0 for q in range(2, int(p ** .5) + 1)):
        p += 1
    seen = {}
    inj = True
    for v in itertools.product(range(-r, r + 1), repeat=L):
        x = sum(c * b ** i for i, c in enumerate(v)) % p
        if x in seen:
            inj = False
        seen[x] = v
    prod = {j: Fr(1, 2) * Fr(r, r + 1) ** j * 2 * Fr(r + 1, r) ** j for j in range(r + 1)}
    print(f"Section 3 (d): m={m}, r={r}, p={p}: injective on the box: {inj}; product of the transforms on A'': {set(prod.values())}; norm {float(2*Fr(r+1, r)**r):.3f} <= 2e")
print(f"time {time.time()-t0:.1f} s")
