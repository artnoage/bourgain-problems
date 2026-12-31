"""Own checks for Section 2 (Lemma 1, Lemma 2) with 50-digit arithmetic, and a symbolic check of Lemma 1(b),(c)."""
import random
import mpmath as mp
import sympy as sp

mp.mp.dps = 50
random.seed(20261231)


def omega(x, k):
    return 2 * mp.sqrt(mp.mpf(x) * (k - x) / k)


def tau(x, k):
    return mp.sqrt(k) * mp.asin(mp.sqrt(mp.mpf(x) / k))


def G(x, u, k):
    x, u = mp.mpf(x), mp.mpf(u)
    a = mp.mpf(1) if x == 0 else (u / x) ** (x / 2)
    b = mp.mpf(1) if x == k else ((k - u) / (k - x)) ** ((k - x) / 2)
    return a * b


# --- definition of G against the monomials themselves (integers j) ---
def G_direct(j, u, k):
    """|z1^j z2^(k-j)| / max over the sphere, |z1|^2 = u/k."""
    p = mp.mpf(u) / k
    val = p ** (mp.mpf(j) / 2) * (1 - p) ** (mp.mpf(k - j) / 2)
    q = mp.mpf(j) / k
    mx = (q ** (mp.mpf(j) / 2) if j > 0 else mp.mpf(1)) * ((1 - q) ** (mp.mpf(k - j) / 2) if j < k else mp.mpf(1))
    return val / mx


worst = mp.mpf(0)
for _ in range(400):
    k = random.choice([1, 2, 3, 7, 30, 401, 10**4])
    j = random.randint(0, k)
    u = mp.mpf(random.random()) * k
    if u == 0:
        continue
    worst = max(worst, abs(G(j, u, k) - G_direct(j, u, k)))
print("max |G - G_direct| =", mp.nstr(worst, 5))

# --- Lemma 1(a), including x = 0 and x = k ---
bad = 0
minlow = mp.inf
minup = mp.inf
for _ in range(4000):
    k = random.choice([1, 2, 3, 5, 10, 100, 1000, 10**5, 10**7])
    u = mp.mpf(random.random()) ** random.choice([1, 3, 8]) * k
    if random.random() < 0.5:
        u = k - u
    if not (0 < u < k):
        continue
    x = random.choice([mp.mpf(0), mp.mpf(k), mp.mpf(random.random()) * k,
                       min(max(u + random.gauss(0, 3) * omega(u, k), 0), k)])
    lg = mp.log(G(x, u, k)) if G(x, u, k) > 0 else -mp.inf
    low = -2 * (x - u) ** 2 / omega(u, k) ** 2
    up = -(tau(x, k) - tau(u, k)) ** 2 / 2
    if lg == -mp.inf:
        continue
    minlow = min(minlow, lg - low)
    minup = min(minup, up - lg)
    if lg < low - mp.mpf(10) ** -30 or lg > up + mp.mpf(10) ** -30:
        bad += 1
print("Lemma 1(a): violations", bad, " min(log G - lower) =", mp.nstr(minlow, 5), " min(upper - log G) =", mp.nstr(minup, 5))

# --- Lemma 1(b),(c) symbolically ---
x, u, v, k = sp.symbols("x u v k", positive=True)
h = -(x / 2 * sp.log(u / x) + (k - x) / 2 * sp.log((k - u) / (k - x)))
print("h(u) =", sp.simplify(h.subs(x, u)), " h'(u) =", sp.simplify(sp.diff(h, x).subs(x, u)),
      " h'' - 2/omega^2 =", sp.simplify(sp.diff(h, x, 2) - 2 / (4 * x * (k - x) / k)))
hv = h.subs(u, v)
print("(b): d^2/dx^2 (log G(x,v) - log G(x,u)) =", sp.simplify(sp.diff(h - hv, x, 2)))

# --- (2.3): omega = d x / d tau and d omega / d tau = 2 cos(2 tau / sqrt k) ---
t = sp.symbols("t", positive=True)
X = k * sp.sin(t / sp.sqrt(k)) ** 2
print("(2.3): dx/dtau^2 - omega^2 =", sp.simplify(sp.diff(X, t) ** 2 - 4 * X * (k - X) / k))

# --- Lemma 2: J_2a(u) in [0,k], omega(x) >= omega(u)/2 on J_a, h'' <= 8/om^2, |h'| <= 8a/om, h <= 4a^2, w-bounds ---
viol = 0
ratios = {"h2": 0, "h1": 0, "h": 0, "w": 0, "w1": 0, "w2": 0, "om": mp.inf}
for _ in range(1500):
    a = random.choice([1, 1, 2, 3])
    k = random.choice([64 * a * a + 1, 300 * a * a, 10**4 * a * a, 10**7])
    # smallest u with omega(u) >= 8a: u(k-u) = 16 a^2 k
    disc = mp.mpf(k) ** 2 - 64 * a * a * k
    if disc < 0:
        continue
    umin = (k - mp.sqrt(disc)) / 2
    u = random.choice([umin, k - umin, umin + mp.mpf(random.random()) * (k - 2 * umin),
                       umin * (1 + mp.mpf(random.random()))])
    if omega(u, k) < 8 * a - mp.mpf(10) ** -30 or not (0 < u < k):
        continue
    om = omega(u, k)
    if u - 2 * a * om < -mp.mpf(10) ** -25 or u + 2 * a * om > k + mp.mpf(10) ** -25:
        viol += 1
    x = u + (2 * mp.mpf(random.random()) - 1) * a * om
    ratios["om"] = min(ratios["om"], omega(x, k) / (om / 2))
    h2 = 2 / omega(x, k) ** 2
    h1 = (mp.log(x / u) - mp.log((k - x) / (k - u))) / 2
    h0 = -mp.log(G(x, u, k))
    ratios["h2"] = max(ratios["h2"], h2 / (8 / om ** 2))
    ratios["h1"] = max(ratios["h1"], abs(h1) / (8 * a / om))
    ratios["h"] = max(ratios["h"], h0 / (4 * a * a))
    vv = random.choice([mp.mpf(random.random()) * k, min(max(u + random.gauss(0, 6) * om, k * mp.mpf("1e-9")), k * (1 - mp.mpf("1e-9")))])
    lw = mp.log(G(x, vv, k)) - mp.log(G(x, u, k)) if G(x, vv, k) > 0 else None
    if lw is None:
        continue
    B = (mp.log(vv / u) - mp.log((k - vv) / (k - u))) / 2
    logE = -(tau(u, k) - tau(vv, k)) ** 2 / 4
    ratios["w"] = max(ratios["w"], mp.e ** (lw - 16 * a * a - logE))
    ratios["w1"] = max(ratios["w1"], abs(B) * a * om * mp.e ** (lw - 16 * a * a - logE))
    ratios["w2"] = max(ratios["w2"], (B * a * om) ** 2 * mp.e ** (lw - 16 * a * a - logE))
print("Lemma 2: J_2a not in [0,k]:", viol, {q: mp.nstr(r, 6) for q, r in ratios.items()}, "(all but 'om' must be <= 1, 'om' >= 1)")

# --- Section 8: norm of the projection onto H_k in C(dB_2) ---
r = sp.symbols("r", positive=True)
K = sp.symbols("K", positive=True, integer=True)
print("(k+1) int_0^1 r^(k/2) dr =", sp.simplify((K + 1) * sp.integrate(r ** (K / 2), (r, 0, 1))))
