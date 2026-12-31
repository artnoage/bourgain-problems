"""High precision check of all numerical constants used in the text (Sections 2, 3) and in the audit (statement (T), Theorem 2*)."""
from mpmath import mp, mpf, e, log, exp, sqrt, pi, besseli, findroot, diff
mp.dps = 30
ok = True
def chk(name, cond, *vals):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name, *[mp.nstr(v, 8) for v in vals])

# --- Section 2
chk("theta_1 = sqrt3 e/5 < 1", sqrt(3)*e/5 < 1, sqrt(3)*e/5)
C1 = 31
chk("3 e^2 <= C_1", 3*e**2 <= C1, 3*e**2)
chk("9 e^4/4 <= 4 C_1", 9*e**4/4 <= 4*C1, 9*e**4/4)
# log16 + 4 log(4/delta) <= 4 C1 log(2/(kappa delta)) for kappa,delta<1: compare constants and slopes
chk("log16+4log4 <= 4C1 log2 and slope 4<=4C1", log(16)+4*log(4) <= 4*C1*log(2))
chk("log16+log 8^4 <= 4C1 log2", log(16)+4*log(8) <= 4*C1*log(2))
chk("(4/3)(1/5+1/4) < 1", mpf(4)/3*(mpf(1)/5+mpf(1)/4) < 1, mpf(4)/3*(mpf(1)/5+mpf(1)/4))
chk("(1/8)*(4/5)/16 = 1/160", mpf(1)/8*mpf(4)/5/16 == mpf(1)/160)
chk("1/16+3/4+1/16 < 1", mpf(1)/16+mpf(3)/4+mpf(1)/16 < 1)
# smallest admissible C_1
print("smallest C_1 that works: max(3e^2, 9e^4/16, 4 (from 16 log 2 /(4 log 2)), 1) =", mp.nstr(max(3*e**2, 9*e**4/16, mpf(4), 1), 8))
# --- Section 3 with C1: 4 C1 kappa^2 = eta/6
eta = mpf(1)
kap2 = eta/(24*C1)
chk("4 C1 kappa^2 = eta/6", abs(4*C1*kap2 - eta/6) < mpf(10)**-25)

# --- (T): Lambda0 >= 40, Y = l*Lambda0 >= 3000
L0 = mpf(40)
chk("Y/N = Lambda0 e^{-Lambda0}/(32e) < 1e-17", L0*exp(-L0)/(32*e) < mpf(10)**-17, L0*exp(-L0)/(32*e))
chk("(1/16) e^{-40/6} < 1e-4", exp(-L0/6)/16 < mpf(10)**-4, exp(-L0/6)/16)
Y = mpf(3000)
beta2 = mpf(10)**-17/8
low = Y/32 - beta2*Y/256 - log(2)
chk("Y/32 - beta^2 Y/256 - log 2 >= 0.031 Y at Y=3000 (difference is increasing in Y)", low >= mpf('0.031')*Y, low/Y)
t = mpf('0.031') - mpf(1)/64
rate = t**2*8/2     # exponent t^2 Y^2/(2 N beta^2) = 4 t^2 Y
chk("4 (0.031-1/64)^2 - 1.1e-4 > log8/3000", rate - mpf('1.1e-4') > log(8)/3000, rate, log(8)/3000)
chk("8/4096 = 1/512", mpf(8)/4096 == mpf(1)/512)
chk("log(87)+40 < 45, 32e<87", log(87)+40 < 45 and 32*e < 87, log(87)+40, 32*e)
# I_0(b) >= 1+b^2/4 >= exp(b^2/4-b^4/32), I_0(b) <= exp(b^2/4)
import itertools
good = all(besseli(0,b) >= 1+b*b/4 and log(1+b*b/4) >= b*b/4-b**4/32 and besseli(0,b) <= exp(b*b/4) for b in [mpf(i)/20 for i in range(0,41)])
chk("I_0 bounds on a grid in [0,2]", good)
# --- Lemma 2 with general Lambda0 >= 0:  (1/16) x e^{-x/6} <= 1/7
chk("max_x x e^{-x/6}/16 = 6/(16 e) <= 1/7", 6/(16*e) <= mpf(1)/7, 6/(16*e))
# --- Theorem 2*: 48 e <= sqrt(K) log K for K >= 1000
chk("sqrt(1000) log 1000 >= 48 e", sqrt(1000)*log(1000) >= 48*e, sqrt(1000)*log(1000), 48*e)
print("ALL OK" if ok else "SOMETHING FAILED")
