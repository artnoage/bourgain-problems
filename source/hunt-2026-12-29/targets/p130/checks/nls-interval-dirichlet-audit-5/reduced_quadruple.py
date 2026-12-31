"""Prediction of the exchange in the resonant quadruple (3,11;7,9) in the presence of |q_1|^2 = A, from the resonant normal form
(second order perturbation theory in the sine basis, exact rational coefficient), for comparison with dirichlet_sim.cpp, mode 1.
Reduced system:  H = delta0*x - (b/4) sum_j I_j^2 + 2 T A sqrt(I_3 I_11 I_7 I_9) cos(phi),
I_3 = I_3^0 + x, I_11 = I_11^0 + x, I_7 = I_7^0 - x, I_9 = I_9^0 - x;  phi' = +-dH/dx,  x' = -+dH/dphi.
delta0 = kappa.omega of the exact linearization at the standing wave with the action A (quadruple_divisor.spectrum)."""
from fractions import Fraction as F
from itertools import product, permutations
from math import sqrt, cos, sin
import sys
from quadruple_divisor import spectrum, G


def sinmean(js):
    """mean over (0,pi) of prod sin(j x), len(js) even"""
    n = len(js)
    s = 0
    for e in product((1, -1), repeat=n):
        if sum(x * y for x, y in zip(e, js)) == 0:
            p = 1
            for x in e:
                p *= x
            s += p
    return F(s, 2 ** n) * (-1) ** (n // 2)


def coef(b, f2):
    """coefficient of |q_1|^2 q_3 q_11 conj(q_7 q_9) in the resonant normal form of order six"""
    qs, bs = (1, 3, 11), (1, 7, 9)                       # letters q and conj q
    # P_6 = (f2/3) mean |u|^6 , u = sqrt2 sum q_j sin jx
    direct = F(f2) / 3 * 8 * 36 * sinmean(qs + bs)
    # sum over trees: m1 = q_x q_y conj(q_z) (feeds mode k), m2 = conj conj q ;  p = (b/2)*4*mean, multiplicities counted by permutations
    tot = F(0)
    for (x, y, w) in set(permutations(qs)):
        if x > y:
            continue
        for (z, r, s) in set(permutations(bs)):
            if r > s:
                continue
            # vertex 1: q_x q_y conj(z) conj(k);  vertex 2: q_k q_w conj(r) conj(s)
            E = x * x + y * y - z * z
            for k in range(1, 40):
                if k * k == E:
                    continue
                c1 = F(b) / 2 * 4 * sinmean((x, y, z, k)) * (2 if x != y else 1) * (2 if z != k else 1)
                c2 = F(b) / 2 * 4 * sinmean((k, w, r, s)) * (2 if k != w else 1) * (2 if r != s else 1)
                # derivative with respect to conj(q_k) of |..k,k..| terms: multiplicity of the letter k
                c1 *= (2 if z == k else 1)
                c2 *= (2 if w == k else 1)
                tot += c1 * c2 / (E - k * k)
    return direct, tot


def reduced(A, r, I0, ph0, b, T, d0, Tend, steps=400000):
    f = lambda x: [I0[0] + x, I0[1] + x, I0[2] - x, I0[3] - x]

    def rhs(x, p):
        I = f(x)
        if min(I) <= 0:
            return 0.0, 0.0
        P = sqrt(I[0] * I[1] * I[2] * I[3])
        dH = d0 - b / 2 * (I[0] + I[1] - I[2] - I[3]) + 2 * T * A * cos(p) * P / 2 * (1 / I[0] + 1 / I[1] - 1 / I[2] - 1 / I[3])
        return 2 * T * A * P * sin(p) * 1.0, dH          # x' = -dH/dphi ,  phi' = dH/dx
    h = Tend / steps
    x, p = 0.0, ph0
    mx = [0.0] * 4
    for _ in range(steps):
        a1, b1 = rhs(x, p)
        a2, b2 = rhs(x + h / 2 * a1, p + h / 2 * b1)
        a3, b3 = rhs(x + h / 2 * a2, p + h / 2 * b2)
        a4, b4 = rhs(x + h * a3, p + h * b3)
        x += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        p += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        for i, v in enumerate(f(x)):
            mx[i] = max(mx[i], abs(v / I0[i] - 1))
    return mx


if __name__ == '__main__':
    for (b, f2) in ((1, 0), (1, 2), (-1, 0)):
        d, t = coef(b, f2)
        print("b=%g f2=%g: coefficient of |q_1|^2 q_3 q_11 conj(q_7 q_9): quintic part %s, cubic part at second order %s = %.6f, sum %.6f" % (b, f2, d, t, float(t), float(d + t)))
    print("mean of kappa.G_1/8 =", float(G(1, 9) + G(1, 121) - G(1, 49) - G(1, 81)) / 8)
