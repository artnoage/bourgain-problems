"""Exact atoms of W_m^* at special parameters; check of  T^2 = A_+ (1+v^-1)/2 (1+u)/2 A_+  and of  max atom(W_2k) <= ||q||^k with ||q|| independent of E."""
from fractions import Fraction as F
from collections import defaultdict
import sympy as sp
def mul(a, b): return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
def inv(a): return (a[3], -a[1], -a[2], a[0])
def A(E, l, v): return (E-l*v, F(-1), F(1), F(0))
def atoms(E, l, M):
    d = {(F(1), F(0), F(0), F(1)): 1}; out = []
    Ap, Am = A(E, l, 1), A(E, l, -1)
    for m in range(1, M+1):
        n = defaultdict(int)
        for g, c in d.items(): n[mul(g, Ap)] += c; n[mul(g, Am)] += c
        d = n; out.append((max(d.values()), len(d)))
    return out
# identity T^2
E, l = F(3, 7), F(2, 5); Ap, Am = A(E, l, 1), A(E, l, -1); I = (F(1), F(0), F(0), F(1))
u, v = mul(Am, inv(Ap)), mul(inv(Am), Ap)
lhs = sorted(mul(a, b) for a in (Ap, Am) for b in (Ap, Am))
rhs = sorted(mul(mul(mul(Ap, x), y), Ap) for x in (I, inv(v)) for y in (I, u))
assert lhs == rhs; print("T^2 identity: OK (as multisets of group elements)")
for l in (F(1, 2), F(1, 4), F(1, 3)):
    for E in (F(0), F(1, 2), F(1), F(3, 2), F(7, 5)):
        r = atoms(E, l, 15)
        print(f"la={l} E={E}: max atom of W_m, m=3,6,9,12,15:", " ".join("%.4f" % (r[m-1][0]/2**m) for m in (3, 6, 9, 12, 15)), " exp(-c0 m) at 15: %.5f" % (2.718281828**(-15/194400)))
# free case: norm of (1+v^-1)(1+u)/4: free multiplicative convolution of two arcsine laws
w, z = sp.symbols('w z')
chi = w*(2+w)**2/(16*(1+w)**3)
crit = sp.solve(sp.numer(sp.together(sp.diff(chi, w))), w); print("critical points", crit, " chi(2)=", chi.subs(w, 2), " => ||q||^2 = 1/(16*chi(2)) =", sp.Rational(1, 16)/chi.subs(w, 2))
# moments of ab by series inversion (Lagrange): m_n = (1/n)[w^{n-1}] (w/chi)^n ; ratio -> 27/2
def mom(n):
    ser = sp.series((16*(1+w)**3/(2+w)**2)**n, w, 0, n).removeO(); return sp.expand(ser).coeff(w, n-1)/n
ms = [mom(n) for n in range(1, 9)]; print("moments tau((ab)^n):", ms)
