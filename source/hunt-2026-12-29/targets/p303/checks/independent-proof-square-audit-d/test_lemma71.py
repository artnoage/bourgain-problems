"""Search for counterexamples to Lemma 7.1 (random Hermitian data, Newton/least squares from random starts)."""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(7)

def crand(*sh): return rng.normal(size=sh) + 1j*rng.normal(size=sh)
def herm(n): A = crand(n, n); return (A + A.conj().T)/2

def data(violate_C6=False):
    while True:
        T = crand(4, 4); G = T.conj().T@T + 0.2*np.eye(4)
        g = crand(1)[0]; Phi3 = np.array([[0, g], [np.conj(g), 0]])
        K1 = herm(2)
        if np.linalg.det(K1).real < -0.1:
            break
    if violate_C6:
        w, F = np.linalg.eig(np.linalg.solve(G[2:, 2:], K1))
        f = F[:, 0]
        # isotropic vector xi for Phi3
        xi = np.array([1, 1j*np.exp(-1j*np.angle(g))])/np.sqrt(2)
        assert abs(xi.conj()@Phi3@xi) < 1e-12
        # change G_xf so that xi^* G_xf f = 0
        Gxf = G[:2, 2:].copy()
        val = xi.conj()@Gxf@f
        Gxf -= np.outer(xi, f.conj())*val/(np.vdot(f, f))
        G[:2, 2:] = Gxf; G[2:, :2] = Gxf.conj().T
        if np.linalg.eigvalsh(G)[0] <= 0.02:
            return data(True)
    return G, Phi3, K1, g

def system(x, G, K1, g):
    th, ph, psi = x[0], x[1], x[2]
    cp, cpp, d1 = x[3]+1j*x[4], x[5]+1j*x[6], x[7]+1j*x[8]
    fs = np.array([np.cos(th), np.exp(1j*ph)*np.sin(th)])
    f1 = np.array([-np.exp(-1j*ph)*np.sin(th), np.cos(th)])
    # isotropic: Re(conj(xi1) g xi2)=0 -> xi=(cos psi, +- i e^{-i arg g} sin psi)
    xi = np.array([np.cos(psi), 1j*np.exp(-1j*np.angle(g))*np.sin(psi)])
    v = np.concatenate([xi, [0, 0]])
    Fs = np.concatenate([[0, 0], fs]); F1 = np.concatenate([[0, 0], f1])
    X = -d1*G.astype(complex); X[2:, 2:] += K1
    KL = np.array([Fs, v - cp*F1]).T; KR = np.array([Fs, v - cpp*F1]).T
    return (KL.conj().T@X@KR).ravel(), fs

for violate in (False, True):
    worst = 0; nsol = 0; bad = 0; types = []
    for trial in range(40):
        G, Phi3, K1, g = data(violate)
        for start in range(25):
            x0 = np.concatenate([rng.uniform(0, 2*np.pi, 3), rng.normal(size=6)*rng.choice([0.3, 1, 3])])
            r = least_squares(lambda x: np.concatenate([(lambda z: z.real)(system(x, G, K1, g)[0]), (lambda z: z.imag)(system(x, G, K1, g)[0])]), x0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if np.linalg.norm(r.fun) < 1e-11:
                nsol += 1
                m = max(np.hypot(r.x[3], r.x[4]), np.hypot(r.x[5], r.x[6]), np.hypot(r.x[7], r.x[8]))
                fs = system(r.x, G, K1, g)[1]
                k = abs(fs.conj()@K1@fs)
                if max(m, k) > 1e-4: bad += 1; types.append((m, k))
                else: worst = max(worst, m, k)
    print("violate (C6):", violate, " solutions found:", nsol, " max(|c'|,|c''|,|d1|,|K1(f*,f*)|) among 'trivial' ones: %.1e" % worst, " non-trivial solutions:", bad)
    if types: print("   examples (max(|c'|,|c''|,|d1|), |K1(f*,f*)|):", [(round(a, 3), round(b, 3)) for a, b in types[:6]])
