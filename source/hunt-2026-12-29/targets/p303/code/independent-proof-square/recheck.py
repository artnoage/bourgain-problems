"""Second computation of F_1,...,F_6 for the eight pair coins (test outside the proof, double precision).
Written from the text of the proof only (2.2, 4.1, 6.1-6.4, 8.3-8.5); it does not import the cert_*.py scripts.
Normalisations as stated in 8.5. Running time about 30 s; 'rho' = error of the residues at x_1,x_2, 'tr' = |tr((D_0D_0^*)^-1 K_1)| (should be 0).
M_0 is computed by a regularised quadrature of Psi_0 from (8.3), not by the partial fractions of (8.4)."""
import numpy as np
from numpy.linalg import inv, det, svd, eigvalsh, solve
s2 = np.sqrt(2.0)
Z1 = np.diag([1, -1, 0, 0]).astype(complex); Z2 = np.diag([0, 0, 1, -1]).astype(complex); ZZ = (Z1, Z2)
f1 = np.array([1, -1, 0, 0]) / s2; f2 = np.array([0, 0, 1, -1]) / s2; f3 = np.array([1, 1, -1, -1]) / 2
f = np.stack([f1, f2, f3], 1).astype(complex); one = np.ones(4, complex); H = lambda A: A.conj().T
gx, gw = np.polynomial.legendre.leggauss(40)


def Kpair(cls, d):
    """K (3x3), X_0, v_0"""
    if cls in ('A', 'B'):
        if cls == 'A':
            p, q, x, y = d; X0, v0 = 1/2, 1/3
            Kp = np.array([[p, x+1j*y], [x-1j*y, q]]); eta = s2*np.array([1/2, -1/3]); k = 1j*Kp@eta; K33 = eta@Kp@eta
        else:
            z, m, K33 = d; X0, v0 = 1/3, 1/2; z = np.array(z); Kp = np.outer(z, z.conj()); k = s2*m*z
        k = k + np.array([X0, -v0])/s2
    else:
        c = d; v0 = 1/3; X0 = np.inf; Kp = np.array([[1, 1+.5j], [1-.5j, 0]])
        k = np.array([3/20+.7j, -1/6+1j])/(2*s2); K33 = (1-16*c)/20
    K = np.zeros((3, 3), complex); K[:2, :2] = Kp; K[:2, 2] = k; K[2, :2] = k.conj(); K[2, 2] = np.real(K33)
    return K, X0, v0


def adj3(A):
    B = np.empty_like(A)
    for i in range(3):
        for j in range(3):
            M = np.delete(np.delete(A, j, 0), i, 1); B[i, j] = (-1)**(i+j)*(M[0, 0]*M[1, 1]-M[0, 1]*M[1, 0])
    return B


KT = lambda X, v: np.diag([X, -X, v, -v]).astype(complex)


