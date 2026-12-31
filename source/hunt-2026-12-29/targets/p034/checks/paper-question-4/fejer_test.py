"""Lemma 11.3(ii) and Theorem 6(b) with a small norm of tau (auditor 4): Gamma~ = Z^2, phi(k) = k1 + Q k2.
F = {|k1|,|k2| <= 2}; Fejer kernel with parameter R; Q = 2R+1.  Floating point, sanity check only."""
import numpy as np
rng = np.random.default_rng(3)
K = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
for R in (10, 20, 60, 200):
    Q = 2*R+1
    s = np.array([(1-abs(a)/(R+1))*(1-abs(b)/(R+1)) for a, b in K])
    normtau = 1+sum(1/s-1)
    # q on a fine grid of T; p on a grid of T^2; the grids overestimate nothing, the relative error is O((deg/grid)^2)
    nq = 40*(2+2*Q); x = np.arange(nq)/nq
    E = np.exp(2j*np.pi*np.outer([a+Q*b for a, b in K], x))
    n2 = 128; g = np.arange(n2)/n2
    U = np.array([np.exp(2j*np.pi*(a*g[:, None]+b*g[None, :])).ravel() for a, b in K])
    lo = 9; viol = 0
    for _ in range(300):
        c = rng.normal(size=len(K))+1j*rng.normal(size=len(K))
        if rng.random() < .5: c *= rng.random(len(K)) < .4
        if not np.any(c): continue
        q = abs(c@E).max(); p = abs(c@U).max()
        lo = min(lo, q/p)
        if q < p/normtau*(1-1e-2) or q > p*(1+1e-2): viol += 1
    print("R=%4d Q=%4d  bound 1/|tau| >= %.3f   smallest |q|/|p| found %.4f   violations %d" % (R, Q, 1/normtau, lo, viol))
