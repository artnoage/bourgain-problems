# |cal A| <= pi for the weight of Lemma 3.1 on a union of intervals, 50 digits, points close to the real axis included.
import random
from mpmath import mp, mpf, mpc, log, exp, pi, nstr
mp.dps = 50
random.seed(7)
iv = [(mpf('-0.9'), mpf('-0.35')), (mpf('-0.3'), mpf('0.1')), (mpf('0.17'), mpf('0.8'))]


def cA(ze):
    H = sum(log((a1-ze)/(a0-ze)) for a0, a1 in iv)/(pi*1j)
    W = exp(1j*pi*H/2)
    return pi*(W-1)/(W+1)


m = mpf(0)
for _ in range(20000):
    ze = mpc(mpf(random.uniform(-1.5, 1.5)), mpf(10)**(-mpf(random.uniform(-1, 30))))
    m = max(m, abs(cA(ze)))
print('20000 points: pi - max|A| =', nstr(pi-m, 5))
