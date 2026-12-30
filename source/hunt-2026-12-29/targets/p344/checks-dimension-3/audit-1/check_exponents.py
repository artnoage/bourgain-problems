"""Exponents of Sections 4, 5 and 8.1 in exact rational arithmetic, for p = 2 + 2k/400, k=1..399.
Every entry is (name, margin) and the margin must be > 0.  Exponents of alpha; polylogs are absorbed by any positive margin."""
from fractions import Fraction as Fr

worst = {}


def rec(name, val, p):
    if name not in worst or val < worst[name][0]:
        worst[name] = (val, p)


for k in range(1, 400):
    p = Fr(2) + Fr(2 * k, 400)
    q = p / 2; q1 = (q + 2) / 2
    cn = (2 - q) / 100; cb = cn / 64; cp = 28 * cn / (q - 1)
    c6 = cb / 8; eI = (q - 1) / 4 * c6; c5 = (q - 1) / 8 * eI; c3 = c5 / 8; c4 = c3 / 16; cc = c4 / 16
    eB = (4 - p) / 4 * cc; c0 = (q - 1) / 16 * eB; c1 = c0 / 3
    ap = Fr(1, 2) - Fr(1, 2 ** 12); eps = Fr(1, 10)
    L = 10 * cn                      # L = alpha^L
    # --- Section 5.1
    rec("5.1 mu_1 <= alpha^{-1/2}", 1 - L - Fr(1, 2), p)
    rec("5.1 c5<=c_nu/2^8", cn / 256 - c5, p)
    rec("5.1 kappa: 2kappa'+4kappa<kappa_1/7", Fr(1, 7) - Fr(2, 32) - Fr(4, 60), p)
    # --- Lemma 5.3 : every contribution  <= alpha^{-c_nu/4}(K+1)E
    rec("5.3(0) (2-q)", (2 - q) - cn / 4, p)
    rec("5.3(0) mu_1^2", 2 * (1 - L) - Fr(1, 2), p)
    rec("5.3(1) q/2-1/4>=1/4", q / 2 - Fr(1, 2), p)
    rec("5.3(2) nu^q >= nu", (q - 1) * cn, p)
    rec("5.3(5) low", (2 - q) - 3 * cn - 2 * L - cn, p)
    rec("5.3(6) generic", L * (q - eps) - 3 * cn - cn, p)
    rec("5.3(6) weight integrable at 0", 1 - eps / 2 - Fr(1, 10), p)
    rec("5.3(7) light", cp * (q - 1) / 2 - 3 * cn - L * (2 - q) - cn, p)
    # --- Prop 5.1: each measure bound is alpha^{-p-margin}, margin >= c_nu/64
    rec("5.1 N", q * cn - cb, p)
    rec("5.1 Z", -4 * c5 + cn / 8 - cb, p)
    rec("5.1 X'", cn / 16 - 2 * q * c5 - cb, p)
    rec("5.1 Stage 2: L^8 alpha^{c_nu} alpha < alpha^{2-2c5}", 1 - 2 * c5 - 8 * L - cn, p)
    # psi(c nu_1 lambda) >= nu_1 alpha^{q-2c5}: exponent of nu_1^{q1/2} lambda^{q1/2} A^{-(q1-q)/2}
    rec("5.1 psi lower bound", (2 - 2 * c5) * q1 / 2 - (q1 - q) - cn / 16 * q1 / 2 - (q - 2 * c5 - cn / 16), p)
    # --- (8.1)-(8.3) with margin 4c1
    m = 4 * c1
    rec("8.1a", cb - eI - 2 * c5 - 2 * c6 - m, p)
    rec("8.1b", c6 * (q - 1) - c5 - eI - m, p)
    rec("8.1c", eI * (q - 1) - q * c5 - m, p)
    rec("8.2a", cc * (4 - p) - 4 * c0 - 2 * eB - m, p)
    rec("8.2b", eB * (q - 1) - p * c0 - m, p)
    rec("8.2c", 2 * (q - 1) - eB - p * c0 - m, p)
    rec("8.3a", ap * c4 - (c5 * (1 - 2 * ap) + 3 * c0 + 2 * eB + cc * (p - 2)) - m, p)
    rec("8.3b", 2 * ap * c5 - q * c3 - 3 * c0 - m, p)
    rec("8.3c", ap * c3 - q * c4 - 5 * c0 - m, p)
    # --- Section 9 interface with Prop 5.1
    H3 = max(Fr(17), 6 * (c5 + c6) / c5)          # H-3
    rec("9.1 P_{t0}|F|^2 >= alpha^{2-4c0}", 4 * c0 - 2 * c0 - 3 * c0 / 2, p)
    rec("9.1 tail", 17 * c0 / 2 - 2 * c0 - 2 * c0, p)
    rec("9.1 4c0<c3", c3 - 4 * c0, p)
    rec("9.2 level: c5+3(c5+c6)/(H-3)<2c5", 2 * c5 - c5 - 3 * (c5 + c6) / H3, p)
    rec("9.2 lightness after normalisation", (cp + 5) - 4 - cp, p)
    rec("9.2 few small windows", 2 - c5 - Fr(3, 2), p)
    rec("9.2 ch-part", eI * (q - 1) - q * c5 - c1, p)
    rec("9.2 V_ex, all blocks", c6 * (q - 1) - c5 - eI - c1, p)
    rec("9.2 total", cb - 2 * (c5 + c6) - eI - c1, p)
    rec("8.4 Ti mass", (2 * cp + 13) - (2 * cp + 10) - 2, p)
    rec("10  c1<=p c0/3", p * c0 / 3 - c1, p)

ok = True
for n, (v, p) in worst.items():
    good = v > 0 or (v == 0 and ("<=c_nu" in n or ">= alpha^{-" in n))
    ok &= v > 0
    print(f"{n:60s} min margin = {float(v):.3e} at p={float(p):.3f} {'ok' if v > 0 else '<<<<<<<< NOT POSITIVE'}")
print("all margins positive:", ok)