class Coin:
    def __init__(s, cls, d):
        s.cls = cls; s.K, s.X0, s.v0 = Kpair(cls, d); I = np.eye(3)
        s.C = np.outer(one, one)/4 + f@((s.K-1j*I)@inv(s.K+1j*I))@H(f); s.Kop = f@s.K@H(f)

    def cal(s, X, v): return s.K - H(f)@KT(X, v)@f

    def P(s, X, v): return det(s.cal(X, v))

    def T(s, X, v): I = np.eye(4); return (KT(X, v)+1j*I)@f@adj3(s.cal(X, v))@H(f)@(KT(X, v)-1j*I)

    def setroots(s):
        """8.3: (A),(B) P=-(q/2)(X-X_0+tau_1 t)(X-X_0+tau_2 t); (C0) P=-x t X+(polynomial in t); both compared with det at random points"""
        K = s.K; p, q, x, y = K[0, 0].real, K[1, 1].real, K[0, 1].real, K[0, 1].imag; k = K[:2, 2]; rng = np.random.default_rng(1)
        s.x = x; s.q = q
        if s.cls == 'C':
            Ad = np.array([[q, -K[0, 1]], [-K[1, 0], p]]); m = (Ad@k).real; c0 = K[2, 2].real*det(K[:2, :2]).real-(k.conj()@Ad@k).real
            assert abs(s.v0-s2*m[0]/x) < 1e-14
            s.lin = lambda v: -p*v*v/2-s2*m[1]*v+c0; PP = lambda X, t: -x*t*X+s.lin(s.v0+t)
            c_ = c0-p*m[0]**2/x**2-2*m[0]*m[1]/x; s.cprime = c_
        else:
            r = np.sqrt(complex(x*x-p*q)); s.tau = ((x+r)/q, (x-r)/q); PP = lambda X, t: -(q/2)*(X-s.X0+s.tau[0]*t)*(X-s.X0+s.tau[1]*t)
        for _ in range(5): X, t = rng.normal(size=2); assert abs(PP(X, t)-s.P(X, s.v0+t)) < 1e-12

    def Psi0(s, t):
        """(8.3) at v=v_0+t"""
        v = s.v0+t; I = np.eye(4); G = .5j*((KT(-1j, v)-1j*I)+s.T(-1j, v)/s.P(-1j, v))
        if s.cls == 'C':
            X = s.lin(v)/(s.x*t); c1 = -s.x*t; good = c1*np.trace(adj3(s.cal(X, v))).real > 0
            if not good: u = s.u2+t*one; return G+np.outer(u, u.conj())/(s.dl*t)
            return G+s.T(X, v)/((1+X*X)*c1)
        w = []
        for a, b in (s.tau, s.tau[::-1]):
            X = s.X0-a*t; dP = -(s.q/2)*(b-a)*t
            if (abs(a.imag) > 1e-14 and X.imag < 0) or (abs(a.imag) <= 1e-14 and (dP*np.trace(adj3(s.cal(X, v)))).real > 0): w.append((X, dP))
        assert len(w) == 1; X, dP = w[0]
        return G+s.T(X, v)/((1+X*X)*dP)

    def points(s):
        K, X0, v0 = s.K, s.X0, s.v0; p, q, x = K[0, 0].real, K[1, 1].real, K[0, 1].real
        s.H1 = -np.array([[p, x], [x, q]])/2
        if s.cls == 'C':
            s.b = np.array([0, 0, 1, -1.]); w = np.linalg.lstsq(np.eye(4)-s.C, 2j*s.b, rcond=None)[0]
            # u(v)=w+c*u_1 ; at v_0: D(0,kappa_2)C u=u
            k2 = 2*np.arctan2(1, v0); D = np.diag(np.exp(1j*np.array([0, 0, k2, -k2]))); A = np.eye(4)-D@s.C
            c = -np.vdot(A@one, A@w)/np.vdot(A@one, A@one); s.u2 = w+c*one; assert np.abs(A@s.u2).max() < 1e-12
            s.dl = 2*(s.u2[1]-s.u2[0]).real; s.T2 = D
            assert abs(abs(s.u2[0])-abs(s.u2[1])) < 1e-12 and abs(abs(s.u2[2])-abs(s.u2[3])) < 1e-12
            # Hessian at x_2 from differences of the simple eigenvalue
            s.H2 = s.hess(D)
        else:
            ker = H(svd(s.cal(X0, v0))[2])[:, 2]; assert np.abs(s.cal(X0, v0)@ker).max() < 1e-12
            s.u2 = (KT(X0, v0)+1j*np.eye(4))@f@ker; s.T2 = (KT(X0, v0)+1j*np.eye(4))@inv(KT(X0, v0)-1j*np.eye(4)); s.H2 = s.hess(s.T2)
        s.u1 = one; assert np.abs(s.T2@s.C@s.u2-s.u2).max() < 1e-12
        hh = s.hess(np.eye(4)); assert np.abs(hh-s.H1).max() < 1e-7
        s.d = [s.dd(s.H1, s.u1), s.dd(s.H2, s.u2)]

    def hess(s, T):
        """second derivatives of E by first order perturbation theory (exact linear algebra)"""
        A = np.eye(4)-T@s.C; u = H(svd(A)[2])[:, 3]; w = [np.linalg.pinv(A)@(1j*Z@u) for Z in ZZ]
        return np.array([[-2*np.vdot(w[b], ZZ[a]@u).real for b in (0, 1)] for a in (0, 1)])

    def dd(s, h, u):
        e = np.linalg.eigvalsh(h); eps = 1j if e[0] > 0 else (-1j if e[1] < 0 else -1)
        return eps/(2*np.pi*np.sqrt(abs(det(h)))*np.vdot(u, u).real)

    def M0(s, Y=30., n=240):
        """pi M_0 = pi*int[g-(2/pi)(rho_2 theta(-y)+rho_1 theta(y))]dy + rho_2(2log2-log b2)+rho_1(2log2-log b1), t=+-e^y"""
        s.setroots(); Q = lambda t: s.Psi0(t)/(np.pi*(1+(s.v0+t)**2)); g = lambda y: np.exp(y)*(Q(np.exp(y))+Q(-np.exp(y)))
        rho = [-np.pi*s.d[0]*np.outer(s.u1, s.u1.conj()), -np.pi*s.d[1]*np.outer(s.u2, s.u2.conj())]
        tot = np.zeros((4, 4), complex); h = 2*Y/n
        for i in range(n):
            a = -Y+i*h
            for x, w in zip(gx, gw): y = a+h*(x+1)/2; tot += w*h/2*(g(y)-(2/np.pi)*(rho[1] if y < 0 else rho[0]))
        s.rhoerr = max(np.abs(g(-14.)*np.pi/2-rho[1]).max(), np.abs(g(14.)*np.pi/2-rho[0]).max())
        lg = lambda b: np.log(abs(b))-(1j*np.pi if b < 0 else 0)
        b2 = -(1+s.v0**2)**2*s.H2[0, 0]/(2*det(s.H2)); b1 = -s.H1[0, 0]/(2*det(s.H1))
        return tot+(rho[1]*(2*np.log(2)-lg(b2))+rho[0]*(2*np.log(2)-lg(b1)))/np.pi


