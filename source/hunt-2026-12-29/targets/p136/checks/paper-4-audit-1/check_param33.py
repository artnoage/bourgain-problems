"""Prop. 3.3: all smallness conditions of the proof in logarithmic form, for the three applications.
For each application we print the values of l = log(1/eps) from which on (on a geometric grid up to 1e110) all conditions hold.  C0 = 1e6 stands for the constants C."""
from mpmath import mp, mpf, log, floor, ceil, sqrt
mp.dps = 200
ln2 = log(2); C0 = mpf(10) ** 6
def cstar():
    c1 = mpf(160) ** -4; c2 = c1 * mpf(10) ** -4; return mpf(10) ** -9 * c1 * c2 ** 2
def conditions(l, lrho, lka, be, A, q):
    """lrho=log rho, lka=log kappa"""
    lu = -l - log(q) + 3 * (A + 1) * be * lrho; lw = -l - log(q) + 5 * (A + 1) * be * lrho; lLa = -10 * (A + 1) * be * lrho
    m = max(1, ceil((-log(cstar()) + 20 * log(l) + 2 * lLa - lw / 2) / ln2)); K = m + 2; lKc = mpf(5) / 4 * log(K)
    dstar = log(13) + (log(K) + lLa + lw / 2) / 3
    c = {
        "(3.14) rho<=1/l": lrho <= -log(l), "(3.14) kappa": A * lrho <= lka <= -A * lrho, "(3.14) beta": 8 <= be <= l,
        "15<=1/rho": log(15) <= -lrho, "K<=l": K <= l, "(3.16) lower": 2 * m * ln2 >= log(q) + 40 * log(l) + l,
        "(3.16) upper": 2 * m * ln2 <= log(4 * q) - 2 * log(cstar()) + 40 * log(l) + l - 45 * (A + 1) * be * lrho + mpf(10) ** -20,
        "(A2): C be^2 rho^-2 K La u<=eps^(1/2)": log(C0) + 2 * log(be) - 2 * lrho + log(K) + lLa + lu <= -l / 2,
        "(A2): eps^(1/2)<=1/200": -l / 2 <= log(mpf(1) / 200),
        "(A4) r_e": (lw - lu) / 4 <= -log(20) - lKc, "r_e<=rho^8<=l^-8": (lw - lu) / 4 <= 8 * lrho + mpf(10) ** -20 and 8 * lrho <= -8 * log(l),
        "(A4) Kc La u<=1e-3": lKc + lLa + lu <= -3 * log(10), "(A4) Kc La sqrt w<=1e-8": lKc + lLa + lw / 2 <= -8 * log(10),
        "(A4) 2^-m": -m * ln2 <= log(cstar()) - 15 * lKc - 2 * lLa + lw / 2,
        "Kc^15<=l^20": 15 * lKc <= 20 * log(l),
        "delta_*<=rho/100": dstar <= lrho - log(100), "eps^(1/3)<=rho/200": -l / 3 <= lrho - log(200),
        "(iv) upper": log(16 * mp.pi * q) - 2 * log(cstar()) <= log(l),
    }
    return c, m
apps = {
    "KdV (rho=2^(-la^2/8), beta=64(l+1)^(1/2), A=1, q=1536, kappa=1e-6)": lambda l: (-(log(l + 1) / ln2) ** 2 / 8 * ln2, log(mpf(10) ** -6), 64 * sqrt(l + 1), 1, 1536),
    "NLS p=2 (rho=l^-7, kappa=l^-19, beta=8, A=3, q=64)": lambda l: (-7 * log(l), -19 * log(l), 8, 3, 64),
    "NLS p=10 (rho=l^-23, kappa=l^-51)": lambda l: (-23 * log(l), -51 * log(l), 8, 3, 64),
    "BO (rho=exp(-l^(1/2)), A=1, q=48, kappa=1e-3)": lambda l: (-sqrt(l), log(mpf(10) ** -3), 8, 1, 48),
    "BO (rho=exp(-l^(1/2)), kappa=1e3)": lambda l: (-sqrt(l), log(mpf(10) ** 3), 8, 1, 48),
    "BO (rho=l^-7, s=2)": lambda l: (-7 * log(l), log(mpf(10) ** -3), 8, 1, 48),
}
grid = [mpf(10) ** (mpf(k) / 4) for k in range(4, 441)]
for name, f in apps.items():
    last_bad = {}
    for l in grid:
        c, m = conditions(l, *f(l))
        for k, ok in c.items():
            if not ok: last_bad[k] = l
    L = max(last_bad.values()); l1 = [l for l in grid if l > L]
    assert l1, name
    c, m = conditions(l1[0], *f(l1[0]))
    print(name, "\n   all conditions hold for l >= about 1e%.1f (up to 1e110); there m/l = %.4f (1/(2 log 2) = %.4f); last to become true:" % (float(mp.log10(l1[0])), float(m / l1[0]), float(1 / (2 * ln2))), max(last_bad, key=last_bad.get))
