#!/usr/bin/env python3
"""
Referee's containment test of the error bounds (Lemmas 3, 4, 5) as programmed.
Single steps of both programs are run with a very low order (N, K small, so that the bounds matter) for random m, position,
step and data, and compared with the result of the same step with high order (reference; its own bound is negligible).
The same test is repeated with weakened bounds, to see that the test would notice an error of the bounds.
"""
import random
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx

random.seed(20261230)
SA, SI = open("copies/verify_vortex_arb.py").read(), open("copies/verify_vortex_int.py").read()


def load(src, *reps):
    for a, b in reps:
        assert src.count(a) == 1, a
        src = src.replace(a, b)
    ns = {"__name__": "x", "__file__": "x.py"}
    exec(compile(src, "x.py", "exec"), ns)
    return ns


def rq(lo, hi, den=4096):
    return fmpq(random.randint(int(lo*den), int(hi*den)), den)


def test_arb(name, trials, *reps):
    ref = load(SA)
    ref["N"] = 160
    bad = [0, 0, 0]
    worst = [0.0]*3
    big = lambda x: float(x.abs_upper())
    for _ in range(trials):
        m, N = random.randint(0, 4), random.randint(4, 12)
        low = load(SA, *reps)
        low["N"] = N
        # ---- Lemma 4
        rho = arb(rq(0.125, 30))
        width = random.choice([0, fmpq(1, 10**6)])
        u, v = arb(rq(-2, 2), width), arb(rq(-2, 2), width)
        C, q = low["majorant"](m, rho, u, v)
        h = arb(fmpq(random.randint(100, 900), 1024))/q                                  # x between 0.1 and 0.9
        h = h.mid()
        L = low["taylor_step"](m, rho, h, u, v, C, q)
        u0, v0 = u.mid()+random.choice([-1, 0, 1])*u.rad(), v.mid()+random.choice([-1, 0, 1])*v.rad()
        # reference: 8 small steps from an exact point of the data
        r, a, b, M, k = rho, u0, v0, arb(0), 8
        fail = False
        for i in range(k):
            Cr, qr = ref["majorant"](m, r, a, b)
            a, b, dM, _, _ = ref["taylor_step"](m, r, h/k, a, b, Cr, qr)
            r, M = r+h/k, M+dM
            fail |= not (L[3].overlaps(a) and L[4].overlaps(b))
        fail |= not (L[0].overlaps(a) and L[1].overlaps(b) and L[2].overlaps(M))
        assert max(big(a-a.mid()), big(b-b.mid()), big(M-M.mid())) < 1e-15
        bad[0] += fail
        if width == 0:
            worst[0] = max(worst[0], big(a-L[0].mid())/float(L[0].rad()), big(b-L[1].mid())/float(L[1].rad()), big(M-L[2].mid())/float(L[2].rad()))
        # ---- Lemma 3
        low["H0"] = ref["H0"] = rq(0.2, 0.55)
        al = arb(rq(0.1, 2.3))
        try:
            A, B = low["first_step"](m, al), ref["first_step"](m, al)
        except AssertionError:                                                           # x >= 1/2
            continue
        bad[1] += not all(p.overlaps(w) for p, w in zip(A, B))
        worst[1] = max([worst[1]]+[big(w-p.mid())/float(p.rad()) for p, w in zip(A, B)])
    print(f"arb  {name:42s} {trials} trials: Lemma 4 violated {bad[0]}, Lemma 3 violated {bad[1]};  largest |error|/radius: {worst[0]:.3f}, {worst[1]:.3f}", flush=True)


def test_int(name, trials, *reps):
    ref = load(SI)
    ONE = ref["ONE"]
    bad, done, worst = 0, 0, 0.0
    while done < trials:
        low = load(SI, *reps)
        K = low["K"] = random.randint(3, 9)
        m, j = random.randint(0, 4), random.randint(1, 4)
        s = random.choice([0, 1, 2, random.randint(3, 12*2**j)])
        r = (s+1)/2**j
        scale = min(1.0, r**-m)
        c0 = int(random.uniform(-2, 2)*scale*2**60)*ONE//2**60
        c1 = 0 if s == 0 else int(random.uniform(-1, 1)*scale*2**60)*ONE//2**60//2**j
        e0 = random.choice([0, ONE//10**8])
        e1 = 0 if s == 0 else random.choice([0, ONE//10**8])
        try:
            L = low["one_step"](m, s, j, c0, c1, e0, e1)
        except AssertionError:                                                           # a priori bound not satisfied: no claim
            continue
        done += 1
        x0, x1 = c0+random.choice([-1, 0, 1])*e0, c1+random.choice([-1, 0, 1])*e1
        # reference: 4 steps of size h/4 with K = 80, exact data
        a, b, ea, eb, lo, hi = x0, x1//4, 0, 0 if s == 0 else 1, 0, 0
        fail = False
        for i in range(4):
            fail |= not (a+ea >= L[4] and 4*s*(m*a)+0 <= 4*s*(m*a))                      # v >= v_low at grid points
            fail |= not (m*a+(4*s+i)*b-m*ea-(4*s+i)*eb <= L[5])                          # m v + x v' <= slope_high
            a, b, ea, eb, _, _, p, q = ref["one_step"](m, 4*s+i, j+2, a, b, ea, eb)
            lo, hi = lo+p, hi+q
        assert max(ea, eb) < ONE//10**30
        fail |= not (a+ea >= L[4] and m*a+(4*s+4)*b-m*ea-(4*s+4)*eb <= L[5])
        d0, d1 = abs(a-L[0]), abs(4*b-L[1])
        fail |= d0 > L[2]+ea or d1 > L[3]+4*eb or hi < L[6] or lo > L[7]
        bad += fail
        worst = max(worst, float(Fr(d0, L[2]+1)), float(Fr(d1, L[3]+1)))
    print(f"int  {name:42s} {trials} trials: Lemma 5 violated {bad};  largest |error|/bound: {worst:.3f}", flush=True)


if __name__ == "__main__":
    test_arb("as programmed", 150)
    test_arb("remainders divided by 50", 40, ("def pm(x):\n", "def pm(x):\n    x = x/50\n"))
    test_int("as programmed", 200)
    test_int("defect d divided by 5", 60, ("S*max(s, 1))\n", "S*max(s, 1))//5\n"))
    test_int("factor (s/(s+1))^(2m+1) -> squared", 200, ("ceil_div(s**(2*m+1)*e1, (s+1)**(2*m+1))", "ceil_div(s**(4*m+2)*e1, (s+1)**(4*m+2))"))
