# Test program of the author of the paper p136-drift-of-actions-non-local-perturbations. Subject: the numbers and elementary inequalities of Sections 2 to 6. Evidence, not a part of a proof.
"""Numbers and elementary inequalities of the paper, Sections 2 to 6. Not used in any proof.
Each line prints a name, the two sides and True/False."""
import math, itertools
from fractions import Fraction as Fr
import numpy as np
ok = True
def t(name, lhs, rel, rhs):
    global ok
    r = {'<=': lhs <= rhs, '>=': lhs >= rhs, '<': lhs < rhs, '>': lhs > rhs, '==': lhs == rhs}[rel]
    ok &= bool(r)
    print(f"{name:58s} {float(lhs):.6g} {rel} {float(rhs):.6g}  {bool(r)}")

print("Section 2")
c1 = Fr(1, 160**4); c2 = c1/10**4; cst = c1*c2**2/10**9
t("(D2) sqrt(23/12)", math.sqrt(23/12), '<=', 1.385)
t("delta_* from K Lambda sqrt(w) <= 1e-8", 13*(1e-8)**(1/3), '<=', 0.029)
t("mu_i lower", 0.979/1.385, '>=', 0.70)
t("a_i lower sqrt(.98)-.01", math.sqrt(.98)-.01, '>=', 0.979)
t("a_i upper sqrt(1.02)+.01", math.sqrt(1.02)+.01, '<=', 1.02)
t("(2.13) 1.02/0.99", 1.02/.99, '<=', 1.04)
t("(2.13) 1.04 -> 1.05", 1.04, '<=', 1.05)
# Lemma 2.3(a): on a grid of chi in [0,2], G in [0,0.006]
chi = np.linspace(0, 2, 2001)[:, None]; G = np.linspace(0, .006, 301)[None, :]
eta = .99*G+.07*chi; tau = .8*eta
worst = -np.inf; low = np.inf
for a in (.979, 1.0, 1.02):
    nb = -chi/10+tau
    H = a*nb+.505*(chi/50+tau**2)-.995*G+.005*(chi/50+tau**2)
    worst = max(worst, H.max())
beta_v = chi/10+tau*(1-chi)
t("L2.3(a) max of H-1/2 on the grid", worst, '<=', 1e-15)
t("L2.3(a) min of beta.v-(1/50)(chi+G)", (beta_v-(chi+G)/50).min(), '>=', -1e-15)
t("L2.3(a) eta<=0.146", .99*.006+.14, '<=', .146)
t("L2.3(a) 1.02+0.51 tau <=1.25", 1.02+.51*.117, '<=', 1.25)
t("L2.3(b) 1.01/0.979", 1.01/.979, '<=', 1.04)
t("L2.3(b) .5*.492/1.02", .5*.492/1.02, '>=', .24)
t("L2.3(b) 1/(4*.24)", 1/(4*.24), '<=', 1.05)
# (2.20) mean value
wm = np.inf
for b in np.linspace(.001, .25, 60):
    for x in np.concatenate([np.linspace(0, .2, 60), np.linspace(.2, 12, 200)]):
        bp = 2*x; s = np.linspace(0, 1, 2001)
        for sg in (1, -1):
            wm = min(wm, np.trapezoid(1-np.cos(b+sg*s*bp), s)/b**2)
t("(2.20) mean value / b^2 (grid)", wm, '>=', .009)
t("(2.20) 1-cos t >= .4 t^2: (3/8)", (1-math.cos(1)), '>=', .4)
xs = np.linspace(1e-3, 30, 40000)
t("(2.20) 1-|sin x|/x >= .15 min(1,x^2)", ((1-np.abs(np.sin(xs))/xs)/np.minimum(1, xs**2)).min(), '>=', .15)
t("L2.4(b) sqrt(6000)", math.sqrt(6000), '<=', 80)
t("L2.4(b) .2 a^2-.5 d^2 with a^2>=10 d^2", .2-.05, '>=', .15-1e-15)
t("L2.4(b) .0045-.0005", .0045-.0005, '>=', .004-1e-15)
t("L2.4(b) 1/.0006", 1/.0006, '<=', 1700)
t("L2.4(b) 1700^(1/4)", 1700**.25, '<=', 7)
t("L2.5 final factor", 2*(2/.99+3*1.01), '<=', 25)
t("L2.5 E_+ on G: 25(1+1/100)", 25*1.01, '<=', 25.3)
t("L2.6 2*25.3", 2*25.3, '<=', 51)
t("L2.6 8*51/.495", 8*51/.495, '<=', 825)
t("L2.6 825^(1/3)", 825**(1/3), '<=', 9.4)
t("L2.6 |X'|<=|P|+.01", math.sqrt(1.02)+.01, '<=', 1.02)
t("L2.6 9K Lambda u", 9e-3, '<=', 1)
t("L2.6 dz/dsigma", .69-.029-.01, '>=', .5)
t("Step 1: (1/25) c1 (c2/5000)^2 = c1c2^2/6.25e8", c1*(c2/5000)**2/25, '==', c1*c2**2/625000000)
t("Step 1: gain per index against linear term", c1*c2**2/625000000, '>', Fr(21, 100)*cst)
t("Step 1: new sum 100/5000", Fr(100, 5000), '<=', Fr(1, 50))
t("sigma_1 lower pi/1.02", math.pi/1.02, '>=', 3)

