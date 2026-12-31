# Attempts to break Lemma 15.1, (14.8) and Lemma 14.3 (numerical evidence, not proof).
# Lemma 15.1 uses only: L convex, L(0)=0, 2 <= L' <= M(w), M(w) >= 2 nondecreasing.
import itertools, math, random
from fractions import Fraction as Fr

random.seed(1415)

def br(n): return max(1, abs(n))

def reduce_letters(letters):
    k = {}
    for n, s in letters: k[n] = k.get(n, 0) + s
    out = []
    for n, c in k.items(): out += [(n, 1 if c > 0 else -1)] * abs(c)
    out.sort(key=lambda x: -abs(x[0]))
    return out, {n: c for n, c in k.items() if c}

# ---------- Lemma 15.1, exact, L(t)=M t with integer M (W(w)=w^M, M(w)=M)
def quotient_exact(letters, M):
    red, k = reduce_letters(letters)
    if not k: return None
    D = sum(n * n * c for n, c in k.items())
    if D == 0: return None
    Psi = sum(br(n) ** M * c for n, c in k.items())
    r = len(letters)
    w1, w3 = br(red[0][0]), br(red[2][0])
    bound = Fr(r * M * w1 ** M * w3 ** 2, w1 ** 2)
    return Fr(abs(Psi), abs(D)) / bound

worst = (Fr(0), None)
count = 0
# exhaustive: four letters, modes up to 30; two signs +, two signs -
for a, b, c in itertools.product(range(-30, 31), repeat=3):
    d = a + b - c
    if a < b or abs(d) > 200: continue
    L = [(a, 1), (b, 1), (c, -1), (d, -1)]
    for M in (2, 3, 6):
        q = quotient_exact(L, M)
        if q is None: continue
        count += 1
        if q > 1: print("VIOLATION 15.1", L, M, float(q))
        if q > worst[0]: worst = (q, (L, M))
# random: 6 to 10 letters, two high modes coupled to low ones, or all comparable
for _ in range(400000):
    h = random.choice([2, 3, 4, 5]); scale = random.choice([3, 10, 100, 10 ** 4, 10 ** 6])
    low = random.choice([2, 5, 30, scale])
    plus = [random.randint(-low, low) for _ in range(h)]
    minus = [random.randint(-low, low) for _ in range(h - 1)]
    plus[0] = random.choice([-1, 1]) * random.randint(1, scale)
    if random.random() < 0.5: minus[0] = plus[0] + random.randint(-low, low)
    minus.append(sum(plus) - sum(minus))
    L = [(n, 1) for n in plus] + [(n, -1) for n in minus]
    M = random.choice([2, 3, 7, 20])
    q = quotient_exact(L, M)
    if q is None: continue
    count += 1
    if q > 1: print("VIOLATION 15.1", L, M, float(q))
    if q > worst[0]: worst = (q, (L, M))
print("Lemma 15.1: exact cases", count, " largest quotient to the bound", float(worst[0]), worst[1])

# ---------- Lemma 15.1 for L with increasing slope, L'(t)=C(1+t)^alpha (floating point, logs)
def Lfun(t, C, al): return C * ((1 + t) ** (1 + al) - 1) / (1 + al)
worst2 = 0; cnt2 = 0
for _ in range(300000):
    C = random.choice([2, 5, 40]); al = random.choice([0.1, 0.5, 0.9])
    h = random.choice([2, 3, 4]); scale = random.choice([5, 50, 10 ** 3, 10 ** 5]); low = random.choice([2, 8, scale])
    plus = [random.randint(-low, low) for _ in range(h)]; minus = [random.randint(-low, low) for _ in range(h - 1)]
    plus[0] = random.randint(1, scale)
    if random.random() < 0.5: minus[0] = plus[0] + random.randint(-low, low)
    minus.append(sum(plus) - sum(minus))
    L = [(n, 1) for n in plus] + [(n, -1) for n in minus]
    red, k = reduce_letters(L)
    if not k: continue
    D = sum(n * n * c for n, c in k.items())
    if D == 0: continue
    w1, w3 = br(red[0][0]), br(red[2][0]); L1 = Lfun(math.log(w1), C, al)
    # Psi divided by W(w1)
    Psi = math.fsum(c * math.exp(Lfun(math.log(br(n)), C, al) - L1) for n, c in k.items())
    bound = len(L) * C * (1 + math.log(w1)) ** al * w3 ** 2 / w1 ** 2
    q = abs(Psi) / abs(D) / bound
    err = 1e-13 * len(L) / abs(D) / bound
    cnt2 += 1
    if q - err > 1: print("VIOLATION 15.1 (alpha)", L, C, al, q)
    worst2 = max(worst2, q - err)
print("Lemma 15.1, increasing slope: cases", cnt2, " largest quotient", worst2)

# ---------- (14.8) and Lemma 14.3 with the extremal slope L'(t)=C_*(1+t)^alpha, M0=8, C_*=16.
# Logarithmic variables, so that log c may be very large; Decimal arithmetic with 60 digits.
from decimal import Decimal as Dc, getcontext
getcontext().prec = 60
def LD(t, C, al):
    al = Dc(str(al)); return Dc(C) * ((1 + t) ** (1 + al) - 1) / (1 + al)
exps = [Dc(10) ** e for e in range(0, 13)]
def g148(al):   # x=y (worst case y/x=1): L(log 2y)-L(log y)-(M0/4) log y
    return [LD(t + Dc(2).ln(), 16, al) - LD(t, 16, al) - 2 * t for t in exps]
def g143(al):   # n=3c, o1=o2=c, r=4: log of the left side minus log of the product, log c = t
    return [(LD(t + Dc(3).ln(), 16, al) - LD(t, 16, al)) / 2 - 2 * t for t in exps]
for name, g in (("(14.8), y=x", g148), ("Lemma 14.3, n=3c, o1=o2=c", g143)):
    for al in (0.5, 0.9, 1.0):
        v = g(al)
        print(name, "alpha", al, ": log c = 10^0,...,10^12:", " ".join("%.3g" % float(x) for x in v),
              "| tends to", "-infinity (bounded)" if v[-1] < 0 else "+infinity (unbounded)")
