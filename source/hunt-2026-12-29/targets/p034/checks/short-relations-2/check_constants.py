"""Constants of the Lemma, the Corollary, Theorem 4 (ii), 'all sets' and the sheet sentence.
Exact rational arithmetic where possible; logs with mpmath intervals."""
from fractions import Fraction as F
import random, math
from mpmath import iv, mpf
iv.dps = 30
random.seed(20261231)
ok = True
def chk(name, c):
    global ok
    if not c:
        ok = False
        print("VIOLATION", name)

# --- Lemma, steps (b)-(d), exact in s and t (M = t s)
for _ in range(20000):
    s = random.choice([144000, 144001, random.randint(144000, 10**7), random.randint(144000, 10**12)])
    t = random.choice([1, 2, random.randint(1, 10**6)])
    M = t * s
    b2 = F(s, 288 * M)                       # beta^2
    chk("b2", b2 <= F(1, 288))
    b2M = b2 * M
    chk("b2M", b2M == F(s, 288) and b2M >= 500)
    tau = b2 / 2
    Fb = tau * tau * M * M / (2 * s)         # bound of F(beta^2/2)
    chk("F", Fb == b2M / 2304)
    chk("b4", b2 * b2 * M / 16 <= b2M / 4608)
    chk("sum", F(1, 4608) + F(1, 2304) == F(1, 1536))
    low = b2M / 4 - b2 * b2 * M / 32 - F(6932, 10000)   # log 2 < 0.6932
    chk("X", low >= b2M / 6)
    chk("McD", 2 * (b2M / 12) ** 2 / (4 * b2M) == b2M / 288)
    chk("contr", b2M * (F(1, 288) - F(1, 1536)) > F(13863, 10000))  # log 4 < 1.3863
    d0 = b2M / 144
    chk("d0", d0 == F(s, 41472))
    chk("d", d0 / 2 >= F(s, 144000))
print("critical beta^2 M:", iv.log(4) / (iv.mpf(1)/288 - iv.mpf(1)/1536))

# --- Corollary (a): C_6
for _ in range(20000):
    C = random.randint(1, 10**6); N = random.randint(1, 10**15)
    # s = ceil(sqrt(N/(2C)))
    s = math.isqrt(N // (2 * C))
    while s * s * 2 * C < N: s += 1
    chk("s", s >= 1 and s * s * 2 * C >= N)
    d = max(F(1), F(s, 144000))
    chk("C6", N <= 2 * 144000**2 * C * d * d)

# --- Corollary (b): random parameters
worst = 0
for _ in range(200000):
    C6 = 10 ** random.uniform(0, 12)
    eta = 10 ** random.uniform(-6, 0)
    K1 = 10 ** random.uniform(3, 9); K2 = 10 ** random.uniform(3, 9)  # K(eta), K(eta')
    etap = eta / (2 * math.sqrt(C6))
    K = max(K1, K2 ** 2)
    dA = max(1.0, 10 ** random.uniform(0, 14))
    hi = C6 * dA * dA
    if hi < K * dA: continue
    N = math.exp(random.uniform(math.log(K * dA), math.log(hi)))
    d = math.exp(random.uniform(math.log(dA), math.log(N / K)))
    if N <= d * d: continue
    dp = math.sqrt(N)
    chk("adm", dp > d and K2 * dp <= N * (1 + 1e-12) and etap <= 1)
    q = (etap * dp / math.log(N / dp)) / (eta * d / math.log(N / d))
    worst = max(worst, q)
    chk("len", q <= 1 + 1e-9)
print("Corollary (b): largest quotient of the lengths", worst)

# --- Sheet sentence, n >= 2, no upper bound for |A|
C2 = 40.0
worst = 0
for _ in range(200000):
    logn = math.log(random.randint(2, 50)) if random.random() < .2 else math.exp(random.uniform(math.log(math.log(2)), math.log(1e6)))
    n = math.exp(logn) if logn < 600 else None
    lognp = math.log(n + 1) if n is not None else logn
    eta = 10 ** random.uniform(-6, 0)
    K0 = 10 ** random.uniform(3, 9)
    K = max(2 * C2 * K0, 4 * C2 * C2)
    d = C2 * lognp
    chk("d", d <= 2 * C2 * logn * (1 + 1e-12))
    M = K * math.exp(random.expovariate(0.1))
    A = M * logn
    chk("KA", K0 * d <= A * (1 + 1e-12))
    q = (eta / (4 * C2)) * d / math.log(A / d) / (eta * logn / math.log(M))
    worst = max(worst, q)
    chk("sheet", q <= 1 + 1e-9)
print("sheet sentence: largest quotient", worst)
for n in range(2, 5000):
    if 2 * n >= math.exp(10) * math.log(n):
        print("smallest n >= 2 with 2n >= e^10 log n:", n); break
else:
    print("no n in 2..4999 with 2n >= e^10 log n")

# --- all sets: d(A) >= l*lambda/6400 from 3.1 and step (c)
for _ in range(100000):
    lam = 40 + random.expovariate(0.05)
    l = random.choice([1, 2, random.randint(1, 10**9)])
    Y = l * lam                      # l*lambda ; beta^2 N = Y/8
    logbeta2 = math.log(Y / 8) - (lam + math.log(32 * math.e * l))   # beta^2 = Y/(8N)
    b2 = math.exp(logbeta2)
    b2N = Y / 8
    Fb = math.log(2) + (Y / 16) * math.exp(-lam / 6)
    if b2N >= 800:
        lhs = math.log(4) + b2 * b2N / 16 + Fb
        chk("all PZ", lhs < b2N / 288)
        chk("all X", b2N / 4 - b2 * b2N / 32 - math.log(2) >= b2N / 6)
        dlow = b2N / 144
    else:
        dlow = 1.0
    chk("all d", dlow >= Y / 6400)
for _ in range(100000):
    L = 80 + random.expovariate(0.02)
    d = max(1.0, L / 12800) * math.exp(random.expovariate(0.1))
    l = math.ceil(12801 * d / L)
    chk("l1", l <= 25601 * d / L * (1 + 1e-12))
    lam = L + math.log(d) - math.log(32 * math.e * l)
    chk("lam", lam >= L / 2 and lam >= 40)
    chk("contradiction", l * lam / 6400 > d)
print("all checks passed" if ok else "SOME CHECK FAILED")
