# Tools: random coins, invariants, critical zeros of a given coin, matrix M(z) with high precision.
import numpy as np
from numpy.linalg import inv, det, eig, eigvals, eigvalsh
TP = 2*np.pi

def haar(rng):
    Z = (rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)))/np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    return Q*(d/abs(d))

def D(k1, k2):
    return np.diag([np.exp(-1j*(k1+k2)), np.exp(1j*k1), np.exp(1j*k2)])

def inv_data(C):
    c = np.diag(C); r = abs(c); de = det(C)
    s = (abs(C[0, 1])**2-abs(C[1, 0])**2)/2
    e1 = (r**2).sum(); e2 = (r[0]*r[1])**2+(r[1]*r[2])**2+(r[2]*r[0])**2; g = r.prod()
    beta = np.angle(de*np.conj(c.prod()))
    return dict(c=c, r=r, delta=de, s=s, e1=e1, e2=e2, g=g, beta=beta, S=(1-e1)**2-4*e2+8*g*np.cos(beta), vM=e2/(2*g))

def region_data(r):
    """sorted r; returns (region, ell, tau, V, beta1, beta3)"""
    r = np.sort(r)
    h0 = 1/r[0]-1/r[1]-1/r[2]
    if h0 > 0: return ('I', None, None, None, None, None)
    a, b = 0.0, r[0]**2
    h = lambda u: (r[0]**2-u)**-.5-(r[1]**2-u)**-.5-(r[2]**2-u)**-.5
    for _ in range(200):
        m = .5*(a+b)
        if m == a or m == b: break
        if h(m) < 0: a = m
        else: b = m
    l = np.sqrt(a); t = np.sqrt(r**2-a); t[0] = -t[0]
    V = t.sum(); q = -t.prod(); ga = np.arctan((l*l*V+q)/l**3)
    if V <= 1: return ('II', l, t, V, ga-np.arcsin(V), np.pi-ga-np.arcsin(V))
    return ('II', l, t, V, None, None)

def critical_zeros(C, n=4000):
    """all critical zeros (z, k1, k2, lambda, sigma, Theta) of the coin C, one representative for each (z,D)."""
    dat = inv_data(C); r = dat['r']; be = dat['beta']; al = np.angle(dat['c']); ad = np.angle(dat['delta'])
    j0 = int(np.argmin(r)); o = [j for j in range(3) if j != j0]
    out = []
    t = np.linspace(0, TP, n+1)
    for s2 in (1, -1):
        def ev(p):
            lam = r[j0]*np.cos(p)
            sg = np.zeros(3+0) if np.isscalar(p) else None
            s0 = r[j0]*np.sin(p); s1 = np.sqrt(r[o[0]]**2-lam**2); s2v = s2*np.sqrt(r[o[1]]**2-lam**2)
            ph = [p, np.arctan2(s1, lam), np.arctan2(s2v, lam)]
            return lam, (s0, s1, s2v), ph
        def f(p):
            lam, sg, ph = ev(p)
            return np.sin(ph[0]+ph[1]+ph[2]-be)-(sg[0]+sg[1]+sg[2])
        F = f(t)
        for i in range(n):
            if F[i]*F[i+1] < 0 or F[i] == 0:
                a, b = t[i], t[i+1]; fa = F[i]
                for _ in range(100):
                    m = .5*(a+b); fm = f(m)
                    if fa*fm <= 0: b = m
                    else: a, fa = m, fm
                p = .5*(a+b)
                lam, sg, ph = ev(p)
                Th = ph[0]+ph[1]+ph[2]-be
                phi = np.zeros(3); sig = np.zeros(3)
                phi[j0], phi[o[0]], phi[o[1]] = ph; sig[j0], sig[o[0]], sig[o[1]] = sg
                for m in range(3):
                    th = (2*Th-ad+TP*m)/3
                    # 2Theta = 3 theta + arg delta must hold with this Theta (mod 2pi): ok by construction
                    k = Th-th-al-phi
                    # sum k = 0 mod 2pi ?
                    err = abs(np.exp(1j*k.sum())-1)
                    out.append(dict(theta=th % TP, z=np.exp(1j*th), k=k, lam=lam, sig=sig, Theta=Th, err=err,
                                    eps2=sig[0]*sig[1]+sig[1]*sig[2]+sig[2]*sig[0]))
    return out

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    worst = 0; nz = []
    for t in range(200):
        C = haar(rng)
        for cz in critical_zeros(C, 1500):
            k = cz['k']
            X = np.eye(3)-cz['z']*np.diag(np.exp(1j*k))@C
            # gradient of det numerically on the torus k0+k1+k2=0
            f = lambda a, b: det(np.eye(3)-cz['z']*np.diag(np.exp(1j*(k+np.array([-a-b, a, b]))))@C)
            h = 1e-5
            gr = max(abs(f(h, 0)-f(-h, 0)), abs(f(0, h)-f(0, -h)))/(2*h)
            worst = max(worst, abs(det(X)), gr, cz['err'])
    print("200 Haar coins: worst |det|, |grad|, |prod d -1| at computed critical zeros:", worst)
