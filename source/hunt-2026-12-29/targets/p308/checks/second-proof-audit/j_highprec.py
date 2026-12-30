# 50-digit checks (mpmath) of the identities and of Lemma 3.3 with closed-form integrals. Not part of any proof.
import random
from mpmath import mp, mpf, mpc, matrix, eye, log, atan, pi, sqrt, conj, quad, exp, floor

mp.dps = 50
random.seed(20261230)
R = lambda a=-2, b=2: mpf(random.randint(0, 10**12))/10**12*(b-a)+a


def inv(M):
    return M**-1


def lemma21(trials=60):
    """Q'(v) = Q_inf + 4 Im(kappa'/(v-zeta)), formula for Q(f), M_x >= 4 sigma eta/|q|^2, inequality (2.1)."""
    worst, ratio = mpf(0), mpf(0)
    for _ in range(trials):
        n = random.randint(4, 7)
        L = matrix(n, n)
        for i in range(n):
            for j in range(i):
                if j == i-1 or random.random() < .4:
                    L[i, j] = L[j, i] = 1
        ports = [0]+random.sample(range(1, n), random.randint(2, n-1))
        sig = {p: R(mpf('0.01'), 1) for p in ports}
        V = [R() for _ in range(n)]
        f = {p: R(0, 1) for p in ports}

        def Q(L0, P):
            G = inv(L0)
            S = {(a, b): (1 if a == b else 0)+2j*sqrt(sig[a]*sig[b])*G[a, b] for a in P for b in P}
            uni = max(abs(sum(conj(S[c, a])*S[c, b] for c in P)-(1 if a == b else 0)) for a in P for b in P)
            return sum(abs(S[a, b])**2*(f[a]-f[b])**2 for a in P for b in P)/2, S, uni
        L0 = L.copy()
        for i in range(n):
            L0[i, i] = V[i]-(1j*sig[i] if i in sig else 0)
        q0, S, u = Q(L0, ports)
        worst = max(worst, u)
        G = inv(L0)
        q = 1/G[0, 0]
        zeta = L0[0, 0]-q
        Mx = sum(abs(S[a, 0])**2*(f[a]-f[0])**2 for a in ports)
        # kappa' from two closed values, then the formula at a third one
        P1 = [p for p in ports if p != 0]

        def Qc(v):
            L1 = L0.copy()
            L1[0, 0] = v
            return Q(L1, P1)[0]
        rows = matrix(3, 3)
        rhs = matrix(3, 1)
        for i, v in enumerate((R(), R(), R())):
            w = 1/(v-zeta)
            rows[i, 0], rows[i, 1], rows[i, 2] = 1, 4*w.imag, 4*w.real
            rhs[i] = Qc(v)
        sol = inv(rows)*rhs
        for v in (R(), R()):
            w = 1/(v-zeta)
            worst = max(worst, abs(Qc(v)-sol[0]-4*(w.imag*sol[1]+w.real*sol[2])))
        kap = mpc(sol[1], sol[2])
        # (2.1) for a discrete law
        pts = [(R(), R(0, 1)) for _ in range(6)]
        tot = sum(p for _, p in pts)
        lhs = sum(p*Qc(v) for v, p in pts)/tot-q0
        mu = q**2/sig[0]*(sum(p/(v-zeta) for v, p in pts)/tot-1/q)
        assert lhs <= abs(mu)*Mx+mpf(10)**-35
        ratio = max(ratio, lhs/(abs(mu)*Mx))
        assert Mx-(q0-sol[0]-4*(kap/q).imag) >= -mpf(10)**-35
    return worst, ratio


