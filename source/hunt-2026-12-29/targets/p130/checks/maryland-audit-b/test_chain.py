"""
High precision numerical test of the complete chain of Sections 5-8 for 3 modes:

  H o phi^1_{F_B}                      = N_lambda + Z_B + T_1 + O(a^{K_1+2})           (5.4)
  xi'_j(u^0) - J_j(phi^{-1}_{F_B}(u^0))  = O(a^{K_1+2})                                 (6.6), (7.11)
  H o phi^1_{F_B} o Psi                = f(eta) + N_0 + P_* + tiny                      Lemma 13
  H o phi^1_{F_B} o Psi o phi^1_F      = f(eta) + N_0 + Z + T' + small                  Lemma 14, (8.2)

lambda fixed (generic), p=5, gauge invariant P with quartic (twist + non-resonant) and sextic terms.
varsigma = 0, so beta = 0, n_* = 3/2.  kappa = 1/16.
"""
import sys, itertools, random
from math import factorial
from mpmath import mp, mpf, mpc, matrix, sqrt, exp, pi, legendre, polyroots, taylor

mp.dps = 45
random.seed(5)
n = 3
I1 = mpc(0, 1)
lam = [mpf(1.2345678), mpf(-0.7391), mpf(2.6180339887)]
B = [[mpf(1.3), mpf('0.05'), mpf('-0.04')], [mpf('0.05'), mpf(-1.1), mpf('0.03')], [mpf('-0.04'), mpf('0.03'), mpf(1.7)]]
p = 5


def padd(A, C, c=1):
    r = dict(A)
    for k, v in C.items():
        r[k] = r.get(k, mpc(0)) + c * v
    return r


def bracket(G, H):
    r = {}
    for (a, b), g in G.items():
        for (a2, b2), h in H.items():
            gh = g * h
            for j in range(n):
                c = a[j] * b2[j] - b[j] * a2[j]
                if c:
                    aa = tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(a, a2)))
                    bb = tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(b, b2)))
                    r[(aa, bb)] = r.get((aa, bb), mpc(0)) - I1 * c * gh
    return r


def conj(G):
    return {(b, a): v.conjugate() for (a, b), v in G.items()}


def mon(*js):
    """u_{j1} u_{j2} .. ubar_{k1}...: positive = u, given as (list u, list ubar)"""
    a, b = [0] * n, [0] * n
    for j in js[0]:
        a[j] += 1
    for j in js[1]:
        b[j] += 1
    return (tuple(a), tuple(b))


Nl = {mon([j], [j]): mpc(lam[j]) for j in range(n)}
P4 = {}
for i in range(n):
    for j in range(n):
        k = mon([i, j], [i, j])
        P4[k] = P4.get(k, mpc(0)) + B[i][j] / 2
nd = {mon([0, 0], [1, 2]): mpc(0.31, 0.12), mon([0, 1], [1, 2]): mpc(-0.21, 0.4), mon([0, 1], [2, 2]): mpc(0.17, -0.3),
      mon([1, 1], [0, 2]): mpc(0.25, 0.05)}
P4 = padd(P4, padd(nd, conj(nd)))
nd6 = {mon([0, 0, 1], [1, 1, 2]): mpc(0.4, 0.2), mon([0, 1, 2], [2, 2, 2]): mpc(-0.3, 0.1), mon([0, 0, 0], [0, 0, 0]): mpc(0.15)}
P6 = padd(nd6, conj(nd6))


def divisor(k):
    return sum((k[0][j] - k[1][j]) * lam[j] for j in range(n))


Z4 = {k: v for k, v in P4.items() if k[0] == k[1]}
F4 = {k: I1 * v / divisor(k) for k, v in P4.items() if k[0] != k[1]}
FB, ZB = F4, Z4                      # p = 5, gauge invariant: only degree 4
K1 = 3
S, term = {}, padd(padd(Nl, P4), P6)
for k in range(K1 + 1):
    S = padd(S, term, mpf(1) / factorial(k))
    term = bracket(term, FB)
