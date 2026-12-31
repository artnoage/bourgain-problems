"""Numerical tests with dim(H^2 - theta H^2) = infinity (floating point, not a proof).

theta = z S, S(z) = exp((z+1)/(z-1)).  With z = (x-i)/(x+i), x real:
S = exp(ix), dm = dx/(pi(1+x^2)), arg theta = x + 2 atan2(-1,x), and the image of
w dm under theta has density sum_n 2 w(x_n)/(x_n^2+3) over theta(x_n) = tau.

1. g = S_{1/2} G, G = reproducing kernel of K_{z S_{1/2}} (outer), so F = S_{1/2} is a
   singular inner function (no zeros at all).
2. F = 1 and w = |1 + (x-i)p(x)|^2, p^(t) = log(1/t) on (0,1): w grows like (log x)^2,
   so w is unbounded.  (The outer part of an element of K_theta is again in K_theta.)
3. Random Blaschke products of degree 3..5 with complex zeros.
"""
import numpy as np

EUL = 0.5772156649015329
NT = 64
T = 2 * np.pi * np.arange(NT) / NT


def fibre(t, n):
    y = t + 2 * np.pi * n
    x = np.where(y > -np.pi, y + 1.0, y + 2 * np.pi)
    for _ in range(60):
        f = x + 2 * np.arctan2(-1.0, x) - y
        x = x - f * (1 + x * x) / (x * x + 3)
    assert np.max(np.abs(x + 2 * np.arctan2(-1.0, x) - y) / (1 + np.abs(y))) < 1e-12
    return x


def zx(x):
    return (x - 1j) / (x + 1j)


def limits(vals, Ns, logs):
    """Remove the tail (A L^2 + B L + C)/N (or C/N) from the partial sums."""
    Ns = np.array(Ns, float)
    L = np.log(Ns)
    cols = [np.ones_like(Ns)] + [L**k / Ns for k in range(logs + 1)]
    A = np.stack(cols, axis=1)
    return np.linalg.lstsq(A, np.array(vals), rcond=None)[0][0]


def push(fw_list, logs, Ns=(12500, 25000, 50000, 100000)):
    """fibre sums of each f*w, as functions of tau on the grid"""
    out = np.zeros((len(fw_list), NT), complex)
    nmax = max(Ns)
    n = np.arange(-nmax, nmax)
    for k, t in enumerate(T):
        x = fibre(t, n)
        ker = 2 / (x * x + 3)
        for i, fw in enumerate(fw_list):
            s = fw(x) * ker
            vals = [s[nmax - N:nmax + N].sum() for N in Ns]
            out[i, k] = limits(vals, Ns, logs)
    return out


