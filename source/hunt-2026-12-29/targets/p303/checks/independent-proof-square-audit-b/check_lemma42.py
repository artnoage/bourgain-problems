"""Lemma 4.2. Random coins of each class; brute force search (double precision, on the coin itself, not on the formulas)
of all critical points with the energy of x_1; comparison with the text.  Also: pq=0 in (A) and c'=0, p=0 in (C0) give a third point."""
import numpy as np, itertools
rng = np.random.default_rng(5)
I = 1j
Z1 = np.array([1, -1, 0, 0.]); Z2 = np.array([0, 0, 1, -1.])

def frame(a, b):
    n = np.hypot(a, b); ah, bh = a/n, b/n
    s = np.sqrt(2)
    F = np.array([[1, 0, bh], [-1, 0, bh], [0, 1, -ah], [0, -1, -ah]])/s
    return F, np.array([a, a, b, b]), ah, bh

def coin(K, a, b):
    F, u, ah, bh = frame(a, b)
    Cpp = (K-I*np.eye(3))@np.linalg.inv(K+I*np.eye(3))
    return np.outer(u, u)/(u@u)+F@Cpp@F.conj().T

def Kof(C, a, b):
    F, u, ah, bh = frame(a, b)
    assert np.linalg.norm(C@u-u) < 1e-10
    Cpp = F.conj().T@C@F
    return I*(np.eye(3)+Cpp)@np.linalg.inv(np.eye(3)-Cpp)

def bands(k1, k2, C):
    d = np.exp(1j*(np.multiply.outer(k1, Z1)+np.multiply.outer(k2, Z2)))
    A = d[..., :, None]*C
    w, V = np.linalg.eig(A)
    return w, V

def crit_at_zero(C, n=160, verbose=False):
    """all critical points (kappa) of D(kappa)C with eigenvalue 1 and balanced eigenvector (energy 0 mod pi: kappa in full torus)"""
    g = (np.arange(n)+.137)*2*np.pi/n
    K1, K2 = np.meshgrid(g, g, indexing='ij')
    w, V = bands(K1, K2, C)
    E = -np.angle(w)                      # eigenvalue e^{-iE}
    V2 = np.abs(V)**2; V2 = V2/V2.sum(axis=-2, keepdims=True)
    g1 = -(V2[..., 0, :]-V2[..., 1, :]); g2 = -(V2[..., 2, :]-V2[..., 3, :])
    mask = (np.abs(E) < .15) & (np.hypot(g1, g2) < .35)
    idx = np.argwhere(mask)
    sols = []
    for (i, j, b) in idx:
        k = np.array([g[i], g[j]]); lam = w[i, j, b]
        ok = False
        for it in range(30):
            ww, VV = bands(k[0], k[1], C)
            m = np.argmin(np.abs(ww-lam)); lam = ww[m]; u = VV[:, m]; u = u/np.linalg.norm(u)
            # unitary: orthonormalise the others through projections
            grad = np.array([-(np.vdot(u, Z1*u)).real, -(np.vdot(u, Z2*u)).real])
            # Hessian: d_a u solves (1-lam^{-1}DC) d_a u = i Z_a u (component orth to u)
            A = np.exp(1j*(k[0]*Z1+k[1]*Z2))[:, None]*C/lam
            M = np.eye(4)-A+np.outer(u, u.conj())
            du = []
            for Z in (Z1, Z2):
                rhs = 1j*Z*u; rhs = rhs-u*np.vdot(u, rhs)
                x = np.linalg.solve(M, rhs); x = x-u*np.vdot(u, x); du.append(x)
            H = np.array([[-2*np.vdot(du[b2], Za*u).real for b2 in range(2)] for Za in (Z1, Z2)])
            if np.linalg.norm(grad) < 1e-13: ok = True; break
            try: step = np.linalg.solve(H, grad)
            except np.linalg.LinAlgError: break
            nn = np.linalg.norm(step)
            if nn > .3: step *= .3/nn
            k = k-step
        if ok or np.linalg.norm(grad) < 1e-9:
            if abs(np.angle(lam)) < 1e-8:
                k = np.mod(k, 2*np.pi)
                new = True
                for (kk, HH, uu) in sols:
                    dd = np.abs(np.angle(np.exp(1j*(kk-k))))
                    if dd.max() < 1e-5: new = False
                if new: sols.append((k, H, u))
    return sols

