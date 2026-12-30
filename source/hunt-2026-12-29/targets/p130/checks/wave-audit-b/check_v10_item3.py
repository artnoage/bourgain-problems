"""Version 10, Section 1.3 item 3 (list item 3).  Exact rational arithmetic, no use of the formula of the text or of my earlier hand formula.
First order perturbation theory at V=0:  psi_j = phi_j + sum_{b != j} phi_b W_{bj}/(j^2-b^2),  W_{ab} = sum_i v_i (1_{a+b=2i} - 1_{|a-b|=2i}).
pi * d/dv_i <psi_j, psi_1^3> |_{v=0} is computed as a Fraction for every i, and compared with
  L_i = (1/j^2) * (1,-3,3,-1)  at  i = (j+3)/2, (j+1)/2, (j-1)/2, (j-3)/2.
Output: which indices i occur, and  sup_j  j^3 * sum_i |pi*derivative_i - L_i|  (= pi * best constant in O(j^-3 max|v_i|))."""
from fractions import Fraction as Fr
from itertools import product


def I4(a, b, c, d):
    """(16/pi) * int_0^pi sin(ax) sin(bx) sin(cx) sin(dx) dx, an integer"""
    s = 0
    for e in product((1, -1), repeat=4):
        if e[0]*a + e[1]*b + e[2]*c + e[3]*d == 0:
            s += e[0]*e[1]*e[2]*e[3]
    return s


def dW(a, b, i):
    return (1 if a + b == 2*i else 0) - (1 if abs(a - b) == 2*i else 0)


def derivs(j):
    """dict i -> pi * d/dv_i <psi_j,psi_1^3>;  <phi_a phi_b phi_c phi_d> = (2/pi)^2 (pi/16) I4 = I4/(4 pi)"""
    out = {}
    imax = (j + 40)//2
    # <phi_b, phi_1^3> != 0 only for b = 1, 3;  <phi_j, phi_1^2 phi_b> != 0 only for b = j-2, j, j+2; the program does not assume this:
    bs = [b for b in range(1, j + 8)]
    A = {b: Fr(I4(b, 1, 1, 1), 4) for b in bs}
    B = {b: Fr(I4(j, 1, 1, b), 4) for b in bs}
    for i in range(1, imax):
        s = Fr(0)
        for b in bs:
            if b != j and A[b] != 0:
                s += Fr(dW(b, j, i), j*j - b*b) * A[b]
            if b != 1 and B[b] != 0:
                s += 3 * Fr(dW(b, 1, i), 1 - b*b) * B[b]
        if s != 0:
            out[i] = s
    return out


if __name__ == "__main__":
    assert all(I4(j, 1, 1, 1) == 0 for j in range(5, 60)), "zeroth order term must vanish"
    worst = (0, None)
    for j in list(range(5, 202, 2)) + [401, 801, 1601]:
        d = derivs(j)
        four = [(j + 3)//2, (j + 1)//2, (j - 1)//2, (j - 3)//2]
        assert set(d) <= set(four), (j, d)          # no other index occurs (at j=5 the coefficient of v_4 is exactly 0)
        d = {i: d.get(i, Fr(0)) for i in four}
        L = dict(zip(four, [Fr(1, j*j), Fr(-3, j*j), Fr(3, j*j), Fr(-1, j*j)]))
        c = j**3 * sum(abs(d[i] - L[i]) for i in four)
        if c > worst[0]:
            worst = (c, j)
        if j in (5, 7, 9, 21, 101, 401, 1601):
            print(f"j={j}: indices {four[::-1]}, pi*derivatives*j^2 = {[round(float(d[i]*j*j), 4) for i in four]}, j^3*sum|error|*pi = {float(c):.3f}")
    print("largest value of j^3*sum|error|*pi:", float(worst[0]), "at j =", worst[1], "-> constant", float(worst[0])/3.141592653589793)
    # closed form of the error coefficients (by hand), checked here, and its monotonicity bound
    for j in range(5, 202, 2):
        d = derivs(j)
        e = Fr(4*j + 3, j*j*(j + 1)*(j + 3)); f = Fr(4*j - 3, j*j*(j - 1)*(j - 3)); g = Fr(9, j*j*(j*j - 9)); h = Fr(1, j*j*(j*j - 1))
        four = [(j + 3)//2, (j + 1)//2, (j - 1)//2, (j - 3)//2]
        d = {i: d.get(i, Fr(0)) for i in four}
        want = [-g/2 - 3*e/2, -3*h/2 + 3*e/2, 3*h/2 + 3*f/2, g/2 - 3*f/2]
        lead = [Fr(1, j*j), Fr(-3, j*j), Fr(3, j*j), Fr(-1, j*j)]
        assert [d[i] - l for i, l in zip(four, lead)] == want
    print("closed form of the four error coefficients confirmed for odd 5 <= j <= 201")