T1 = {k: v for k, v in S.items() if sum(k[0]) + sum(k[1]) > p and abs(v) > mpf(10) ** -38}
low = {k: v for k, v in S.items() if sum(k[0]) + sum(k[1]) <= p}
err = max(abs(v) for v in padd(low, padd(Nl, ZB), -1).values())
print("terms of degree <= 5: max deviation from N+Z_B:", mp.nstr(err, 3), " #T1 =", len(T1),
      "min degree of T2:", min(sum(k[0]) + sum(k[1]) for k, v in term.items()))


def peval(G, u):
    ub = [x.conjugate() for x in u]
    s = mpc(0)
    for (a, b), c in G.items():
        t = c
        for j in range(n):
            if a[j]:
                t *= u[j] ** a[j]
            if b[j]:
                t *= ub[j] ** b[j]
        s += t
    return s


def grad_ubar(G, u, j):
    ub = [x.conjugate() for x in u]
    s = mpc(0)
    for (a, b), c in G.items():
        if b[j]:
            t = c * b[j]
            for i in range(n):
                t *= u[i] ** a[i]
                t *= ub[i] ** (b[i] - (i == j))
            s += t
    return s


# Gauss-Legendre collocation, s stages
def gl(s):
    c = taylor(lambda x: legendre(s, x), 0, s)[::-1]
    x = sorted(polyroots(c, maxsteps=200, extraprec=200), key=lambda z: z.real)
    x = [(1 + z.real) / 2 for z in x]
    A = [[None] * s for _ in range(s)]
    b = []
    # Lagrange polynomials
    for j in range(s):
        num = [mpf(1)]
        den = mpf(1)
        for m in range(s):
            if m != j:
                num = [(num[i - 1] if i > 0 else 0) - x[m] * (num[i] if i < len(num) else 0) for i in range(len(num) + 1)]
                den *= x[j] - x[m]
        integ = lambda t: sum(num[i] * t ** (i + 1) / (i + 1) for i in range(len(num))) / den
        b.append(integ(mpf(1)))
        for i in range(s):
            A[i][j] = integ(x[i])
    return A, b


SG = 10
AG, bG = gl(SG)


def flow(vf, z, t, steps=2):
    h = mpf(t) / steps
    for _ in range(steps):
        k = [vf(z) for _ in range(SG)]
        for it in range(200):
            knew = [vf([z[c] + h * sum(AG[i][j] * k[j][c] for j in range(SG)) for c in range(len(z))]) for i in range(SG)]
            d = max(abs(knew[i][c] - k[i][c]) for i in range(SG) for c in range(len(z)))
            k = knew
            if d < mpf(10) ** (-(mp.dps - 6)):
                break
        z = [z[c] + h * sum(bG[j] * k[j][c] for j in range(SG)) for c in range(len(z))]
    return z


def flowF(u, t):
    return flow(lambda z: [-I1 * grad_ubar(FB, z, j) for j in range(n)], u, t)


H = padd(padd(Nl, P4), P6)
kap = mpf(1) / 16
nst = mpf(3) / 2
cj = [mpf(1), mpf('0.6'), mpf('0.35')]          # a_j = A c_j
th0 = [mpf('0.7'), mpf('2.1'), mpf('-1.3')]
eta = [mpf('0.4'), mpf('-0.8'), mpf('0.9')]

adJ = []
for j in range(n):
    t = {mon([j], [j]): mpc(1)}
    lst = [t]
    for k in range(K1):
        t = bracket(t, FB)
        lst.append(t)
    adJ.append(lst)


def xi_prime(u):
    return [sum((-1) ** k * peval(adJ[j][k], u).real / factorial(k) for k in range(K1 + 1)) for j in range(n)]