def rs(lo=.3, hi=1.8): return rng.uniform(lo, hi)
def sg(): return rng.choice([-1, 1])
def assemble(Kp, k, K33):
    K = np.zeros((3, 3), complex); K[:2, :2] = Kp; K[:2, 2] = k; K[2, :2] = np.conj(k); K[2, 2] = K33
    return K

def random_class(name):
    a, b = rs(.4, 1.6), rs(.4, 1.6)
    n = np.hypot(a, b); ah, bh = a/n, b/n
    r0 = rng.uniform(-1.5, 1.5, 2)
    if name in ("SS+", "SS-", "EE+", "EE-"):
        while True:
            p, q, x, y = rng.uniform(-1.6, 1.6, 4)
            dQ = p*q-x*x; dK = dQ-y*y
            if min(abs(dQ), abs(dK), abs(p*q)) < .1: continue
            if name == "SS+" and dQ < 0 and p*q > 0: break
            if name == "SS-" and p*q < 0: break
            if name == "EE+" and dQ > 0 and dK > 0: break
            if name == "EE-" and dQ > 0 and dK < 0: break
        Kp = np.array([[p, x+1j*y], [x-1j*y, q]]); eta = rng.uniform(-1.2, 1.2, 2)
        K = assemble(Kp, r0+1j*Kp@eta, (eta@Kp@eta).real)
        kap = (2*np.arctan2(1, r0[0]/bh), 2*np.arctan2(1, -r0[1]/ah))
        data = (p, q, x, y)
    elif name in ("B>", "B<"):
        lam = sg()*rs()
        while True:
            z = rng.normal(size=2)+1j*rng.normal(size=2)
            y = lam*(z[0]*np.conj(z[1])).imag
            if abs(y) > .25: break
        mu = rng.normal()+1j*rng.normal()
        if name == "B>": K33 = (abs(mu)**2+rs(.2, 1))/lam
        else: K33 = (abs(mu)**2-rs(.2, 2))/lam
        Kp = lam*np.outer(z, z.conj())
        K = assemble(Kp, r0+mu*z, K33)
        kap = (2*np.arctan2(1, r0[0]/bh), 2*np.arctan2(1, -r0[1]/ah))
        data = (lam, y)
    else:
        p = sg()*rs(); x = sg()*rs(); y = rng.uniform(-1.5, 1.5)
        k = rng.uniform(-1.2, 1.2, 2)+1j*rng.uniform(-1.2, 1.2, 2)
        cp = rs(.3, 1.5)*(np.sign(p) if name == "C+" else -np.sign(p))
        if name == "C0c": cp = 0.
        if name == "C0p": p = 0.; cp = rs(.3, 1.5)
        Kp = np.array([[p, x+1j*y], [x-1j*y, 0]])
        adj = np.array([[0, -(x+1j*y)], [-(x-1j*y), p]])
        m = (adj@k).real; kk = (k.conj()@adj@k).real
        K33 = (cp+kk+p*m[0]**2/x**2+2*m[0]*m[1]/x)/(-(x*x+y*y))
        K = assemble(Kp, k, K33)
        kap = (0., 2*np.arctan2(1, m[0]/(ah*x)))
        data = (p, x, cp)
    return K, a, b, np.array(kap), data

if __name__ == "__main__":
    for name in ("SS+", "SS-", "EE+", "EE-", "B>", "B<", "C+", "C-", "C0c", "C0p"):
        res = []
        for rep in range(12):
            K, a, b, kap, data = random_class(name)
            C = coin(K, a, b)
            sols = crit_at_zero(C)
            # is x_1 (0) and x_2 (kap) among them, types
            d0 = min(np.abs(np.angle(np.exp(1j*(s[0])))).max() for s in sols)
            d2 = min(np.abs(np.angle(np.exp(1j*(s[0]-kap)))).max() for s in sols)
            types = sorted("S" if np.linalg.det(s[1]) < 0 else "E" for s in sols)
            res.append((len(sols), "".join(types), d0 < 1e-5, d2 < 1e-5, min(abs(np.linalg.det(s[1])) for s in sols) > 1e-7,
                        min(np.abs(s[2]).min() for s in sols) > 1e-6))
        from collections import Counter
        print(name, Counter(res))
