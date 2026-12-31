# Exact check of the kernel in F8 of AUDIT-FINITE-FORM-A.md: k = |A|^-1 |sum_{chi in A} chi|^2,
# A = A_N = {sum n_gamma gamma : 0 <= n_gamma < N}, in Z x Z_4 with four dependent characters.
# k^(gamma) = |A cap (A+gamma)|/|A| = k^(-gamma) >= 2 - |A_{N+1}|/|A_N| for gamma in F.
import itertools
from fractions import Fraction

MODS = (0, 4)
F = [(1, 0), (2, 1), (3, 1), (0, 2)]

def red(v):
    return tuple(x % m if m else x for x, m in zip(v, MODS))

def box(N):
    return {red(tuple(sum(a * f[i] for a, f in zip(n, F)) for i in range(len(MODS))))
            for n in itertools.product(range(N), repeat=len(F))}

def coeff(A, g):
    return Fraction(sum(1 for x in A if red(tuple(a - b for a, b in zip(x, g))) in A), len(A))

print("t4: kernel of F8, exact arithmetic")
for N in (2, 4, 8, 14):
    A, B = box(N), box(N + 1)
    low = 2 - Fraction(len(B), len(A))
    c = [coeff(A, g) for g in F]
    for g, v in zip(F, c):
        assert v == coeff(A, tuple(-y for y in g)) and v >= low
    print(f"  N={N:2d} |A_N|={len(A):4d} coefficients on F: {[round(float(v), 3) for v in c]} lower bound {float(low):.3f}")
print("t4: all assertions passed")
