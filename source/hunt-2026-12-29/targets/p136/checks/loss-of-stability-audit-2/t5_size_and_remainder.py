"""Own test 5 (auditor 2).
 A. remainder of f_i by divided differences:  |f_i(x)| <= rho |om0| |x| ((1+e) om_* |x|)^(2k) (k!)^2/((2k)!(2k+1)),  and the text's bound.
 B. bounds of the paragraph 'Size' (constant 4) and of Lemma 3 (constant 2) at random, structured and hill-climbed points of the complexification."""
import numpy as np, mpmath as mp, random
mp.mp.dps = 160
random.seed(3)
w1 = w2 = mp.mpf(0)
for trial in range(4000):
    k = random.randint(1, 10); om = mp.mpf(random.uniform(1, 50)); e = mp.mpf(random.uniform(0, .3))
    wp = [om*(p+e*random.random()) for p in range(1, k+1)]
    w0 = om*mp.mpf(random.uniform(-1, 1)); rho = mp.mpf(random.uniform(.1, 2))
    chi = []
    for p in range(k):
        x = mp.mpf(-1)
        for q in range(k):
            if q != p: x *= (wp[q]**2-w0**2)/(wp[q]**2-wp[p]**2)
        chi.append(x)
    # k om x up to about 3 (beyond the range needed, k om_* tau<=1/m)
    x = mp.mpf(random.uniform(1e-3, 3))/(k*om)*random.choice([-1, 1])
    f = rho*mp.sin(w0*x)+sum(chi[p]*rho*w0/wp[p]*mp.sin(wp[p]*x) for p in range(k))
    b = rho*abs(w0*x)*((1+e)*om*abs(x))**(2*k)*mp.factorial(k)**2/(mp.factorial(2*k)*(2*k+1))
    # exact form of the bound: prod |om0^2-omp^2| instead of (1+e)^(2k) om^(2k) (k!)^2
    pr = mp.mpf(1)
    for v in wp: pr *= abs(w0**2-v**2)
    b0 = rho*abs(w0*x)*abs(x)**(2*k)*pr/(mp.factorial(2*k)*(2*k+1))
    tau = 2*abs(x); btext = rho*abs(w0)*tau*(k*om*tau)**(2*k)*mp.mpf((1+e)**2/(1-e))**(k-1)  # text's bound allows chi<=2*(3/2)
    w1 = max(w1, abs(f)/b0); w2 = max(w2, abs(f)/btext); assert abs(f) <= b0*(1+mp.mpf(10)**-20) and b0 <= b*(1+mp.mpf(10)**-20)
print("A: largest |f_i|/(divided-difference bound) =", mp.nstr(w1, 8), "; largest |f_i|/(text bound) =", mp.nstr(w2, 5))

rng = np.random.default_rng(11)
def inst(k, m, s, d, M, R, seed):
    rng = np.random.default_rng(seed)
    r = R/4; D = 2*d; G = np.arange(2*m, 3*m); N = 3*m+np.arange(k); w2G = G**(2*s); w2N = N**(2*s)
    nu = rng.uniform(1, 2, m); mu = m**-.25; tau = 8/mu; t = (np.arange(M)+.5)*tau
    c = r/np.sqrt(m)*np.exp(-1j*np.outer(t, nu)); e = rng.normal(size=c.shape)+1j*rng.normal(size=c.shape); c = c+e/np.linalg.norm(e, axis=1)[:, None]*r/m
    P = (4*m)**(-2*s)/D
    bst = min(1/k, 1/(np.sqrt(k)*(4*m)**(2*s))) if k else 0
    b = rng.choice([-1, 1], size=(M, k))*bst
    th = rng.uniform(0, 6.3, M); thp = rng.uniform(0, 6.3, (M, k))
    Gam = (np.abs(c.conj()@c.T)**d).sum(1).max()/r**D
    def FX(y, v, u, y_, v_, u_):   # z=(y,v,u) scaled by n^s; w=(y_,v_,u_)
        q = c.conj()@u/r**2; qt = c@u_/r**2
        S = (np.exp(1j*th)*y-np.exp(-1j*th)*y_)/(2j)
        if k: S = S+(b*(np.exp(1j*thp)*v-np.exp(-1j*thp)*v_)).sum(1)/(2j)
        g = (q*qt)**d; F = P*(g*S).sum()
        X1 = P/2*(g*np.exp(-1j*th)).sum()
        Xp = P/2*w2N*((g[:, None]*b*np.exp(-1j*thp)).sum(0)) if k else np.zeros(0)
        Xn = -1j*P*d*w2G/r**2*((q**d*qt**(d-1)*S)@c)
        return abs(F), np.sqrt(abs(X1)**2+(abs(Xp)**2).sum()+(abs(Xn)**2).sum())
    return r, D, Gam, c, FX, m, k
def nrm(y, v, u): return np.sqrt(abs(y)**2+(abs(v)**2).sum()+(abs(u)**2).sum())
for k, const in ((0, 2), (1, 4), (3, 4)):
    best = [0, 0]
    for seed in range(6):
        r, D, Gam, c, FX, m, kk = inst(k, 150, .5, 12, 30, 1.0, seed); rho = 1.0
        if Gam > 2: print("   Gamma =", Gam, "> 2, instance skipped"); continue
        cg = lambda n: rng.normal(size=n)+1j*rng.normal(size=n)
        for trial in range(300):
            i = rng.integers(len(c)); mix = rng.random()
            def pt(conj):
                lam = rng.random(); y = cg(1)[0]; v = cg(k)
                y, v = y*lam, v*lam*rng.random(); u = (c[i].conj() if conj else c[i])/r*rng.random()*3+mix*cg(m)/np.sqrt(m)*rng.random()
                n = nrm(y, v, u); return [y/n*rho, v/n*rho, u/n*rho]
            A = pt(False); B = pt(True); val = FX(*A, *B)
            ratio = [val[0]/(const*rho*(rho/r)**D), val[1]/(const*(rho/r)**D)]
            if trial % 10 == 0:                     # hill climbing on the X ratio
                step = .3
                for it in range(150):
                    A2 = [a+step*cg(np.size(a)).reshape(np.shape(a))/np.sqrt(max(np.size(a), 1)) if np.size(a) else a for a in A]; B2 = [a+step*cg(np.size(a)).reshape(np.shape(a))/np.sqrt(max(np.size(a), 1)) if np.size(a) else a for a in B]
                    A2 = [a*rho/nrm(*A2) for a in A2]; B2 = [a*rho/nrm(*B2) for a in B2]
                    v2 = FX(*A2, *B2)
                    if v2[1] > val[1]: A, B, val = A2, B2, v2
                    else: step *= .97
                ratio = [max(ratio[0], val[0]/(const*rho*(rho/r)**D)), max(ratio[1], val[1]/(const*(rho/r)**D))]
            best = [max(best[0], ratio[0]), max(best[1], ratio[1])]
    print(f"B: k={k}: largest |F|/bound = {best[0]:.4f}, largest |X|_s/bound = {best[1]:.4f}  (Gamma/r^D of last instance {Gam:.4f} <= 2)")
