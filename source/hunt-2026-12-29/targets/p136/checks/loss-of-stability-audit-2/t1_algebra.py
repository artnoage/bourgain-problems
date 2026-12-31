"""Own test 1 (auditor 2).  Exact rational arithmetic and 60-digit arithmetic.
 A. (6.3) for k=1..12, also with omega_0 = 0, omega_0 < 0, and unevenly shifted nodes; next moment = prod(om0^2-omp^2).
 B. |chi_p| <= 2 (k!)^2/((k-p)!(k+p)!) ((1+e)^2/(1-e))^(k-1), for random shifts e_q in [0,e] and |om0| <= om_star.
 C. order of vanishing of l_i along the free orbit, computed from complex variables and the definition of l_i in Section 6.
 D. gradient of F_A by differences in 60 digits, compared with k_0, h_p, k_n of the text (all signs)."""
from fractions import Fraction as Fr
from math import factorial
import random
import mpmath as mp
random.seed(20261231)

def chis(w0, w):
    out = []
    for p in range(len(w)):
        x = Fr(-1)
        for q in range(len(w)):
            if q != p:
                x *= Fr(w[q]**2-w0**2)/Fr(w[q]**2-w[p]**2)
        out.append(x)
    return out

# ---------- A
cnt = 0
for k in range(1, 13):
    for trial in range(30):
        ws = Fr(random.randint(3, 50))
        w = [ws*(p+Fr(random.randint(0, 40), 100)) for p in range(1, k+1)]
        w0 = random.choice([Fr(0), Fr(-random.randint(1, 100), 50), Fr(random.randint(1, 100), 50), Fr(random.randint(-90, 90), 7)])
        ch = chis(w0, w)
        for l in range(k):
            pw0 = Fr(1) if l == 0 else w0**(2*l)     # 0^0 = 1
            assert pw0+sum(c*x**(2*l) for c, x in zip(ch, w)) == 0
        pr = Fr(1)
        for x in w: pr *= (w0**2-x**2)
        assert w0**(2*k)+sum(c*x**(2*k) for c, x in zip(ch, w)) == pr
        cnt += 1
print("A: (6.3) exact for l<k and moment 2k = prod(om0^2-omp^2) exact:", cnt, "cases, k<=12, incl. om0=0 and om0<0")

# ---------- B
worst = 0
for k in range(1, 13):
    for trial in range(200):
        e = Fr(random.randint(0, 45), 100)
        eq = [e*Fr(random.randint(0, 100), 100) for _ in range(k)]
        w = [Fr(q+1)+eq[q] for q in range(k)]               # omega_* = 1
        w0 = Fr(random.randint(-100, 100), 100)
        ch = chis(w0, w)
        for p in range(1, k+1):
            pr = Fr(2*factorial(k)**2, factorial(k-p)*factorial(k+p))
            assert pr <= 2
            bound = pr*((1+e)**2/(1-e))**(k-1)
            assert abs(ch[p-1]) <= bound
            worst = max(worst, float(abs(ch[p-1])/bound))
print("B: bound for chi exact in all cases; largest ratio", worst)

# ---------- C, D: one small family with real weights n^s, a_n = n^(2 s')
mp.mp.dps = 80
mpf, mpc = mp.mpf, mp.mpc
def setup(k, m, s, sp, R, lam1, rho, om_star, seed):
    rnd = random.Random(seed)
    G = list(range(2*m, 3*m)); N = [3*m+p-1 for p in range(1, k+1)]
    a = lambda n: mpf(n)**(2*sp)
    return rnd, G, N, a

for k in (1, 2, 3, 4):
    for lam1 in (mpf('0.7'), mpf('-1.3')):
        m = 5; s = mpf('0.6'); sp = mpf('0.25'); R = mpf('1.3'); r = R/4
        rnd, G, N, a = setup(k, m, s, sp, R, lam1, None, None, 5)
        om_star = mpf(11); beta = r/mp.sqrt(k)
        # state x_i at time i*tau
        rho = mpf('0.41'); al = mpf('0.77'); rp = [beta*(1+mpf(rnd.randint(-20, 20))/100) for _ in range(k)]
        ap = [mpf(rnd.randint(0, 600))/100 for _ in range(k)]
        tau = mpf('0.05')
        w0 = lam1+a(1)*rho**2
        wp = [p*om_star+a(N[p-1])*mpf(N[p-1])**(-2*s)*rp[p-1]**2 for p in range(1, k+1)]
        chi = []
        for p in range(k):
            x = mpf(-1)
            for q in range(k):
                if q != p: x *= (wp[q]**2-w0**2)/(wp[q]**2-wp[p]**2)
            chi.append(x)
        b = [chi[p]*rho*w0/(rp[p]*wp[p]) for p in range(k)]
        th = al+w0*tau/2; thp = [ap[p]+wp[p]*tau/2 for p in range(k)]
        # free orbit through the original variables z_1, z_{n_p}; omega_n(I)=lambda_n+a_n I_n
        def ell(x):
            t = tau/2+x
            z1 = rho*mp.e**(-1j*al); z1 *= mp.e**(-1j*(lam1+a(1)*abs(z1)**2)*t)
            val = mp.im(mp.e**(1j*th)*z1)
            for p in range(k):
                n = N[p]; zn = mpf(n)**(-s)*rp[p]*mp.e**(-1j*ap[p])
                zn *= mp.e**(-1j*((p+1)*om_star+a(n)*abs(zn)**2)*t)
                val += b[p]*mp.im(mp.e**(1j*thp[p])*mpf(n)**s*zn)
            return val
        hs = [mpf(2)**(-j) for j in (10, 11, 12)]
        vals = [ell(h) for h in hs]
        slope = [mp.log(abs(vals[j]/vals[j+1]), 2) for j in range(2)]
        lead = mpf(1)
        for x in wp: lead *= (w0**2-x**2)
        lead *= (-1)**k*rho*w0/mp.factorial(2*k+1)
        print(f"C: k={k} lam1={mp.nstr(lam1,3)} om0={mp.nstr(w0,5)} order of vanishing: {mp.nstr(slope[1],10)} (2k+1={2*k+1});  "
              f"l_i(h)/(-lead h^(2k+1)) = {mp.nstr(vals[2]/(-lead*hs[2]**(2*k+1)),12)};  l_i(0) = {mp.nstr(ell(mpf(0)),3)}")

