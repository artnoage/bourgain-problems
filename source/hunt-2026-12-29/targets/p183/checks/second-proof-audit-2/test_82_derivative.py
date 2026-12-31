"""(8.2), second part: |(1/Theta')'(y')| <= C e^{D/5} / Theta'(y') with enough digits."""
import random
from mpmath import mp, mpf, cos, sin, exp, log, cot, atan
random.seed(7)
mp.dps = 5200


def T_of(uG, uB, ang2, a):
    By2 = exp(uB) * sin(a) ** 2 + exp(-uB) * cos(a) ** 2
    b = ang2 + atan(exp(-uB) * cot(a))
    GB2 = exp(uG) * sin(b) ** 2 + exp(-uG) * cos(b) ** 2
    return By2 * GB2


D = mpf(100)
s, b = 22020 * D, 1000 * D
lo, hi, dmax = mpf(10) ** 9, mpf(0), mpf(-10) ** 9
for trial in range(60):
    N = mpf(random.uniform(30000, 60000)) * D
    uG = N - s - 5 * D + mpf(random.choice([-0.5, 0.5])) * D
    uB = 22 * b + mpf(random.choice([-10.0, 44.0]))
    ang2 = random.choice([-1, 1]) * exp(-D / 10)
    ang3 = random.choice([-1, 1]) * exp(-D / 10)
    yp = mpf(random.uniform(-1, 1)) * 10 * exp(-20 * D)
    T = T_of(uG, uB, ang2, ang3 + yp)
    h = exp(-30 * D)
    der = (T_of(uG, uB, ang2, ang3 + yp + h) - T_of(uG, uB, ang2, ang3 + yp - h)) / (2 * h)
    v = (N - log(T)) / D
    lo, hi = min(lo, v), max(hi, v)
    dmax = max(dmax, log(abs(der) / T) / D)
print("log(e^N Theta')/D in [%s, %s] (claim: [24, 27])" % (mp.nstr(lo, 8), mp.nstr(hi, 8)))
print("max log(|(1/Theta')'| Theta')/D = %s (claim: <= 0.2 + O(1/D))" % mp.nstr(dmax, 8))
