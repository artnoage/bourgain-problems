"""Test E (double precision, illustration): a larger family of w*-continuous projections of norm one, compatible with Theorem 8.

theta = z prod b_{a_i} finite Blaschke product of degree n, theta(0) = 0; g = p / prod(1 - conj(a_i) z), deg p <= n-1, i.e. g in H^2 - theta H^2;
F = Blaschke product of the zeros of p in D (inner factor of g), dnu = |g|^2 dm / ||g||^2.
P h = F E_nu(conj(F) h | theta),   Q h = E_nu(h | theta)   (finite averages over the fibres of theta with weights >= 0 of sum 1, so ||P|| <= 1).
Reason: int conj(F) h conj(theta)^k |g|^2 dm = 0 for k < 0, because g = F G is orthogonal to theta H^2.
Checked: P z^m and Q z^m have no negative frequencies; P^2 = P; P(F k o theta) = F k o theta; formula (3): P(h f) = (Q h) f for f in the range;
sum of the weights = 1.  Counter-check: with deg p = n (g not in H^2 - theta H^2) negative frequencies appear.
"""
import numpy as np

rng = np.random.default_rng(20261231)
N = 2048
W = np.exp(2j * np.pi * np.arange(N) / N)


def bl(z, a):
    return (z - a) / (1 - np.conj(a) * z)


def neg(vals):
    c = np.fft.fft(vals) / N
    return np.max(np.abs(c[N // 2:]))


def run(n, degp, zero_radius):
    a = 0.6 * np.sqrt(rng.random(n - 1)) * np.exp(2j * np.pi * rng.random(n - 1))
    zeros = zero_radius(degp)
    theta = lambda z: z * np.prod([bl(z, x) for x in a], axis=0) if n > 1 else z
    dtheta = lambda z: 1 + sum((1 - abs(x) ** 2) / np.abs(z - x) ** 2 for x in a)
    g = lambda z: np.prod([z - x for x in zeros], axis=0) / np.prod([1 - np.conj(x) * z for x in a], axis=0)
    inside = [x for x in zeros if abs(x) < 1]
    F = lambda z: np.prod([bl(z, x) for x in inside], axis=0) if inside else np.ones_like(z)
    # fibre of theta over theta(w): roots of z prod(z-a_i) - zeta prod(1-conj(a_i) z)
    num = np.poly(np.concatenate([[0], a]))
    den = np.array([1.0 + 0j])
    for x in a:
        den = np.polymul(den, np.array([-np.conj(x), 1]))
    den = np.concatenate([np.zeros(n + 1 - len(den)), den])
    fib = np.array([np.roots(num - t * den) for t in theta(W)])     # N x n, points of T
    assert np.max(np.abs(np.abs(fib) - 1)) < 1e-9
    wt = np.abs(g(fib)) ** 2 / dtheta(fib)
    tot = wt.sum(axis=1)
    p = wt / tot[:, None]
    P = lambda h: F(W) * np.sum(p * np.conj(F(fib)) * h(fib), axis=1)
    Q = lambda h: np.sum(p * h(fib), axis=1)
    bad = 0.0
    for m in range(0, 8):
        bad = max(bad, neg(P(lambda z: z ** m)), neg(Q(lambda z: z ** m)))
    k = np.poly1d([0.3, -1.1j, 0.7])
    fr = lambda z: F(z) * k(theta(z))
    err = np.max(np.abs(P(fr) - fr(W)))
    h = lambda z: 1 + 2j * z - z ** 3
    err3 = np.max(np.abs(P(lambda z: h(z) * fr(z)) - Q(h) * fr(W)))
    ph = P(h)
    # P h restricted to F * (function of theta): P^2 h = P h, evaluated through interpolation of the trigonometric polynomial series
    c = np.fft.fft(ph) / N
    Ph = lambda z: np.polyval(c[: N // 2][::-1], z)
    err2 = np.max(np.abs(P(Ph) - ph))
    return bad, err, err2, err3, np.ptp(tot) / np.max(tot), len(inside)


def main():
    worst = np.zeros(5)
    inner_degrees = set()
    for n in (2, 3, 4):
        for _ in range(12):
            zr = lambda d: (0.2 + 1.6 * rng.random(d)) * np.exp(2j * np.pi * rng.random(d))
            r = run(n, n - 1, zr)
            worst = np.maximum(worst, r[:5])
            inner_degrees.add((n, r[5]))
    print("Test E: worst errors: negative frequencies %.1e, P = id on the range %.1e, P^2 = P %.1e, formula (3) %.1e, E(|g|^2|theta) constant %.1e" % tuple(worst))
    print("        (deg theta, deg F) that occurred:", sorted(inner_degrees))
    assert np.max(worst) < 1e-8
    zr = lambda d: (0.2 + 1.6 * rng.random(d)) * np.exp(2j * np.pi * rng.random(d))
    c = [run(n, n, zr)[0] for n in (2, 3, 4) for _ in range(4)]
    print("        counter-check, deg p = n: smallest size of the negative frequencies %.1e" % min(c))
    assert min(c) > 1e-6


if __name__ == "__main__":
    main()