# ---------- D: gradient
def FA(z, w, P, r, s, d, G, N, cen, th, thp, b):
    """holomorphic extension; z,w dicts index->value"""
    tot = mpc(0)
    for i in range(len(cen)):
        q = sum(mpf(n)**s*z[n]*mp.conj(cen[i][n]) for n in G)/r**2
        qt = sum(mpf(n)**s*w[n]*cen[i][n] for n in G)/r**2
        S = (mp.e**(1j*th[i])*z[1]-mp.e**(-1j*th[i])*w[1])/(2j)
        for p, n in enumerate(N):
            S += b[i][p]*mpf(n)**s*(mp.e**(1j*thp[i][p])*z[n]-mp.e**(-1j*thp[i][p])*w[n])/(2j)
        tot += (q*qt)**d*S
    return P*tot
rnd = random.Random(9)
maxerr = mpf(0)
for trial in range(4):
    m = 4; k = 3; s = mpf('0.6'); d = 3; D = 2*d; M = 3; R = mpf('1.3'); r = R/4; P = mpf('0.37')
    G = list(range(2*m, 3*m)); N = [3*m+p-1 for p in range(1, k+1)]
    rc = lambda: mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
    cen = [{n: rc()*r/2 for n in G} for _ in range(M)]
    th = [mpf(rnd.random())*6 for _ in range(M)]; thp = [[mpf(rnd.random())*6 for _ in N] for _ in range(M)]
    b = [[mpf(rnd.gauss(0, 1)) for _ in N] for _ in range(M)]
    z = {n: rc()*mpf(n)**(-s)/3 for n in [1]+G+N}
    real = (trial < 2)
    w = {n: (mp.conj(z[n]) if real else rc()*mpf(n)**(-s)/3) for n in z}
    h = mpf(10)**(-25)
    grad = {}
    for n in z:
        wp_, wm_ = dict(w), dict(w); wp_[n] += h; wm_[n] -= h
        grad[n] = (FA(z, wp_, P, r, s, d, G, N, cen, th, thp, b)-FA(z, wm_, P, r, s, d, G, N, cen, th, thp, b))/(2*h)
    # formulas of the text (eps = 1), in the extension q_i^d qt_i^d etc.
    q = [sum(mpf(n)**s*z[n]*mp.conj(cen[i][n]) for n in G)/r**2 for i in range(M)]
    qt = [sum(mpf(n)**s*w[n]*cen[i][n] for n in G)/r**2 for i in range(M)]
    ell = [(mp.e**(1j*th[i])*z[1]-mp.e**(-1j*th[i])*w[1])/(2j)+sum(b[i][p]*mpf(n)**s*(mp.e**(1j*thp[i][p])*z[n]-mp.e**(-1j*thp[i][p])*w[n])/(2j) for p, n in enumerate(N)) for i in range(M)]
    k0 = P/2*sum((q[i]*qt[i])**d*mp.e**(-1j*th[i]) for i in range(M))
    maxerr = max(maxerr, abs(-1j*grad[1]-k0)/abs(k0))
    for p, n in enumerate(N):
        hp = P/2*mpf(n)**(2*s)*sum((q[i]*qt[i])**d*b[i][p]*mp.e**(-1j*thp[i][p]) for i in range(M))
        maxerr = max(maxerr, abs(-1j*mpf(n)**s*grad[n]-hp)/abs(hp))
    for n in G:
        kn = -1j*P*d*mpf(n)**(2*s)/r**2*sum(q[i]**d*qt[i]**(d-1)*ell[i]*cen[i][n] for i in range(M))
        maxerr = max(maxerr, abs(-1j*mpf(n)**s*grad[n]-kn)/abs(kn))
        if real:
            kn2 = -1j*P*d*mpf(n)**(2*s)/r**2*sum(abs(q[i])**(D-2)*q[i]*ell[i]*cen[i][n] for i in range(M))
            maxerr = max(maxerr, abs(kn2-kn)/abs(kn))
print("D: gradient of F_A against k_0, h_p, k_n (real points and extension): largest relative error", mp.nstr(maxerr, 3))