pi = np.pi
TAB = {3: {(0, 1, 1, 0): 1j/3},
       4: {(0, 1, 1, 0): -pi/2+1j, (0, 1, 1, 1): 1j/4, (0, 1, 2, 0): 1j/2, (0, 2, 1, 0): 1j/2, (1, 1, 1, 0): 1j/4},
       5: {(0, 1, 1, 0): -2*pi-7j*pi**2/15+4j, (0, 1, 1, 1): -2*pi/5+1j, (0, 1, 2, 0): -4*pi/5+2j, (0, 2, 1, 0): -6*pi/5+2j, (1, 1, 1, 0): -3*pi/5+1j,
           (0, 1, 1, 2): 1j/5, (0, 1, 2, 1): 2j/5, (0, 1, 3, 0): 3j/5, (0, 2, 1, 1): 2j/5, (0, 2, 2, 0): 4j/5, (0, 3, 1, 0): 3j/5, (1, 1, 2, 0): 2j/5,
           (1, 2, 1, 0): 2j/5, (2, 1, 1, 0): 1j/5}}


def inverse_series(A, d, deg=3):
    """(A+diag(d l))^{-1} = sum over monomials l1^-q1 l2^-q2 : E - E A E + E A E A E - ..., E=diag(1/(d l))"""
    E = {(1, 0): np.diag([1/d[0], 0]).astype(complex), (0, 1): np.diag([0, 1/d[1]]).astype(complex)}
    tot = dict(E); cur = dict(E)
    for _ in range(deg-1):
        new = {}
        for (a, b), X in cur.items():
            for (c, e), Y in E.items(): new[(a+c, b+e)] = new.get((a+c, b+e), 0)-X@A@Y
        cur = new
        for k, X in cur.items(): tot[k] = tot.get(k, 0)+X
    return tot


def Phis(A, d, GW):
    R = inverse_series(A, d); out = []
    for k in (3, 4, 5):
        S = np.zeros((2, 2), complex)
        for (q1, q2), Y in R.items():
            for (p1, p2), X in R.items():
                e = (p1, p2, q1, q2); e2 = (q1, q2, p1, p2); c = TAB[k].get(e)
                if c is None: c = np.conj(TAB[k][e2]) if e2 in TAB[k] else 0
                S += c*(H(X)@GW@Y)
        out.append(S)
    return out