def neg(j):
    c = np.fft.fft(j) / NT  # c[k] = k-th Fourier coefficient
    return np.max(np.abs(c[NT // 2:])), np.max(np.abs(c[:NT // 2]))


tests = {
    "h=1": lambda x: np.ones_like(x) + 0j,
    "h=z": lambda x: zx(x),
    "h=z^3": lambda x: zx(x) ** 3,
    "h=1/(1-mu z)": lambda x: 1 / (1 - (0.3 + 0.4j) * zx(x)),
    "h=S^(1/3)": lambda x: np.exp(1j * x / 3),
}


def case1():
    lam = 0.35 - 0.5j
    S = lambda z, s: np.exp(s * (z + 1) / (z - 1))
    c = np.conj(lam * S(lam, 0.5))
    G = lambda x: (1 - c * zx(x) * np.exp(0.5j * x)) / (1 - np.conj(lam) * zx(x))
    nrm = (1 - abs(c) ** 2) / (1 - abs(lam) ** 2)
    w = lambda x: np.abs(G(x)) ** 2
    F = lambda x: np.exp(0.5j * x)
    fs = [w] + [lambda x, h=h: np.conj(F(x)) * h(x) * w(x) for h in tests.values()]
    # negative control: F = S_{0.8} is not the inner factor of g
    fs += [lambda x: np.exp(-0.8j * x) * w(x)]
    out = push(fs, 0)
    print("case 1: F = S_1/2 singular; density/||G||^2 deviates from 1 by %.1e" % np.max(np.abs(out[0] / nrm - 1)))
    for name, j in zip(tests, out[1:]):
        print("   %-13s negative coefficients of j: %.1e   (others up to %.2f)" % (name, *neg(j / nrm)))
    print("   control (wrong F): %.1e" % neg(out[-1] / nrm)[0])


def Eint(x):
    """int_0^x (e^{iu}-1)/u du"""
    a = np.abs(x)
    r = np.empty_like(a, complex)
    big = a > 40
    b = a[big]
    s, term = np.zeros_like(b, complex), np.ones_like(b, complex)
    for k in range(1, 25):
        s += term
        term = term * k / (1j * b)
    r[big] = -EUL - np.log(b) + 1j * np.pi / 2 + np.exp(1j * b) / (1j * b) * s
    q, wq = np.polynomial.legendre.leggauss(120)
    q, wq = (q + 1) / 2, wq / 2
    sm = a[~big]
    r[~big] = ((np.exp(1j * np.outer(sm, q)) - 1) / q) @ wq
    return np.where(x < 0, np.conj(r), r)


def case2():
    G0 = lambda x: 1 + (x - 1j) * Eint(x) / (1j * x)
    w = lambda x: np.abs(G0(x)) ** 2
    print("case 2: F = 1, w unbounded: w at x = 1e1, 1e3, 1e5:", np.round(w(np.array([1e1, 1e3, 1e5])), 1))
    fs = [w] + [lambda x, h=h: h(x) * w(x) for h in tests.values()]
    out = push(fs, 2)
    M = np.mean(out[0]).real
    print("   density/M deviates from 1 by %.1e" % np.max(np.abs(out[0] / M - 1)))
    for name, j in zip(tests, out[1:]):
        print("   %-13s negative coefficients of q_h: %.1e   (others up to %.2f)" % (name, *neg(j / M)))
    # control: S_{1.3}-type weight is not |g|^2 with g in K_theta
    bad = lambda x: np.abs(1 + 0.5 * np.exp(1.3j * x)) ** 2
    o = push([bad], 0)[0]
    print("   control (g not in K_theta): density deviates by %.1e" % np.max(np.abs(o / np.mean(o) - 1)))


def case3(rng):
    worst, ctl = 0, np.inf
    for _ in range(60):
        d = rng.integers(3, 6)
        a = np.concatenate([[0], rng.uniform(0, 0.8, d - 1) * np.exp(2j * np.pi * rng.uniform(0, 1, d - 1))])
        if rng.uniform() < 0.3:
            a[1] = 0  # theta with a multiple zero at 0
        p = np.poly(a)
        q = np.conj(p)[::-1]
        c = rng.normal(size=d) + 1j * rng.normal(size=d)
        if rng.uniform() < 0.3:
            c[-1] = 0  # g(0) = 0, so F(0) = 0
        rts = np.roots(np.trim_zeros(c, "f")) if d > 1 else []
        ins = [r for r in rts if abs(r) < 1]
        den = np.poly1d(q)
        g = lambda z: np.polyval(c, z) / den(z)
        F = lambda z: np.prod([(z - r) / (1 - np.conj(r) * z) for r in ins], axis=0) if ins else np.ones_like(z)
        absd = lambda z: 1 + sum((1 - abs(b) ** 2) / abs(1 - np.conj(b) * z) ** 2 for b in a[1:])
        n = 256
        tau = np.exp(2j * np.pi * np.arange(n) / n)
        eta = np.array([np.roots(p - t * q) for t in tau])
        w = np.abs(g(eta)) ** 2 / absd(eta)
        M = w.sum(1)
        assert np.ptp(M) < 1e-8 * M.mean()
        h = lambda z: np.exp(z) + z**2 / (1 - 0.4j * z)
        j = (np.conj(F(eta)) * h(eta) * w).sum(1) / M
        cf = np.fft.fft(j) / n
        worst = max(worst, np.max(np.abs(cf[n // 2:])))
        jb = (np.conj(F(eta) * eta) * h(eta) * w).sum(1) / M  # F replaced by zF
        ctl = min(ctl, np.max(np.abs((np.fft.fft(jb) / n)[n // 2:])))
        # Step 5: Pi z^r = conj(theta_r) theta for the measure m
        r = int(np.sum(a == 0))
        for i in range(1, r + 1):
            Pz = (eta**i / absd(eta)).sum(1)
            co = np.fft.fft(Pz) / n
            assert np.max(np.abs(np.delete(co, 1))) < 1e-8 and ((abs(co[1]) > 1e-9) == (i == r))
    print("case 3: 60 random Blaschke products: worst negative coefficient %.1e; control with zF instead of F: >= %.1e" % (worst, ctl))


case1()
case2()
case3(np.random.default_rng(1))
