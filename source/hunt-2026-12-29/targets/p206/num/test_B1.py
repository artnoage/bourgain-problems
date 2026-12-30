"""Numerical tests of (B1), formula (1.1).
 f = u + v, g = u + b v, w = conj v, (1-conj b) u w = i q, q real trig polynomial, Delta>=0.
 u = z^k * (Blaschke factor taken from the zeros of q in D) * outer(|u|),  w = i q c/u, c = 1/(1-conj b).
"""
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=160)

def outer(logmod):
    """boundary values of exp(P[logmod] + i conj)"""
    M = len(logmod)
    c = np.fft.fft(logmod) / M
    n = np.fft.fftfreq(M, 1.0 / M)
    a = np.where(n > 0, 2 * c, 0); a[0] = c[0]
    return np.exp(np.fft.ifft(a) * M)

def wind(h):
    a = np.angle(np.roll(h, -1) / h)
    assert np.max(np.abs(a)) < 3.0
    return int(round(np.sum(a) / (2 * np.pi)))

def run(name, M, b, qfun, qdeg, signfun, k, pick, rot=1.0):
    x = np.arange(M) / M
    z = np.exp(2j * np.pi * x)
    c = 1 / (1 - np.conj(b))
    kap = (1j * c).real
    q = qfun(x)
    D = (1 - 2 * kap * q) ** 2 - 4 * abs(c) ** 2 * q ** 2
    assert D.min() > -1e-12, "Delta negative %g" % D.min()
    D = np.maximum(D, 0)
    s = signfun(x)
    x1 = 0.5 * ((1 - 2 * kap * q) + s * np.sqrt(D))
    # zeros of q strictly inside the disc
    co = np.fft.fft(q) / M
    pol = np.array([co[(j - qdeg) % M] for j in range(2 * qdeg + 1)])  # z^qdeg q
    rts = np.roots(pol[::-1])
    inside = sorted([r for r in rts if abs(r) < 1 - 1e-6], key=lambda t: (abs(t), np.angle(t)))
    B = np.ones(M, complex)
    for j in [j for j in pick if j < len(inside)]:
        a = inside[j]
        B = B * (z - a) / (1 - np.conj(a) * z)
    # |u| may vanish where q vanishes and s=-1: divide by |q| there
    circ = [r for r in rts if abs(abs(r) - 1) <= 1e-6]
    # log-modulus with zeros on the circle removed when u is the small one there
    R1 = np.ones(M, complex)
    for r in circ:
        t = (np.angle(r) / (2 * np.pi)) % 1
        if signfun(np.array([t]))[0] < 0:
            R1 = R1 * (z - r)
    lm = 0.5 * np.log(np.maximum(x1, 1e-300)) - np.log(np.maximum(np.abs(R1), 1e-300))
    bad = np.abs(R1) < 1e-6
    if bad.any():
        idx = np.arange(M)
        lm[bad] = np.interp(idx[bad], idx[~bad], lm[~bad])
    u = rot * z ** k * B * R1 * outer(lm)
    with np.errstate(all="ignore"):
        w = 1j * q * c / u
    bad = ~np.isfinite(w) | (np.abs(u) < 1e-9)
    if bad.any():
        idx = np.arange(M)
        w[bad] = np.interp(idx[bad], idx[~bad], w[~bad].real) + 1j * np.interp(idx[bad], idx[~bad], w[~bad].imag)
    v = np.conj(w)
    f, g = u + v, u + b * v
    n = np.fft.fftfreq(M, 1.0 / M)
    cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
    N = max(-k, qdeg + k) + 1
    N = max(N, 1)
    e_pos = np.max(np.abs(cg - cf)[(n >= N) & (n < M / 4)])
    e_neg = np.max(np.abs(cg - b * cf)[(n <= -N) & (n > -M / 4)])
    mid = np.abs(n) < N
    rhs = np.sum(n[mid] * (np.abs(cg[mid]) ** 2 - np.abs(cf[mid]) ** 2))
    print("%s: b=exp(i%.3f) N=%d" % (name, np.angle(b), N))
    print("   unimodular err %.1e %.1e ; coefficient relations err %.1e (n>=N) %.1e (n<=-N)" % (
        np.max(np.abs(np.abs(f) - 1)), np.max(np.abs(np.abs(g) - 1)), e_pos, e_neg))
    print("   wind f=%d wind g=%d ; wind g-wind f=%d ; finite sum (1.1) = %.10f" % (wind(f), wind(g), wind(g) - wind(f), rhs))
    print("   energy of f beyond N: %.3e (n>=N) %.3e (n<=-N); max | |g^|-|f^| | for |n|<N: %.4f" % (
        np.sum(np.abs(cf[n >= N]) ** 2), np.sum(np.abs(cf[n <= -N]) ** 2), np.max(np.abs(np.abs(cg[mid]) - np.abs(cf[mid])))))

