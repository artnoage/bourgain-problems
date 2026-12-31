"""Side remark: second order divisors of quadruples in a Galerkin system with N modes (standing wave of mode 1, b=1), exact rational arithmetic.
divisor/A^2 = sum_j kappa_j B_j ,  B_j = sum_k 1/(j^2-k^2) - 1/(2j^2-2) - (1/4) sum_k 1/(j^2+k^2-2), k = j+-2, k<=N (full equation: all k).
Lemma 6.5 (for the restricted normal form) gives |divisor| >= (1/25) kappa.z (for a > 2)."""
from fractions import Fraction as F
from quadruple_divisor import quads
def B(j, N):
    ks = [k for k in (j + 2, j - 2) if k <= N]
    return sum(F(1, j * j - k * k) for k in ks) - F(1, 2 * j * j - 2) - F(1, 4) * sum(F(1, j * j + k * k - 2) for k in ks)
full, gal = [], []
for (a, b, c, d) in quads(120):
    if a <= 2:
        continue
    kz = F(1, a * a) + F(1, b * b) - F(1, c * c) - F(1, d * d)
    full.append((B(a, 10**6) + B(b, 10**6) - B(c, 10**6) - B(d, 10**6)) / kz)
    N = b                                   # the largest mode is the last one of the Galerkin system
    gal.append(((B(a, N) + B(b, N) - B(c, N) - B(d, N)) / kz, (a, b, c, d)))
print("quadruples with 2<a, b<=120:", len(full))
print("full equation: divisor/(A^2 kappa.z) between %.4f and %.4f" % (float(min(full)), float(max(full))))
print("Galerkin system with N=b: between %.4f and %.4f; number with positive sign %d; smallest absolute values:" % (float(min(gal)[0]), float(max(gal)[0]), sum(g[0] > 0 for g in gal)))
for g in sorted(gal, key=lambda g: abs(g[0]))[:5]:
    print("   ", g[1], "%.5f" % float(g[0]))
print("number of quadruples with |divisor| < kappa.z/25 in the Galerkin system:", sum(abs(g[0]) < F(1, 25) for g in gal))
print("check with the spectrum of the exact linearization (b=1, c=0), quadruple (7,51;21,47):")
from quadruple_divisor import spectrum
kz = 1 / 49 + 1 / 51**2 - 1 / 21**2 - 1 / 47**2
for N in (51, 52, 53, 80):
    row = []
    for I in (0.04, 0.02):
        om = spectrum(I, 1.0, 0.0, N)
        row.append((om[6] + om[50] - om[20] - om[46]) / I**2 / kz)
    print("   N=%d: divisor/(I^2 kappa.z) = %.5f (I=.04), %.5f (I=.02), extrapolated %.5f" % (N, row[0], row[1], 2 * row[1] - row[0]))
