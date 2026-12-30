# Exact zeros for m=2: E_i=0 or E_i+E_j=0 (i.e. H_n has two eigenvalues E,-E, or E=0)  <=>  gcd(P_n(x),P_n(-x)) is not constant.
# Exact polynomial arithmetic over Q (python-flint).  For integer Bernoulli letters.
# Also m=3: E_i+E_j-E_k=0, E_i+E_j+E_k=0, 2E_i-E_j=0 ... are tested numerically with exact confirmation for small n only (not here).
import random, sys
from flint import fmpz_poly
random.seed(11)
x = fmpz_poly([0, 1])
def charpoly(V):
    a, b = fmpz_poly([0]), fmpz_poly([1])
    for v in V: a, b = b, (x-v)*b-a
    return b
def refl(P):
    c = P.coeffs(); return fmpz_poly([(-1)**i*int(t) for i, t in enumerate(c)])
for letters in [(0, 1), (1, -1), (1, -2), (0, 3)]:
    for n, cntmax in [(10, 20000), (11, 20000), (20, 20000), (21, 20000), (40, 8000), (41, 8000), (80, 3000), (81, 3000), (120, 1500), (121, 1500)]:
        z0 = 0; z1 = 0
        for _ in range(cntmax):
            V = [random.choice(letters) for _ in range(n)]
            P = charpoly(V); g = P.gcd(refl(P))
            if g.degree() >= 1:
                if P[0] == 0: z0 += 1
                if g.degree() >= 2: z1 += 1
        print('letters', letters, 'n=%d' % n, 'samples', cntmax, ' P(0 eigenvalue)=%.5f' % (z0/cntmax), ' P(E and -E eigenvalues, E!=0)=%.5f' % (z1/cntmax), flush=True)
