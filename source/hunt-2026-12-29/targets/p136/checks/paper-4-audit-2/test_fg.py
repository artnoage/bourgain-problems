# Two and three open gaps: independent finite gap solver through the Abelian integrals P/R, Q/R
# (not through the integral equations (4.12)-(4.15)).  Numerical evidence only.
#   w' = P(z^2)/R(z),  E' = Q(z^2)/R(z),  R = prod sqrt((z^2-a^2)(z^2-b^2)), all integrals over gaps vanish.
# Unknowns: band edges a_n < b_n (n in E); equations: re w = pi n on g_n, I_n = (4/pi) int v s ds given.
# Checks: d H_K / d I_n (H_K from (W4), numerical differentiation) = 8 e_n;
#         second derivative of H_K = -6 delta + O(|I|); size of V_3 derivative.
from mpmath import mp, mpf, pi, cos, sin, sqrt, matrix, lu_solve, nstr, acosh
import itertools, sys
mp.dps = 30

NQ = 120   # Gauss-Chebyshev nodes on the bands
NG = 24    # nodes on the gaps

class FG:
    def __init__(self, modes, a, b):
        self.modes, self.a, self.b, self.N = modes, a, b, len(modes)
        N = self.N
        self.gn = [[(a[i]+b[i])/2+(b[i]-a[i])/2*cos(pi*(q+mpf(1)/2)/NG) for q in range(NG)] for i in range(N)]
        # 1/|R| * sqrt((s-a)(b-s)) and sign: on the upper side of g_i, R = i*rho*sqrt((s+a)(s+b))*prod_{k != i} R_k, R_k<0 for s<a_k
        self.gw = [[self.rest(i, s) for s in self.gn[i]] for i in range(N)]
        # m[i][l] = int_{g_i} s^{2l} / (R/i) ds
        self.m = [[sum(self.gw[i][q]*self.gn[i][q]**(2*l) for q in range(NG))*pi/NG for l in range(N+3)] for i in range(N)]
        # P(x) = x^N + ..., Q(x) = 3 x^{N+1} + q_N x^N + ...
        A = matrix(N, N); rp = matrix(N, 1)
        for i in range(N):
            for l in range(N): A[i, l] = self.m[i][l]
            rp[i] = -self.m[i][N]
        p = lu_solve(A, rp)
        self.P = [p[l] for l in range(N)]+[mpf(1)]
        # expansion of 1/R: R = z^{2N}(1 - S/(2 z^2) + ...), S = sum (a^2+b^2)
        S = sum(x*x for x in a)+sum(x*x for x in b)
        # w' = 1 + (p_{N-1}+S/2)/z^2 ; w = z - (p_{N-1}+S/2)/z ; w^2 = z^2 - 2(...) = la + O(1/la) -> la_0 = -2 (p_{N-1}+S/2)
        self.la0 = -2*(self.P[N-1]+S/2)
        qN = mpf(3)/2*self.la0-mpf(3)*S/2
        rq = matrix(N, 1)
        for i in range(N): rq[i] = -3*self.m[i][N+1]-qN*self.m[i][N]
        q = lu_solve(A, rq)
        self.Q = [q[l] for l in range(N)]+[qN, mpf(3)]
        # values of re w and e_n on the gaps from the bands
        self.rew, self.e = [], []
        cw = ce = mpf(0)
        lo = -a[0]
        for i in range(N):
            hi = a[i]
            sw = se = mpf(0)
            for q in range(NQ):
                s = (lo+hi)/2+(hi-lo)/2*cos(pi*(q+mpf(1)/2)/NQ)
                # dz/R, R real on the band
                r = mpf(1)
                for k in range(N):
                    x = sqrt(abs((s*s-a[k]**2)*(s*s-b[k]**2)))
                    r *= x if s > a[k] else -x
                f = sqrt((s-lo)*(hi-s))/r
                x = s*s
                sw += f*sum(c*x**l for l, c in enumerate(self.P)); se += f*sum(c*x**l for l, c in enumerate(self.Q))
            sw *= pi/NQ; se *= pi/NQ
            if i == 0: sw /= 2; se /= 2
            cw += sw; ce += se
            self.rew.append(cw); self.e.append(ce)
            lo = b[i]
        # v on the gap: v(s) = +- int_a^s P/(R/i): expand  f(theta) in cosines and integrate exactly
        self.I, self.V3, self.V5 = [], [], []
        for i in range(N):
            vals = [self.gw[i][q]*sum(c*self.gn[i][q]**(2*l) for l, c in enumerate(self.P)) for q in range(NG)]
            # s = c + d cos th ; int_s^b f ds/rho = int_0^th f dth
            co = [2*sum(vals[q]*cos(k*pi*(q+mpf(1)/2)/NG) for q in range(NG))/NG for k in range(NG)]
            c, d = (a[i]+b[i])/2, (b[i]-a[i])/2
            s1 = s3 = s5 = mpf(0); M = 2*NG
            for q in range(M):
                th = pi*(q+mpf(1)/2)/M
                v = abs(sum(co[k]*sin(k*th)/k for k in range(1, NG)))
                wt = pi/M*d*sin(th)*2*(c+d*cos(th))
                s1 += wt*v; s3 += wt*v**3; s5 += wt*v**5
            self.I.append(2/pi*s1); self.V3.append(s3); self.V5.append(s5)
    def rest(self, i, s):
        a, b = self.a, self.b
        r = sqrt((s+a[i])*(s+b[i]))
        for k in range(self.N):
            if k != i:
                x = sqrt((s*s-a[k]**2)*(s*s-b[k]**2))
                r *= x if s > a[k] else -x
        return 1/r
    def HK(self):
        return sum((2*pi*n)**3*I for n, I in zip(self.modes, self.I))-16*sum(n*v for n, v in zip(self.modes, self.V3))

