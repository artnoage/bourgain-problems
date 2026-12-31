"""Numerical test of 4.1: (4.1), (4.2), (4.3), (2.3), claims (i), (ii).
Random Hermitian K, random a:b, random kappa. 40 digits (mpmath)."""
import mpmath as mp, random
mp.mp.dps = 40
random.seed(1)
I = mp.mpc(0, 1)

def rnd(): return mp.mpf(random.uniform(-2, 2))
def crnd(): return mp.mpc(rnd(), rnd())

def frame(a, b):
    n = mp.sqrt(a*a+b*b); ah, bh = a/n, b/n
    s2 = mp.sqrt(2)
    F = mp.matrix(4, 3)
    F[0,0], F[1,0] = 1/s2, -1/s2
    F[2,1], F[3,1] = 1/s2, -1/s2
    F[0,2], F[1,2], F[2,2], F[3,2] = bh/s2, bh/s2, -ah/s2, -ah/s2
    u = mp.matrix([a, a, b, b])
    return F, u, ah, bh

def coin(K, a, b):
    F, u, ah, bh = frame(a, b)
    E = mp.eye(3)
    Cpp = (K-I*E)*mp.inverse(K+I*E)
    return u*u.H/(2*(a*a+b*b)) + F*Cpp*F.H

def D(k1, k2):
    return mp.diag([mp.expj(k1), mp.expj(-k1), mp.expj(k2), mp.expj(-k2)])

def herm():
    K = mp.matrix(3, 3)
    for i in range(3):
        K[i,i] = rnd()
        for j in range(i):
            K[i,j] = crnd(); K[j,i] = mp.conj(K[i,j])
    return K

def Sigma(r1, r2):
    return mp.matrix([[0,0,r1],[0,0,r2],[r1,r2,0]])

worst = [mp.mpf(0)]*8
for trial in range(40):
    K = herm(); a, b = mp.mpf(random.uniform(.2, 2)), mp.mpf(random.uniform(.2, 2))
    F, u, ah, bh = frame(a, b)
    C = coin(K, a, b)
    assert mp.norm(C*C.H-mp.eye(4)) < mp.mpf(10)**-35
    k1, k2 = mp.mpf(random.uniform(0, 6.28)), mp.mpf(random.uniform(0, 6.28))
    X, v = mp.cot(k1/2), mp.cot(k2/2)
    r1, r2 = bh*X, -ah*v
    KT = mp.diag([X, -X, v, -v])
    # Sigma = F^* K_T F
    worst[0] = max(worst[0], mp.norm(F.H*KT*F - Sigma(r1, r2)))
    KK = K - Sigma(r1, r2)
    A = mp.eye(4)-D(k1, k2)*C
    lhs = mp.det(A)
    rhs = 16*mp.sin(k1/2)**2*mp.sin(k2/2)**2*mp.det(KK)/mp.det(K+I*mp.eye(3))
    worst[1] = max(worst[1], abs(lhs-rhs))
    Ainv = mp.inverse(A)
    rhs2 = I/2*((KT-I*mp.eye(4)) + (KT+I*mp.eye(4))*F*mp.inverse(KK)*F.H*(KT-I*mp.eye(4)))
    worst[2] = max(worst[2], mp.norm(Ainv-rhs2)/mp.norm(Ainv))
    # (4.3)
    Kp = K[0:2, 0:2]
    adj = mp.matrix([[Kp[1,1], -Kp[0,1]], [-Kp[1,0], Kp[0,0]]])
    d = mp.matrix([K[0,2]-r1, K[1,2]-r2])
    P = K[2,2]*mp.det(Kp) - (d.H*adj*d)[0]
    worst[3] = max(worst[3], abs(P-mp.det(KK)))
    # (ii) kappa_1=0
    A0 = mp.det(mp.eye(4)-D(0, k2)*C)
    rhs = -16*bh**2*mp.re(K[1,1])*mp.sin(k2/2)**2/mp.det(K+I*mp.eye(3))
    worst[4] = max(worst[4], abs(A0-rhs))
    A0 = mp.det(mp.eye(4)-D(k1, 0)*C)
    rhs = -16*ah**2*mp.re(K[0,0])*mp.sin(k1/2)**2/mp.det(K+I*mp.eye(3))
    worst[5] = max(worst[5], abs(A0-rhs))
    # (2.3): det(1-D(kappa)C) near 0 is i E * prod(other): Hessian by finite differences
    detp = mp.mpf(1)
    lam = mp.det(-I*2*mp.inverse(K+I*mp.eye(3)))  # placeholder
    # prod over the other eigenvalues of (1-lambda) = det(1-C'') = det(2i (K+i)^{-1})
    c = (2*I)**3/mp.det(K+I*mp.eye(3))
    h = mp.mpf(10)**-10
    f = lambda x, y: mp.det(mp.eye(4)-D(x, y)*C)/(I*c)
    H11 = (f(h,0)+f(-h,0)-2*f(0,0))/h**2
    H22 = (f(0,h)+f(0,-h)-2*f(0,0))/h**2
    H12 = (f(h,h)+f(-h,-h)-f(h,-h)-f(-h,h))/(4*h**2)
    x12 = mp.re(K[0,1])
    e = max(abs(H11+ah**2*mp.re(K[0,0])), abs(H22+bh**2*mp.re(K[1,1])), abs(H12+ah*bh*x12))
    worst[6] = max(worst[6], e)
print("Sigma      ", mp.nstr(worst[0], 5))
print("(4.1)      ", mp.nstr(worst[1], 5))
print("(4.2) rel  ", mp.nstr(worst[2], 5))
print("(4.3)      ", mp.nstr(worst[3], 5))
print("(ii) k1=0  ", mp.nstr(worst[4], 5))
print("(ii) k2=0  ", mp.nstr(worst[5], 5))
print("(2.3) FD   ", mp.nstr(worst[6], 5), " (finite differences, expect ~1e-19)")
