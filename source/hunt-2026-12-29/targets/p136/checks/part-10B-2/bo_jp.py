"""Audit 2 of Part 10B, Lemma 57.3 for Benjamin-Ono (u_t = H u_xx - (u^2)_x on R/2 pi Z).

J_p(u) = |L_u^p u_+|^2, L_u f = D f - Pi(u f).  Mean value as integral.
1. Exact (Gaussian rationals): L_u 1 = -u_+, B_u 1 = 0, B_u - i L_u^2 = i (T_{|D|u} - T_u^2) on monomials,
   dJ_p(u)[H u_xx - (u^2)_x] = 0, and two formulas for dJ_p(u)[psi]:
     (a) 2 Re < dot w_p | w_p >  (the text),
     (b) - sum_{j=0}^{2p+1} < psi, h_{2p+1-j} conj(h_j) >,  h_j = L_u^j 1   (own derivation).
2. (57.6), (57.7), (57.8) for u = low part + N^{-(p-1)} (high part), N -> infinity.
"""
from fractions import Fraction as Fr
import random
import numpy as np


class G:
    """Gaussian rational."""
    __slots__ = ("r", "i")

    def __init__(self, r=0, i=0):
        self.r = Fr(r)
        self.i = Fr(i)

    def __add__(self, o):
        return G(self.r + o.r, self.i + o.i)

    def __sub__(self, o):
        return G(self.r - o.r, self.i - o.i)

    def __mul__(self, o):
        if isinstance(o, (int, Fr)):
            return G(self.r * o, self.i * o)
        return G(self.r * o.r - self.i * o.i, self.r * o.i + self.i * o.r)

    def conj(self):
        return G(self.r, -self.i)

    def zero(self):
        return self.r == 0 and self.i == 0


def padd(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, G()) + v * s
    return {k: v for k, v in r.items() if not v.zero()}


def pmul(a, b):
    r = {}
    for k, v in a.items():
        for l, w in b.items():
            r[k + l] = r.get(k + l, G()) + v * w
    return {k: v for k, v in r.items() if not v.zero()}


def Pi(a):
    return {k: v for k, v in a.items() if k >= 0}


def Dop(a, m=1):
    return {k: v * (k ** m) for k, v in a.items() if k != 0 or m == 0}


def conj(a):
    return {-k: v.conj() for k, v in a.items()}


def ip(a, b):
    r = G()
    for k, v in a.items():
        if k in b:
            r = r + v * b[k].conj()
    return r


def L(u, f):
    return padd(Dop(f), Pi(pmul(u, f)), -1)


I = G(0, 1)


def scal(a, c):
    return {k: v * c for k, v in a.items() if not (v * c).zero()}


def B(u, f):
    """[GK], (2.1): B_u = i D^2 + 2 i T_{D(Pi u)} - 2 i D T_u."""
    r = scal(Dop(f, 2), I)
    r = padd(r, scal(Pi(pmul(Dop(Pi(u)), f)), I * 2))
    return padd(r, scal(Dop(Pi(pmul(u, f))), I * 2), -1)


def random_real(deg, rng):
    u = {}
    for k in range(1, deg + 1):
        z = G(Fr(rng.randint(-9, 9), rng.randint(1, 7)), Fr(rng.randint(-9, 9), rng.randint(1, 7)))
        if not z.zero():
            u[k] = z
            u[-k] = z.conj()
    return u


def bo_field(u):
    # H d_x^2: multiplier (-i sgn k)(-k^2) = i k^2 sgn k;  -(u^2)_x : -i k
    r = {k: v * I * (k * k * (1 if k > 0 else -1)) for k, v in u.items()}
    sq = pmul(u, u)
    return padd(r, {k: v * I * (-k) for k, v in sq.items() if k != 0})


def dJ_text(u, psi, p):
    w = Pi(u)
    dw = Pi(psi)
    for _ in range(p):
        dw = padd(L(u, dw), Pi(pmul(psi, w)), -1)
        w = L(u, w)
    return ip(dw, w).r * 2


def dJ_own(u, psi, p):
    h = [{0: G(1)}]
    for _ in range(2 * p + 1):
        h.append(L(u, h[-1]))
    s = Fr(0)
    for j in range(2 * p + 2):
        s -= ip(psi, pmul(conj(h[2 * p + 1 - j]), h[j])).r
    return s


rng = random.Random(7)
ok = True
for trial in range(4):
    u = random_real(3, rng)
    one = {0: G(1)}
    ok &= padd(L(u, one), Pi(u)) == {}
    ok &= B(u, one) == {}
    absD = {k: v * abs(k) for k, v in u.items()}
    for m in range(0, 6):
        e = {m: G(1)}
        left = padd(B(u, e), scal(L(u, L(u, e)), I), -1)
        right = scal(padd(Pi(pmul(absD, e)), Pi(pmul(u, Pi(pmul(u, e)))), -1), I)
        ok &= padd(left, right, -1) == {}
