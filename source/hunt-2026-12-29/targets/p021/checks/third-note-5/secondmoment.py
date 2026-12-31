# Full enumeration over N, averages in FLOATING POINT (tolerance 1e-9), compared with the exact integer criterion.
# Not exact arithmetic; the relations themselves are proved by hand in the report. For N uniform on {0..2^J-1}, X_a=cos(2 pi N l 2^-a): E X_a = [2^a | l], and
# E X_a X_b = 1/2 sum_{+-} [2^b | l(2^(b-a)+-1)] for a<b<=J; vanishes unless 2^b | l.
from fractions import Fraction as F
import cmath, math
bad = 0
for J in range(1, 9):
    for l in range(1, 17):
        for a in range(1, J+1):
            e = sum(math.cos(2*math.pi*((N*l) % 2**a)/2**a) for N in range(2**J))/2**J
            bad += abs(e-(1 if l % 2**a == 0 else 0)) > 1e-9
            for b in range(a+1, J+1):
                e2 = sum(math.cos(2*math.pi*((N*l) % 2**a)/2**a)*math.cos(2*math.pi*((N*l) % 2**b)/2**b) for N in range(2**J))/2**J
                pred = F(sum((l*(2**(b-a)+s)) % 2**b == 0 for s in (1, -1)), 2)
                bad += abs(e2-float(pred)) > 1e-9
                bad += (pred != 0) and (l % 2**b != 0)
print('orthogonality relations violated in', bad, 'cases')