def solve(modes, I):
    N = len(modes)
    # unknowns: centre c_i and D_i = half length squared
    x = [pi*n for n in modes]+[I[i]/(2*pi*modes[i]) for i in range(N)]
    def F(x):
        a = [x[i]-sqrt(x[N+i]) for i in range(N)]; b = [x[i]+sqrt(x[N+i]) for i in range(N)]
        g = FG(modes, a, b)
        return g, [g.rew[i]-pi*modes[i] for i in range(N)]+[g.I[i]/I[i]-1 for i in range(N)]
    J = None
    for it in range(40):
        g, r = F(x)
        e = max(abs(t) for t in r)
        if e < mpf(10)**(-25): return g
        if it < 3:
            J = matrix(2*N, 2*N)
            for j in range(2*N):
                h = mpf(10)**(-14)*(1 if j < N else x[j])
                y = list(x); y[j] += h
                r2 = F(y)[1]
                for i in range(2*N): J[i, j] = (r2[i]-r[i])/h
        dx = lu_solve(J, matrix([-t for t in r]))
        x = [x[i]+dx[i] for i in range(2*N)]
    raise RuntimeError("no convergence %s" % nstr(e, 5))

def test(modes, I):
    modes = list(modes); I = [mpf(t) for t in I]; N = len(modes)
    g = solve(modes, I)
    H0 = g.HK(); nI = sqrt(sum(t*t for t in I))
    print("modes", modes, "I", [nstr(t, 4) for t in I], " la_0 = %s" % nstr(g.la0, 8))
    h = [t*mpf(10)**(-5) for t in I]
    gp = []; gm = []
    for i in range(N):
        J = list(I); J[i] += h[i]; gp.append(solve(modes, J))
        J = list(I); J[i] -= h[i]; gm.append(solve(modes, J))
    for i in range(N):
        d = (gp[i].HK()-gm[i].HK())/(2*h[i])
        lin = (2*pi*modes[i])**3
        dv = 8*g.e[i]-lin+6*I[i]
        print("   n=%d  dH/dI (num.diff.) - (2 pi n)^3 = %s ; 8 e_n - (2 pi n)^3 = %s ; -6 I_n = %s ; dV_3/dI_n = %s ; /|I|^2 = %s" % (modes[i], nstr(d-lin, 14), nstr(8*g.e[i]-lin, 14), nstr(-6*I[i], 8), nstr(dv, 8), nstr(dv/nI**2, 5)))
    print("   Hessian of H_K from differences of 8 e_n:")
    for i in range(N):
        row = [(8*gp[k].e[i]-8*gm[k].e[i])/(2*h[k]) for k in range(N)]
        print("     ", [nstr(t, 10) for t in row], "  (row + 6 delta)/|I|:", [nstr((t+(6 if k == i else 0))/nI, 4) for k, t in enumerate(row)])
    sys.stdout.flush()

test([1, 3], [0.02, 0.01])
test([1, 3], [0.4, 0.3])
test([1, 3, 5], [0.05, 0.05, 0.05])
test([1, 3, 5], [0.9, 0.9, 0.9])
test([3, 5, 7], [0.1, 0.2, 0.05])
test([1, 2, 3], [0.1, 0.1, 0.1])
