"""Exponents of Proposition 7.1, re-derived from the ingredients (not copied from the text), exact arithmetic.

Powers of A are tracked as linear forms.  qp = q', eps3, eps4, eps5, cV, cA = c_A^+.
"""
from fractions import Fraction as F
import sympy as sp

qp, e3, e4, e5, cV, cA, q0 = sp.symbols("qp e3 e4 e5 cV cA q0", positive=True)
n = sp.symbols("n", positive=True)

# weight on Omega_R: Sigma >= A^(2-cV) and qp-2<0  => Sigma^(qp-2) <= A^((qp-2)(2-cV))
wt = (qp - 2) * (2 - cV)

# --- step 2: |T1|^2 <= C Sigma * sum L_P*(|U_l|^2 1{max>A^(1+e4)});  Sigma <= A^(2+cV)
#     1{V>A^(1+e4)} <= A^(-(2qp-2)(1+e4)) V^(2qp-2);  int V_h^(2qp-2)|U_l|^2 <= A^(2 e3) E_l
step2 = wt + (2 + cV) - (2 * qp - 2) * (1 + e4) + 2 * e3
print("step2 - text =", sp.simplify(step2 - ((3 - qp) * cV + 2 * e3 - (2 * qp - 2) * e4)))

# --- step 3: |T2| <= A^(2-e5) sqrt(a_R);  |Omega_R| <= A^(-(2-cV) qp) E
step3 = wt + 2 * (2 - e5) - (2 - cV) * qp
print("step3 - text =", sp.simplify(step3 - (2 * cV - 2 * e5)))

# --- step 4: Exc_R: c A^(2-cV) <= A^(-(2qp-2)(1+e5)) sum m W^(2qp)
exc = -(2 - cV) - (2 * qp - 2) * (1 + e5)
print("|Exc| exponent - text =", sp.simplify(exc - (-2 * qp + cV - (2 * qp - 2) * e5)))
step4 = wt + 2 * (2 + 2 * e4) + exc
print("step4 - text =", sp.simplify(step4 - ((3 - qp) * cV + 4 * e4 - (2 * qp - 2) * e5)))

# --- step 5: t = A^(1-2 e5); |T3|^2 <= sqrt(a) A^(4+4e4) sum c int L 1;  (n-2) factors A^(cV+2 e5)
step5 = wt + 4 + 4 * e4 + (n - 2) * (cV + 2 * e5) - (1 - 2 * e5) * (2 * q0 + cA) + e3
rest = sp.expand(step5 - (2 * qp - 2 * q0 - cA))
print("step5 = 2q' - 2q0 - cA^+ + (", sp.collect(rest, [cV, e3, e4, e5]), ")")

# --- step 1: exponents of the discarded pairs, times eps3: q'-1, (q'-1)^2/q', (q'-1)/q', 1/q'
print("\nchecks for n = 4,5,6,... with q' in [q0 - cV, q0), eps5=e, eps4=e^2, eps3=e^3, cV=e^4")
for N in (4, 5, 6, 7, 10, 20):
    q_0 = F(N - 1, N - 2)
    for cAp in (F(1, 10), F(1, 1000), F(1, 10 ** 6)):
        # take e = cAp/(100 n) (also <= 1/(4 n^2) etc.)
        e = min(cAp / (100 * N), F(1, 16 * N * N))
        eps5, eps4, eps3, c_V = e, e ** 2, e ** 3, e ** 4
        ok = True
        margins = {}
        for q_p in (q_0 - c_V, q_0 - c_V / 2, q_0 - c_V / 10 ** 6):
            s1 = -eps3 * min(q_p - 1, (q_p - 1) ** 2 / q_p, (q_p - 1) / q_p, 1 / q_p)
            s2 = (3 - q_p) * c_V + 2 * eps3 - (2 * q_p - 2) * eps4
            s3 = 2 * c_V - 2 * eps5
            s4 = (3 - q_p) * c_V + 4 * eps4 - (2 * q_p - 2) * eps5
            s5 = (q_p - 2) * (2 - c_V) + 4 + 4 * eps4 + (N - 2) * (c_V + 2 * eps5) - (1 - 2 * eps5) * (2 * q_0 + cAp) + eps3
            ok &= s1 <= -eps3 / (2 * N * N) and eps3 / (2 * N * N) >= 2 * c_V
            ok &= s2 <= -eps4 / N and s3 <= -eps5 and s4 <= -eps5 / N and s5 <= -cAp / 2
            ok &= max(s1, s2, s3, s4, s5) <= -2 * c_V          # room for constants and logs
            ok &= q_p - 1 >= F(1, N) and c_V <= cAp / 2 and q_p >= q_0 - cAp / 2
            ok &= 2 * eps5 > c_V / 2                           # t = A^(1-2eps5) below c A^(1-cV/2)
            ok &= eps4 <= eps5                                 # V_h, V_l >= t in the case (3)
            margins[float(q_p)] = [float(x) for x in (s1, s2, s3, s4, s5)]
        print(N, float(cAp), "e=%.2e" % float(e), "OK" if ok else "FAIL")
        assert ok

# the general inequality (q'-1)^2/q' >= 1/(n(n+1)) > 1/(2 n^2) for q' >= 1+1/n
x = sp.symbols("x", positive=True)
print("\n(x^2/(1+x))' =", sp.factor(sp.diff(x ** 2 / (1 + x), x)), "; at x=1/n:", sp.factor((1 / n) ** 2 / (1 + 1 / n)))