def cluster(trials=60):
    """(6.1)-(6.3) for a random kernel matrix M(phi), random Xi with Im Xi >= 0 and vanishing row e."""
    worst = mpf(0)
    for _ in range(trials):
        n = 5
        Zs = matrix(n, n)
        for i in range(n):
            for j in range(i+1):
                Zs[i, j] = Zs[j, i] = R()
        phi = matrix([1]+[R(mpf('0.3'), 1) for _ in range(n-1)])
        Zp = Zs*phi
        M = -Zs
        for i in range(n):
            M[i, i] += Zp[i]/phi[i]
        sig, z = R(mpf('1e-6'), mpf('1e-2')), mpc(R(), -R(mpf('0.01'), 1))
        amp = R(mpf('1e-4'), mpf('1e-2'))
        B = matrix(n, 3)
        for i in range(n-1):
            for j in range(3):
                B[i, j] = amp*R()
        Xiz = B*B.T*mpc(R(), 0)+1j*(B*B.T)
        k = matrix([sqrt(amp)*mpc(R(), R()) if i < n-1 else 0 for i in range(n)])
        zo = mpc(R(), R(0, mpf('1e-3')))

        def G00(Xi):
            X = M-Xi
            X[0, 0] -= 1j*sig
            return inv(X), X

        def red(X, Xi):
            N = matrix(n, n)
            Y = inv(X[1:n, 1:n])
            for i in range(1, n):
                for j in range(1, n):
                    N[i, j] = Y[i-1, j-1]
            pt = phi+N*(Xi*phi)
            q = -1j*sig-(phi.T*(Xi*phi))[0]-((Xi*phi).T*(N*(Xi*phi)))[0]
            return N, pt, q
        XI, X = G00(Xiz)
        N, pt, q = red(X, Xiz)
        E = XI-(pt*pt.T)/q-N
        worst = max(worst, abs(q*XI[0, 0]-1), max(abs(E[i, j]) for i in range(n) for j in range(n))*abs(q))
        p, b = (k.T*pt)[0]**2, (k.T*(N*k))[0]
        for v in (R(), R(), zo.real+mpf('1e-9')):
            Rv = (z-v)/((v-zo)*(z-zo))
            XIv, _ = G00(Xiz+Rv*(k*k.T))
            qv = q-p*Rv/(1-b*Rv)
            worst = max(worst, abs(qv*XIv[0, 0]-1))
            # arc length density: |dg/dv| against a difference quotient of the exact formula
            h = mpf(10)**-20*max(1, abs(v-zo))*mpf('1e-6')

            def g(t):
                Rt = (z-t)/((t-zo)*(z-zo))
                return sig/(q-p*Rt/(1-b*Rt))
            d = abs((g(v+h)-g(v-h))/(2*h))
            r = sig*abs(p)/(abs(v-zo)**2*abs(1-b*Rv)**2*abs(qv)**2)
            worst = max(worst, abs(d/r-1)*mpf(10)**-8)
    return worst


def lemma33():
    """Lemma 3.3 for b = 1 on finitely many intervals: all integrals in closed form, also for REAL poles in gaps."""
    sup, supreal, cases = mpf(0), mpf(0), 0
    for prof in range(5):
        for h in (mpf(1)/8, mpf(1)/64):
            # gaps [2^-k, 2^-k(1+g_k)] on both sides of v_2 = 0
            gaps = []
            for k in range(3, 44):
                for s in (1, -1):
                    x = mpf(2)**-k*(1 if s == 1 else mpf('1.23'))
                    L = [mpf('0.3'), mpf('0.05'), mpf(2)**(-mpf(k)/3), mpf(2)**(-mpf(k)/8)/4, mpf('0.6') if k % 5 == 0 else mpf('0.01')][prof]*mpf(2)**-k*mpf('0.7')
                    if x+L < h:
                        gaps.append((x, x+L) if s == 1 else (-x-L, -x))
            gaps.sort()
            W0, W1 = -mpf('1.4')*h, mpf('1.6')*h
            iv, a = [], W0
            for g0, g1 in gaps:
                iv.append((a, g0))
                a = g1
            iv.append((a, W1))
            rs = sorted(set([abs(t) for g in gaps for t in g]+[h]))
            lack = lambda r: sum(max(mpf(0), min(g1, r)-max(g0, -r)) for g0, g1 in gaps)
            om = max(lack(r)/(2*r) for r in rs if r <= h)
            for lw in (4, 7, 11, 17, 25, 33):
                w = h*mpf(2)**-lw
                bnd = om+sqrt(w/h)

                def ratio(ze):
                    ei, xi = ze.imag, ze.real
                    if ei == 0:
                        D = sum(1/(a0-xi)-1/(a1-xi) for a0, a1 in iv)
                    else:
                        D = sum((atan((a1-xi)/ei)-atan((a0-xi)/ei))/ei for a0, a1 in iv)
                    P = mpc(0)
                    for a0, a1 in iv:
                        l1 = log(abs((a1-ze)/(a0-ze)))
                        t1 = (atan((a1-xi)/ei)-atan((a0-xi)/ei)) if ei > 0 else mpf(0)
                        l2 = log(abs((a1-1j*w)/(a0-1j*w)))
                        t2 = atan(a1/w)-atan(a0/w)
                        P += (mpc(l1, t1)-mpc(l2, t2))/(ze-1j*w)
                    Zp = sum((atan(a1/w)-atan(a0/w))/pi for a0, a1 in iv)
                    return abs(P)**2*w/(pi*Zp*D)/bnd      # |E F - F(z)|^2 / E|F - F(z)|^2 / (omega + (w/h)^(1/2))
                for g0, g1 in gaps[::3]:
                    for t in (mpf('1e-12'), mpf('1e-3'), mpf('0.2'), mpf('0.5'), mpf('0.9')):
                        r = ratio(mpc(g0+t*(g1-g0), 0))
                        supreal, cases = max(supreal, r), cases+1
                for m in range(1, 45, 4):
                    for s in (1, -1, mpf('1.3'), 0):
                        for le in (0, 6, 14, 24, 36, 60, 100):
                            ze = mpc(s*h*2*mpf(2)**-m, h*mpf(2)**-le)
                            if abs(ze-1j*w) < w*mpf('1e-6'):
                                continue
                            sup, cases = max(sup, ratio(ze)), cases+1
    return sup, supreal, cases


