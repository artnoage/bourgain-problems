"""Bookkeeping of ALL parameter inequalities used in core-RESULT.md, Sections 1-6.
Each inequality is compared in the logarithmic domain with 60 digits; the unnamed absolute constants are replaced by
C = CC (large) and c = 1/CC (small), so a True for Lambda = 10^X means: true for that Lambda with these constants.
This is a check of exponents, not a proof (the proofs are the hand computations in the report)."""
from mpmath import mp, mpf, log, exp, floor, sqrt
import sys
mp.dps = 60

CC = mpf(10) ** 4      # absolute constants C
c0 = mpf(10) ** -4     # constant of (I4)
C0 = mpf(10) ** 4      # constant of (I1)
lgC = log(CC)
C3 = 2000


def run(X, verbose=False):
    Lam = mpf(10) ** X
    L = log(Lam)
    lam = 1 / Lam
    bad = []
    count = [0]

    def ck(name, small, big):
        """asserts small <= big"""
        count[0] += 1
        if not small <= big:
            bad.append(name)

    lgM = (C3 + 400) * L
    lgA0 = (C3 + 275) * L
    N1 = floor(Lam ** C3)
    # ---------------- Section 1
    c1 = mpf(1) / 50000
    n0 = Lam ** 3
    logrho0 = -Lam ** (mpf(1) / 100)
    ck("L1.1a c1", 2 * c1 * Lam, lam ** 2 * (n0 / 2 - 1) / 10368)
    ck("L1.1a |We_x|", c1 * Lam / 2, logrho0 + c1 * Lam)
    ck("L1.1a p0 small (1)", lgC + 131 * L + logrho0, log(c1) - 2 * L - log(8) - lgC)
    ck("L1.1a p0 small (2)", -c1 * Lam, log(c1) - 2 * L - log(8) - lgC)
    ck("L1.1a rate", lam ** 6, c1 * lam ** 2 / (4 * (n0 + 1)))
    ck("L1.1b conj", 4 * lam ** 3 * (log(2) + L / 3), log(2))
    # (d): s >= Lam^7/2, increments CC*Lam^6, end terms 2 CC Lam^6
    s = Lam ** 7 / 2
    ck("L1.1d end terms", 2 * CC * Lam ** 6, s / 2)
    ck("L1.1d Azuma", lam ** 13 * 2, 1 / (8 * CC ** 2 * Lam ** 12))
    # Prop 1.2
    n2log = Lam ** (mpf(1) / 100) / 2
    lgeps2 = lgC + 195 * L - n2log / 2
    lgdelta = -(C3 + 7) * L
    ck("P1.2 eps2/delta^2", lgeps2 - 2 * lgdelta, -lgC)
    ck("P1.2 frequency window", 130 * L, n2log)
    K0 = Lam ** (C3 + 7)
    q = Lam ** (mpf(1) / 3)
    ck("P1.2 (1+2delta)^K0", 2 * exp(lgdelta) * (K0 + 1), mpf(4))
    ck("P1.2 rate q", C0 * lam ** (mpf(1) / 3) * (q + 1), 2 * C0)
    ck("P1.2 tail", lgC + 2 * Lam ** C3 - lam ** 6 * q * K0, 0)
    ck("P1.2 final", lgC + (269 + C3 + mpf(2) / 3) * L, (C3 + 275) * L)
    # ---------------- Section 2
    c5 = mpf(1) / 33
    lgdl = -N1 ** c5 / 2
    # sum_{N>=N1} exp(-N^c5) <= C*N1*exp(-N1^c5) (crude) , C4=CC
    ck("P2.2 delta", lgC + 2 * log(N1) + lgC - N1 ** c5, lgdl)
    for qq in (2, 4):
        lgK0 = lgC + lgA0
        lgeps3 = log(2) + lgM - mpf(N1) / 2
        ck(f"P2.1 hypothesis q={qq}", qq * (lgC + 133 * L + lgK0) + log(2) + max(lgdl, lgeps3), 0)
        ck(f"P2.2 output q={qq}", (qq - 1) * (lgC + 133 * L + lgK0 + lgA0) / qq + (log(4) / 2 if qq == 2 else 0),
           lgM if qq == 2 else 2 * lgM)
    ck("H(N1)", log(2) + lgA0, 2 * lgM)
    ck("nu(2I)<1/4", log(20) + lgA0 - N1, log(mpf(1) / 4))
    ck("R^2/4>=R+1", N1 + 1, mpf(N1) ** 2 / 4)
    ck("3R'+1<=R^2 at R'=R^2/4", 3 * mpf(N1) ** 2 / 4 + 1, mpf(N1) ** 2)
    # ---------------- Section 3, Z>=M^20
    for lgZ in (20 * lgM, 200 * lgM, mpf(10) ** 6 * lgM):
        m0 = Lam ** 7 * lgZ
        al = lam ** 3
        ck("P3.2 G^c", lgC + 20 * lgZ - lam ** 6 * m0, -lgZ)
        ck("P3.2 g^-1 X", log(32) + 2 * lgM - 2 * 10 * Lam ** 3 * lgZ, -log(4) - 2 * lgZ)
        ck("P3.2 F diff", log(Lam ** 7) + al * lgZ * mpf(3) / 2 - 20 * lgZ, -lgZ)
        ck("P3.2 product", lgC + 2 * lgM - lgZ / 2, lgM - lgZ / 4)
        ck("P3.2 step4", lgC + 7 * L + al * lgZ - lam ** 6 * m0, lgM - lgZ / 4)
        ck("P3.2 1/8", 2 * lgC + lgM - lgZ / 4, -lgZ / 8)
        ck("P3.2 rate", lam ** 8, lam ** 7 / 48)
        ck("P3.2 prefactor", lgC + lgZ / 8, lgZ)
        ck("P3.2 errors", lgC - lgZ / 2, lgM - lgZ / 4)
    # Lemma 3.3 / 4.1 for D>=Lam^26
    for D in (Lam ** 26, Lam ** 40, Lam ** 400):
        n = Lam ** 10 * D
        ck("L3.3 M^100", 100 * lgM, D / 100)
        ck("L3.3 dev s>=Lam^7", Lam ** 7, D / 100)
        ck("L3.3 dev", lam ** 24 * D, lam ** 13 * (D / 20) ** 2 / (2 * n))
        ck("L3.3 p_w small", log(2) + max(lgC + lgM - D / 32, lgC + D / 8 - lam ** 6 * n), -D / 40)
        ck("L3.3 low zeta phase", 20 * lgM, D / 2)
        ck("L3.3 low zeta", lgC + log(D) + 20 * lgM - D / 2, -D / 4)
        ck("L3.3 mid derivs", 4 * (lgC + mpf('12.2') * D), 60 * D)
        ck("L3.3 mid", lgC + log(D) + 60 * D - lam ** 8 * n, -D)
        ck("L3.3 high derivs", 3 * (lgC + mpf('12.2') * D), 39 * D)
        ck("L3.3 high", lgC + log(D) + 39 * D - 80 * D, -D)
        ck("L3.3 total", log(6) + max(-lam ** 24 * D, -D / 40), -lam ** 25 * D)
        # Lemma 4.1
        Llow, Lup = lam ** 2 / 20736, C0 * lam ** (mpf(1) / 3)
        ck("L4.1 s>=10D", 10 * D, 2 * n * Llow)
        ck("L4.1 s<=Lam^10 D", 2 * (n + 1) * Lup, n)
        ck("L4.1 G_q dev", lam ** 24 * D, lam ** 13 * (D / 100) ** 2 / (2 * n))
        ck("L4.1 G_q dir", log(2) + max(lgC + lgM - D / 200, lgC + D / 100 - lam ** 6 * n), -lam ** 24 * D)
        ck("L4.1 G_q total", log(12) - lam ** 24 * D, -lam ** 25 * D)
        ck("L4.1 window", lgC + 2 * D, n)          # j-s >= Lam^10 D is much larger than D
        ck("L4.1 err", lgC - mpf('0.9') * D, -lam ** 25 * D)
        ck("L4.1 final", -lam ** 25 * D / 2 + lgC, -lam ** 26 * D)
    # ---------------- Section 5
    for NN in (mpf(N1), mpf(N1) ** mpf('1.01'), mpf(N1) ** 2, mpf(N1) ** 30, mpf(N1) ** 1000):
        l0 = floor(NN ** (mpf(1) / 16))
        b = sqrt(l0)
        a = Lam ** 11
        t0 = 2 * l0 ** 6
        ck("5.1 b>=Lam^61", Lam ** 61, b)
        ck("5.1 b/1000", 10 * lgM + 10 * log(NN), b / 1000)
        ist = 4 * a * log(200 * l0 ** 5 / c0) + 2
        ck("5.1 i*", ist, Lam ** 12 * log(NN))
        ck("5.1 i*<=lam b", Lam ** 12 * log(NN), lam * b)
        tmin = c0 * l0 / 200
        Dmin = tmin / a
        ck("5.1 Dmin", lam ** 12 * l0, Dmin)
        ck("5.1 Dmin2", Lam ** 49 * b, lam ** 12 * l0)
        ck("5.1 t0", t0, sqrt(NN))
        # depth of W_{l0}
        ck("5.2 u(W_l0)", 2 * (log(4) + 2 * L / 3) + 2 * C0 * lam ** (mpf(1) / 3) * l0, c0 * l0 / 100)
        ck("5.2 D0/100", c0 * l0 / 100 + 3, t0 / a / 100)
        ck("5.2 tau0<tau1", c0 * l0 / 100 + 3, t0 / a / 4)
        ck("5.2 l_max", lam ** 3 * NN + lgC - lam ** 6 * NN ** 2, -NN)
        ck("5.3 radius", l0 * log(3) - (t0 - 5 * t0 / a), -l0 ** mpf('5.5'))
        ck("I4 range", L, l0)
        ck("Gamma_i*", mpf('0.7') * c0 * l0, mpf('0.99') * c0 * l0 - 3 * b * ist)
        ck("P5.1 volume", lgC + 3 * c0 * l0 / 100 - mpf('0.7') * c0 * l0, -mpf('0.6') * c0 * l0)
        ck("P5.1 k-sum", log(2 * NN + 1) + lgC - mpf('0.6') * c0 * l0, -b)
        ck("P5.1 total", log(3) + max(-NN, log(ist) - b / 20, -b), -b / 22)
        for D in (Dmin, t0 / a):
            s2 = CC * Lam ** 2 * D
            ck("5.a prob", log(2 + 4 * s2) - lam ** 15 * D / CC, -b)
            ck("5.a s>=Lam^7", Lam ** 7, D / 100)
            ck("5.4 D>=Lam^26", Lam ** 26, D)
            ck("5.4 j>=2Lam^10 D", 2 * Lam ** 10 * D, (a - 5) * D)
            ck("5.4 lam^26 D>=b", b, lam ** 26 * D)
            ck("5.e j'>=U", D / 2, (a - mpf('4.25')) * D)
            Uh = D / 2
            ck("5.e M_kappa", lgC + log(Uh + 1) + 2 * lgM + b / 2, b)
            ck("5.e Cheb", log(NN ** 2 + 1) + log(Uh + 1) + log(2) + 2 * lgM - b / 4, -b / 5)
        ck("5.d", lgC + 2 * log(NN) - b, -b / 2)
        ck("5.e Y0", lgC + lgM - b / 16, -b / 19)
        ck("L5.2 total", log(4) + max(-b, -b / 2, -b / 19, -b / 5), -b / 20)
        ck("5.e rho'", log(5), b / 8)
        ck("5.4 total", log(3) + lgC + max(-b / 22, log(ist + 1) - b / 2, lgM - b / 4), -b / 23)
        ck("5.4 c5", NN ** (mpf(1) / 33), b / 23)
    # Section 6
    ck("6.3 tail sum", lgC + mpf(4) / 3 * lgM + 2 * log(N1) - mpf(N1) ** c5 / 3, -lgC)
    return bad, count[0]


for X in [int(x) for x in sys.argv[1:]] or [10, 100, 300, 350, 400, 500, 1000, 3000]:
    bad, n = run(X)
    print(f"Lambda=10^{X}: {n} inequalities, false: {sorted(set(bad)) if bad else 'none'}")
