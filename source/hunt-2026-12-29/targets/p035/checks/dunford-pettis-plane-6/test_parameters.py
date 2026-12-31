"""Consistency of the choice of the parameters in 1.4 of NOTE-DUNFORD-PETTIS-PLANE.md.

The numbers are chosen in the order of 1.4, each one from the earlier ones only (the function `choose`
receives them one after the other). Then every inequality which I used in my own derivation of Sections 1-7
is checked, with explicit constants.  mpmath is used, because K_0 = 2^(C_0+2) K_A/beta_1 is astronomically large.
This is a check of the book-keeping only. It proves nothing about the theorem.
"""
import itertools
import mpmath as mp

mp.mp.dps = 80
F = mp.mpf


def choose(delta, Cstar, Abar, C, c0, c):
    P = {}
    # 1. absolute constants
    Ahat = Cstar * (Abar + 1)
    A2 = 12 * Ahat + 31
    A3 = 90 * Ahat + 3
    A0 = A2 + 12 * A3 + 2
    K2 = F(100)
    cD = 1 / (100 * K2)
    # 2.
    epsp = delta / (400 * A0)
    eps0 = delta / (128 * A0)
    vark = delta / (128 * A0)
    beta0 = vark * delta / (256 * A0)
    # 3.
    theta0 = min(F(1) / 100, beta0 / (100 * Ahat))
    beta5 = theta0 * epsp / 100
    beta = c0 * beta0
    # 4.
    KA = 128 / epsp + C / beta
    tau = theta0 * epsp * beta5 / (800 * 12 * KA)
    # Lemma 2.1: some bound that depends on the preceding ones; a crude form with the right dependence
    C0 = mp.ceil(C * KA / (beta * tau ** 2 * epsp ** 2) + C / (theta0 * epsp) ** 2)
    beta1 = c * beta / KA
    K0 = mp.power(2, C0 + 2) * KA / beta1
    theta = c0 * beta0 / C0
    K3 = 100 / theta
    K4 = 10 / theta
    K6 = 100 * K3 / theta
    eps2 = cD * theta0 * epsp / (3000 * K6)
    m0 = mp.ceil(C * C0 * (mp.log(K0, 2) + mp.log(1 / eps2, 2) + 4))
    K7 = 3 * C * m0 / (c0 * beta0)
    K8 = max(100 * K7, 3 * C * K7 * m0 / (c0 * beta0))
    eps = min(F(1) / 50, 1 / K3, 1 / (100 * K0 * K7), theta / (600 * K3 * eps2),
              c0 * beta0 / (3 * C * m0 * K7 * K0))
    csig = eps / (2 * K2)
    K9 = 4000 * K4 / (eps * cD * theta0 * epsp)
    # 5.
    kappa = min(1 / (1000 * K9), F(10) ** -6 * cD * theta0 * epsp / K6)
    eta = min(1 / (100 * K6), 1 / (100 * K8))
    theta3 = 1 / (10 * K7)
    etaS = c * theta0 * eta / 8
    # 6.
    nu4 = c0 * beta0 / C0
    nu_goal = c0 * beta0 / (C0 + m0)
    # negligible quantities: C (nu2 + nu3/nu2^2) * (number of points) <= nu_goal
    npoints = C * (1 + theta3 ** -3)
    nu2 = nu_goal / (4 * npoints)
    nu3 = min(nu2 / 2, nu2 ** 2 * nu_goal / (4 * npoints))
    # 7. etabar = Sum eta_k^{1/2}
    small = min(nu_goal, nu3 * nu4 * nu_goal, F(1))
    etabar = small * min(etaS, kappa, eta) * epsp / (C * C0 * 1000)
    epsstar = C * etabar ** 2
    P.update(locals())
    return P


