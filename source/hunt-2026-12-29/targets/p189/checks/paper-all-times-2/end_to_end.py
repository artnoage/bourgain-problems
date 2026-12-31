#!/usr/bin/env python3
"""End-to-end test of Sections 5-8 on 2 and 3 sites, by comparison with true frequencies.

 omega^B  of (6.6) [recentred actions xi'],  error expected O(a^2) (derivative of <T_1>),
 omega^B + d<T_1,6>/dJ (xi')  [first order of the second normal form],  error expected O(a^3),
 while the naive formula with the given actions xi_j=|u_j|^2 in place of xi' has an error c a^2 with a different c.
"""
import numpy as np, random, sys
from mpmath import mp, mpf, mpc
import first_normal_form as f1
import frequencies as fr
mp.dps = 34
np.set_printoptions(precision=6, linewidth=160)

def predict(n, V0, b, h, u, K1=3):
    full = lambda A: True
    lam, phi, N, P, Ple, e, zero = f1.setup(n, [mpf(v) for v in V0], [mpf(x) for x in b], full)
    dot = lambda k: sum((k[0][j]-k[1][j])*lam[j] for j in range(n))
    F = {k: mpc(0, 1)*v/dot(k) for k, v in Ple.items() if k[0] != k[1]}
    Z4 = {k: v for k, v in Ple.items() if k[0] == k[1]}
    maxdeg = 8
    adP, adQ, fact, terms = Ple, f1.padd((1, Z4), (-1, Ple)), mpf(1), []
    for m in range(1, K1+1):
        fact *= m
        adP = f1.bracket(adP, F, n, maxdeg); terms.append((1/fact, adP))
        if m <= K1-1:
            adQ = f1.bracket(adQ, F, n, maxdeg); terms.append((1/(fact*(m+1)), adQ))
    T1 = f1.padd(*terms)
    S = [[phi[j][x]**2 for x in range(n)] for j in range(n)]
    B = [[(2-(i == j))*sum(b[x]*S[i][x]*S[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    # coordinates u with respect to the eigenfunctions phi: u given in the same basis
    xi = [abs(z)**2 for z in u]
    xip = []
    for j in range(n):
        ad = {(e(j), e(j), zero): mpf(1)}; s = f1.evaluate(ad, u, h); fact = mpf(1)
        for m in range(1, K1+1):
            ad = f1.bracket(ad, F, n, 2*m+2); fact *= -m
            s += f1.evaluate(ad, u, h)/fact
        xip.append(s.real)
    omB = [lam[j]+sum(S[j][x]*h[x] for x in range(n))+sum(B[j][i]*xip[i] for i in range(n)) for j in range(n)]
    omB0 = [lam[j]+sum(S[j][x]*h[x] for x in range(n))+sum(B[j][i]*xi[i] for i in range(n)) for j in range(n)]
    corr = [mpf(0)]*n
    for (a, a2, c), v in T1.items():
        if a == a2 and f1.degree((a, a2, c)) == 6:
            for j in range(n):
                if a[j]:
                    t = v*a[j]
                    for i in range(n):
                        t *= xip[i]**(a[i]-(i == j))*(h[i]**c[i])
                    corr[j] += t.real
    return lam, phi, omB0, omB, [omB[j]+corr[j] for j in range(n)]

cases = [("2 sites, resonant", [0.3, 0.35], [1, 1.7]), ("2 sites, b<0", [0.3, 0.5], [-1, -1.4]),
         ("3 sites, 1 and 3 resonant through 2", [0.70, 2.9, 0.75], [1, 1.7, 1.2]), ("3 sites, all spread", [0.7, 1.3, 0.4], [1, 1.5, 1.2])]
for name, V0, b in cases:
    n = len(V0); prev = None
    for amp in (3e-2, 1e-2, 3e-3):
        rng = np.random.default_rng(3)
        xi = amp*rng.uniform(0.5, 1, n); th = rng.uniform(-np.pi, np.pi, n); hh = amp*rng.uniform(-1, 1, n)
        lam, phi, o0, oB, o1 = predict(n, V0, b, [mpf(x) for x in hh], [mpf(np.sqrt(x))*mp.expj(-mpf(t)) for x, t in zip(xi, th)])
        PHI = np.array([[float(phi[j][x]) for x in range(n)] for j in range(n)])
        q0 = (np.sqrt(xi)*np.exp(-1j*th)) @ PHI
        q, step = fr.simulate(np.array(V0)+hh, np.array(b, float), q0, dt=0.05, sub=8, nsamp=2**16)
        U = q @ PHI.T
        om = np.array([fr.line(U[:, j], step, None) for j in range(n)])
        errs = [np.max(np.abs(om-np.array([float(x) for x in o]))) for o in (o0, oB, o1)]
        s = "" if prev is None else "  orders %.2f %.2f %.2f" % tuple(np.log(prev[i]/errs[i])/np.log(prev[3]/amp) for i in range(3))
        print(f"{name}, a={amp:g}: |om-om(xi)| {errs[0]:.2e}, |om-om^B| {errs[1]:.2e}, |om-om^B-d<T_1>| {errs[2]:.2e}{s}")
        prev = errs+[amp]
