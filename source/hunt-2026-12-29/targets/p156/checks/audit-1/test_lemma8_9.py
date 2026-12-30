"""Lemma 8 (roots) and Lemma 9 (three resonances) for several potentials, including a potential with smaller period and
critical energies.  Adversarial start points: two resonances are forced at prescribed sites."""
import numpy as np, sys
rng = np.random.default_rng(3)
gold = (np.sqrt(5) - 1) / 2
pots = {  # Fourier coefficients: list of (n, a_n cos, b_n sin)
    'cos(2pi x)': [(1, 1, 0)],
    'cos(4pi x) [period 1/2]': [(2, 1, 0)],
    'cos2+0.8cos4 [4 crit pts]': [(1, 1, 0), (2, 0.8, 0)],
    'sin2+0.8sin4': [(1, 0, 1), (2, 0, 0.8)],
    'cos2+cos6': [(1, 1, 0), (3, 1, 0)],
}


def roots(co, e):
    """all zeros of v-e on the cylinder"""
    m = max(n for n, _, _ in co)
    p = np.zeros(2 * m + 1, complex)      # polynomial in w=e^{2 pi i x} times w^m
    for n, a, b in co:
        p[m + n] += (a - 1j * b) / 2
        p[m - n] += (a + 1j * b) / 2
    p[m] -= e
    w = np.roots(p[::-1])
    return np.log(w) / (2j * np.pi)


def V(co, x):
    return sum(a * np.cos(2 * np.pi * n * x) + b * np.sin(2 * np.pi * n * x) for n, a, b in co)


def dist(z):
    return np.hypot(np.abs(z.real - np.round(z.real)), z.imag)


for name, co in pots.items():
    m = max(n for n, _, _ in co)
    xs = np.linspace(0, 1, 200001)
    vs = V(co, xs)
    crit = [vs[i] for i in range(1, len(xs) - 1) if (vs[i] - vs[i - 1]) * (vs[i + 1] - vs[i]) <= 0] + [vs[0]]
    supv = np.abs(vs).max()
    rho1 = 0.15
    # Lemma 8: C_R on a grid
    M = 2 * m
    CR = 1
    egrid = np.concatenate([np.linspace(-supv - 1, supv + 1, 201), crit])
    X = rng.random(4000) + 1j * rng.uniform(-rho1 / 2, rho1 / 2, 4000)
    for e in egrid:
        z = roots(co, e)
        z = z[np.abs(z.imag) <= rho1]
        x = X
        if len(z):
            x = np.concatenate([X] + [zi + 10 ** rng.uniform(-6, -1, 200) * np.exp(2j * np.pi * rng.random(200)) for zi in z])
            x = x[np.abs(x.imag) <= rho1 / 2]
            dm = np.min(np.array([dist(x - zi) for zi in z]), axis=0)
        else:
            dm = np.ones(len(x))
        CR = max(CR, np.max(np.minimum(1, dm ** M) / np.abs(V(co, x) - e)))
    # Lemma 9
    worst = {}
    for B in (8, 15):
        c_om = min(np.abs(n * gold - np.round(n * gold)) * n for n in range(1, B ** 3 + 1))
        eta = 0.99 * c_om * B ** (-3.0) / (2 * B)
        theta = eta ** M / CR
        best = 0
        for e in list(crit) + list(rng.uniform(-supv, supv, 6)):
            z = roots(co, e)
            zr = z[np.abs(z.imag) < 1e-6].real
            if len(zr) == 0:
                continue
            for k1 in range(0, B + 1):
                for k2 in range(k1 + 1, B + 1):
                    for r1 in zr:
                        for r2 in zr:
                            p = np.arange(k2 - k1)
                            y = (r2 - r1 + p - (k2 * (k2 - 1) - k1 * (k1 - 1)) / 2 * gold) / (k2 - k1)
                            x = r1 - k1 * y - k1 * (k1 - 1) / 2 * gold
                            k = np.arange(B + 1)
                            xk = x[:, None] + k * y[:, None] + k * (k - 1) / 2 * gold
                            # count with the distance eta to the roots (weaker than |v-e|<=theta: more sites)
                            dd = np.min(np.array([dist((xk - zi).astype(complex)) for zi in z]), axis=0)
                            best = max(best, int(np.max(np.sum(dd <= eta, axis=1))))
        worst[B] = (best, theta)
    print("%-28s M=%d  C_R=%.2e  max number of resonant sites: %s  (bound 2M=%d)" % (name, M, CR, worst, 2 * M))
