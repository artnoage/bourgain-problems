"""Section 3: (3.1)-(3.3), Phi(v)=1/AGM(s,1/s), Lemma 8a (random/adversarial), claim (3.4)."""
import numpy as np, math, random
from numba import njit, prange
rng = np.random.default_rng(5)

# ---------- (3.1): zeta recursion
def test31():
    worst = 0
    for _ in range(200):
        k = rng.uniform(0.2, 2.9); E = 2*math.cos(k)
        V = rng.uniform(-3, 3, 30)
        p = [rng.normal(), rng.normal()]
        for n in range(1, 30):
            p.append((E-V[n])*p[n]-p[n-1])
        z = [p[n+1]-np.exp(-1j*k)*p[n] for n in range(30)]
        for n in range(1, 30):
            xi = np.exp(1j*k)*z[n-1]
            u = xi - (V[n]/math.sin(k))*xi.imag
            worst = max(worst, abs(u-z[n])/abs(z[n]))
            R2 = p[n]**2+p[n+1]**2
            assert (1-abs(math.cos(k)))*R2*(1-1e-9) <= abs(z[n])**2 <= 2*R2*(1+1e-9)
    print('(3.1) worst relative error', worst)

# ---------- (3.3): blocks g_1=K, g_i=K^i-K^{i-1}
def test33():
    worst = 0
    for _ in range(50):
        K = int(rng.integers(4, 8)); m = 3
        k = rng.uniform(0.2, 2.9); E = 2*math.cos(k)
        x = int(rng.integers(0, 10)); L = x+K**m+2
        V = np.zeros(L); V[:x+1] = rng.uniform(-2, 2, x+1)
        for i in range(1, m+1): V[x+K**i] = rng.choice([-1, 1])*rng.uniform(.5, 2)
        p = [0., 1.]
        for n in range(1, L-1): p.append((E-V[n])*p[n]-p[n-1])
        z = lambda n: p[n+1]-np.exp(-1j*k)*p[n]
        prev = x
        for i in range(1, m+1):
            g = K if i == 1 else K**i-K**(i-1)
            xi = np.exp(1j*g*k)*z(prev); v = V[x+K**i]/math.sin(k)
            u = xi - v*xi.imag
            worst = max(worst, abs(u-z(x+K**i))/abs(u)); prev = x+K**i
    print('(3.3) worst relative error', worst)

# ---------- Phi
def Phi(v, n=4096):
    ph = (np.arange(n)+.5)*2*np.pi/n
    return np.mean(1/np.sqrt(1-v*np.sin(2*ph)+v*v*np.sin(ph)**2))
def agm(a, b):
    for _ in range(60): a, b = (a+b)/2, math.sqrt(a*b)
    return a
def testPhi():
    for v in [0, .1, .5, 1, 2, 5]:
        s = (math.sqrt(v*v+4)+abs(v))/2
        print('v=%.1f Phi=%.12f  1/AGM(s,1/s)=%.12f' % (v, Phi(v), 1/agm(s, 1/s)))

# ---------- Lemma 8a
def test8a(trials=20000):
    worst = 1e9; used = 0
    J = np.array([[0., -1.], [1., 0.]])
    for t in range(trials):
        m = int(rng.integers(1, 25))
        kap = rng.uniform(1.01, 3)
        S = []
        mode = rng.integers(0, 4)
        a0 = rng.uniform(0, np.pi)
        for i in range(m):
            sg = kap if rng.random() < .5 or mode == 0 else rng.uniform(1, kap)
            if mode == 2: th, ph = a0+0.02*rng.normal(), a0
            else: th, ph = rng.uniform(0, np.pi), rng.uniform(0, np.pi)
            if mode == 3 and i > m//2: th, ph = th, ph+np.pi/2
            R = lambda q: np.array([[math.cos(q), -math.sin(q)], [math.sin(q), math.cos(q)]])
            S.append(R(th)@np.diag([sg, 1/sg])@R(-ph))
        kappa = max(np.linalg.norm(s, 2) for s in S)
        P = np.eye(2)
        for s_ in S: P = s_@P
        s = np.linalg.norm(P, 2)
        # adversarial w0: near the contracted direction of P
        u, sv, vt = np.linalg.svd(P)
        for eps in [0, 1e-3, 1e-2, .1, .3, 1]:
            w = vt[1]+eps*rng.normal()*vt[0]; w0 = np.linalg.norm(w)
            d = 1.0; x = w
            for s_ in S:
                x = s_@x; d = min(d, np.linalg.norm(x)/w0)
            if s >= 2/d:
                used += 1
                lower = s*d*d/(2*(1+m*kappa))
                worst = min(worst, (np.linalg.norm(x)/w0)/lower)
    print('Lemma 8a: cases with s>=2/delta:', used, ' min of |w_m|/|w_0| divided by the lower bound:', worst)

# ---------- claim (3.4)
@njit(parallel=True, fastmath=False)
def integral_inv(k1, k2, K, vals, npts):
    m = len(vals)
    chunks = 256
    acc = np.zeros((chunks, m))
    per = npts//chunks
    h = (k2-k1)/(per*chunks)
    for c in prange(chunks):
        for j in range(per):
            k = k1+(c*per+j+.5)*h
            sn = math.sin(k)
            x, y = 1.0, 0.0
            g = K; prev = 0
            for i in range(m):
                Ki = K**(i+1)
                g = Ki-prev if i > 0 else K
                prev = Ki
                ang = g*k
                co, si = math.cos(ang), math.sin(ang)
                x, y = x*co-y*si, x*si+y*co
                x = x-vals[i]/sn*y
                acc[c, i] += h/math.sqrt(x*x+y*y)
    out = np.zeros(m)
    for i in range(m):
        for c in range(chunks): out[i] += acc[c, i]
    return out

def test34():
    k1, k2 = 0.6, 2.4
    grid = np.linspace(k1, k2, 2001)
    for K, m, lam in [(30, 3, 1.0), (30, 4, 1.0), (30, 4, 0.5), (12, 5, 1.0), (6, 6, 1.0), (4, 8, 1.0), (4, 8, 0.5)]:
        best = None
        for trial in range(6):
            sg = rng.choice([-1., 1.], m)
            if trial == 0: sg = np.ones(m)
            if trial == 1: sg = np.array([(-1.)**i for i in range(m)])
            npts = int(min(4e8, 24*(k2-k1)/(2*np.pi)*K**m))
            npts = max(npts, 10**6)
            I = integral_inv(k1, k2, K, lam*sg, npts)
            r = I/np.concatenate(([k2-k1], I[:-1]))
            best = I[-1] if best is None else max(best, I[-1])
            if trial < 3: print('K=%d m=%d lam=%.1f signs %s: successive ratios %s' % (K, m, lam, ''.join('+' if s > 0 else '-' for s in sg), np.round(r, 4)))
        q0 = max(Phi(lam/math.sin(k)) for k in grid); qm = min(Phi(lam/math.sin(k)) for k in grid)
        print('   max Phi on the interval q_0=%.4f, min Phi=%.4f, largest integral/(k2-k1)=%.5f, q_0^m=%.5f' % (q0, qm, best/(k2-k1), q0**m))

if __name__ == '__main__':
    test34()
