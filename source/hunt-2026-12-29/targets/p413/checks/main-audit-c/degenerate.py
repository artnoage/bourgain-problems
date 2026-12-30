"""Lemma 14.1(ii) with a degenerate critical point (evidence only).
v(x) = sin^3(2 pi x) = (3 sin(2 pi x) - sin(6 pi x))/4: odd, type II, mean 0, max 1, v'(x) = O(x^2) at x = 0, and x = 0, y = 0 lies on the exact
resonance y = -x.  Line x(t) = x0 + mu t, y(t) = -x(t) + d(t), d(t) = z dh(t), E = z Eh, max(|dh0|,|nu|,|Eh|) = 1.
f = v(x)+v(y)-E = v(x)-v(x-d)-E is computed without cancellation from sin a - sin b = 2 cos((a+b)/2) sin((a-b)/2).
Claim of the lemma: |{t : |f| < delta * o}| <= C delta^c with C, c independent of z.  Expected here: exponent c = 1/2 (E = 0), not 1.
"""
import numpy as np

tp = 2*np.pi


def vdiff(x, d):
    s = lambda k: 2*np.cos(k*tp*(x-d/2))*np.sin(k*tp*d/2)
    return (3*s(1)-s(3))/4


t = (np.arange(4_000_000)+0.5)/4_000_000
print("rows: line data; columns: measure of {|f| < delta*o} for delta = 1e-1, 1e-2, 1e-3, 1e-4")
for name, x0, mu, dh0, nu, Eh in (("E=0, d const        ", -0.37, 1.0, 1.0, 0.0, 0.0),
                                  ("E=0, d linear       ", -0.37, 1.0, -0.3, 1.0, 0.0),
                                  ("E=z/2, d const      ", -0.37, 1.0, 1.0, 0.0, 0.5),
                                  ("E=0, slope 1/8      ", -0.05, 0.125, 1.0, 0.0, 0.0)):
    for z in (1e-2, 1e-4, 1e-8, 1e-12):
        x, d = x0+mu*t, z*(dh0+nu*t)
        f = vdiff(x, d)-z*Eh
        y = -x+d
        r = lambda a: np.abs(a-np.round(a))
        o1 = np.abs(d)                                  # distance to y = -x (mod 1), computed without cancellation
        o2 = r(2*x+0.5-d)                               # distance to y = x + 1/2
        o = np.minimum(1, np.maximum(abs(z*Eh), np.minimum(o1, o2)))
        print(name, f"z={z:.0e}", "  ".join(f"{np.mean(np.abs(f) < dl*o):.2e}" for dl in (1e-1, 1e-2, 1e-3, 1e-4)))
