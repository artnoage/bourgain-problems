"""Exact check, for ALL p in (2,4), of every inequality between exponents used in Sections 5, 8, 9, 10.
x = q-1 in (0,1), p = 2(1+x).  Each expression LHS-RHS-4*c1 is a polynomial in x with rational coefficients.
We divide by the maximal powers of x and (1-x) and certify positivity on [0,1] by Bernstein coefficients (exact rationals)."""
from sympy import symbols, Rational as R, Poly, binomial, factor, together, fraction, degree, simplify, S, div

x = symbols('x')
q = 1 + x
p = 2*q
ap = R(1, 2) - R(1, 2**12)

c_nu = (2 - q)/100
c_b = c_nu/64
cprime_x = 28*c_nu            # c' * (q-1)
c6 = c_b/8
eI = (q - 1)/4*c6
c5 = (q - 1)/8*eI
c3 = c5/8
c4 = c3/16
ccut = c4/16
eB = (4 - p)/4*ccut
c0 = (q - 1)/16*eB
c1 = c0/3


def positive_on_unit_interval(expr):
    P = Poly(expr.expand(), x)
    a = b = 0
    while P.eval(0) == 0:
        P = P.quo(Poly(x, x)); a += 1
    while P.eval(1) == 0:
        P = P.quo(Poly(1 - x, x)); b += 1
    n = P.degree()
    for N in range(n, n + 60, 5):
        coeffs = P.all_coeffs()[::-1]
        coeffs += [0]*(N - len(coeffs) + 1)
        bern = [sum(R(binomial(j, i), binomial(N, i))*coeffs[i] for i in range(j + 1)) for j in range(N + 1)]
        if all(c > 0 for c in bern):
            return True, (a, b, N, min(bern))
        if any(P.eval(R(k, 200)) < 0 for k in range(0, 201)):
            return False, (a, b, 'negative value')
    return None, (a, b, 'undecided')


ineqs = {
    '(8.1a) c5 <= c_nu/2^8': c_nu/2**8 - c5,
    '(8.1b) c_b > eI+2c5+2c6': c_b - (eI + 2*c5 + 2*c6) - 4*c1,
    '(8.1c) c6(q-1) > c5+eI': c6*(q-1) - (c5 + eI) - 4*c1,
    '(8.1d) eI(q-1) > q c5': eI*(q-1) - q*c5 - 4*c1,
    '(8.2a) ccut(4-p) > 4c0+2eB': ccut*(4-p) - (4*c0 + 2*eB) - 4*c1,
    '(8.2b) eB(q-1) > p c0': eB*(q-1) - p*c0 - 4*c1,
    '(8.2c) 2(q-1) > eB + p c0': 2*(q-1) - (eB + p*c0) - 4*c1,
    '(8.3a) A1': ap*c4 - (c5*(1-2*ap) + 3*c0 + 2*eB + ccut*(p-2)) - 4*c1,
    '(8.3b) A2': 2*ap*c5 - (q*c3 + 3*c0) - 4*c1,
    '(8.3c) B': ap*c3 - (q*c4 + 5*c0) - 4*c1,
    '4c0 < c3': c3 - 4*c0,
    'c3<c5': c5 - c3,
    'c4<c3': c3 - c4,
    'c1 <= p c0/3': p*c0/3 - c1,
    # Section 9.1: N_0 : p c0 >= c1 (+margin)
    'N0: p c0 > c1': p*c0 - 2*c1,
    # Section 9.1: last term: 2+2c0-17c0/2 < 2-2c0
    '9.1 tail': (2 - 2*c0) - (2 + 2*c0 - R(17, 2)*c0),
    '9.1 2-2c0-3c0/2 > 2-4c0': (2 - 2*c0 - R(3, 2)*c0) - (2 - 4*c0),
    # Section 5: 81 c_nu < 1 - 2 c5  (Stage 2)
    '5: 81c_nu+2c5<1': 1 - 81*c_nu - 2*c5,
    '5: Stage1  c_nu/8 - 4c5 >= c_nu/64': c_nu/8 - 4*c5 - c_nu/64,
    '5: Stage2  c_nu/16 - 2q c5 > c_nu/64': c_nu/16 - 2*q*c5 - c_nu/64,
    # Lemma 5.3 (5):  (2-q) - 23c_nu > c_nu
    '5.3(5)': (2 - q) - 23*c_nu - c_nu,
    # Lemma 5.3 (6): -3+10(q-eps) >= 1, eps=1/10
    '5.3(6)': -3 + 10*(q - R(1, 10)) - 1,
    # Lemma 5.3 (7): c'(q-1)/2 - 13c_nu >= c_nu
    '5.3(7)': cprime_x/2 - 13*c_nu - c_nu,
}
ok = True
for name, e in ineqs.items():
    e = e.expand()
    if e == 0:
        print(f'{name:45s} equality (allowed: >=)')
        continue
    res, info = positive_on_unit_interval(e)
    ok &= bool(res)
    print(f'{name:45s} {res}   (order at x=0, order at x=1, Bernstein degree, min coeff) = {info}')
print('ALL OK' if ok else 'PROBLEM')
