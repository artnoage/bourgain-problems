"""(4.3) recomputed without sampling on the unit circle (consistency check, NOT a proof).

b(q a(z^j)) has the coefficients v_l * (q o kappa_w)^(l-j), l >= j, and 0 for l < j, where kappa_w(u) = (u+w)/(1+conj(w)u).
The Taylor coefficients are computed on |u| = 1/2 in 40-digit arithmetic (trapezoidal rule, 256 nodes: the
aliasing error is <= sup|q| * 2^{-256}/(1-2^{-256}) * 2^{l}, i.e. negligible).
"""
import mpmath as mp

mp.mp.dps = 40
k = 4
J = 256
R = mp.mpf(1) / 2


def v(l):
    return mp.mpf(1) if l <= k else 2 - mp.mpf(l) / k


def coeffs(q, w, L):
    us = [R * mp.expj(2 * mp.pi * s / J) for s in range(J)]
    vals = [q((u + w) / (1 + mp.conj(w) * u)) for u in us]
    return [mp.fsum(vals[s] * mp.expj(-2 * mp.pi * s * l / J) for s in range(J)) / J / R ** l for l in range(L)]


tests = {
    "q = z(1+z)/2, zeta_0 = 1, c_0 = 1": (lambda z: z * (1 + z) / 2, mp.mpc(1), mp.mpc(1)),
    "q = exp(-(1-z)/(1+z)), zeta_0 = 1, c_0 = 1": (lambda z: mp.exp(-(1 - z) / (1 + z)), mp.mpc(1), mp.mpc(1)),
    "q = z-1, zeta_0 = i, c_0 = i-1": (lambda z: z - 1, mp.mpc(0, 1), mp.mpc(-1, 1)),
}
for name, (q, z0, c0) in tests.items():
    print(name)
    for r in ('0.9', '0.99', '0.999', '0.9999', '0.999999'):
        w = mp.mpf(r) * z0
        co = coeffs(q, w, 2 * k + 1)
        err = mp.mpf(0)
        for j in range(k + 1):
            for l in range(2 * k + 1):
                m = v(l) * co[l - j] if l >= j else mp.mpf(0)
                err += abs(m - (c0 if l == j else 0))
        print("   r = %-9s sum of |coefficient errors| = %s" % (r, mp.nstr(err, 5)))
