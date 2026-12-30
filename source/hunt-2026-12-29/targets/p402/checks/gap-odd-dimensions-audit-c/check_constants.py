"""Exact rational test of the system of exponents of 3.1 (all inequalities that Sections 3-7 use).
The numbers which come from existence statements (k_A, eps5A, epsA, k_B, eps5B, eps6B, beta') are drawn at random.
Every inequality is written as  value > 0  (an inequality between powers of T, M or curly M; constants C are absorbed
because T is large).  This is a test of the arithmetic, not a proof."""
from fractions import Fraction as F
import random
import math

random.seed(402)


def rnd(lo, hi):
    """random rational in (lo,hi), log-uniform"""
    x = math.exp(random.uniform(math.log(lo), math.log(hi)))
    return F(x).limit_denominator(10 ** 14)


def system(p, beta, kA, e5A, eA, kB, e5B, e6B, bp, verbose=False):
    d = 2 * p + 1
    a2 = F(1, 64 * (d + 3))
    k1 = a2 * beta / 2 ** (d + 3)
    e1 = min(eA, e5A, F(1)) / (400 * d)
    eh = e1 / 100
    c3, c5 = e1 / 8, e1 / 32
    e2 = 6 * eh + c3 + 2 * c5
    w1 = e1 * beta / (2000 * d * (kA + 2))
    om = min(eh * w1 / 40, k1 * eh / 256)
    # q, b1
    bound = min(e5B / 4, om) / 2
    q = 1 + max(0, math.ceil(math.log(float((1 - e1) / bound)) / math.log(1.25)) - 1)
    while (1 - e1) * F(4, 5) ** (q - 1) > bound:
        q += 1
    b = (1 - e1) * F(4, 5) ** (q - 1)
    b1 = b
    kap = F(1, 100 * (kA + kB + 2))
    inv = F(1, 1000) * e1 * beta * kap * b1 * min(e5B, om) / (d * (kB + 2))
    N0 = math.ceil(1 / inv)
    N0 += (-N0) % kap.denominator          # K = kappa N0 integer
    K = kap * N0
    eg = min(e5B, om) / 4
    ineq = {
        # Section 3
        "eps''<eps'/2": e1 / 2 - e2,
        "c3-4eh-c5>eps'/20": c3 - 4 * eh - c5 - e1 / 20,
        "eps''>c3+c5": e2 - c3 - c5,
        "(N1) list: beta/10>2 om1": beta / 10 - 2 * w1,
        "(N2) list: eps' beta/4>2 om1": e1 * beta / 4 - 2 * w1,
        "(N2) 2/K<=b1 eps'/16": b1 * e1 / 16 - 2 / K,
        "(N2) 3eps'beta/16-2om1>=eps'beta/8": 3 * e1 * beta / 16 - 2 * w1 - e1 * beta / 8,
        # Section 4
        "(4.2) L: eh*beta>4 om": eh * beta - 4 * om,
        "(4.2) N: eh om1/2-b1>4 om": eh * w1 / 2 - b1 - 4 * om,
        "Step1: (c3-4eh-c5)beta>=om1/2": (c3 - 4 * eh - c5) * beta - w1 / 2,
        "Step1: c5 beta>=om1/2": c5 * beta - w1 / 2,
        "Step1: total 4om-om1/4<=-om1/5": -w1 / 5 - 4 * om + w1 / 4,
        "Step1: beta<=... c3>4eh (b)": c3 - 4 * eh,
        "Step2: (1/2-eps'')beta>om1": (F(1, 2) - e2) * beta - w1,
        "Step2: beta/8>om1": beta / 8 - w1,
        "Step2: 4om+om1+(d+2)/K-beta/4<=-om1/5": -w1 / 5 - 4 * om - w1 - F(d + 2) / K + beta / 4,
        "Step3: 2/K<1/20": F(1, 20) - F(2) / K,
        "Step3: 2om<=om1/2": w1 / 2 - 2 * om,
        # Section 5
        "splitting (24k_B+3)kappa<1": 1 - (24 * kB + 3) * kap,
        "Prop 8: om<=k1 eh/256": k1 * eh / 256 - om,
        "Prop 8: eh<=1/4": F(1, 4) - eh,
        "(2.3) left: eg+b1<eps5B": e5B - eg - b1,
        "(2.3) right: eg<eps5B": e5B - eg,
        "(2.3) right: om1/2<=beta": beta - w1 / 2,
        "(4.1): om+eg<=2 om": om - eg,
        "L' in H_w: (1-eps')om1>=om1/2": (1 - e1) * w1 - w1 / 2,
        "L' in H_w: eps''<eps'": e1 - e2,
        "end of 5.4: om1/10>6 om": w1 / 10 - 6 * om,
        # Section 6
        "Case 1: K'eps'>=1": math.ceil(2 * b1 * K) * e1 - 1,
        "Case 1: K'<=2K": 2 * K - math.ceil(2 * b1 * K),
        "(6.2) third: (1-e)(1-e/2)/2>=1/3": (1 - e1) * (1 - e1 / 2) / 2 - F(1, 3),
        "(6.2) last: 2/K<=b1 eps'/2": b1 * e1 / 2 - F(2) / K,
        "a_k long: 1-2kappa(12k_A+1)>=1/2": F(1, 2) - 2 * kap * (12 * kA + 1),
        "a_k>=12K": F(1, 2) - 12 * kap,
        "lists: om1(k_A+2)/2<=eps'/100": e1 / 100 - w1 * (kA + 2) / 2,
        "cells: eps5A/4-2d eps'>eps'/2": e5A / 4 - 2 * d * e1 - e1 / 2,
        "epsA/4>eps'/2": eA / 4 - e1 / 2,
        "end of 6.5": -e1 / 4 - e1 / 100 + e1 / 2,
        # Section 7
        "1-4kappa>=1/N0": 1 - 4 * kap - F(1, N0),
        "1-kappa>=1/N0": 1 - kap - F(1, N0),
        "i2<=2N0-1": K - 1,
        "blocks m>=2K+2": N0 - 2 * K - 2 * K - 2,
    }
    es = min(kap * b1 * w1 / 2, kap * b1 * e1 * beta / 8, 2 * kap * b1 * e1 / 4,
             kap * min(F(5), eg, e6B / 4, (w1 / 5 - 6 * om) * bp / 4)) / 2
    eps = min(es, F(1, N0)) / 6
    ineq["end: 5eps<min(eps*,1/N0)"] = min(es, F(1, N0)) - 5 * eps
    if verbose:
        print("d=%d p=%d beta=%s: kappa1=%.3e eps'=%.3e eh=%.3e om1=%.3e om=%.3e eps''/eps'=%.4f b1=%.3e q=%d kappa=%.3e "
              "N0=%.3e K=%.3e eps*=%.3e eps=%.3e" % (d, p, beta, k1, e1, eh, w1, om, float(e2 / e1), b1, q, kap,
                                                 N0, K, es, eps))
    return ineq


if __name__ == "__main__":
    worst = {}
    n = 2000
    for t in range(n):
        p = random.choice([2, 2, 3, 4, 5, 8])
        par = dict(p=p, beta=rnd(1e-6, 0.999), kA=random.choice([3, 5, 21, 301, 10 ** 5]), e5A=rnd(1e-8, .9),
                   eA=rnd(1e-8, .9), kB=random.choice([1, 7, 1001, 10 ** 6]), e5B=rnd(1e-10, .9), e6B=rnd(1e-10, .9),
                   bp=rnd(1e-8, .9))
        for k, v in system(**par).items():
            if v < 0:
                print("VIOLATED", k, par)
                raise SystemExit
            worst[k] = min(worst.get(k, F(10 ** 9)), v)
    print("%d random parameter sets, %d inequalities each: all satisfied" % (n, len(worst)))
    print("inequalities that hold with equality in some test:", [k for k, v in worst.items() if v == 0])
    system(2, F(1, 9), 21, F(1, 100), F(1, 100), 101, F(1, 1000), F(1, 1000), F(1, 10), verbose=True)
