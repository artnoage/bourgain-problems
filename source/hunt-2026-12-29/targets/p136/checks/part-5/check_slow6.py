# Exact tests for Section 30.7 (d = 1, G = 1, lambda = L symbolic number), rational arithmetic only.
# (1) resonant part of (1/2){H_4,chi_2} on the modes -3..6 (inner index unrestricted) = -(L^2/2) sum_{a!=b} I_a^2 I_b/(a-b)^2
# (2) the constants in the slow system: with I = e^2 J, sigma = -L e^2 t the function -(Z_4+Z_6+M P)/(L e^4) is
#     (1/2)|J|^2 - (sum J)^2 + e^2 (L/2) sum J_a^2 J_b/(a-b)^2 - e^4 (sum J) sum g_k prod J^{|k|/2} cos
from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict
L = F(3, 7)
modes = range(-3, 7)
def inv(n1, n2, m, l):              # 1/Omega, 0 for a trivial quadruple
    if sorted((n1, n2)) == sorted((m, l)): return F(0)
    return F(1, n1*n1 + n2*n2 - m*m - l*l)
co = defaultdict(F)
for n in product(modes, repeat=3):
    for m1, m2 in product(modes, repeat=2):
        m3 = sum(n) - m1 - m2
        if m3 not in modes: continue
        if sum(x*x for x in n) != m1*m1 + m2*m2 + m3*m3: continue
        l = n[0] + n[1] - m1
        co[tuple(sorted(n)), tuple(sorted((m1, m2, m3)))] += L*L/2*(inv(n[0], n[1], m1, l) - inv(l, n[2], m2, m3))
phase = [k for k in co if k[0] != k[1]]
print('phase dependent resonant sextic monomials:', len(phase), ' non-zero coefficients:', sum(co[k] != 0 for k in phase))
bad = 0; cnt = 0
for (n, m), c in co.items():
    if n != m: continue
    cnt += 1
    s = set(n)
    if len(s) == 2:
        a = max(s, key=n.count); b = min(s, key=n.count)
        e = -L*L/2/F((a-b)**2)
    else: e = F(0)
    bad += (c != e)
print('monomials in the actions:', cnt, ' different from (30.10):', bad)
# (2) constants
e = F(1, 5); J = {0: F(1), 1: F(2, 3), 3: F(5, 4)}
I = {k: e**2*v for k, v in J.items()}
M = sum(I.values()); S = sum(J.values())
Z4 = L*M**2 - L/2*sum(v*v for v in I.values())
Z6 = -L*L/2*sum(I[a]**2*I[b]/F((a-b)**2) for a in I for b in I if a != b)
P = L*e**6*F(9, 11)                 # P = L e^6 * (sum g_k prod J cos), the bracket is called 9/11
lhs = -(Z4 + Z6 + M*P)/(L*e**4)
rhs = F(1, 2)*sum(v*v for v in J.values()) - S**2 + e**2*L/2*sum(J[a]**2*J[b]/F((a-b)**2) for a in J for b in J if a != b) - e**4*S*F(9, 11)
print('slow Hamiltonian, constants right:', lhs == rhs)
