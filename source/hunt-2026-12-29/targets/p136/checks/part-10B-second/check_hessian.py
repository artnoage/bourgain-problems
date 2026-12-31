"""Numerical sanity check (not part of any proof) of the finite gap formula
   d^2 H(I)[h,h] = 4 sum_n r_n vdot(ldot_n)^2 ,  r_n = Res_{ldot_n} E'/p' < 0,  |r_n| >= 12 kappa_n
for g = 2 open gaps with labels p = pi, 2 pi (1-periodic mean zero potentials)."""
from mpmath import mp, mpf, matrix, lu_solve, quad, sqrt, pi, sin, cos, findroot, taylor, polyval, chop
import mpmath as m
mp.dps = 30
G = 2
LAB = [1, 2]

def gauss_nodes(n=60):
    # Gauss-Chebyshev nodes on theta: int_{-1}^1 f(x)/sqrt(1-x^2) dx = pi/n sum f(cos((2k-1)pi/2n))
    return [m.cos((2*k-1)*pi/(2*n)) for k in range(1, n+1)]
NODES = gauss_nodes()

def absR_reduced(l, edges, i, j):
    p = mpf(1)
    for k, e in enumerate(edges):
        if k not in (i, j):
            p *= (l-e)
    return p

def interval_int(f, edges, i, j):
    """int over [edges[i],edges[j]] of f(l)/sqrt|R(l)| dl"""
    a, b = edges[i], edges[j]
    c, r = (a+b)/2, (b-a)/2
    s = mpf(0)
    for x in NODES:
        l = c+r*x
        s += f(l)/sqrt(abs(absR_reduced(l, edges, i, j)))
    return s*pi/len(NODES)

def crit(edges):
    """zeros ldot of p' : monic poly of degree g with zero gap integrals"""
    A = matrix(G, G); b = matrix(G, 1)
    for n in range(G):
        i, j = 2*n+1, 2*n+2
        for k in range(G):
            A[n, k] = interval_int(lambda l: l**k, edges, i, j)
        b[n] = -interval_int(lambda l: l**G, edges, i, j)
    c = lu_solve(A, b)
    # monic poly coefficients high to low
    co = [mpf(1)]+[c[G-1-k] for k in range(G)]
    roots = m.polyroots(co, maxsteps=200, extraprec=200)
    return co, sorted([m.re(x) for x in roots])

def series_d(edges, ldot, K=4):
    # prod(1-ldot x)/sqrt(prod(1-l_i x)) = sum d_k x^k
    f = lambda x: m.fprod([1-l*x for l in ldot])/m.sqrt(m.fprod([1-e*x for e in edges]))
    # exact series through log
    # log = sum_k x^k/k ( 1/2 sum e^k - sum ldot^k )
    s = [mpf(0)]+[(sum(e**k for e in edges)/2-sum(l**k for l in ldot))/k for k in range(1, K+1)]
    d = [mpf(1)]+[mpf(0)]*K
    for n in range(1, K+1):
        d[n] = sum(k*s[k]*d[n-k] for k in range(1, n+1))/n
    return d

def data(edges):
    co, ldot = crit(edges)
    d = series_d(edges, ldot)
    P = lambda l: polyval(co, l)
    # p on gaps: p_n = int over bands of |p'|
    lab = []
    acc = mpf(0)
    for n in range(G):
        acc += abs(interval_int(lambda l: P(l)/2, edges, 2*n, 2*n+1))
        lab.append(acc)
    # actions I_n = (2/pi) int v dl = -(2/pi) int l v' dl
    I = []
    for n in range(G):
        val = interval_int(lambda l: l*P(l)/2, edges, 2*n+1, 2*n+2)
        I.append(abs(val)*2/pi)
    H = -16*(-d[3]/5)
    return dict(co=co, ldot=ldot, d=d, lab=lab, I=I, H=H)

def solve(Itarget, guess):
    def F(*e):
        D = data(list(e))
        return [D['lab'][n]-pi*LAB[n] for n in range(G)]+[D['d'][1]]+[D['I'][n]-Itarget[n] for n in range(G)]
    x = findroot(F, guess, tol=mpf(10)**(-24), maxsteps=40)
    return [x[i] for i in range(2*G+1)]

