# Lemma 4.1: sup of sum |chi_i| over G in the right half plane; bound |chi_i| <= 2/(1+2^i Re G)
from mpmath import mp, mpf, mpc, pi, exp, quad, inf
mp.dps = 30
def S(G, M=70):
    s = mpf(0); worst = mpf(0)
    for i in range(-M, M+1):
        a = 1/(1+mpf(2)**i*G); b = 1/(1+mpf(2)**(i+1)*G)
        c = abs(a-b)
        s += c
        worst = max(worst, c*(1+mpf(2)**i*G.real)/2)
    return s, worst
best = (0, None)
wmax = 0
for ph in [0, 0.3, 0.6, 0.9, 1.2, 1.4, 1.5, 1.55, 1.57, 1.5707, 1.570796]:
    for k in range(12):
        r = mpf(2)**(mpf(k)/12)
        G = r*exp(mpc(0, ph))
        s, w = S(G)
        wmax = max(wmax, w)
        if s > best[0]: best = (s, (ph, k))
print("max sum|chi_i| =", mp.nstr(best[0], 12), "at", best[1], " pi/2 =", mp.nstr(pi/2, 12))
print("max |chi_i|(1+2^i v)/2 =", mp.nstr(wmax, 8), "(must be <= 1)")
# integral bound for G = r e^{i phi}: int_0^inf |G|/|1+tG|^2 dt  = phi/sin(phi)
for ph in [0.0001, 0.5, 1.0, 1.5, 1.5707]:
    G = exp(mpc(0, ph))
    v = quad(lambda t: abs(G)/abs(1+t*G)**2, [0, 1, 10, inf])
    print(ph, mp.nstr(v, 10), mp.nstr(ph/mp.sin(ph), 10))
