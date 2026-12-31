"""Worked example after Lemma 27.1: the sextuple (26.6) and an arbitrary matrix G = [[a,b],[b,c]].
Exact computation with polynomials (sympy)."""
from sympy import symbols, factor, simplify, Rational
a, b, c = symbols('a b c')
n = [(3, 1), (-1, 2), (-2, -3)]
m = [(2, -1), (1, 3), (-3, -2)]
assert [sum(v[i] for v in n) for i in (0, 1)] == [sum(v[i] for v in m) for i in (0, 1)]
for i in (0, 1):
    for j in (0, 1):
        assert sum(v[i]*v[j] for v in n) == sum(v[i]*v[j] for v in m)
print('second moments', [sum(v[i]*v[j] for v in n) for i, j in ((0, 0), (0, 1), (1, 1))])
def form(p, q):
    return a*p[0]*q[0] + b*(p[0]*q[1] + p[1]*q[0]) + c*p[1]*q[1]
X, Y, Z = a + b - 2*c, 2*a - b - c, 2*a + 5*b + 2*c
tot = 0
groups = {}
for cc in range(3):
    i, j = [r for r in range(3) if r != cc]
    row = []
    for k in range(3):
        d = form((n[i][0]-m[k][0], n[i][1]-m[k][1]), (n[j][0]-m[k][0], n[j][1]-m[k][1])).expand()
        for name, L in (('X', X), ('Y', Y), ('Z', Z)):
            r = simplify(d/L)
            if r.is_number:
                row.append(f'{r}{name}')
                groups.setdefault(name, []).append((cc+1, k+1, r))
        tot += 1/d
    print('c =', cc+1, row)
for g, v in groups.items():
    print(g, v, 'c+k mod 3:', sorted({(q[0]+q[1]) % 3 for q in v}), 'sum of the inverses:', sum(1/q[2] for q in v))
print('sum of the nine inverses:', simplify(tot))
