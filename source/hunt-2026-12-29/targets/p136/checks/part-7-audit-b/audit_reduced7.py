#!/usr/bin/env python3
"""(40.2) -> (40.5) -> (40.12): the vector field (40.5) is computed from the monomials in (40.2) at random points of the
invariant subspace (chain nu, low modes in cells < N'), and compared with the reduced equations.  80 digits; the identity
is algebraic, so this is a test of signs and factors, not a proof."""
import random
from mpmath import mp, mpf, mpc, nstr
from audit_exact7 import D, Y, b, succ, term, add, scal, q       # integer data (own program)
mp.dps = 80
special = (4, 7)

def monomials(cells):
    """list of (coef, [(n, a, b)]) for Re-monomials: -coef * Re prod zeta_n^a conj zeta_n^b"""
    out = []
    for c in cells:
        for co, k, g in term(c):
            fac = {}
            for n, x in k.items():
                a, bb = fac.get(n, (0, 0)); fac[n] = (a+max(x, 0), bb+max(-x, 0))
            for n, x in g.items():
                a, bb = fac.get(n, (0, 0)); fac[n] = (a+x, bb+x)
            out.append((-mpf(co.numerator)/co.denominator, sorted((n, a, bb) for n, (a, bb) in fac.items())))
    return out

def P_and_grad(z, mons):
    """P and dP/d conj zeta_n;  z: dict of nonzero coordinates"""
    val, gr = mpf(0), {}
    for co, fac in mons:
        if any(n not in z for n, _, _ in fac): continue           # every mode occurs at least twice
        m = mpc(1)
        for n, a, bb in fac: m *= z[n]**a * mp.conj(z[n])**bb
        val += co*mp.re(m)
        for n, a, bb in fac:                                      # Re m = (m + conj m)/2
            gr[n] = gr.get(n, mpc(0)) + co*(bb*m + a*mp.conj(m))/(2*mp.conj(z[n]))
    return val, gr

def run(m, nu, Np, kappa, eps, rho, seed):
    random.seed(seed); rnd = lambda s: mpf(random.randint(-10**9, 10**9))/10**9*s
    cs = [2**nu*(2*j+1)-1 for j in range(m+2)]; rj = [max(mpf(2)**(-j), rho) for j in range(m+2)]
    J = {}
    for j in range(m+2):
        for V, t, use in ((D(cs[j]), 24*cs[j]+1, j <= m), (Y(cs[j]), 24*cs[j]+13, True)):
            if use:
                for n in V: J[n] = (12 if n-t in special else 6)*rj[j]
    J[b(cs[m])] = rho
    vec = [D(cs[j]) for j in range(m+1)] + [Y(cs[j]) for j in range(m+2)]
    sz = [rj[j] for j in range(m+1)] + [rj[j] for j in range(m+2)]
    P = [rnd(mpf('1.04'))*s for s in sz]
    act = lambda P: {n: kappa*(J[n] + mp.fsum(P[i]*vec[i].get(n, 0) for i in range(len(vec)))) for n in J}
    g = act(P); phi = {n: rnd(3) for n in J}
    X = [mp.fsum(x*phi[n] for n, x in v.items()) for v in vec]
    z = {n: mp.sqrt(g[n])*mp.expj(phi[n]) for n in J}
    assert all(x > 0 for x in g.values())
    for n in range(1, 24*Np+1): z[n] = mpc(rnd(1), rnd(1))
    cells = range(0, cs[-1]+1)
    _, gr = P_and_grad(z, monomials(cells))
    top = max(z)
    om = {n: n*n - 2*mp.fsum(min(k, n)*abs(z[k])**2 for k in z) for n in z}
    zd = {n: 1j*om[n]*z[n] + eps*1j*gr.get(n, mpc(0)) for n in z}
    gd = {n: 2*mp.re(mp.conj(z[n])*zd[n]) for n in z}
    fd = {n: mp.im(mp.conj(z[n])*zd[n])/abs(z[n])**2 for n in z}
    cons = [mp.fsum(n**r*x for n, x in gd.items()) for r in range(4)]
    # reduced Hamiltonian (40.11) from (40.3)
    def PE(P, X):
        g = act(P); pr = lambda v: mp.fprod(g[n] for n in v)
        d, y = X[:m+1], X[m+1:]
        s = mpf(0)
        for j in range(m): s += pr(vec[j])*pr(vec[j+1])**2*mp.cos(d[j]-2*d[j+1])
        s += g[b(cs[m])]*pr(vec[2*m+2])*mp.cos(y[m+1])
        for j in range(m+1):
            A, B = y[j+1]-y[j], y[j+1]+y[j]-d[j]
            s += pr(vec[j])*pr(vec[m+1+j])**2*pr(vec[m+2+j])**2*(1-(1-mp.cos(A))*(1-mp.cos(B)))
        return -s
    H = lambda P, X: mp.fsum(p*p for p in P)/2 - eps/(48*kappa**2)*PE(P, X)
    h = mpf(10)**(-22)
    def dd(f, i, P, X, which):
        Q1, Q2 = list(P), list(P); Z1, Z2 = list(X), list(X)
        if which == 'P': Q1[i] += h; Q2[i] -= h
        else: Z1[i] += h; Z2[i] -= h
        return (f(Q1, Z1)-f(Q2, Z2))/(2*h)
    Pd = [48*kappa*dd(H, i, P, X, 'X') for i in range(len(P))]
    Xd = [-48*kappa*dd(H, i, P, X, 'P') for i in range(len(P))]
    e1 = max(abs(mp.fsum(x*fd[n] for n, x in vec[i].items()) - Xd[i])/(1+abs(Xd[i])) for i in range(len(P)))
    e2 = max(abs(gd[n] - kappa*mp.fsum(Pd[i]*vec[i].get(n, 0) for i in range(len(P)))) for n in J)/max(abs(x) for x in gd.values())
    print(f"m={m} nu={nu} N'={Np}: X-equation {nstr(e1,3)}, P-equation {nstr(e2,3)}, sums n^r dgamma/dt (relative) {[nstr(abs(c)/mp.fsum(n**r*abs(x) for n, x in gd.items()),2) for r, c in enumerate(cons)]}, max|dgamma/dt|={nstr(max(abs(x) for x in gd.values()),3)}")

if __name__ == "__main__":
    for m, nu, Np in ((1, 0, 0), (2, 0, 0), (1, 1, 1), (1, 2, 3), (3, 0, 0)):
        run(m, nu, Np, mpf('0.7'), mpf('0.01'), mpf('0.2'), 10*m+nu)
