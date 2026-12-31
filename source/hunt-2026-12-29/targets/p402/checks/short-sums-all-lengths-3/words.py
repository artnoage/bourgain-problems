"""Section 3 (Lemma 7(b),(c)) and (3.1) for random Moebius letters gamma(x)=p+lam O J(x-q), poles separated from the points used.
Checks the formulas and the ORDER of the errors: the printed quotients must stay bounded when tau -> 0.  50 digits; no proof."""
from mpmath import mp, mpf, matrix, sqrt, norm, eye
import random
mp.dps = 50
random.seed(11)
def vec(d, R=1): return matrix([mpf(random.uniform(-R, R)) for _ in range(d)])
def ip(a, b): return sum(a[i]*b[i] for i in range(len(a)))
def n2(a): return ip(a, a)
def refl(v): return eye(len(v))-2*(v*v.T)/n2(v)
def orth(d, det=None):
    M = eye(d); s = 1
    for _ in range(random.choice([2, 3])): M = M*refl(vec(d)); s = -s
    if det is not None and s != det: M = M*refl(vec(d))
    return M
def J(v): return v/n2(v)
def Jp(v): return refl(v)/n2(v)
class L:
    def __init__(s, d, lam, q):
        s.lam, s.O, s.q = mpf(lam)*random.uniform(0.6, 1.6), orth(d, -1 if d == 2 else None), q
        while True:
            s.p = vec(d)
            if sqrt(n2(s.p-s.q)) > 0.3: break
    def pt(s, P):
        Z, e = P; u = Z-s.q; n = n2(u)+e*e
        return s.p+s.lam*(s.O*u)/n, s.lam*e/n
    def bd(s, x): return s.p+s.lam*(s.O*J(x-s.q))
def fresh(d, avoid):
    while True:
        q = vec(d)
        if sqrt(n2(q-avoid)) > 0.4: return q
def opn(M):                      # operator norm of a positive multiple of an orthogonal matrix
    return sqrt(sum(M[i, 0]**2 for i in range(M.rows)))
for d, k in ((2, 1), (2, 2), (3, 1), (3, 2), (4, 1)):
    print("d=%d k=%d" % (d, k))
    for tau in ("1e-2", "1e-3", "1e-4"):
        tau = mpf(tau); h = tau; r1 = tau**mpf("1.2"); s1 = tau*tau/10; worst = [mpf(0)]*4
        for _ in range(40):
            # letters from right to left: a_k, b_k, ..., a_1, b_1, a_0, u;   the pole of each letter is away from p of the next one on its right
            Zg, Zg2 = vec(d), vec(d); eg = s1*random.uniform(0.7, 1.4)
            while True:
                q = fresh(d, Zg)
                if sqrt(n2(q-Zg2)) > 0.4: break
            w = [L(d, tau, q)]
            for j in range(2*k): w.append(L(d, tau if j < 2*k-1 else r1, fresh(d, w[-1].p)))
            w.append(L(d, h, fresh(d, w[-1].p)))
            w = w[::-1]                                   # w = (u, a0, b1, a1, ..., bk, ak)
            u, a, b = w[0], w[1::2], w[2::2]
            P = (Zg, eg)
            for e in w[::-1]: P = e.pt(P)
            z = Zg; z2 = Zg2
            for e in w[:0:-1]: z, z2 = e.bd(z), e.bd(z2)   # E' Z_g, E' Z_g'
            Zl = [b[l].lam/tau*Jp(b[l].p-a[l].q)*b[l].O*Jp(a[l+1].p-b[l].q) for l in range(k)]
            zeta = [opn(M) for M in Zl]
            s = s1*h*r1*tau**(2*k)
            rho = eg/s/n2(Zg-a[k].q)*u.lam/n2(a[0].p-u.q)*tau**k
            for x in a: rho *= x.lam
            pr = mpf(1)
            for x in zeta: pr *= x
            sig = tau**k
            for x in a: sig *= x.lam
            m = lambda x: J(x-a[k].q)
            v = a[k].O*(m(Zg)-m(Zg2))
            for l in range(k-1, -1, -1): v = a[l].O*(Zl[l]*v)
            q1 = abs(P[1]/s/(rho*pr)-1)/tau
            q2 = sqrt(n2(P[0]-u.bd(z)))/(h*s1**2)
            q3 = sqrt(n2(z-z2-sig*v))/(tau*sig*sqrt(n2(v)))
            q4 = max(rho, 1/rho)
            worst = [max(x, y) for x, y in zip(worst, (q1, q2, q3, q4))]
        print("  tau=%s  |eta(P1)/(s rho prod zeta)-1|/tau <= %s;  |Z(uE'go')-u(E'Z_g)|/(h s1^2) <= %s;  |E'Z-E'Z'-main|/(tau |main|) <= %s;  rho in [1/K,K], K=%s"
              % ((mp.nstr(tau, 2),)+tuple(mp.nstr(x, 3) for x in worst)))
