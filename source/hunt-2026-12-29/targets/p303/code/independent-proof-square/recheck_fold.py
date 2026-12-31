"""Second computation of B_3 for the fold coin (test outside the proof, 40 digits without error bounds).
Written from the text of the proof only (4.1, 5.2, 5.3, 8.2); it does not import the cert_*.py scripts.
K is computed by quadrature of Psi_0 from (8.3) (finite part as in 8.2(beta)), not by the residues of (8.2)."""
from mpmath import mp, mpf, mpc, matrix, sqrt, pi, exp, beta, binomial, eye, diag, inverse, det, eighe, legendre, findroot
import numpy as np
mp.dps = 40
i_ = mpc(0, 1); s2 = sqrt(mpf(2))
f = matrix(4, 3)
for r, row in enumerate([(1/s2, 0, .5), (-1/s2, 0, .5), (0, 1/s2, -.5), (0, -1/s2, -.5)]):
    for c in range(3): f[r, c] = mpf(row[c]) if not isinstance(row[c], mpf) else row[c]
K3 = matrix([[-1, 1+i_, i_/s2], [1-i_, -1, i_/(2*s2)], [-i_/s2, -i_/(2*s2), 0]])
one = matrix([1, 1, 1, 1]); H = lambda A: A.H
C = one*one.T/4+f*((K3-i_*eye(3))*inverse(K3+i_*eye(3)))*f.H
rows = [(225+189j, 489+27j, 78-702j, 274+486j), (-447-77j, 393-11j, 442+286j, 678-198j), (297-49j, 347-7j, 39+182j, -150-126j), (347-7j, -255-1j, 234+26j, 207-18j)]
print('C as printed in 8.2:', max(abs(C[a, b]-mpc(rows[a][b])/(1066 if a < 2 else 533)) for a in range(4) for b in range(4)) < mpf(10)**-35)


def adj3(A):
    B = matrix(3, 3)
    for a in range(3):
        for b in range(3):
            r = [x for x in range(3) if x != b]; c = [x for x in range(3) if x != a]
            B[a, b] = (-1)**(a+b)*(A[r[0], c[0]]*A[r[1], c[1]]-A[r[0], c[1]]*A[r[1], c[0]])
    return B


KT = lambda X, v: diag([X, -X, v, -v])


def T_P(X, v):
    k = K3-f.H*KT(X, v)*f; ad = adj3(k); I = i_*eye(4)
    return (KT(X, v)+I)*f*ad*f.H*(KT(X, v)-I), det(k), ad[0, 0]+ad[1, 1]+ad[2, 2]


def Psi0(v):
    """(8.3); P=(tau^2+3v+2)/2, tau=X-v+1/2"""
    T, P, _ = T_P(-i_, v); G = (i_/2)*(KT(-i_, v)-i_*eye(4)+T/P); w = []; rt = sqrt(mpc(-(3*v+2)))
    for tau in (rt, -rt):
        X = tau+v-mpf(1)/2; T, P, tr = T_P(X, v); assert abs(P) < mpf(10)**-25*(1+abs(v))**2
        if (abs(X.imag) > 1e-30 and X.imag < 0) or (abs(X.imag) <= 1e-30 and (tau*tr).real > 0): w.append(T/((1+X*X)*tau))
    assert len(w) == 1
    return G+w[0]


def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n); xs = []
    for a in x:
        r = findroot(lambda z: legendre(n, z), mpf(float(a))); d = n*(r*legendre(n, r)-legendre(n-1, r))/(r*r-1); xs.append((r, 2/((1-r*r)*d*d)))
    return xs


def finite_part():
    """v=-2/3-+y^2; K=int_0^inf (g(y)-g(inf))dy"""
    def g(y): return sum(((Psi0(v)/(pi*(1+v*v)))*2*y for v in (-mpf(2)/3-y*y, -mpf(2)/3+y*y)), matrix(4, 4))
    z = mpf(10)**-8; g1, g2, g3 = g(1/z), g(1/(2*z)), g(1/(4*z)); a1 = (4*g1-g2)/3; a2 = (4*g2-g3)/3; ginf = (16*a1-a2)/15
    lin = (g(1/mpf('1e-4'))-ginf)*mpf('1e4'); print('term 1/tau at infinity (should be about 1e-4 x const):', mp.nstr(mp.mnorm(lin, 1), 3))
    K = -ginf
    for x, w in gauss(48):
        y = (x+1)/2; K = K+w/2*g(y)+w/2*(g(1/y)-ginf)/(y*y)
    return K


# local data at the cusp: kappa=xi(1,1)+eta(1,-1)
def taylor(nmax=4):
    """D(kappa)C u=e^{-iE}u ; bivariate Taylor coefficients of E and u (U_ij orthogonal to U_00 for (i,j)!=(0,0))"""
    Zx = diag([1, -1, 1, -1]); Ze = diag([1, -1, -1, 1]); idx = [(a, n-a) for n in range(nmax+1) for a in range(n, -1, -1)]
    fac = mp.factorial; Dk = {(a, b): (i_*Zx)**a*(i_*Ze)**b/(fac(a)*fac(b)) for a, b in idx}
    U = {(0, 0): one/2}; E = {(0, 0): mpf(0)}; DC = {k: Dk[k]*C for k in idx}; pr = one*one.T/4; Rinv = inverse(eye(4)-C+pr)-pr
    mul = lambda P, Q: {k: sum((P[a]*Q[(k[0]-a[0], k[1]-a[1])] for a in P if (k[0]-a[0], k[1]-a[1]) in Q), mpf(0)) for k in idx}
    def expiE(E):       # e^{iE} up to degree nmax
        out = {k: mpf(1) if k == (0, 0) else mpf(0) for k in idx}; p = dict(out)
        for n in range(1, nmax+1):
            p = mul(p, {k: i_*E.get(k, 0) for k in idx}); out = {k: out[k]+p[k]/fac(n) for k in idx}
        return out
    for k in idx[1:]:
        E[k] = mpf(0); ex = expiE(E); U[k] = matrix(4, 1); s = matrix(4, 1)
        for a in idx:
            for b in idx:
                c = (k[0]-a[0]-b[0], k[1]-a[1]-b[1])
                if min(c) >= 0 and c in U and c != k: s = s+ex[a]*(DC[b]*U[c])
        E[k] = (i_*(one.T*s)[0]/2); s = s+i_*E[k]*U[(0, 0)]; U[k] = Rinv*s      # (1-C)U_k = s, <U_00,s>=0
        assert abs(E[k].imag) < 1e-30; E[k] = E[k].real
    return E, U