def test(A):
    A = mpf(A)
    a = [A * c for c in cj]
    nu = [x ** (nst - 3 * kap) for x in a]
    tau = [x ** (nst - 2 * kap) for x in a]
    Iu = [x ** (nst - kap) for x in a]
    Ihat = [x / 2 ** 15 for x in a]
    v0 = [B[j][j] * a[j] * mpf('0.8') for j in range(n)]
    v = [v0[j] + tau[j] * eta[j] for j in range(n)]
    xi = [v[j] / B[j][j] for j in range(n)]
    u0 = [sqrt(xi[j]) * exp(-I1 * th0[j]) for j in range(n)]
    # (5.4) numerically at u0
    lhs = peval(H, flowF(u0, 1)).real
    rhs = (peval(Nl, u0) + peval(ZB, u0) + peval(T1, u0)).real
    e1 = abs(lhs - rhs) / A ** (K1 + 2)
    # xi' versus actions of phi^{-1}(u0)
    w = flowF(u0, -1)
    xp = xi_prime(u0)
    e2 = max(abs(abs(w[j]) ** 2 - xp[j]) for j in range(n)) / A ** (K1 + 2)
    # omega^B
    om = [lam[j] + sum(B[j][m] * xp[m] for m in range(n)) for j in range(n)]
    return dict(A=A, a=a, nu=nu, tau=tau, Iu=Iu, Ihat=Ihat, xi=xi, xp=xp, om=om, u0=u0, w=w, e1=e1, e2=e2)


def Hnew(D, th, y):
    """H o phi^1_{F_B} o Psi at (theta,y)"""
    u = [sqrt(D['xp'][j] + D['Iu'][j] * y[j]) * exp(-I1 * th[j]) for j in range(n)]
    return peval(H, flowF(u, 1)).real


def Pstar(D, th, y):
    J = [D['xp'][j] + D['Iu'][j] * y[j] for j in range(n)]
    u = [sqrt(J[j]) * exp(-I1 * th[j]) for j in range(n)]
    Zge2 = sum(B[i][j] * D['Iu'][i] * y[i] * D['Iu'][j] * y[j] for i in range(n) for j in range(n)) / 2
    return Zge2 + peval(T1, u).real


if __name__ == "__main__":
    for A in ['1e-2', '1e-3', '1e-4']:
        D = test(A)
        print("\nA = %s:  |(5.4) defect|/A^{K1+2} = %s   |xi'-J(phi^-1)|/A^{K1+2} = %s" % (
            A, mp.nstr(D['e1'], 4), mp.nstr(D['e2'], 4)))
        # Lemma 13: difference between two points (theta,y), same eta
        pts = [([mpf('0.3'), mpf('1.9'), mpf('-2.2')], [mpf('0.9'), mpf('-0.7'), mpf('0.5')]),
               ([mpf('2.3'), mpf('0.4'), mpf('1.2')], [mpf('-0.6'), mpf('0.8'), mpf('-1.0')]),
               ([mpf('-1.0'), mpf('2.4'), mpf('0.1')], [mpf('0.0'), mpf('0.0'), mpf('0.0')])]
        vals = []
        for th, y in pts:
            N0 = sum(D['om'][j] * D['Iu'][j] * y[j] for j in range(n))
            vals.append((Hnew(D, th, y) - N0 - Pstar(D, th, y), Pstar(D, th, y), N0))
        d = max(abs(vals[i][0] - vals[0][0]) for i in range(3))
        dP = max(abs(vals[i][1] - vals[0][1]) for i in range(3))
        print("  Lemma 13: spread of H-N_0-P_* over (theta,y): %s;  spread of P_*: %s;  nu I = %s;  A^{K1+2} = %s" % (
            mp.nstr(d, 4), mp.nstr(dP, 4), mp.nstr(D['nu'][0] * D['Iu'][0], 4), mp.nstr(D['A'] ** (K1 + 2), 4)))
        # given point in new coordinates
        th1 = [-mp.arg(D['w'][j]) for j in range(n)]
        y1 = [(abs(D['w'][j]) ** 2 - D['xp'][j]) / D['Iu'][j] for j in range(n)]
        print("  given point: |y^1| = %s, |theta^1-theta^0| = %s" % (
            mp.nstr(max(abs(x) for x in y1), 4),
            mp.nstr(max(abs((th1[j] - th0[j] + pi) % (2 * pi) - pi) for j in range(n)), 4)))