def minors(R):
    n = R.shape[1]; return [(-1)**j*det(np.delete(R, j, 1)) for j in range(n)]


def Fq(n): return n[0]*n[1]-n[2]**2-n[3]**2


GAM = {'SS+': 13/8, 'SS-': 29/8, 'EE+': -24/25, 'EE-': 8/5, 'B>': 718/245, 'B<': -18/5}


def run(name, cls, d):
    c = Coin(cls, d); c.points(); M0 = c.M0()
    # vectors u_1,u_2 of the table (8.5)
    w1 = one/2; w2 = {'A': np.array([1-3j, 1+3j, -14/9+2j, -14/9-2j]), 'B': np.array([1+3j, 1-3j, (9-12j)/5, -3]), 'C': np.array([5/4, -3/4-1j, 1/3+1j, 1/3-1j])}[cls]*GAM.get(name, 1)
    r = np.vdot(c.u2, w2)/np.vdot(c.u2, c.u2); assert np.abs(w2-r*c.u2).max() < 1e-11; dj = [c.d[0]*4, c.d[1]/abs(r)**2]; V = np.stack([w1, w2], 1); Vt = V@inv(H(V)@V)
    sg = lambda X: abs(X[0, 0])+abs(X[1, 1])+abs(X[0, 1])
    # basis (*,1,*,0),(*,0,*,1) of U^perp
    B = []
    for tgt in ((1, 0), (0, 1)):
        # unknown entries E,N ; W=tgt[0], S=tgt[1]: V^* x = 0
        A = H(V)[:, [0, 2]]; rhs = -H(V)[:, [1, 3]]@np.array(tgt); z = solve(A, rhs); B.append(np.array([z[0], tgt[0], z[1], tgt[1]]))
    Ph = np.stack(B, 1); w, U = np.linalg.eigh(H(Ph)@Ph); Rm = U@np.diag(w**-.5)@H(U); F = Ph@Rm  # F orthonormal, F f = Ph (Rm f)
    D0 = H(F)@M0@F; W = Vt-F@inv(D0)@H(F)@M0@Vt; A = H(Vt)@M0@W; GW = H(W)@W
    P3, P4, P5 = Phis(A, dj, GW); Gxf = H(V)@M0@F; Gff = H(F)@H(M0)@M0@F
    row = lambda X: [X[0, 0].real, X[1, 1].real, 2*X[0, 1].real, -2*X[0, 1].imag]
    F2 = Fq(minors(np.array([np.array(row(X))/sg(X) for X in (P3, P4, P5)])))
    sw = np.array([[0, 1], [1, 0]]); Q3, Q4, Q5 = Phis(sw@A@sw, dj[::-1], sw@GW@sw); F2b = Fq(minors(np.array([np.array(row(X))/sg(X) for X in (Q3, Q4, Q5)])))
    if cls != 'C':
        al = []
        for T_, h, u, dd in ((np.eye(4), c.H1, w1, dj[0]), (c.T2, c.H2, w2, dj[1])):
            y = [H(F)@np.linalg.pinv(np.eye(4)-T_@c.C)@(1j*Z@u) for Z in ZZ]; hi = inv(h)
            al.append(dd*sum(hi[i, j]*np.outer(y[i], y[j].conj()) for i in (0, 1) for j in (0, 1)))
        g = np.stack([.5j*H(W[:, 0])@F@inv(D0)@al[1]/np.conj(dj[0]), .5j*H(W[:, 1])@F@inv(D0)@al[0]/np.conj(dj[1])])
        beta = lambda xi: (al[0], al[1]); wt = lambda xi: 2*xi*(1-xi); Bx = lambda xi: xi*al[0]-(1-xi)*al[1]; FB = None
    else:
        loc = local(c, F); dl = c.dl; c1, c2, a2 = loc; FB = np.stack([c2[0], c1[1]])
        def beta(xi):
            s, t = xi, xi-1; X = [s*c1[i]+t*c2[i] for i in (0, 1)]; o = lambda a, b: np.outer(a.conj(), b)
            def der(j):
                r = a2[j][0]*xi*xi+a2[j][1]*xi+a2[j][2]; cj, m = (c1, s) if j == 0 else (c2, t)
                for i in (0, 1): r = r-(o(m*cj[i], X[i])+o(X[i], m*cj[i]))/c.d[i]
                return r+o(X[j], X[j])/c.d[j]
            return der(0), der(1)
        wt = lambda xi: -2.; Bx = lambda xi: sum(beta(xi))
    KK = [np.zeros((2, 2), complex) for _ in range(4)]  # K'(lam)=sum_k lam^(k-1) k KK_k
    for x, w_ in zip(gx, gw):
        xi = (x+1)/2; b = beta(xi); BB = Bx(xi); Di = inv(D0); ser = [Di]
        for _ in range(3): ser.append(-Di@BB@ser[-1])
        Xs = [[sum(ser[i]@b[j]@ser[n-i] for i in range(n+1))@D0 for n in range(4)] for j in (0, 1)]
        for n in range(4):
            S = sum(H(Xs[0][i])@Xs[1][n-i] for i in range(n+1)); KK[n] += w_/2*wt(xi)*(S-H(S))/2j/(n+1)
    Ri = inv(Rm); cv = lambda X: H(Ri)@X@Ri; Gp = cv(Gff); Kp = [cv(X) for X in KK]
    F3 = det(inv(Gff)@KK[0]).real; Tt = inv(Gff)@KK[0]
    if cls != 'C': X = cv(KK[0]-H(g)@inv(P3)@g); F4 = (X[0, 0]*Gp[1, 1]-X[1, 1]*Gp[0, 0]).real
    else: F4 = np.conj(det(FB@Ri))*(pi*c.dl)**2
    dt = [0]*6
    for i in range(4):
        for j in range(4):
            if i+j+2 <= 4: dt[i+j+2] += (Kp[i][0, 0]*Kp[j][1, 1]-Kp[i][0, 1]*Kp[j][1, 0]).real
    R5 = np.array([row(Kp[k])+[-dt[k+1]] for k in range(4)]); R5s = R5/np.array([[sg(Kp[0])**k] for k in (1, 2, 3, 4)]); F5 = Fq(minors(R5s))
    adj2 = np.array([[P3[1, 1], -P3[0, 1]], [-P3[1, 0], P3[0, 0]]]); Pf = H(Gxf)@adj2@Gxf; t0 = np.trace(inv(Gff)@Pf).real; t1 = np.trace(inv(Gff)@Pf@Tt).real
    F6 = t1**2-t0*t1*np.trace(Tt).real+t0**2*det(Tt).real
    if cls != 'C': F6 /= t0**2*det(Tt).real
    cr = lambda z: '%.5g%+.5gi' % (z.real, z.imag)
    print('%-6s rho %.0e Re D0>=1/2: %s |u2|^2 %.6g  F1 %s  F2 %.5g / %.5g  F3 %.4g  F4 %s  F5 %.5g  F6 %.4g  tr %.0e' % (
        name, c.rhoerr, eigvalsh((D0+H(D0))/2).min() >= .5-1e-9, np.vdot(c.u2, c.u2).real, cr(GW[0, 1]), F2, F2b, F3, cr(F4) if cls == 'C' else '%.5g' % F4, F5, F6,
        abs(np.trace(inv(D0@H(D0))@KK[0]))), flush=True)
    return dict(M0=M0, KK=KK, D0=D0)