E, U = taylor(); print({k: mp.nstr(v, 6) for k, v in E.items()})
E02, E30, E21, E12, E40 = E[(0, 2)], E[(3, 0)], E[(2, 1)], E[(1, 2)], E[(4, 0)]
ph2 = -E21/(2*E02); c4 = E40+E21*ph2+E02*ph2**2; g1 = E30**(-mpf(1)/3); g2 = -c4*g1**2/(3*E30); j1 = g2/g1-E12*g1/(4*E02); j0 = sqrt(2*g1/(4*pi**2*sqrt(E02)))
u0 = j0*U[(0, 0)]; u1 = j0*(g1*U[(1, 0)]+j1*U[(0, 0)]); u2 = j0*(g2*U[(1, 0)]+g1**2*(U[(2, 0)]+ph2*U[(0, 1)])+j1*g1*U[(1, 0)]); w1 = j0/sqrt(E02)*U[(0, 1)]
K = finite_part(); ReK = (K+K.H)/2; print('Re P_F K P_F >= 1/2 : eigenvalues of Re K on F', [mp.nstr(x, 6) for x in eighe((eye(4)-one*one.T/4)*ReK*(eye(4)-one*one.T/4))[0]])


def I(n, b): return ((-1)**n+exp(-i_*pi*mpf(n+1)/3))/3*beta(mpf(n+1)/3, -b-mpf(n+1)/3)


def phi(m, l, kmax=3): return [binomial(l-mpf(1)/2, k)*mpf(3)**k*I(m+k, l-mpf(1)/2-k) for k in range(kmax+1)]


sy = lambda a, b: a*b.H+b*a.H
A00 = u0*u0.H; A10 = sy(u0, u1); A20 = sy(u0, u2)+u1*u1.H; A30 = sy(u1, u2); A01 = w1*w1.H
M = {(0, 0): K}                                              # (5.8): (power of varsigma, power of theta)
for A, w, (m, l) in ((A00, -1, (0, 0)), (A10, 1, (1, 0)), (A20, 3, (2, 0)), (A30, 5, (3, 0)), (A01, 5, (0, 1))):
    for k, c in enumerate(phi(m, l)): M[(w, k)] = M.get((w, k), matrix(4, 4))+pi*c*A
# basis with first vector parallel to u_0; first row multiplied by varsigma
Q = matrix(4, 4); B = [[.5, .5, .5, .5], [.5, .5, -.5, -.5], [.5, -.5, .5, -.5], [.5, -.5, -.5, .5]]
for a in range(4):
    for b in range(4): Q[b, a] = mpf(B[a][b])
S = {}
for (w, k), X in M.items():
    Y = Q.H*X*Q; first = matrix(4, 4); rest = matrix(4, 4)
    for b in range(4):
        first[0, b] = Y[0, b]
        for a in range(1, 4): rest[a, b] = Y[a, b]
    if w == -1: assert mp.mnorm(rest, 1) < 1e-30
    S[(w+1, k)] = S.get((w+1, k), matrix(4, 4))+first
    if w >= 0: S[(w, k)] = S.get((w, k), matrix(4, 4))+rest
R = {(0, 0): inverse(S[(0, 0)])}; W, KM = 6, 3
for w in range(W+1):
    for k in range(KM+1):
        if (w, k) == (0, 0): continue
        s = matrix(4, 4)
        for (a, b), X in S.items():
            if (a, b) != (0, 0) and (w-a, k-b) in R: s = s+X*R[(w-a, k-b)]
        R[(w, k)] = -R[(0, 0)]*s
e1 = matrix(4, 4); e1[0, 0] = 1; e2 = eye(4)-e1
N = {(w, k): Q*(R[(w, k)]*e2+(R[(w-1, k)]*e1 if w else matrix(4, 4)))*Q.H for w in range(W+1) for k in range(KM+1)}   # N=(S M)^{-1} S


def Bk(kap):
    tot = matrix(4, 4)
    for k in range(kap+1):
        kk = kap-k
        for w in range(0, 4*kap-6+1):
            ww = 4*kap-6-w
            if w > W or ww > W: continue
            tot = tot+(1-exp(i_*pi*mpf(ww-4*kk)/3))*(N[(w, k)].H*N[(ww, kk)])
    return tot


print('B_2 = 0 :', mp.nstr(mp.mnorm(Bk(2), 1), 3)); B3 = Bk(3); print('B_3 Hermitian:', mp.nstr(mp.mnorm(B3-B3.H, 1), 3)); print('eigenvalues of B_3:', [mp.nstr(x, 12) for x in eighe((B3+B3.H)/2)[0]])
for x in (-1000, -1, -mpf(1)/100, 1, 3): print('det(B_3-(%s)) = %s' % (mp.nstr(x, 4), mp.nstr(det(B3-x*eye(4)).real, 10)))