def v_on_gap(edges, n, l):
    """v(l) on gap n by integration of v' from the left edge"""
    co, ldot = crit(edges)
    a, b = edges[2*n+1], edges[2*n+2]
    c, r = (a+b)/2, (b-a)/2
    th1 = m.asin((l-c)/r)
    f = lambda th: polyval(co, c+r*m.sin(th))/2/sqrt(abs(absR_reduced(c+r*m.sin(th), edges, 2*n+1, 2*n+2)))
    return abs(quad(f, [-pi/2, th1]))

def quasi_energy(edges):
    """P of degree g+1, leading coeff 6, zero gap integrals, E' = 6 nu + O(nu^-3)"""
    # P = 6 l^{g+1} + c_g l^g + ...; coefficient of nu^{-1} : c_g + 6*(1/2 sum e) = 0
    cg = -3*sum(edges)
    A = matrix(G, G); b = matrix(G, 1)
    for n in range(G):
        i, j = 2*n+1, 2*n+2
        for k in range(G):
            A[n, k] = interval_int(lambda l: l**k, edges, i, j)
        b[n] = -interval_int(lambda l: 6*l**(G+1)+cg*l**G, edges, i, j)
    c = lu_solve(A, b)
    return [mpf(6), cg]+[c[G-1-k] for k in range(G)]

def main():
    I0 = [mpf('0.8'), mpf('0.5')]
    h = [mpf('0.7'), mpf('-0.4')]
    # initial guess: small gaps around (pi n)^2
    g1 = sqrt(8*pi*1*I0[0]); g2 = sqrt(8*pi*2*I0[1])
    guess = [mpf('-0.5'), pi**2-g1/2, pi**2+g1/2, 4*pi**2-g2/2, 4*pi**2+g2/2]
    e0 = solve(I0, guess)
    D0 = data(e0)
    print('edges', [m.nstr(x, 12) for x in e0], 'ldot', [m.nstr(x, 12) for x in D0['ldot']])
    print('H', m.nstr(D0['H'], 15), ' linear part', m.nstr(8*pi**3*(I0[0]+8*I0[1]), 15), ' -3 sum I^2', m.nstr(-3*(I0[0]**2+I0[1]**2), 10),
          ' nonlinear part', m.nstr(D0['H']-8*pi**3*(I0[0]+8*I0[1]), 15))
    t = mpf('0.001')
    ep = solve([I0[i]+t*h[i] for i in range(G)], e0)
    em = solve([I0[i]-t*h[i] for i in range(G)], e0)
    Hp, Hm = data(ep)['H'], data(em)['H']
    print('finite difference d2H[h,h] =', m.nstr((Hp-2*D0['H']+Hm)/t**2, 12), ' first derivative', m.nstr((Hp-Hm)/(2*t), 12))
    P = quasi_energy(e0)
    ld = D0['ldot']
    tot = mpf(0)
    for n in range(G):
        r = 2*polyval(P, ld[n])/m.fprod([ld[n]-ld[k] for k in range(G) if k != n])
        vd = (v_on_gap(ep, n, ld[n])-v_on_gap(em, n, ld[n]))/(2*t)
        a, b = e0[2*n+1], e0[2*n+2]
        # sigma = |v'|/|l-ldot_n|
        num = interval_int(lambda l: (l-ld[n])**2*abs(m.fprod([l-ld[k] for k in range(G) if k != n])), e0, 2*n+1, 2*n+2)
        den = interval_int(lambda l: abs(m.fprod([l-ld[k] for k in range(G) if k != n])), e0, 2*n+1, 2*n+2)
        print('n', n+1, 'r_n', m.nstr(r, 12), ' -12 kappa_n', m.nstr(-12*num/den, 12), ' vdot', m.nstr(vd, 12))
        tot += 4*r*vd**2
    print('formula 4 sum r vdot^2 =', m.nstr(tot, 12))
    # frequencies omega_n = 2 e_n
    en = []
    acc = mpf(0)
    for n in range(G):
        acc += interval_int(lambda l: polyval(P, l)*(1 if True else 0), e0, 2*n, 2*n+1)*((-1)**(G-n))
        en.append(acc)
    print('2 e_n', [m.nstr(2*x, 12) for x in en], ' sum h_n 2 e_n =', m.nstr(sum(2*en[n]*h[n] for n in range(G)), 12))

main()
