#!/usr/bin/env python3
"""Numerical test of (4.1), (4.7) and of Step 2 (3)-(5) of Section 5 for single random paths.

N_0 = 7, K = 1, n = 7 N_0 = 49, k_0 = N_0 + 1 = 8, m = 57, T = r^(-7), s = sigma + i (T + 0.3).
Letters: random p, q in the unit ball of R^d, lambda = r * U, U in [4/5, 5/4], random O in O(d)
(reflections included), with 0.8 <= |p_{i+1} - q_i| <= 1.3.  THE SAME p, q, O, U, y- and x-directions are used
for all r; only r changes.  So if the claim is right, max |LHS/RHS - 1| / r must stabilise for r -> 0.

LHS = |(jg)'(z)|^s, computed ONLY from the chain rule along the orbit of z (no formula of the paper).
RHS = lam_j^s |l'(y')|^(-s) lam_m^s lam_R^s |p_R-q_m|^(-2s) |y'-p_m|^(-2s)
      * exp(2 i T lam_m <J(y'-p_m), O_m J(x-q_m)>) * |z-q_{R0}|^(-2s)
with y random, |y-q_j| <= 2 r^{k0}; y' = l^{-1}(y); x random, |x-p_R| <= 2 r^{n-v}; R0 = last 3 N_0 letters.
The text claims LHS / RHS = 1 + O(r).  Reported: max |LHS/RHS - 1| / r over all windows, for several r.
Controls: the same quotient without the phase, and with the opposite sign of the phase; reported is the
fraction of the windows for which |quotient - 1| > 1/10.
"""
import random
import sys
from mpmath import mp, mpf, mpc, matrix, sqrt, log, exp, eye, inverse, norm

mp.dps = 700
random.seed(7)
N0, K = 7, 1
n, k0 = 7 * N0, N0 + 1
m = k0 + n


def rnd(lo, hi):
    return mpf(lo) + (mpf(hi) - mpf(lo)) * mpf(random.getrandbits(200)) / mpf(2) ** 200


def ball(d, rad=1):
    while True:
        v = matrix([rnd(-1, 1) for _ in range(d)])
        if nn(v) <= 1:
            return v * rad


def dot(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))


def nn(a):
    return sqrt(dot(a, a))


def J(v):
    return v / dot(v, v)


def refl(v):
    d = len(v)
    return eye(d) - 2 * (v * v.T) / dot(v, v)


def orth(d):
    A = matrix(d, d)
    for i in range(d):
        for j in range(i):
            t = rnd(-2, 2)
            A[i, j], A[j, i] = t, -t
    O = (eye(d) - A) * inverse(eye(d) + A)
    if random.random() < .5:
        for j in range(d):
            O[0, j] = -O[0, j]
    return O


class M:
    def __init__(s, p, q, lam, O):
        s.p, s.q, s.lam, s.O = p, q, lam, O

    def __call__(s, x):
        return s.p + s.lam * (s.O * J(x - s.q))

    def cf(s, x):
        w = x - s.q
        return s.lam / dot(w, w)

    def inv(s):
        return M(s.q, s.p, s.lam, s.O.T)


def prod(a, b):
    """Lemma 2.1"""
    e = b.p - a.q
    return M(a(b.p), b.inv()(a.q), a.lam * b.lam / dot(e, e), a.O * refl(e) * b.O)


def word(ls):
    g = ls[0]
    for h in ls[1:]:
        g = prod(g, h)
    return g


def ext(v, h=0):
    """point of Z = R^d x [0,oo)"""
    return matrix(list(v) + [h])


def extM(g):
    d = len(g.p)
    O = matrix(d + 1, d + 1)
    for i in range(d):
        for j in range(d):
            O[i, j] = g.O[i, j]
    O[d, d] = 1
    return M(ext(g.p), ext(g.q), g.lam, O)


def chain(d):
    ls = []
    while len(ls) < m:
        g = M(ball(d), ball(d), rnd("0.8", "1.25"), orth(d))
        if ls and not mpf("0.8") <= nn(g.p - ls[-1].q) <= mpf("1.3"):
            continue
        ls.append(g)
    return ls


def main():
    for d in (1, 2, 3, 5):
        geo = chain(d)
        while True:
            z0 = ball(d, 3)
            if nn(z0 - geo[-1].q) >= 1:
                break
        z = ext(z0, rnd(0, 1))
        sigma = rnd("0.2", "1.5")
        by, bx = ball(d), ball(d)
        for r10 in (2, 3, 4, 5, 6):
            r = mpf(10) ** (-r10)
            T = r ** (-N0)
            s = mpc(sigma, T + mpf("0.3"))
            ls = [M(g.p, g.q, r * g.lam, g.O) for g in geo]
            L = mpf(0)
            pt = z
            for g in reversed(ls):
                ge = extM(g)
                L += log(ge.cf(pt))
                pt = ge(pt)
            jl, el = ls[:k0], ls[k0:]
            j, g = word(jl), word(el)
            jg = prod(j, g)
            # (4.1) for all prefixes and suffixes of the word e
            c41 = mpf(0)
            for a in range(1, n + 1):
                pre, suf = word(el[:a]), word(el[-a:])
                c41 = max(c41, nn(pre.p - g.p) / r ** a, nn(suf.q - g.q) / r ** a)
            chk = abs(log(jg.lam) - 2 * log(nn(z - ext(jg.q))) - L)
            assert chk < mpf(10) ** (-300), chk
            y = j.q + by * 2 * r ** k0
            R0 = word(el[4 * N0:])
            mx, bad0, bad1, mxyi, nwin = mpf(0), 0, 0, mpf(0), 0
            for Kp in (1, 2, 3):
                for u in range(1, 4 * N0 - (N0 - Kp) + 1):
                    v = u + N0 - Kp
                    assert 1 <= u < v <= 4 * N0
                    l, mm, R = word(el[:u]), word(el[u:v]), word(el[v:])
                    yp = l.inv()(y)
                    mxyi = max(mxyi, nn(yp - l.q) / r ** u)      # (4.7), first part
                    # (4.7), second part, is an identity
                    assert abs(l.cf(yp) * l.lam / dot(y - l.p, y - l.p) - 1) < mpf(10) ** (-150)
                    x = R.p + bx * 2 * r ** (n - v)
                    logabs = (log(j.lam) - log(l.cf(yp)) + log(mm.lam) + log(R.lam)
                              - 2 * log(nn(R.p - mm.q)) - 2 * log(nn(yp - mm.p))
                              - 2 * log(nn(z - ext(R0.q))))
                    ph = 2 * T * mm.lam * dot(J(yp - mm.p), mm.O * J(x - mm.q))
                    base = s * (L - logabs)
                    mx = max(mx, abs(exp(base - mpc(0, ph)) - 1) / r)
                    bad0 += abs(exp(base) - 1) > mpf("0.1")
                    bad1 += abs(exp(base + mpc(0, ph)) - 1) > mpf("0.1")
                    nwin += 1
            print(f"d={d} r=1e-{r10} windows={nwin}: max|LHS/RHS-1|/r = {mp.nstr(mx, 8)}   "
                  f"[controls: no phase fails for {bad0}/{nwin}, wrong sign for {bad1}/{nwin}]   "
                  f"(4.1): {mp.nstr(c41, 6)}  (4.7): {mp.nstr(mxyi, 6)}", flush=True)


main()
