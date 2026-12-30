"""Lemma 5.3: uniformity in C_i of   |U_h(x-alpha n_A/(C_i R^2))|^2 <= C (1+|alpha|)^C  W_R*|U_h|^2 (x).

For exponential sums with frequencies z_k in ONE window (|z_k-a|<=delta R, |w(z_k)|<=eps s^2) the best constant is the
largest generalised eigenvalue of the pair (N,D),
  N_kl = betahat((w_k-w_l)/(eps s^2)) e(-alpha n_A.(z_k-z_l)/(C_i R^2)),
  D_kl = betahat((w_k-w_l)/(eps s^2)) What((z_k-z_l)/R),
because x enters only through unimodular diagonal factors.  50-digit arithmetic (the matrices are ill conditioned).
Second column: the same without the modulation variable v (betahat=1), which must fail.
beta(v)=c(1+v^2)^{-n-1}, n=3 as in the text; W(y)=(1+|y|)^{-H}, H=n+10=13.
"""
import mpmath as mp, random
mp.mp.dps = 50
random.seed(4)
n = 3; H = 13

def betahat(s):
    # Fourier transform of c(1+v^2)^{-4}: e^{-a}(1+a+2a^2/5+a^3/15), a=2 pi |s|
    a = 2*mp.pi*abs(s)
    return mp.e**(-a)*(1+a+2*a**2/5+a**3/15)

def What_table():
    # Taylor coefficients of int 4 pi r^2 (1+r)^{-H} sinc(2 pi r x) dr up to the moments that exist; small x only -> integrate
    cache = {}
    def f(x):
        x = mp.mpf(x)
        if x == 0: x = mp.mpf(10)**-20
        return mp.quad(lambda r: 4*mp.pi*r*r*(1+r)**(-H)*mp.sinc(2*mp.pi*r*x), [0, .5, 1, 2, 4, 8, 16, 64, 1024, mp.inf])
    return f
What = What_table()

def best(M, D):
    # largest generalised eigenvalue via Cholesky
    L = mp.cholesky(D)
    Li = L**-1
    S = Li*M*Li.H
    S = (S+S.H)/2
    return max(mp.eighe(S, eigvals_only=True))

def experiment(C1, K, delta, alpha, clustered):
    R = mp.mpf('0.02'); s = R/2; eps = mp.mpf('0.1')
    v = mp.matrix([C1, 1, 0]); nv = mp.sqrt(C1**2+1)
    vp = mp.matrix([-1/nv, C1/nv, 0]); bp = mp.mpf(random.uniform(.2, 3))
    B = bp*(vp*vp.T); B[2, 2] = 1
    gam = vp*mp.mpf(random.uniform(-.02, .02)); gam[2] = mp.mpf(random.uniform(-.02, .02))
    def w(z):
        Bz = B*z
        return z[0]/C1+2*sum(gam[j]*z[j] for j in range(3))+sum(z[j]*Bz[j] for j in range(3))
    def solve(z, target):
        z = z.copy()
        for _ in range(12):
            Bz = B*z; g0 = Bz[0]+gam[0]
            z[0] -= (w(z)-target)/(1/C1+2*g0)
        return z
    z0 = solve(mp.matrix([0, mp.mpf(random.uniform(-.01, .01)), mp.mpf(random.uniform(-.01, .01))]), 0)
    zs = []
    for k in range(K):
        d = delta*(mp.mpf(10)**(-random.uniform(0, 3)) if clustered else 1)
        z = mp.matrix([0, z0[1]+R*d*mp.mpf(random.uniform(-1, 1)), z0[2]+R*d*mp.mpf(random.uniform(-1, 1))])
        zs.append(solve(z, eps*s**2*mp.mpf(random.uniform(-1, 1))))
    ws = [w(z) for z in zs]
    g0 = B*z0+gam
    gA = g0+R*mp.matrix([random.uniform(-2, 2) for _ in range(3)])
    nA = 2*C1*gA; nA[0] += 1
    M = mp.matrix(K, K); D = mp.matrix(K, K); M1 = mp.matrix(K, K); D1 = mp.matrix(K, K)
    for k in range(K):
        for l in range(K):
            dz = zs[k]-zs[l]
            bh = betahat((ws[k]-ws[l])/(eps*s**2))
            ph = mp.expjpi(-2*alpha*sum(nA[j]*dz[j] for j in range(3))/(C1*R**2))
            wh = What(mp.sqrt(sum(dz[j]**2 for j in range(3)))/R) if k <= l else D1[l, k]
            M[k, l] = bh*ph; D[k, l] = bh*wh; M1[k, l] = ph; D1[k, l] = wh
    return best(M, D), best(M1, D1)

for C1 in ['1', '1e-2', '1e-4', '1e-6', '1e-8']:
    for alpha in (0, 1, 4):
        a = b = mp.mpf(0)
        for tr in range(6):
            x, y = experiment(mp.mpf(C1), 7, mp.mpf('0.1'), mp.mpf(alpha), tr % 2 == 1)
            a = max(a, x); b = max(b, y)
        print(f"C_i={C1:>5s} alpha={alpha}: best constant with v: {mp.nstr(a, 5):>10s}   without v: {mp.nstr(b, 5)}")
