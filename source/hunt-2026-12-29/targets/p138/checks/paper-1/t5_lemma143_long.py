# Lemma 14.3 with log c up to 1e8, everything computed in logarithms.
# worst value of [ (L(log n)-L(log c))/2 - (M0/8) sum log<o_i> ] / r   for L'(t)=C(1+t)^al,
# o_i = c^frac (i=1..m), n = c + m o, r = m+2.  Bounded <=> a constant C(C_*,al) exists.
import math

def Ldiff(C, al, t, d):
    # L(t+d)-L(t) for L'(t)=C(1+t)^al, stable for small d
    a = 1 + al
    x = (1 + t)
    if d / x < 1e-6:
        return C * x**al * d * (1 + al * d / (2 * x))
    return C * ((x + d)**a - x**a) / a

def check(M0, C, al, tmax):
    worst, arg = -1e300, None
    t = 0.25
    while t <= tmax:
        for m in range(1, 7):
            for i in range(0, 201):
                fr = i / 200
                lo = fr * t
                d = math.log1p(m * math.exp(lo - t))
                val = (0.5 * Ldiff(C, al, t, d) - (M0 / 8) * m * lo) / (m + 2)
                if val > worst:
                    worst, arg = val, (t, m, fr)
        t *= 1.05
    return worst, arg

for al in (0.0, 0.5, 0.8, 0.9, 1.0):
    for M0, C in ((10, 10), (10, 40)):
        for tmax in (1e2, 1e4, 1e6, 1e8):
            w, a = check(M0, C, al, tmax)
            print("al=%.1f M0=%d C=%d log c<=%.0e: worst %.4g at log c=%.4g, r=%d, frac=%.3f" % (al, M0, C, tmax, w, a[0], a[1] + 2, a[2]))
