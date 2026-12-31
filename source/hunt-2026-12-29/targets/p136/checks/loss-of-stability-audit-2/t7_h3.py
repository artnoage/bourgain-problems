"""Own test 7 (auditor 2): identity (H3) for F_A of Section 6 (with absorbers), 50 digits:
 F(R^xi_1 z)-F(z) = - int_0^1 sum xi_n g_n(R^xi_r z) dr,  g_n = 2 Re(conj(z_n) X_n(z)),
 X_1=k_0/eps, X_{n_p}=n_p^{-s} h_p/eps, X_n=n^{-s} k_n/eps with k_0,h_p,k_n as printed in the text."""
import mpmath as mp, random
mp.mp.dps = 50
mpf, mpc = mp.mpf, mp.mpc
for seed in range(3):
    rnd = random.Random(seed); m, k, s, d, M, R = 4, 3, mpf('0.7'), 3, 3, mpf('1.1'); D = 2*d; r = R/4; P = mpf('0.21')
    G = list(range(2*m, 3*m)); N = [3*m+p for p in range(k)]
    g = lambda: mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
    c = [{n: g()*r/2 for n in G} for _ in range(M)]; th = [mpf(rnd.uniform(0, 6)) for _ in range(M)]
    thp = [[mpf(rnd.uniform(0, 6)) for _ in N] for _ in range(M)]; b = [[mpf(rnd.gauss(0, 1)) for _ in N] for _ in range(M)]
    z = {n: g()*mpf(n)**(-s)/3 for n in [1]+G+N}; xi = {n: mpf(rnd.uniform(-1, 1))*2 for n in z}
    def parts(z):
        q = [sum(mpf(n)**s*z[n]*mp.conj(c[i][n]) for n in G)/r**2 for i in range(M)]
        l = [mp.im(mp.expj(th[i])*z[1])+sum(b[i][p]*mp.im(mp.expj(thp[i][p])*mpf(n)**s*z[n]) for p, n in enumerate(N)) for i in range(M)]
        return q, l
    F = lambda z: P*sum(abs(q)**D*l for q, l in zip(*parts(z)))
    def X(z):
        q, l = parts(z); out = {1: P/2*sum(abs(q[i])**D*mp.expj(-th[i]) for i in range(M))}
        for p, n in enumerate(N): out[n] = mpf(n)**(-s)*P/2*mpf(n)**(2*s)*sum(abs(q[i])**D*b[i][p]*mp.expj(-thp[i][p]) for i in range(M))
        for n in G: out[n] = mpf(n)**(-s)*(-1j)*P*d*mpf(n)**(2*s)/r**2*sum(abs(q[i])**(D-2)*q[i]*l[i]*c[i][n] for i in range(M))
        return out
    rot = lambda t: {n: mp.expj(-t*xi[n])*z[n] for n in z}
    def integrand(t):
        w = rot(t); x = X(w); return sum(xi[n]*2*mp.re(mp.conj(w[n])*x[n]) for n in w)
    lhs = F(rot(mpf(1)))-F(z); rhs = -mp.quad(integrand, mp.linspace(0, 1, 9))
    print("seed", seed, " F(R_1 z)-F(z) =", mp.nstr(lhs, 15), "  -int =", mp.nstr(rhs, 15), "  rel. difference", mp.nstr(abs(lhs-rhs)/abs(lhs), 3))
