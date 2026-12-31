"""Relation of the edge formula of Section 5 to Theorem 1 of Krichever (Dokl. Akad. Nauk SSSR 270 (1983) 1312-1317).
Section 5 gives, before the residues are moved to the mu_k,
    H'' = 16 sum_e Res_e eta g^2/(chi R) = 4 sum_e eta(e) chi(e) e'^2 / R'(e)      (2g(e) = -chi(e) e').
For the functional F of the hierarchy whose quasi-energy is sqrt(R) one has eta = R', and the same formula reads
    F'' = 4 sum_e chi(e) e'^2.
Check for N = 2: (a) H'' against the edge formula; (b) F'' for F = sum_j c_j H_j with q_F = sqrt(R_0), at t=0, along
I(t) = I + t h, by the Lagrange method of own_theorem1.py (coefficients of kappa at infinity)."""
import own_theorem1 as o
from mpmath import mp, mpf, matrix, lu_solve, fsum, pi, sqrt
mp.dps = 50
idx, gam, h = [1, 2], [mpf(7), mpf(11)], [mpf(1), mpf('-0.6')]
N = 2
D = 2 * N + 1
e = o.solve_edges(idx, gam)
C, I, H, P, c = o.data(e, idx)
def ser(e, order):
    cc = o.chi_coeff(e)
    s = o.series(e, cc, order)
    # kappa = l^(1/2)(1 + sum e_j l^-j), kappa' = 1/2 l^(-1/2)(1 + sum c_j l^-j): e_j = c_j/(1-2j)
    return [s[j] / (1 - 2 * j) for j in range(order + 1)]
# expansion of sqrt(R_0) = l^(5/2) (1 + sum r_j l^-j);   (1/2 pi i) oint sqrt(R_0) kappa dl over a large circle, needed coefficient: sum_{i+j=4} r_i e_j
r = [mpf(1), mpf(0), mpf(0), mpf(0), mpf(0)]
for x in e:
    b = [mpf(1), -x / 2, -x ** 2 / 8, -x ** 3 / 16, -5 * x ** 4 / 128]
    r = [fsum(r[i] * b[k - i] for i in range(k + 1)) for k in range(5)]
def Fval(y):
    ee = ser(y, 4)
    # normalisation: F'' = 16 * ( - second variation of the coefficient ), as for H: q kappa'' -> e_3'' = -H''/16
    return -16 * fsum(r[i] * ee[4 - i] for i in range(5))
def second_variation(func):
    st = mpf(10) ** (-14)
    J, G = matrix(D, D), matrix(D, 1)
    for j in range(D):
        v = []
        for s in (-2, -1, 1, 2):
            y = list(e); y[j] += s * st
            q = o.data(y, idx)
            v.append((q[0], q[1], func(y)))
        dd = lambda f: (f(v[0]) - 8 * f(v[1]) + 8 * f(v[2]) - f(v[3])) / (12 * st)
        for i in range(N + 1): J[i, j] = dd(lambda q: q[0][i])
        for i in range(N): J[N + 1 + i, j] = dd(lambda q: q[1][i])
        G[j] = dd(lambda q: q[2])
    b = matrix(D, 1)
    for i in range(N): b[N + 1 + i] = h[i]
    de = lu_solve(J, b); lag = lu_solve(J.T, G)
    def L(t):
        y = [e[j] + t * de[j] for j in range(D)]
        q = o.data(y, idx)
        return func(y) - fsum(lag[i] * q[0][i] for i in range(N + 1)) - fsum(lag[N + 1 + i] * q[1][i] for i in range(N))
    s2 = mpf(10) ** (-8)
    g = [L(k * s2) for k in (-3, -2, -1, 0, 1, 2, 3)]
    return (g[0] / 90 - 3 * g[1] / 20 + 3 * g[2] / 2 - 49 * g[3] / 18 + 3 * g[4] / 2 - 3 * g[5] / 20 + g[6] / 90) / s2 ** 2, de, [lag[N + 1 + i] for i in range(N)]
Hdd, de, om = second_variation(lambda y: 16 * o.series(y, o.chi_coeff(y))[3] / 5)
mu = o.mus(e, c)
chi = lambda l: (l - mu[0]) * (l - mu[1])
Rp = lambda e0: mp.fprod(e0 - x for x in e if x != e0)
# r_k by contour normalisation: int_{G_n} V chi / sqrt|R| = 0, V = 3 l - sum r_k/(l-mu_k)
A, bb = matrix(2, 2), matrix(2, 1)
for n in range(2):
    i, j = 1 + 2 * n, 2 + 2 * n
    for k in range(2):
        A[n, k] = o.arc(e, i, j, lambda l: chi(l) / (l - mu[k]))
    bb[n] = o.arc(e, i, j, lambda l: 3 * l * chi(l))
rr = lu_solve(A, bb)
eta = lambda l: 3 * l * chi(l) - rr[0] * (l - mu[1]) - rr[1] * (l - mu[0])
print("H''  Lagrange      :", mp.nstr(Hdd, 25))
print("     edge formula  :", mp.nstr(4 * fsum(eta(e[j]) * chi(e[j]) * de[j] ** 2 / Rp(e[j]) for j in range(D)), 25))
Fdd, de2, omF = second_variation(Fval)
print("F''  Lagrange      :", mp.nstr(Fdd, 25), "   frequencies of F (should vanish):", [mp.nstr(x, 3) for x in omF])
print("     4 sum chi e'^2:", mp.nstr(4 * fsum(chi(e[j]) * de[j] ** 2 for j in range(D)), 25))
