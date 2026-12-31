# Exact check of the remark in Section 5(a) of the report: for five of the vectors w_j = (1,tau,tau^2,tau^3),
# tau_j = q^j, q = 4N+1, the unique linear relation has signs +-+-+ (3 against 2), and the largest
# coefficient belongs to one of the two vectors on the smaller side.
from fractions import Fraction
from itertools import combinations

def coeffs(t):
    out = []
    for i in range(5):
        p = Fraction(1)
        for k in range(5):
            if k != i:
                p *= (t[i] - t[k])
        out.append(1 / p)
    return out

count = 0
for N in (1, 2, 3, 5, 10):
    q = 4 * N + 1
    for J in combinations(range(1, 13), 5):
        t = [q ** j for j in J]
        c = coeffs(t)
        for e in range(4):
            assert sum(ci * ti ** e for ci, ti in zip(c, t)) == 0
        signs = [1 if ci > 0 else -1 for ci in c]
        assert signs == [1, -1, 1, -1, 1]
        a = [abs(ci) for ci in c]
        m = max(a)
        assert a.count(m) == 1 and a.index(m) in (1, 3)
        count += 1
print("five-term relation: signs + - + - +, largest coefficient on the side with two vectors:", count, "cases, no failure")
