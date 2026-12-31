"""Test B (high precision, not a proof): w*-continuous projections of rank two.

Nodes w1 = r, w2 = -r.  F1 = ((1+z)/2)^2, F2 = ((1-z)/2)^2, |F1|+|F2| = (1+|z|^2)/2 <= 1.
G = M^{-1} F with M_{ij} = F_i(w_j), so that P f = f(w1) G1 + f(w2) G2 is a projection onto span{F1, F2}.
||P|| = sup_{|z|=1} || G1(z) delta_{w1} + G2(z) delta_{w2} ||_{(H^inf)*}.

Norm of alpha delta_{w1} + beta delta_{w2}: by Schwarz-Pick the pairs (f(w1), f(w2)), ||f|| <= 1, are exactly
the pairs (s, t) in the closed disc with pseudohyperbolic distance <= rho = |w1-w2|/|1-conj(w2) w1|.
After a rotation s = x in [0,1], and an extremal f is a constant or an automorphism, so
t = (x + rho e^{i phi})/(1 + x rho e^{i phi}).

Theorem 8 says ||P|| > 1 for every r < 1.  In the limit r -> 1 the evaluations leave L^1/H^1_0 and the limit projection has norm one.
"""
import numpy as np
from mpmath import mp, mpf, mpc, exp, pi

mp.dps = 30


def functional_norm(al, be, rho):
    """max over (x, phi); coarse grid in double precision, then shrinking pattern search in 30 digits"""
    a, b, p = complex(al), complex(be), float(rho)
    xs = 1 - np.linspace(0, 1, 121) ** 3
    ph = np.linspace(0, 2 * np.pi, 241)
    X, PH = np.meshgrid(xs, ph)
    E = p * np.exp(1j * PH)
    V = np.abs(a * X + b * (X + E) / (1 + X * E))
    k = np.unravel_index(np.argmax(V), V.shape)
    x, f = mpf(float(X[k])), mpf(float(PH[k]))

    def val(x, f):
        e = rho * exp(mpc(0, 1) * f)
        return abs(al * x + be * (x + e) / (1 + x * e))

    best, hx, hf = val(x, f), mpf("0.02"), mpf("0.03")
    while hf > mpf(10) ** (-12):
        moved = False
        for dx, df in ((hx, 0), (-hx, 0), (0, hf), (0, -hf), (hx, hf), (-hx, -hf), (hx, -hf), (-hx, hf)):
            y = min(mpf(1), max(mpf(0), x + dx))
            v = val(y, f + df)
            if v > best:
                best, x, f, moved = v, y, f + df, True
        if not moved:
            hx /= 2
            hf /= 2
    return max(best, abs(al + be))


def main():
    print("  1-r        ||P|| - 1 (sup over 73 points of the upper half circle, a lower bound for the sup)")
    for q in ("0.5", "0.2", "0.1", "0.03", "0.01", "0.001", "0.0001"):
        r = 1 - mpf(q)
        rho = 2 * r / (1 + r * r)
        F = lambda z: (((1 + z) / 2) ** 2, ((1 - z) / 2) ** 2)
        A, B = F(r)                      # F1(r), F2(r); F1(-r) = F2(r), F2(-r) = F1(r)
        det = A * A - B * B
        best = mpf(0)
        for k in range(73):
            z = exp(mpc(0, 1) * pi * k / 72)
            f1, f2 = F(z)
            g1, g2 = (A * f1 - B * f2) / det, (A * f2 - B * f1) / det
            best = max(best, functional_norm(g1, g2, rho))
        print("  %-8s   %s" % (q, mp.nstr(best - 1, 8)))
        assert best > 1


if __name__ == "__main__":
    main()
