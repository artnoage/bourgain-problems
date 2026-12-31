# Test of (43.8), (45.2)-(45.6): vector field of the original system (35.1) with Hamiltonian H_K(I)+eps P(v)
# against the reduced Hamiltonian H(P,X)=h(P)-V(P,X) of (34.2),(45.6), at random points of the invariant set.
# Short chain: r=3 (B=16), so that sum n^3 k_n = 0 holds; toy V_3 (a cubic+quartic polynomial which mixes all modes).
import mpmath as mp, random
mp.mp.dps = 50
random.seed(5)
tau = lambda a: -1 if bin(a).count('1') % 2 else 1
r = 3; B = 2**(r+1); L = 2*B+1; nu = 1
n = lambda i: 2**nu*(2*i+1)
Dv = lambda j: {n(j*L+a): 2*tau(a) for a in range(B)}
Yv = lambda j: {n(j*L+B+a): 2*tau(a) for a in range(B)}
b = lambda j: n(j*L+2*B)
a_nu = mp.mpf('0.37'); eps = mp.mpf('0.013'); kappa = mp.mpf('0.21')

def lin(*parts):
    k = {}
    for c, S in parts:
        for q, x in S.items(): k[q] = k.get(q, 0)+c*x
    return {q: x for q, x in k.items() if x}

def monomials(jmax):
    """-P = sum coef * prod I^(|k|/2+e) cos(k.phi); from (43.4),(35.4)"""
    out = []
    for j in range(jmax+1):
        D0, D1, Y0, Y1 = Dv(j), Dv(j+1), Yv(j), Yv(j+1)
        out.append((1, lin((1, D0), (-2, D1)), {}))
        out.append((1, lin((1, Y1)), {b(j): 1}))
        out.append((1, lin((1, Y1), (-1, Y0)), {**{q: 1 for q in D0}, **{q: 1 for q in Y0}, **{q: 1 for q in Y1}}))
        out.append((1, lin((1, Y1), (1, Y0), (-1, D0)), {**{q: 1 for q in Y0}, **{q: 1 for q in Y1}}))
        out.append((mp.mpf(-1)/2, lin((2, Y1), (-1, D0)), {q: 2 for q in Y0}))
        out.append((mp.mpf(-1)/2, lin((1, D0), (-2, Y0)), {q: 2 for q in Y1}))
    return out

def original_field(I, phi, mons, gradV3):
    """dI/dt = dH/dphi, dphi/dt = -dH/dI for H=H_K+eps*a_nu*P_nu, restricted to modes with I>0"""
    dI = {q: mp.mpf(0) for q in I}; dphi = {}
    gI = {q: mp.mpf(0) for q in I}
    for c, k, e in mons:
        qs = set(k) | set(e)
        if any(q not in I for q in qs): continue        # degree >= 2 outside E: no contribution on h_E
        A = c
        for q in qs: A *= I[q]**(mp.mpf(abs(k.get(q, 0)))/2+e.get(q, 0))
        ph = sum(x*phi[q] for q, x in k.items()); C, S = mp.cos(ph), mp.sin(ph)
        for q, x in k.items(): dI[q] += eps*a_nu*A*S*x            # P=-(...): d/dphi(-A cos)=A sin * k
        for q in qs: gI[q] += -a_nu*A*C*(mp.mpf(abs(k.get(q, 0)))/2+e.get(q, 0))/I[q]
    g3 = gradV3(I)
    for q in I: dphi[q] = -((2*mp.pi*q)**3-6*I[q]+g3[q]+eps*gI[q])
    return dI, dphi