def local(c, F):
    """8.4: c_1^(i), c_2^(i) (rows, i=0,1) and the quadratic forms alpha_j^(2)=t^2(a xi^2+b xi+c), s=t xi"""
    u1, u2, dl, v0, b = c.u1, c.u2, c.dl, c.v0, c.b; n2 = np.vdot(u2, u2).real; KI = c.Kop+1j*(np.eye(4)-np.outer(one, one)/4)
    h1 = lambda u: np.array([u[0], -u[1], -(u[0]-u[1])/2, -(u[0]-u[1])/2]); h2 = lambda u: np.array([u[0], u[1], -(u[0]+u[1])/2, -(u[0]+u[1])/2])
    # q(v) = s*qs(v) + t*qt(v); numbers u^# for real v; tau*q is a polynomial in v of degree <=3
    def q0(v, s, t, tau0=None):
        tau = v-v0; u = u2+tau*u1
        if tau0 is None: k1 = (s*np.vdot(u, u).real-t*n2)/(dl*tau)
        else: k1 = 2*s*np.vdot(u2, u1).real/dl          # limit tau->0 for s=t
        return H(F)@(.5*k1*KI@h1(u)+.5*s*KI@h2(u)-(t*n2/4)*b)
    # F(t)=F+tVX+O(t^2) with F(t)^#V(t)=0 : F(t)^# u(v) = q0(v)-t*q2, q2 = F^* (d/dt)u_2(t) = q0(v_0) at s=t=1
    q2 = q0(v0, 1., 1., 0)
    q = lambda v, s, t: q0(v, s, t)-t*q2
    vs = np.array([1., 2., 3., -1., -2., 4.])+v0
    def pol(s, t):  # coefficients of tau*q in powers of tau (exact interpolation)
        return np.linalg.solve(np.vander(vs-v0, 6, increasing=True), np.array([(v-v0)*q(v, s, t) for v in vs]))
    ps, pt = pol(1., 0.), pol(0., 1.)
    def res(num, k):
        """residues at tau=0 and at infinity of num(tau) dtau /((1+(tau+v0)^2) tau^k), num = array of coefficients"""
        N = len(num); a = 1+v0*v0; inv_ = [1/a, 0]; inv_[1] = -2*v0/a*inv_[0]
        for i in range(2, N+k+3): inv_.append((-2*v0*inv_[i-1]-inv_[i-2])/a)
        r0 = sum(num[i]*inv_[k-1-i] for i in range(min(k, N)))
        inf = [1., -2*v0]  # 1/(1+(tau+v0)^2) = tau^-2 (1 - 2v0/tau + ...)
        for i in range(2, N+3): inf.append(-2*v0*inf[i-1]-a*inf[i-2])
        ri = 0*num[0]
        for i in range(N):
            m = i-2-k+1
            if m >= 0: ri = ri+num[i]*inf[m]
        return ri*(-1), r0      # (v_1=infinity, v_2=v_0)
    sg = np.sign(dl); pre = [sg/(pi*dl), -sg/(pi*dl)]; c1 = []; c2 = []
    out = {}
    for lab, p in (('s', ps), ('t', pt)):
        out[lab] = [[pre[j]*res(p, 2-e)[j] for j in (0, 1)] for e in (1, 0)]    # e=1: coefficient of u_1^#, e=0: of u_2^#
    # a_1 F = s(...), a_2 F=(s-t)(...)
    chk = max(np.abs(out['t'][i][0]).max() for i in (0, 1)); chk = max(chk, max(np.abs(out['s'][i][1]+out['t'][i][1]).max() for i in (0, 1)))
    assert chk < 1e-9, chk
    c1 = [out['s'][i][0].conj() for i in (0, 1)]; c2 = [out['s'][i][1].conj() for i in (0, 1)]
    def prod(p, r):
        N = np.zeros((11, 2, 2), complex)
        for i in range(6):
            for j in range(6): N[i+j] += np.outer(p[i], r[j].conj())
        return N
    a2 = []
    for j in (0, 1):
        ss = pre[j]*res(prod(ps, ps), 3)[j]; st = pre[j]*res(prod(ps, pt)+prod(pt, ps), 3)[j]; tt = pre[j]*res(prod(pt, pt), 3)[j]; a2.append((ss, st, tt))
    return c1, c2, a2


COINS = [('SS+', 'A', (1, 1, 5/4, 1/2)), ('SS-', 'A', (1, -1, 3/4, 1/2)), ('EE+', 'A', (1, 1, 3/5, 2/5)), ('EE-', 'A', (1, 1, 3/5, 6/5)),
         ('B>', 'B', ((1, .5+1j), 1/5+1j/7, 1)), ('B<', 'B', ((1, .5+1j), 1/5+1j/2, -1/2)), ('C+', 'C', 5/8), ('C-', 'C', -5/8)]
if __name__ == '__main__':
    import sys
    for n, k, d in COINS:
        if len(sys.argv) < 2 or n in sys.argv[1:]: run(n, k, d)