def lemma81(trials=6):
    """|A| <= pi for A = pi B, a = Im B on a union of intervals, and the formula for mu against a direct quadrature."""
    worst, big = mpf(0), mpf(0)
    iv = [(mpf('-0.9'), mpf('-0.35')), (mpf('-0.3'), mpf('0.1')), (mpf('0.17'), mpf('0.8'))]

    def cA(ze):
        H = sum(log((a1-ze)/(a0-ze)) for a0, a1 in iv)/(pi*1j)
        W = exp(1j*pi*H/2)
        return pi*(W-1)/(W+1)

    def a(v):
        s = sum(log(abs((a1-v)/(a0-v))) for a0, a1 in iv)/pi
        tau = exp(s/2*pi)            # w = i*tau on the set; H = 1 - i s
        return 2*tau/(1+tau**2)
    for _ in range(400):
        big = max(big, abs(cA(mpc(R(), mpf(10)**(-R(0, 12))))))
    for _ in range(trials):
        c, sig = R(mpf('-0.25'), mpf('0.05')), R(mpf('0.05'), mpf('0.3'))
        xi = mpc(c, -sig)
        q = mpc(R(-mpf('0.3'), mpf('0.3')), -sig-R(mpf('0.05'), mpf('0.3')))
        ze = xi-q
        P = lambda v: sig/pi/((v-c)**2+sig**2)
        I = lambda F: sum(quad(F, [a0, (a0+a1)/2, a1]) for a0, a1 in iv)
        Zs = I(lambda v: P(v)*a(v))
        mu1 = q**2/sig*(I(lambda v: P(v)*a(v)/(v-ze))/Zs-1/q)
        mu2 = -q/(pi*Zs)*(cA(ze)-cA(conj(xi)))/(ze-conj(xi))
        worst = max(worst, abs(mu1-mu2), abs(Zs-cA(conj(xi)).imag/pi))
    return worst, big


if __name__ == '__main__':
    w, r = lemma21()
    print('Lemma 2.1: largest error of identities %s; largest lhs/(|mu| M_x) = %s' % (mp.nstr(w, 3), mp.nstr(r, 4)), flush=True)
    print('(6.1)-(6.3): largest relative error %s' % mp.nstr(cluster(), 3), flush=True)
    w, b = lemma81()
    print('Lemma 3.1/8.1: error of the formula for mu %s; max |A| = %s (pi = %s)' % (mp.nstr(w, 3), mp.nstr(b, 8), mp.nstr(pi, 8)), flush=True)
    s, sr, n = lemma33()
    print('Lemma 3.3: %d cases; sup ratio: Im zeta > 0: %s, REAL poles in gaps: %s' % (n, mp.nstr(s, 4), mp.nstr(sr, 4)), flush=True)