print("Section 3")
q = {**{a: 1 for a in (0, 4, 7, 11)}, **{b: -1 for b in (1, 2, 9, 10)}}
for k in range(4): t(f"(3.9) power sum k={k}", sum(x*n**k for n, x in q.items()), '==', 0)
t("(3.9) power sum k=4", sum(x*n**4 for n, x in q.items()), '==', 720)
t("(N3) 2^(5/8)", 2**(5/8), '<=', 2)
def lam(j): return math.log2(j+1)
def rj(j): return max(5, int(math.floor(.5*lam(j))))
Js = [j for j in range(0, 200000)]
L = [2*2**(rj(j)+1)+1 for j in Js]; s = np.concatenate([[0], np.cumsum(L)])
be = np.array([2**(rj(j)+1) for j in Js]); J = np.array(Js, float)
t("(N1) beta_j>=(j+1)^(1/2)", (be/np.sqrt(J+1)).min(), '>=', 1)
t("(N1) beta_j<=64(j+1)^(1/2)", (be/np.sqrt(J+1)).max(), '<=', 64)
t("(N1) s_j>=129j", (s[1:len(J)]/(J[1:])).min(), '>=', 129)
t("(N1) s_j<=129 j^(3/2)", (s[1:len(J)]/J[1:]**1.5).max(), '<=', 129)
worst = 0
rho = 2.0**(-np.log2(J+1)**2/8)
for j in list(range(1, 3000))+list(range(3000, 200000, 997)):
    th = 1/(4*lam(j)); jp = np.searchsorted(s[1:], (1-th)*s[j], side='right')   # smallest j' with s_{j'+1} > (1-theta)s_j
    worst = max(worst, rho[jp]/rho[j])
t("(N3) max rho_j'/rho_j (tested)", worst, '<=', 2)
t("(3.24) 6-2*1.04, 12+2*1.04 in [3,15]", 6-2.08, '>=', 3); t("", 12+2.08, '<=', 15)

print("Section 4")
t("circle: .005*pi*10 >= 1/20", .005*math.pi*10, '>=', .05)
t("x_n: .005*pi*10 >= .15", .005*math.pi*10, '>=', .15)
t("distance .2 pi*10-.1 >= 5", .2*math.pi*10-.1, '>=', 5)
t("2/.145 <= 14", 2/.145, '<=', 14)
t("56/258*(j+1)/j at j=1", 56/258*2, '<=', 1)
N = lambda lo, hi: sum(n*n for n in range(lo, hi+1, 2))
Q = 129**2*64
t("N(Y_0)", N(129, 255), '==', 2446656); t("N(Y_1)", N(387, 513), '==', 13047360)
t("N(Y_0)+N(Y_1) >= 14.5 Q", N(129, 255)+N(387, 513), '>=', 14.5*Q)
ser = sum(Fr(2*j+1)**2/Fr(4)**j for j in range(200))
t("sum 4^-j(2j+1)^2 = 164/27", abs(float(ser)-164/27), '<=', 1e-12)
t("bracket factor >= 2/3", Fr(3, 22)*Fr(29, 2)-Fr(9, 44)*Fr(164, 27), '>=', Fr(2, 3))
t("160 pi^2 (2/3 Q-1) >= 1000 Q", 160*math.pi**2*(2/3*Q-1), '>=', 1000*Q)

print("Sections 5 and 6")
t("NLS limit", 1440*(3/math.sqrt(11/6)-2/math.sqrt(4/3)), '>=', 696.3)
t("NLS exponent 45*4*8", 45*4*8, '==', 1440)
t("BO exponent 45*2*8", 45*2*8, '==', 720)
t("KdV exponent 45*2", 45*2, '==', 90)
t("BO 6/11(2160+1530)-3/4*2160 = 4320/11", Fr(6, 11)*3690-Fr(3, 4)*2160, '==', Fr(4320, 11))
t("BO 6/11(17280+4050)-3/4*17280 = -14580/11", Fr(6, 11)*21330-Fr(3, 4)*17280, '==', Fr(-14580, 11))
t("BO sqrt(6/11)", math.sqrt(6/11), '>=', .738)
t("BO 2*(.5*mu_N) >= .68", math.sqrt(6/11), '>=', .68)
print("ALL TRUE" if ok else "SOME FALSE")
