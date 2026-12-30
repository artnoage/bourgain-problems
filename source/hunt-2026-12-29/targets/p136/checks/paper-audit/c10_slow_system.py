# Independent check of (5.3), (5.8), (5.9), (6.3), (6.4): the equations i w' = dH/d(conj w) for
# H = Lambda + Z_4 + P (one term (B,m) of P) are differentiated numerically in the variables w,
# with 80 digits, and are compared with the slow system in (J, phi) and with the reduced system in (p, x).
# The parameters are toy values (B, m, eps); the identities are algebraic and hold for all values.
# Evidence only; the identities are also derived by hand in the report.
import random
from mpmath import mp, mpf, mpc, matrix, sqrt, exp, sin, cos, pi, lu_solve, re, im, arg

mp.dps = 80
random.seed(1)

def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def run(B, m, eps, lam):
    cube = [-1, 3, -3, 1]                                  # (z-1)^3
    lock = polymul(cube, [-1, 0, 0, 0, 0, B])              # (z-1)^3 (B z^5 - 1)
    npos = 5 * m + 5
    nstar = m + 2 * B + 1
    modes = [1, 3, 5, 7] + [2 * i + 2 for i in range(npos)] + [nstar]
    idx = {n: i for i, n in enumerate(modes)}
    assert len(idx) == len(modes) == 5 * m + 10

    def chainvec(coeffs, shift):
        v = [0] * len(modes)
        for s, c in enumerate(coeffs):
            v[idx[2 * (s + shift) + 2]] += c
        return v

    kP = [0] * len(modes)
    for n, c in ((1, -1), (3, 3), (5, -3), (7, 1)):
        kP[idx[n]] = c
    ks = [chainvec(lock, i) for i in range(5 * m - 3)]
    Ys = [chainvec(cube, 5 * m), chainvec(cube, 5 * m + 1)]
    for k in ks + Ys + [kP]:
        assert sum(k) == 0 and sum(c * n for c, n in zip(k, modes)) == 0
        assert sum(c * n * n for c, n in zip(k, modes)) == 0
    b = mpf(B) ** (-50 * B * m)
    # b is extremely small; for a meaningful test of the coupling term it is replaced by 1/7
    b = mpf(1) / 7

    def mono(w, k):
        z = mpc(1)
        for c, wn in zip(k, w):
            if c > 0:
                z *= wn.conjugate() ** c
            elif c < 0:
                z *= wn ** (-c)
        return z

    def Pfun(w):
        zP = mono(w, kP)
        W = im(zP) ** 2 * (1 + b * sum(re(mono(w, Y) ** 2) for Y in Ys))
        W += sum(im(mono(w, k)) ** 2 for k in ks)
        return lam * abs(w[idx[nstar]]) ** 2 * W

    J0 = [mpf(1)] * 4 + [mpf(B) ** (-(i // 5)) for i in range(npos)] + [mpf(B) ** (-mpf(nstar) / 10)]
    J = [j * (1 + mpf(random.uniform(-0.2, 0.2))) for j in J0]
    th = [mpf(random.uniform(0, 6.28)) for _ in modes]
    w = [eps * sqrt(j) * exp(-1j * t) for j, t in zip(J, th)]

    h = mpf(10) ** (-25)
    def grad_conj(f, w):
        g = []
        for i in range(len(w)):
            wp = list(w); wm = list(w)
            wp[i] = w[i] + h; wm[i] = w[i] - h
            dx = (f(wp) - f(wm)) / (2 * h)
            wp[i] = w[i] + 1j * h; wm[i] = w[i] - 1j * h
            dy = (f(wp) - f(wm)) / (2 * h)
            g.append((dx + 1j * dy) / 2)
        return g

    M = sum(abs(x) ** 2 for x in w)
    gP = grad_conj(Pfun, w)
    wdot = [-1j * ((n * n + 2 * lam * M - lam * abs(x) ** 2) * x + g) for n, x, g in zip(modes, w, gP)]
    # sigma = -lam eps^2 t
    dJ = [2 * re(x.conjugate() * xd) / eps ** 2 / (-lam * eps ** 2) for x, xd in zip(w, wdot)]
    thdot = [-im(xd / x) for x, xd in zip(w, wdot)]
    dphi = [td / (-lam * eps ** 2) + (n * n + 2 * lam * M) / (lam * eps ** 2) for td, n in zip(thdot, modes)]

    # (5.9): W(J, phi) and its derivatives by hand
    def powJ(J, k):
        z = mpf(1)
        for c, j in zip(k, J):
            if c:
                z *= j ** abs(c)
        return z
    dot = lambda k, x: sum(c * y for c, y in zip(k, x) if c)
    s = idx[nstar]
    e14 = eps ** 14
    eL = eps ** (16 * B + 14)
    def Wfun(J, ph):
        val = J[s] * e14 * powJ(J, kP) * sin(dot(kP, ph)) ** 2 * (1 + b * eps ** 16 * sum(powJ(J, Y) * cos(2 * dot(Y, ph)) for Y in Ys))
        val += J[s] * eL * sum(powJ(J, k) * sin(dot(k, ph)) ** 2 for k in ks)
        return val
    ph = list(th)          # sigma = 0: phi = theta
    dWJ, dWp = [], []
    for i in range(len(modes)):
        Jp = list(J); Jm = list(J); Jp[i] += h; Jm[i] -= h
        dWJ.append((Wfun(Jp, ph) - Wfun(Jm, ph)) / (2 * h))
        pp = list(ph); pm = list(ph); pp[i] += h; pm[i] -= h
        dWp.append((Wfun(J, pp) - Wfun(J, pm)) / (2 * h))
    scale = e14
    err1 = max(abs(a - q) for a, q in zip(dJ, dWp)) / scale
    err2 = max(abs(a - (j - q)) for a, j, q in zip(dphi, J, dWJ)) / scale
    # invariance: dJ/dsigma lies in the span of the vectors k (orthogonal to Q + {y^: y in T}), so in H
    N = len(modes)
    orth = []
    chain = range(npos)
    for deg in range(3):
        v = [mpf(0)] * N
        for i in chain:
            v[idx[2 * i + 2]] = mpf(i) ** deg
        orth.append(v)
        v = [mpf(0)] * N
        for i in chain:
            v[idx[2 * i + 2]] = mpf(B) ** (-(i // 5)) * mpf(i % 5) ** deg
        orth.append(v)
    err3 = max(abs(dot(v, dJ)) for v in orth) / scale
    print("B=%d m=%d eps=%s lam=%s: |dJ/dsigma - dW/dphi|/eps^14 = %s, |dphi/dsigma - (J - dW/dJ)|/eps^14 = %s, component of dJ/dsigma outside H: %s"
          % (B, m, mp.nstr(eps, 3), mp.nstr(lam, 3), mp.nstr(err1, 3), mp.nstr(err2, 3), mp.nstr(err3, 3)))
    assert err1 < mpf(10) ** (-20) and err2 < mpf(10) ** (-20) and err3 < mpf(10) ** (-20)

run(2, 4, mpf("0.7"), mpf(1))
run(2, 4, mpf("0.8"), mpf(-2))
run(3, 4, mpf("0.9"), mpf("0.5"))
run(2, 8, mpf("1.1"), mpf(-1))      # m has to be even: otherwise the switch frequency m+2B+1 is even and collides with the chain
print("finished")
