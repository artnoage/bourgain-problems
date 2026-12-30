"""High precision check of the lower bounds for B_p in the second derivation (AUDIT-TREES-WITH-LINEAR-CONDITIONS.md, Section 4), with C_1 = 1.

B_p(x,y) = (1/lam) int_{lam/2}^{3 lam} B_{e^t}(x,y) dt is computed in closed form.
 (i)   xy>0, 0<delta<=1, l>0 :  B_p >= (3/10)(1/lam)|x| delta^2
 (ii)  delta>1, l>0 (any signs, y=0 allowed): B_p >= (1/2)(1-e^{-1/2})(1/lam)|x| max(1,l)
 (iii) xy<0, delta<=1, l>0 :  B_p >= (1/8)(1-e^{-1/2})|x|
where delta = |log|x| - log|y|| and l = length of [log|x|,log|y|] cap [lam,2 lam].
The program prints the smallest quotient left side / right side in each case (it must be >= 1).
"""
import random, sys
from mpmath import mp, mpf, exp, log

mp.dps = 700   # e^{1000} occurs, so the difference p(x)-p(y)-p'(y)(x-y) needs many digits
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
rnd = random.Random(seed)


def p(n, lam):
    n = abs(n)
    a, b = exp(lam / 2), exp(3 * lam)
    if n <= a:
        return mpf(0)
    m = min(n, b)
    # int_a^m (n - s) ds/(lam s)
    return (n * (log(m) - lam / 2) - (m - a)) / lam


def dp(n, lam):
    if n == 0:
        return mpf(0)
    s = 1 if n > 0 else -1
    n = abs(n)
    if n <= exp(lam / 2):
        return mpf(0)
    return s * (min(log(n), 3 * lam) - lam / 2) / lam


def Bp(x, y, lam):
    return p(x, lam) - p(y, lam) - dp(y, lam) * (x - y)


def ell(lx, ly, lam):
    lo, hi = min(lx, ly), max(lx, ly)
    return max(mpf(0), min(hi, 2 * lam) - max(lo, lam))


mins = {"i": mpf(10) ** 9, "ii": mpf(10) ** 9, "iii": mpf(10) ** 9}
arg = {}
cnt = {"i": 0, "ii": 0, "iii": 0}
c = 1 - exp(mpf(-1) / 2)
for _ in range(trials):
    lam = mpf(rnd.choice([4, 4, 4.0001, 4.5, 5, 6, 8, 12, 20, 50, 200]))
    r = rnd.random()
    if r < 0.4:
        lx = mpf(rnd.uniform(-2, float(4 * lam)))
        ly = lx + mpf(rnd.uniform(-1, 1)) * mpf(rnd.choice([1, 1, 0.1, 0.001]))
    elif r < 0.7:
        lx = mpf(rnd.uniform(-5, float(5 * lam)))
        ly = mpf(rnd.uniform(-5, float(5 * lam)))
    else:
        ends = [lam / 2, lam, 2 * lam, 3 * lam]
        lx = rnd.choice(ends) + mpf(rnd.uniform(-1.2, 1.2))
        ly = rnd.choice(ends) + mpf(rnd.uniform(-1.2, 1.2))
    if rnd.random() < 0.03:
        ly = mpf("-inf")
    x = exp(lx)
    y = mpf(0) if ly == mpf("-inf") else exp(ly) * rnd.choice([1, -1])
    l = ell(lx, ly, lam)
    if l <= 0:
        continue
    d = abs(lx - ly)
    b = Bp(x, y, lam)
    if d > 1:
        k, rhs = "ii", c / 2 / lam * x * max(mpf(1), l)
    elif y > 0:
        k, rhs = "i", mpf(3) / 10 / lam * x * d ** 2
    else:
        k, rhs = "iii", c / 8 * x
    if rhs == 0:
        continue
    cnt[k] += 1
    qn = b / rhs
    if qn < mins[k]:
        mins[k] = qn
        arg[k] = (float(lam), float(lx), float(ly) if ly != mpf("-inf") else "-inf", 1 if y >= 0 else -1)
print("seed", seed)
for k in ("i", "ii", "iii"):
    print(k, "cases", cnt[k], "min quotient", mp.nstr(mins[k], 8), "at", arg.get(k))
