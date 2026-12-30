"""
Experiment J (check of the second derivation, omega = p/q rational).
T_E(z) = tr M_q(z,E).  Claim (exact identity on Im E > 0, inside the region where T_E has winding -1/+1 per cell on Im z = +-y):
   z_1(E) = (i/2pi)(w_q(E)-W_q(E)) + real const,   z_2(E) = -(i/2pi)(w_q(E)-W_q^#(E)) + real const,
   w_q(E) = int_0^{1/q} log T_E(x) dx  (sum of logs of E-mu_j, 0<arg<pi),  W_q(E) = int_0^{1/q} log(T_E(x+iy) e^{2 pi i q (x+iy)}) dx.
Boundary values on R: z_pm = pm N_q/2 + a_q + const, i.e. (11.6).
"""
import numpy as np
def run(p, q, lam, eps, phi, y, E0, rad, seed=1):
    v = lambda z: 2*lam*(np.cos(2*np.pi*z)+eps*np.cos(4*np.pi*z+phi))
    def T(z, E):
        z = np.atleast_1d(np.asarray(z, complex)); M = np.zeros((len(z), 2, 2), complex); M[:, 0, 0] = M[:, 1, 1] = 1
        for k in range(q): M = np.stack([(E-v(z+k*p/q))[:, None]*M[:, 0]-M[:, 1], M[:, 0]], 1)
        return M[:, 0, 0]+M[:, 1, 1]
    n = 256; xs = np.arange(n)/(n*q)
    H = np.zeros((n, q, q), complex); idx = np.arange(q)
    for i, x in enumerate(xs):
        h = np.diag(v(x+idx*p/q)).astype(complex); h[idx[:-1], idx[1:]] += 1; h[idx[1:], idx[:-1]] += 1; h[0, q-1] += 1j; h[q-1, 0] += -1j; H[i] = h
    mu = np.linalg.eigvalsh(H)                                    # mu_j(x), Bloch phase i
    chk = np.abs(T(xs, 0.3)-np.prod(0.3-mu, 1)).max()/np.abs(np.prod(0.3-mu, 1)).max()
    def w(E): return np.log(E-mu).sum(1).mean()/q                 # = int over a cell
    def W(E, s=1):                                                # s=+1: upper line, s=-1: lower line (gives W^#)
        z = xs+1j*s*y; f = T(z, E)*np.exp(2j*np.pi*q*s*z); a = np.unwrap(np.angle(f)); return ((np.log(np.abs(f))+1j*a).mean())/q, (np.angle(f[0]/f[-1])+a[-1]-a[0])/(2*np.pi)
    def newton(z, E):
        for _ in range(60):
            h = 1e-6; f = T([z, z+h, z-h], E); d = f[0]*2*h/(f[1]-f[2]); z = z-d
            if abs(d) < 1e-15: break
        return z
    def zeros(E):                                                 # two zeros per cell via moments of the argument principle
        out = []
        g = np.linspace(-y, y, 121); X, Y = np.meshgrid(np.arange(48)/(48*q), g); Z = X.ravel()+1j*Y.ravel(); A = np.abs(T(Z, E))
        for i in np.argsort(A)[:60]:
            z = newton(Z[i], E)
            if abs(z.imag) < y and abs(T([z], E)[0]) < 1e-6*np.median(A):
                z = z.real % (1/q)+1j*z.imag
                if all(abs((z-u).real*q-round((z-u).real*q))/q+abs((z-u).imag) > 1e-8 for u in out): out.append(z)
        return sorted(out, key=lambda z: -z.imag)
    rng = np.random.default_rng(seed); r1 = []; r2 = []; cnt = set(); wn = set()
    for _ in range(40):
        E = E0+rad*(rng.uniform(-1, 1)+1j*rng.uniform(.02, 1)); zz = zeros(E); cnt.add(len(zz))
        if len(zz) != 2: continue
        (Wu, a1), (Wl, a2) = W(E), W(E, -1); wn |= {round(a1), round(a2)}
        t1 = 1j/(2*np.pi)*(w(E)-Wu); t2 = -1j/(2*np.pi)*(w(E)-Wl)
        r1.append(zz[0]-t1); r2.append(zz[1]-t2)
    def spread(r):
        r = np.array(r); u = np.exp(2j*np.pi*q*r.real); c = u.mean()/abs(u.mean()); return np.abs(np.angle(u/c)).max()/(2*np.pi*q), np.abs(r.imag).max()
    print("p/q=%d/%d lam=%.1f eps=%.2f phi=%.1f y=%.2f: det identity %.0e; zeros per cell %s; winding of T e^{+-2 pi i q z}: %s;  z1-theta_+ : spread mod 1/q %.1e, |Im| %.1e;  z2-theta_- : spread %.1e, |Im| %.1e  (%d energies)"
          % (p, q, lam, eps, phi, y, chk, cnt, wn, *spread(r1), *spread(r2), len(r1)))
run(8, 13, 2.0, .15, .9, .16, 0.5, 1.5)
run(8, 13, 2.0, .15, .9, .16, -2.5, 1.0)
run(13, 21, 1.5, .12, 2.0, .14, 0.0, 1.0)
run(21, 34, 2.0, .10, .4, .15, 1.0, 1.0)
