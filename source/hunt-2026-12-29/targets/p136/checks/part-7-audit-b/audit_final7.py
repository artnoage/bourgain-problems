#!/usr/bin/env python3
"""Last check of single numbers quoted in AUDIT-PART-7-B.md. Exact (Fractions) except where 'float' is said."""
from fractions import Fraction as Fr
import math
PLUS, MINUS = (0,4,7,11), (1,2,9,10)
def q(t):
    d = {t+a: 1 for a in PLUS}; d.update({t+b: -1 for b in MINUS}); return d
def J0(m, rho):
    J = {}
    for j in range(m+2):
        rj = max(Fr(1, 2**j), rho); c = 2*j
        for t, use in ((24*c+1, j <= m), (24*c+13, True)):
            if use:
                for a in PLUS+MINUS: J[t+a] = (12 if a in (4,7) else 6)*rj
    J[24*2*m+4] = rho
    return J
# 1. S_1 of the reference actions
for m, rho in ((1, Fr(1,4)), (2, Fr(1,10)), (12, Fr(1,10**6))):
    print("S_1(J^0), m =", m, ":", float(sum(J0(m, rho).values())))
# 2. gamma_4 = 0: the mode 4 is not in E for m >= 1
assert all(4 not in J0(m, Fr(1,100)) for m in range(1, 8)); print("ok   4 is not in E, m=1..7;  1,2,3 are in E:", all(n in J0(3, Fr(1,100)) for n in (1,2,3)))
# 3. change of lambda_n = n - S_{n+1}, all n, for P: mu_0 v_0 -> mu_N v_N (in units of kappa), exact in terms of p_y = P_{y_0}=P_{y_1}, p_d
def dlam(m, dpd, dpy):
    v = {}
    for j in range(m+1):
        for n, x in q(48*j+1).items(): v[n] = v.get(n, 0)+2*dpd[j]*x
    for j in range(m+2):
        for n, x in q(48*j+13).items(): v[n] = v.get(n, 0)+2*dpy[j]*x
    N = max(v); S = [Fr(0)]*(N+3)
    for n in range(N, 0, -1): S[n] = S[n+1]+v.get(n, 0)
    return {n: -S[n+1] for n in range(N+1) if S[n+1] != 0}
m = 3; muN, mu0 = Fr(7385, 10000), Fr(8660, 10000)
d = dlam(m, [(muN-mu0)/2**j for j in range(m+1)], [muN/2, muN/2]+[Fr(0)]*m)
big = sorted(n for n, x in d.items() if abs(x) == muN)
print("n with |d lambda_n| = 2|dP_{y_0}|, all n:", big, "  among n<24:", [n for n in big if n < 24])
assert [n for n in big if n < 24] == [13,15,16,20,21,23]
# 4. numbers of 4.1
Q = lambda a, b: sum(Fr(a*j+b, 4**j) for j in range(200))
A = Q(3456, 432); print("sum 4^-j(3456j+432) =", round(float(A), 12), "  (1296+4752)/4 =", Fr(1296+4752, 4), "  72*13+360, 72*61+360 =", 72*13+360, 72*61+360)
assert abs(A-2112) < Fr(1, 10**50)
assert -(Fr(6,11)*(2112+1512)-Fr(3,4)*2112) == Fr(-4320, 11); assert Fr(6,11)*(17280+4050)-Fr(3,4)*17280 == Fr(-14580, 11); print("ok   -4320/11, -14580/11 from 2112, 1512, 17280, 4050")
# 5. one-gap example: directly and by (40.17)
for N in (1, 2, 3, 7):
    for c in (Fr(1,3), Fr(5,2)):
        g = {N: N*c}; S = {n: (N*c if n <= N else 0) for n in range(1, N+2)}; E2 = N*g[N]
        assert E2*E2/2 + N**3*g[N] - 3*sum((n-Fr(1,2))*S[n]**2 for n in S) + sum(x**3 for x in S.values()) == N**4*(c-c*c+c**3)
print("ok   E_4 = N^4(c-c^2+c^3) for gamma_N = N c")
# direct computation from the Fourier coefficients r^k (float)
r = 0.6; c = r*r/(1-r*r); K = 400
Lg = [-c]+[(1-c)*r**k for k in range(1, K)]                      # (1-c) g - c
g = [0.0]+[r**k for k in range(1, K)]
Tu = [sum(g[k-l]*g[l] for l in range(1, k)) + sum(r**(l-k)*r**l for l in range(k+1, K)) for k in range(60)]   # Pi(u g), u=g+conj g
assert max(abs(k*g[k]-Tu[k]-Lg[k]) for k in range(60)) < 1e-12
print("ok   L_u g = (1-c) g - c (float);  |L_u g|^2 =", sum(x*x for x in Lg), " c-c^2+c^3 =", c-c*c+c**3)
# 6. correction by the switch mode, exact, random values
import random
random.seed(3)
for _ in range(50):
    k, rho, rm, p, R = (Fr(random.randint(1, 99), random.randint(1, 99)) for _ in range(5)); t = random.randint(1, 500)
    sig = {1:-1,3:1,4:1,8:-1,9:-1,11:1}; w = {1:9,3:7,4:7,8:3,9:3,11:1}
    def f(p, sw): return sum(-3*(t+a-Fr(1,2))*x**2+x**3 for a in sig for x in [k*(6*rm*w[a]+R+(rho if sw and a <= 3 else 0)+2*p*sig[a])])
    corr = (f(p, 1)-f(0, 1))-(f(p, 0)-f(0, 0))
    assert corr == -24*k**2*rho*p-144*k**3*rho*rm*p+24*k**3*rho*p**2
    assert f(p, 0)-f(0, 0) == -k**2*p**2*(72*t+396)+k**3*p**2*(2160*rm+72*R)
print("ok   block formula and correction by the switch mode (all n outside the six positions do not depend on p)")
# 7. other small numbers
assert 12+Fr(208,100) == Fr(1408,100) and 12+Fr(4,100) == Fr(1204,100); assert (14-12)**2 > 3
print("ok   14.08, 12.04, 12+sqrt3<14;  102*0.1/115 =", 10.2/115, " (102/115)/(1-0.0887) =", (102/115)/(1-10.2/115))
print("ALL OK")
