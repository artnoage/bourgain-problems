"""Exact (rational) check of the exponents used in Sections 4 to 10 of [G] for general d.
Every line is an inequality between rational numbers; beta is taken as large as allowed (1/100),
gamma_0 is kept as a unit (all rates are multiples of gamma_0)."""
from fractions import Fraction as F

kap = F(1, 32); ns = F(11, 8); s = F(1, 10); beta = F(1, 100)
nu, tau, I, Ih = ns - 3*kap, ns - 2*kap, ns - kap, 1 + kap
loss = kap/500          # (4.5): total loss allowed for one use of "prec"
ok = True
def chk(name, cond):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)

chk("(4.2) I^2 = nu I a^{2k}", 2*I == nu + I + 2*kap)
chk("(4.2) a^{2n*} = nu I a^{4k}", 2*ns == nu + I + 4*kap)
for d in (1, 2, 3, 4, 10):
    print("--- d =", d)
    K0 = 56*d + 41
    M0 = max(4*K0/beta, F(200*d))
    c0 = 40*(3*ns + 24 + 2*d)              # C_0 * gamma_0
    chk(f"M_0 >= 400(56d+41) = {400*K0}", M0 >= 400*K0)
    chk("sums sum_j a_j^x, x >= 1/128 converge with M_0 = 200 d only", F(200*d, 128) > d)
    chk("rho_0/gamma_0 <= 10^-5", beta/c0 <= F(1, 10**5))
    chk("(4.4): 100 rho_0 <= gamma/10 for gamma = gamma_0/100", 100*beta/c0 <= F(1, 1000))
    chk("Lemma 8: gamma_0 C_0/2 >= 20", c0/2 >= 20)
    chk("6.5 (1): distance of j to a maximum <= rho_j", F(3, 2)*beta <= c0)
    chk("6.5 (2): |tilde q - q| << a^{1/2}", tau - (1+kap)/2 - loss > F(1, 2))
    chk("6.5 (2): 8 sum a^{1/4}", tau - 1 - 2*kap == F(1, 4))
    chk("6.5 (3): exponent 7/32 -> 1/8", nu - (1+2*kap) == F(7, 32) and F(7, 32) - loss > F(1, 8))
    chk("6.5 (3): volume, exponent 1/64", F(200*d, 64) > d)
    chk("7.1: weight exponent s I + 2 tau <= 2.1 n*", s*I + 2*tau <= F(21, 10)*ns)
    chk("7.1: 2.1 n*(1+beta) + loss <= 3 n*", F(21, 10)*ns*(1+beta) + loss <= 3*ns)
    # Lemma 11(b), text version: sum over k and R
    chk("11(b): rate 7 rho_0 < gamma_0/40", 7*beta/c0 < F(1, 40))
    chk("11(b): exponent of a_k >= 23+2d", c0/40 - 3*ns - 4*s*beta >= 23 + 2*d)
    # Lemma 11(b), second derivation: sum over x
    t = F(100, 101)*c0                     # t >= (100/101) C_0 log(1/a_x)
    ex = t/20 - (s*I + 2*tau)*(1+beta) - 4*s*beta*(1+beta) - loss
    chk(f"11(b) second derivation: exponent of a_x = {float(ex):.3f} >= 56", ex >= 56)
    chk("11(b) second derivation: rate", (3+1)*beta/c0 + F(1, 25) <= F(1, 20))
    chk("11(b) second derivation without 2d in C_0: exponent >= 50 > 20",
        F(100, 101)*40*(3*ns+24)/20 - (s*I+2*tau)*(1+beta) - 4*s*beta*(1+beta) - loss >= 50)
    K1 = -(-(10*(3*ns + 23 + 2*d))//1)     # ceiling
    K2 = -(-(5*(3*ns + 23 + 2*d)/kap)//1) - 1
    chk(f"K_1 = {K1}: (5.7)", F(K1, 10) >= 3*ns + 23 + 2*d)
    chk(f"K_2 = {K2}: (8.1)", F(K2+1, 5)*kap >= 3*ns + 23 + 2*d)
    chk("(7.11): K_1 + 2 - I >= 3 + loss", K1 + 2 - I >= 3 + loss)
    chk("(9.10): exponent gamma_0 C_0/8 - 4 beta >= 2", c0/8 - 4*beta >= 2)
    chk("10.3: 8 rho_0/gamma_0 <= 10^-4", 8*beta/c0 <= F(1, 10**4))
    chk("10.3: l^2 convergence, exponent 1-6 beta", (1 - 6*beta)*200*d > d)
    chk("10.3: lower bound 2 - 2 beta > 7/4", 2 - 2*beta > F(7, 4))
    chk("10.4: gamma_0 C_0/16 - 2 beta >= 2", c0/16 - 2*beta >= 2)
    chk("10.4: gamma_0 C_0/2 - 4 beta >= 10", c0/2 - 4*beta >= 10)
    # sqrt 2 (2/3)^d < 1 for all d >= 1 : square it
    chk("10.3: 2 (4/9)^d < 1", 2*F(4, 9)**d < 1)
    chk("1.4: second moment: (99/100) not needed; M_0 - d > 2", 200*d - d > 2)
    chk("1.4: second moment for every profile: 0.99*200 d - 2 > d", F(99, 100)*200*d - 2 > d)
print("ALL OK" if ok else "SOME CHECK FAILED")