one = lambda x: np.ones_like(x)

# (i) Delta > 0, generic b, Blaschke factors
rng = np.random.default_rng(1)
for t in range(4):
    b = np.exp(1j * rng.uniform(0.4, 5.8))
    c = 1 / (1 - np.conj(b)); kap = (1j * c).real
    deg = 3
    aa = rng.normal(size=(deg + 1, 2))
    q0 = lambda x, aa=aa: sum(aa[j, 0] * np.cos(2 * np.pi * j * x) + aa[j, 1] * np.sin(2 * np.pi * j * x) for j in range(deg + 1))
    xx = np.arange(4096) / 4096
    big = np.max(2 * kap * q0(xx) + 2 * abs(c) * np.abs(q0(xx)))
    qf = lambda x, q0=q0, big=big: 0.85 * q0(x) / big
    sgn = 1.0 if t % 2 == 0 else -1.0
    run("generic %d (sign %+d)" % (t, sgn), 2 ** 13, b, qf, deg, lambda x, sgn=sgn: sgn * np.ones_like(x), [0, -2, 1, -1][t], [[], [0], [0, 1], [1]][t], np.exp(1j * t))

# (ii) Delta touches 0 at two points x1,x2 where the sign of |u|-|w| flips: different winding numbers
def touching(b, x1, x2, m):
    c = 1 / (1 - np.conj(b)); kap = (1j * c).real
    qp = 1 / (2 * kap + 2 * abs(c)); qm = 1 / (2 * kap - 2 * abs(c))
    base = lambda x: (4 * np.sin(np.pi * (x - x1)) ** 2 * 4 * np.sin(np.pi * (x - x2)) ** 2)
    xx = np.arange(4096) / 4096
    big = base(xx).max()
    C = m * (qp - qm) / big
    return (lambda x: qp - C * base(x)), 2

for (ang, x1, x2, m, k, pick) in [(np.pi, 0.2, 0.55, 0.9, 0, []), (2.0, 0.1, 0.7, 0.8, -1, []), (np.pi, 0.2, 0.55, 0.45, 0, [0]), (4.0, 0.1, 0.42, 0.45, -1, [0, 1])]:
    b = np.exp(1j * ang)
    qf, deg = touching(b, x1, x2, m)
    sg = lambda x, x1=x1, x2=x2: np.where((x > x1) & (x < x2), 1.0, -1.0)
    run("two flips", 2 ** 15, b, qf, deg, sg, k, pick)
    run("no flip (kinks at x1,x2: only Lipschitz moduli)", 2 ** 19, b, qf, deg, one, k, pick)

print("=== q touches q_+ at x=0 and q_- at x=1/2, sign of |u|-|w| flips at both: different winding numbers ===")
def updown(b, eps, al, be, ga):
    c = 1 / (1 - np.conj(b)); kap = (1j * c).real
    qp = 1 / (2 * kap + 2 * abs(c)); qm = 1 / (2 * kap - 2 * abs(c))
    def q(x):
        t = 2 * np.pi * x
        s = np.cos(t) + eps * np.sin(t) ** 2 * (al + be * np.cos(t) + ga * np.sin(t))
        return 0.5 * (qp + qm) + 0.5 * (qp - qm) * s
    return q, 3
for (ang, eps, al, be, ga, k, pick) in [(np.pi, 0.25, 1, 0.5, 0.7, 0, []), (np.pi, 0.4, 0.3, -0.5, 0.9, 1, [0]), (1.7, 0.4, 0.8, 0.1, -0.6, 0, []), (4.4, 0.3, -0.8, 0.4, 0.6, -1, [0, 1])]:
    b = np.exp(1j * ang)
    qf, deg = updown(b, eps, al, be, ga)
    sg = lambda x: np.where((x % 1 > 0) & (x % 1 < 0.5), 1.0, -1.0)
    run("up-down flips", 2 ** 14, b, qf, deg, sg, k, pick)
    run("up-down, kinks instead of flips", 2 ** 19, b, qf, deg, one, k, pick)