def check(P):
    g = P
    bad = []

    def req(name, cond):
        if not cond:
            bad.append(name)

    d = g['delta']
    A0, Ahat, A2, A3 = g['A0'], g['Ahat'], g['A2'], g['A3']
    ep, e0, vk, b0, b = g['epsp'], g['eps0'], g['vark'], g['beta0'], g['beta']
    th0, b5, KA, tau, C0, b1, K0 = g['theta0'], g['beta5'], g['KA'], g['tau'], g['C0'], g['beta1'], g['K0']
    th, K2, K3, K4, K6 = g['theta'], g['K2'], g['K3'], g['K4'], g['K6']
    e2, m0, K7, K8, eps, cs, K9 = g['eps2'], g['m0'], g['K7'], g['K8'], g['eps'], g['csig'], g['K9']
    eta, kap, th3, eS = g['eta'], g['kappa'], g['theta3'], g['etaS']
    n4, n2, n3, ng = g['nu4'], g['nu2'], g['nu3'], g['nu_goal']
    cD, C, c0 = g['cD'], g['C'], g['c0']
    epsst, eb = g['epsstar'], g['etabar']
    # Section 1
    req('eps0<=1/4', e0 <= F(1) / 4)
    req('epsp<=1/8', ep <= F(1) / 8)
    lhs = A0 * (2 * e0 + 6 * ep) + 2 * b0 / vk + 2 * A0 * (vk + 2 * b0 / vk)
    req('Prop 1.2: contradiction', lhs < d / 4)
    # Section 2: (2.2)
    err = th0 * ep / 100 + 12 * tau * KA + 24 * tau * KA / b5
    req('(2.2) angle', (mp.pi / 2) * err / (ep - err) <= th0 / 20)
    req('(2.2) chord', ep - err >= ep / 2)
    # Section 3
    req('Lip sigma_j', max(cs, cD) <= 1 / (100 * K2) and eps <= F(1) / 50)
    # 4.2
    req('I(p) in the phase', 2 * K2 * cs <= eps)
    # Prop 5.2
    req('theta K3', th * K3 >= 100 - F(10) ** -30)
    req('Case I layer', th * K3 / 60 > 1)
    req('I.1 layer', th * K4 > 1)
    req('c_sigma K9 > 3K4', cs * K9 > 3 * K4)
    Rp = 6 * K4 / cD
    h = 400 * Rp / (th0 * ep)
    req('I.2 T of witnesses', eps * (K9 - 2 * Rp) >= h)
    req('I.2 T(p)', 1 / e2 >= h)
    req('I.2 (i) kappa K9 small', kap * K9 <= F(1) / 10)
    req('I.2 (ii) C kappa small', 6 * kap * 4 * Rp * 100 / (th0 * ep) <= F(1) / 10)
    req('I.2 W small', 4 * eta * K4 <= F(1) / 10)
    req('(5.2)', 1 / (eps * e2) >= 600 * K3 / th)
    req('c_sigma (K3+1)<=1', cs * (K3 + 1) <= 1)
    req('W(p) small (prep)', eta * cs * (K3 + 1) <= F(1) / 10)
    req('Q attached', F('2.1') * (K3 + 1) < 600 * K3 / th - 2 * K3)
    req('(5.4) same Q_{j-1}', th * (600 * K3 / th) / 60 >= 1 + F('1.7') * (K3 + 1))
    req('c_sigma s >= 10 K6 R', 1 / (2 * K2 * e2) >= 10 * K6)
    req('II layer', th * K6 >= 1 + F('1.7') * (K3 + 1))
    req('II active', K6 >= F('1.6') * (K3 + 1))
    IIa = 2 * (F('5.1') + F('9.6')) + 2 * (F(1) / 10) + 2 * 12 * kap
    req('II(a) 30R', IIa <= 30)
    req('II(b) 4 delta <= K6 R', 4 * (K3 + 1) <= K6)
    req('II(b) small', eta * (K3 + 1) <= F(1) / 10 and 4 * kap * (K3 + 1) <= F(1) / 10)
    Rp3 = 6 * K6 / cD
    h3 = 400 * Rp3 / (th0 * ep)
    req('III T witnesses', 1 / e2 - eps * Rp3 >= h3)
    req('III C kappa small', 6 * kap * 4 * Rp3 * 100 / (th0 * ep) <= F(1) / 10)
    req('III W small', 4 * eta * K6 <= F(1) / 10)
    req('III sigma at x(o)', 3 * K6 + (1 + F('1.7') * (K3 + 1)) * cD <= 4 * K6)
    req('Prop 5.2 total', max(2 * Ahat + 4, 12 * Ahat + 30, 6) <= A2)
    # Section 6
    th1 = C * (1 / K7 + K7 / K8 + K7 * K0 * eps)
    req('(6.2)', th1 <= c0 * b0 / m0 * (1 + F(10) ** -30))
    req('(6.4a)', 1 / (8 * K0 * eps) - 2 >= 1 / (10 * K0 * eps))
    req('(6.4b)', 1 / (10 * K0 * eps) >= 10 * K7 * (1 - F(10) ** -30))
    req('alpha: K7>2', K7 > 60 * 8 * 3)
    req('alpha: A3', 3 * Ahat + 3 + 4 * kap <= A3)
    req('alpha/beta: G5', 2 * K8 * eta <= 1)
    req('beta: rho1<=l(P0)', K8 / 3 >= 10 * K7)
    req('beta: c_sigma(K7+1)<=1', cs * (K7 + 1) <= 1)
    req('beta: attached', F('2.1') * (K7 + 1) <= 4 * K7 and 10 * K7 - 1 - (K7 + 1) / 20 > 4 * K7)
    req('beta: 5K7', F('1.7') * (K7 + 1) + 1 <= 5 * K7)
    req('beta: eta rho1<=rho', 10 * K7 * eta <= 1)
    req('beta: A3', 90 * Ahat + 1 + eta + 0 <= A3)
    req('A0', max(A2 + 8 * A3, 12 * A3 + 2) <= A0)
    # Section S
    req('eta_S<=theta_0', eS <= th0)
    req('eta_S for S5', eS <= g['c'] * th0 * eta / 8 * (1 + F(10) ** -30))
    req('nu3<=nu2/2<=1/4', n3 <= n2 / 2 <= F(1) / 4)
    # Lemma 5.1, negligible quantities
    npts = C * (1 + th3 ** -3)
    req('S1/S5: nu2+nu3/nu2^2', npts * (n2 + n3 / n2 ** 2) <= ng)
    req('eps_*/eta', C * epsst / eta <= ng and C * eb / eta <= ng)
    req('Lemma 4.2', C * C0 / (ep * n3 * n4) * (epsst / eS ** 2 + eb ** 2 / kap) <= ng)
    req('(2.1),(2.5)', C * eb ** 2 / (kap * n3) <= ng and C * eb / kap <= ng)
    # Section 7
    P3 = C * b + ng + 2 * C0 * (32 * th + C * n4 + ng) + 2 * m0 * (th1 + ng)
    req('(P3) <= beta0/4', P3 <= b0 / 4)
    P2 = 2 * (eS + Ahat * th0 + eb ** 2)
    req('(P2) <= beta0/4', P2 <= b0 / 4)
    return bad


n = 0
allbad = {}
for delta, Cstar, Abar, C in itertools.product([F(1), F(1) / 10, F(1) / 1000], [F(1), F(10) ** 4], [F(1), F(10) ** 3], [F(10), F(10) ** 5]):
    c0 = 1 / (2000 * C)
    c = 1 / (1000 * C)
    P = choose(delta, Cstar, Abar, C, c0, c)
    bad = check(P)
    n += 1
    if bad:
        allbad[(str(delta), str(Cstar), str(Abar), str(C))] = bad
print('parameter sets tested:', n, ' violated:', allbad if allbad else 'none')
P = choose(F(1), F(1), F(1), F(10), F(1) / 20000, F(1) / 10000)
for k in ['A0', 'epsp', 'beta0', 'theta0', 'KA', 'tau', 'C0', 'theta', 'K6', 'eps2', 'm0', 'K7', 'K8', 'eps', 'K9', 'kappa', 'eta', 'nu4', 'nu2', 'nu3', 'etabar']:
    v = P[k]
    print(f'{k:7s} log10 = {mp.nstr(mp.log10(v), 8)}')