for m in (1, 2):
    E = set()
    for j in range(m+1): E |= set(Dv(j))
    for j in range(m+2): E |= set(Yv(j))
    E |= {b(m)}
    E = sorted(E)
    M = 5
    rho = mp.mpf('0.05')
    rj = lambda j: max(mp.mpf(2)**(-j), mp.mpf(j+1)**(-M))
    J0 = {}
    for j in range(m+1):
        for q in Dv(j): J0[q] = 6*rj(j)
    for j in range(m+2):
        for q in Yv(j): J0[q] = 6*rj(j)
    J0[b(m)] = rho
    vec = [Dv(j) for j in range(m+1)]+[Yv(j) for j in range(m+2)]
    rk = [rj(j) for j in range(m+1)]+[rj(j) for j in range(m+2)]
    nn = 2*m+3
    # toy V3
    w1 = {q: mp.mpf(random.uniform(-1, 1)) for q in E}; w2 = {q: mp.mpf(random.uniform(-1, 1)) for q in E}
    def V3(I):
        s1 = sum(w1[q]*I[q] for q in I); s2 = sum(w2[q]*I[q]**2 for q in I)
        return s1**3/50+s1*s2/30+s2**2/70+sum(I[q]**3/q for q in I)
    def gradV3(I):
        s1 = sum(w1[q]*I[q] for q in I); s2 = sum(w2[q]*I[q]**2 for q in I)
        return {q: 3*s1**2*w1[q]/50+w1[q]*s2/30+s1*2*w2[q]*I[q]/30+2*s2*2*w2[q]*I[q]/70+3*I[q]**2/q for q in I}
    mons = monomials(m+3)
    # reduced Hamiltonian, formulas (34.1),(34.2),(45.6); Upsilon_0 = identity in the tested range
    pref = a_nu*eps/(24*B)
    def Jt(P):
        J = dict(J0)
        for k in range(nn):
            for q, x in vec[k].items(): J[q] = J[q]+P[k]*x
        return J
    def prod(J, S):
        x = mp.mpf(1)
        for q in S: x *= J[q]
        return x
    def UW(P):
        J = Jt(P)
        U = [pref*kappa**(3*B-2)*prod(J, Dv(j))*prod(J, Dv(j+1))**2 for j in range(m)]
        U.append(pref*kappa**(B-1)*rho*prod(J, Yv(m+1)))
        W = [pref*kappa**(5*B-2)*prod(J, Dv(j))*prod(J, Yv(j))**2*prod(J, Yv(j+1))**2 for j in range(m+1)]
        return U, W
    U00, W00 = UW([mp.mpf(0)]*nn)
    V30 = V3({q: kappa*x for q, x in J0.items()})
    def Hred(P, X):
        d = X[:m+1]; y = X[m+1:]
        U, W = UW(P)
        h = sum(p*p for p in P)/2-(V3({q: kappa*x for q, x in Jt(P).items()})-V30)/(24*B*kappa**2)+sum(U)-sum(U00)+sum(W)-sum(W00)
        e = [d[j]-2*d[j+1] for j in range(m)]+[y[m+1]]
        V = sum(U[j]*(1-mp.cos(e[j])) for j in range(m+1))
        for j in range(m+1):
            A = y[j+1]-y[j]; BB = y[j+1]+y[j]-d[j]
            V += W[j]*(1-mp.cos(A))*(1-mp.cos(BB))
        return h-V
    worst = 0
    for trial in range(3):
        P = [mp.mpf(random.uniform(-1.05, 1.05))*rk[k] for k in range(nn)]
        th = {q: mp.mpf(random.uniform(-3, 3)) for q in E}
        t = mp.mpf('0.77')
        J = Jt(P); I = {q: kappa*J[q] for q in E}
        phi = {q: th[q]-(2*mp.pi*q)**3*t for q in E}
        X = [sum(x*th[q] for q, x in S.items()) for S in vec]
        X2 = [sum(x*phi[q] for q, x in S.items()) for S in vec]
        assert max(abs(a-c) for a, c in zip(X, X2)) < mp.mpf(10)**(-25)       # k.phi = k.theta
        dI, dphi = original_field(I, phi, mons, gradV3)
        # slow variables
        dJ = {q: dI[q]/kappa/(24*B*kappa) for q in E}
        dth = {q: (dphi[q]+(2*mp.pi*q)**3)/(24*B*kappa) for q in E}
        dP = [sum(x*dJ[q] for q, x in S.items())/(4*B) for S in vec]
        res = max(abs(dJ[q]-sum(dP[k]*vec[k].get(q, 0) for k in range(nn))) for q in E)
        dX = [sum(x*dth[q] for q, x in S.items()) for S in vec]
        hh = mp.mpf(10)**(-17)
        gX = []; gP = []
        for k in range(nn):
            Xp = list(X); Xm = list(X); Xp[k] += hh; Xm[k] -= hh
            gX.append((Hred(P, Xp)-Hred(P, Xm))/(2*hh))
            Pp = list(P); Pm = list(P); Pp[k] += hh; Pm[k] -= hh
            gP.append((Hred(Pp, X)-Hred(Pm, X))/(2*hh))
        relX = max(abs(dP[k]+gX[k]) for k in range(nn))/max(abs(g) for g in gX)
        relP = max(abs(dX[k]-gP[k]) for k in range(nn))/max(abs(g) for g in gP)
        worst = max(worst, relX, relP)
        U, W = UW(P)
        print("m=%d trial %d: |dP+H_X|/|H_X| = %s   |dX-H_P|/|H_P| = %s   leaves affine space: %s   U~%s W~%s"
              % (m, trial, mp.nstr(relX, 3), mp.nstr(relP, 3), mp.nstr(res, 3), mp.nstr(max(U), 3), mp.nstr(max(W), 3)))
    print("   H(0,0) =", mp.nstr(Hred([mp.mpf(0)]*nn, [mp.mpf(0)]*nn), 5), " worst", mp.nstr(worst, 3))
