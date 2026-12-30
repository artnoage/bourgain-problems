"""
Numerical study of Lemma 2 (evidence only, not proof).

A = ( psi_i(j)^2 )_{1<=j<=J_q, 1<=i<=q},   J_q = 2 q (floor(log2 q)+1).
Quantity:  s(v) = smallest singular value of A.   sup_j |sum c_i psi_i(j)^2| lies in
[ s/sqrt(J_q), s ] for the minimising c, so s is the right quantity up to sqrt(J_q).

1. exact degenerate potentials (rational arithmetic)
2. multiprecision samples: typical size and lower quantiles for spread / clustered / +-e energies
3. lower tail exponent for q = 2 (double precision, many samples)
4. search for bad potentials by minimisation over v in [-B,B]^{J-1}
"""
import math, random, sys
import numpy as np
import mpmath as mp
from flint import fmpq, fmpq_mat

random.seed(2024)
np.random.seed(2024)
mp.mp.dps = 80


def Jq(q):
    return 2 * q * (int(math.floor(math.log2(q))) + 1)


def table(e, M, v, J, num=mp.mpf):
    q = len(e)
    A = []
    p0, p1 = [num(x) for x in M], [num(1)] * q
    for j in range(1, J + 1):
        A.append([x * x for x in p1])
        p0, p1 = p1, [(e[i] - v[j - 1]) * p1[i] - p0[i] for i in range(q)]
    return A


print("== 1. exact degenerate examples ==")
for (e0, M0) in ((fmpq(1, 3), fmpq(2, 5)), (fmpq(7, 5), fmpq(0))):
    A = fmpq_mat(table([e0, -e0], [M0, -M0], [fmpq(0)] * 40, 40, fmpq))
    print("V=0, energies +-", e0, " M=+-", M0, ": exact rank of the 40 x 2 matrix =", A.rank())
# q=4 with two +- pairs and V=0: rank?
A = fmpq_mat(table([fmpq(1, 3), fmpq(-1, 3), fmpq(6, 5), fmpq(-6, 5)], [fmpq(1, 7), fmpq(-1, 7), fmpq(2), fmpq(-2)],
                   [fmpq(0)] * 60, 60, fmpq))
print("V=0, two pairs +-e: exact rank of the 60 x 4 matrix =", A.rank())
# constant V=v0 and energies v0+-e : same degeneracy, any v0
A = fmpq_mat(table([fmpq(1, 2) + fmpq(1, 3), fmpq(1, 2) - fmpq(1, 3)], [fmpq(1, 7), fmpq(-1, 7)], [fmpq(1, 2)] * 40, 40, fmpq))
print("V=1/2 constant, energies 1/2+-1/3: exact rank =", A.rank())
# V=0, generic distinct energies (how many squares are independent for periodic V?)
for q in (2, 3, 4, 5, 6):
    e = [fmpq(random.randint(-19, 19), 10 + i) for i in range(q)]
    if len(set(map(str, e))) < q or any(x == -y for x in e for y in e if x is not y):
        continue
    M = [fmpq(random.randint(-9, 9), 7) for _ in range(q)]
    print("V=0, generic energies q=%d: exact rank =" % q, fmpq_mat(table(e, M, [fmpq(0)] * 80, 80, fmpq)).rank())


def smin_mp(e, M, v, J):
    A = mp.matrix(table(e, M, v, J))
    # column scaling is not applied: |c|=1 as in the lemma
    s = mp.svd_r(A, compute_uv=False)
    return min(s)


print("== 2. multiprecision samples, B=1 uniform ==")
B = 1
for q in (1, 2, 3, 4, 5, 6, 8):
    J = Jq(q)
    for kind in ("spread", "cluster g=1e-3", "+-pairs", "M=1/g, g=1e-3"):
        vals = []
        nS = 60 if q <= 4 else 25
        for _ in range(nS):
            if kind.startswith("spread"):
                e = [mp.mpf(-2) + mp.mpf(4) * (i + mp.mpf(random.random()) / 2) / q for i in range(q)]
                M = [mp.mpf(random.gauss(0, 1)) for _ in range(q)]
            elif kind.startswith("cluster"):
                e = [mp.mpf('0.7') + i * mp.mpf('1e-3') for i in range(q)]
                M = [mp.mpf('0.3')] * q
            elif kind.startswith("+-"):
                base = [mp.mpf(i // 2 + 1) / 2 for i in range(q)]
                e = [b if i % 2 == 0 else -b for i, b in enumerate(base)]
                M = [mp.mpf(1) if i % 2 == 0 else mp.mpf(-1) for i in range(q)]
            else:
                e = [mp.mpf('0.7') + i * mp.mpf('1e-3') for i in range(q)]
                M = [mp.mpf(1000) * (-1) ** i for i in range(q)]
            v = [mp.mpf(random.uniform(-B, B)) for _ in range(J)]
            vals.append(smin_mp(e, M, v, J))
        vals.sort()
        L = [float(mp.log10(x)) for x in vals]
        print("q=%d J=%d %-16s log10 s: min %.2f  10%%: %.2f  median %.2f" % (q, J, kind, L[0], L[len(L) // 10], L[len(L) // 2]))
    sys.stdout.flush()