print("L_u 1 = -u_+, B_u 1 = 0, B_u - i L_u^2 = i (T_{|D|u} - T_u^2):", ok)
for p in (1, 2, 3, 4, 5):
    c = []
    same = []
    for trial in range(3):
        u = random_real(3 if p < 5 else 2, rng)
        psi = random_real(5, rng)
        c.append(dJ_text(u, bo_field(u), p) == 0)
        same.append(dJ_text(u, psi, p) == dJ_own(u, psi, p) and dJ_text(u, psi, p) != 0)
    print("p =", p, " dJ_p[BO field] = 0:", c, "  formula of the text = own formula:", same)


# floating point part ---------------------------------------------------------------------------
def fl_L(uh, f, M):
    """uh: full spectrum on -M..M (array of length n, FFT order); f: spectrum of a Hardy function."""
    n = len(uh)
    k = np.fft.fftfreq(n, 1.0 / n)
    prod = np.fft.fft(np.fft.ifft(uh) * np.fft.ifft(f)) * n
    prod[k < 0] = 0
    return k * f - prod


def sob(f, s):
    n = len(f)
    k = np.fft.fftfreq(n, 1.0 / n)
    return np.sqrt(np.sum((1 + k * k) ** s * np.abs(f) ** 2))


def f1(x, s):
    return np.sin(3 * s) * (1 + np.cos(x)) + s ** 4 * np.sin(2 * x) + np.exp(s)


def test(p, seed, Ns):
    g = np.random.default_rng(seed)
    a = g.normal(size=(4, 2))
    ph = g.uniform(0, 2 * np.pi, size=3)
    rows = []
    for N in Ns:
        n = max(1024, 32 * N)
        x = 2 * np.pi * np.arange(n) / n
        k = np.fft.fftfreq(n, 1.0 / n)
        u = sum(0.4 * (a[j, 0] * np.cos(j * x) + a[j, 1] * np.sin(j * x)) / j for j in range(1, 4))
        u = u + N ** (-(p - 1.0)) * (np.cos(N * x + ph[0]) + np.cos((N + 1) * x + ph[1])
                                     + 0.7 * np.sin((2 * N + 1) * x + ph[2]) / 2 ** (p - 1))
        uh = np.fft.fft(u) / n
        uh[np.abs(k) > 2 * N + 5] = 0
        u = np.real(np.fft.ifft(uh) * n)
        phi = np.fft.fft(f1(x, u)) / n
        psi = 1j * k * phi
        psi[np.abs(k) > n // 4] = 0
        w = np.where(k > 0, uh, 0)
        dw = np.where(k > 0, psi, 0)
        rn = []
        for j in range(p):
            pw = np.fft.fft(np.fft.ifft(psi) * np.fft.ifft(w)) * n
            pw[k < 0] = 0
            dw = fl_L(uh, dw, N) - pw
            w = fl_L(uh, w, N)
            r = w - np.where(k > 0, uh, 0) * k ** (j + 1.0)
            rn.append((sob(r, p - j - 1), sob(r, p - j)))
        npp = np.sqrt(np.sum(np.abs(k) ** (2 * p) * np.abs(uh) ** 2))
        np1 = np.sqrt(np.sum(np.abs(k) ** (2 * p - 2) * np.abs(uh) ** 2))
        Jp = np.sum(np.abs(w) ** 2)
        dJ = 2 * np.real(np.sum(dw * np.conj(w)))
        naive = np.sqrt(np.sum(np.abs(k) ** (2 * p) * np.abs(psi) ** 2)) * npp / (1 + npp ** 2)
        rows.append((N, np1, npp, abs(Jp - npp ** 2 / 2) / (1 + npp), abs(dJ) / (1 + npp ** 2), naive,
                     max(q[0] for q in rn), max(q[1] for q in rn) / (1 + npp)))
    return rows


for p in (3, 4):
    print(f"\np = {p}:    N   |u|_(p-1)    |u|_p     |J_p-|u|^2/2|/(1+|u|_p)  |dJ_p|/(1+|u|_p^2)  without cancellation   max|r_j|_(p-j)   max|r_j|_(p+1-j)/(1+|u|_p)")
    for seed in (1, 2, 3):
        for r in test(p, seed, [8, 32, 128, 512, 2048]):
            print("   %6d %9.3f %11.4g   %14.6g   %14.6g   %14.6g   %12.5g   %12.5g" % r)
