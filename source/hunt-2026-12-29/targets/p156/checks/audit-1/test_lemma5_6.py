"""Tests of Lemma 5 (replacement of Cartan's lemma) and Lemma 6."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def lemma5(trials=4000):
    worst_n = -np.inf
    worst_r = -np.inf
    cnt = 0
    for _ in range(trials):
        K = 10 ** rng.uniform(2, 5)
        n = int(rng.integers(1, 7))
        mode = rng.integers(0, 3)
        if mode == 0:      # n zeros close to the circle of radius 1/sqrt K, clustered
            s = K ** -0.5 * rng.uniform(0.2, 1.2)
            z = s * np.exp(2j * np.pi * rng.random()) * (1 + 10 ** rng.uniform(-6, -1) * (rng.normal(size=n) + 1j * rng.normal(size=n)))
        elif mode == 1:    # clustered inside the small disc
            s = rng.uniform(0.1, 1) / K
            z = s * np.exp(2j * np.pi * rng.random()) * (1 + 10 ** rng.uniform(-6, 0) * (rng.normal(size=n) + 1j * rng.normal(size=n)))
        else:
            z = 10 ** rng.uniform(-6, 0, n) * np.exp(2j * np.pi * rng.random(n))
        # zero-free factor exp(h), h linear+quadratic
        h1, h2 = (rng.normal(size=2) + 1j * rng.normal(size=2)) * 10 ** rng.uniform(-2, 1)
        lf = lambda w: np.sum(np.log(np.abs(w[..., None] - z)), axis=-1) + (h1 * w + h2 * w * w).real
        th = np.exp(2j * np.pi * np.arange(4000) / 4000)
        sup = lf(th).max()
        at0 = lf(np.array([0j]))[0]
        # normalise: multiply f by a constant c such that sup log|cf| = -log|cf(0)| = a
        lc = -(sup + at0) / 2
        a = (sup - at0) / 2 * (1 + 1e-6)
        if a <= 0:
            continue
        cnt += 1
        nmax = 4 * a / np.log(K)
        nin = np.sum(np.abs(z) < K ** -0.5)
        worst_n = max(worst_n, nin / nmax)
        for t in 2 * a + a * 10 ** rng.uniform(-2, 2.0, 4):
            R = np.exp(-(t - 2 * a) * np.log(K) / (4 * a))
            # sample points of the small disc where |f| <= e^{-t}, near the zeros
            for zi in z:
                rr = 10 ** rng.uniform(-14, 0, 400) / K
                w = zi + rr * np.exp(2j * np.pi * rng.random(400))
                w = w[np.abs(w) <= 1 / K]
                if len(w) == 0:
                    continue
                small = lf(w) + lc <= -t
                if small.any():
                    zz = z[np.abs(z) < K ** -0.5]
                    if len(zz) == 0:
                        print("LEMMA 5 VIOLATED (no zeros)")
                        continue
                    dd = np.min(np.abs(w[small][:, None] - zz), axis=1).max()
                    worst_r = max(worst_r, dd / R)
                    if dd > R * (1 + 1e-9):
                        print("LEMMA 5 VIOLATED", K, n, a, t, dd, R)
    print("Lemma 5: %d functions, max (number of zeros)/(4a/log K) = %.3f, max distance/radius = %.3f" % (cnt, worst_n, worst_r))


def lemma6(trials=3000):
    # C'' computed from the proof: c'/2 <= C(r0) delta mu^{-r0},  C(r0)=r0!(r0+1)(r0+1)^{r0}, eta0=min(1/2,c'/(4C'))
    from math import factorial
    worst = -np.inf
    for _ in range(trials):
        r0 = int(rng.integers(1, 5))
        co = (rng.normal(size=r0 + 3) + 1j * rng.normal(size=r0 + 3)) * 10 ** rng.uniform(-3, 0, r0 + 3)
        f = np.polynomial.Polynomial(co)
        ders = [f.deriv(r) if r else f for r in range(r0 + 2)]
        cp = max(abs(ders[r](0)) for r in range(r0 + 1))
        t = np.linspace(-0.5, 0.5, 2001)
        Cp = max(1, max(np.abs(ders[r](t)).max() for r in range(r0 + 2)))
        eta0 = min(0.5, cp / (4 * Cp))
        eta = eta0 * rng.uniform(0.1, 1)
        t = np.linspace(-eta, eta, 20001)
        vals = np.abs(f(t))
        CC = (2 * factorial(r0) * (r0 + 1) ** (r0 + 1) / cp) ** (1 / r0)
        for delta in vals.max() * 10 ** rng.uniform(-4, 0, 5):
            mu = np.mean(vals <= delta) * 2 * eta
            worst = max(worst, mu / (CC * delta ** (1 / r0)))
    print("Lemma 6: max measure/(C'' delta^{1/r0}) = %.3f" % worst)


lemma5()
lemma6()
