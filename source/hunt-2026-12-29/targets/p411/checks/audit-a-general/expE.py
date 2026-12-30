"""
Second derivation, exact identity for omega = p/q.  t(z,E) = tr M_q(z,E) is 1/q-periodic in z.  Two zeros z_1, z_2 per cell in |Im z| < y.
Claim: z_+(E) - z_-(E) = N_q(E) - n_0/q  (real zeros),  z_1 + z_2 = 2 a_q(E) + const (mod 1/q),  Im z = +- l_q(E)/2pi (complex zeros),
a_q = Im W_q/2pi, W_q = (1/q) mean of log(t e^{2 pi i q z}) over a cell on Im z = y, l_q = (1/q) mean log|t| on R - Re W_q.
"""
import numpy as np, sys
tp = 2*np.pi
def run(p, q, lam, eps, phi, y=0.1):
    def v(z): return 2*lam*(np.cos(tp*z)+eps*np.cos(2*tp*z+phi))
    def t(z, E):
        z = np.asarray(z, complex); a = np.ones_like(z); b = np.zeros_like(z); c = np.zeros_like(z); d = np.ones_like(z); lg = 0
        for k in range(q):
            T = E-v(z+k*p/q); a, c = T*a-c, a; b, d = T*b-d, b
            s = max(abs(a).max(), abs(b).max(), abs(c).max(), abs(d).max()); a, b, c, d = a/s, b/s, c/s, d/s; lg += np.log(s)
        return a+d, lg
    def mu(th):                       # zeros of t(th, .): Bloch phase i
        H = np.diag(v(th+np.arange(q)*p/q)).astype(complex)+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1); H[0, -1] += 1j; H[-1, 0] += -1j
        return np.linalg.eigvalsh(H)
    n = 512; cell = np.arange(n)/n/q
    mus = np.array([mu(th) for th in cell[::8]])
    res = []
    for j in (q//5, q//3, q//2, (3*q)//4):
        lo, hi = mus[:, j].min(), mus[:, j].max(); nxt = mus[:, j+1].min()
        Es = np.concatenate([np.linspace(lo, hi, 9)[1:-1], [hi+(nxt-hi)*0.4, hi+(nxt-hi)*0.6]])
        prev = None
        for E in Es:
            f, lg = t(cell+1j*y, E); f = f*np.exp(1j*tp*q*(cell+1j*y)); L = np.log(abs(f))+1j*np.unwrap(np.angle(f)); wind = (np.angle(f[0]/f[-1])+L[-1].imag-L[0].imag)/tp
            Wq = (L.mean()+lg)/q; aq = Wq.imag/tp
            # zeros in the cell, by Delves-Lyness on the two lines: use u = e^{2 pi i q z}; two zeros in annulus
            fr, lr = t(cell, E); lq = (np.log(abs(fr)).mean()+lr)/q-Wq.real
            # zeros by Newton from a grid of starting points
            zs = []
            for z0 in [x+1j*h for x in np.linspace(0, 1/q, 12, endpoint=False) for h in (0, lq/tp, -lq/tp)]:
                z = z0
                for _ in range(80):
                    h = 1e-6/q; a0, l0 = t(np.array([z, z+h, z-h]), E); dd = (a0[1]-a0[2])/(2*h); dz = a0[0]/dd
                    if abs(dz) > 0.05/q: dz *= 0.05/q/abs(dz)
                    z = z-dz
                    if abs(dz) < 1e-15: break
                if abs(t(np.array([z]), E)[0][0]) < 1e-9 and abs(z.imag) < y:
                    z = (z.real % (1/q))+1j*z.imag
                    if all(min(abs(z-w), abs(z-w+1/q), abs(z-w-1/q)) > 1e-7/q for w in zs): zs.append(z)
            if len(zs) != 2: res.append((E, 'zeros', len(zs))); continue
            z1, z2 = zs
            # N_q(E) from exact zeros: n(theta) on the cell
            if abs(z1.imag) < 1e-9:
                a_, b_ = sorted([z1.real, z2.real]); mid = (a_+b_)/2; nin = (mu(mid) <= E).sum(); nout = (mu(b_+(1/q-(b_-a_))/2) <= E).sum()
                fr_ = q*(b_-a_); Nq = (nin*fr_+nout*(1-fr_))/q; n0 = min(nin, nout)
                zp, zm = (b_, a_) if nin > nout else (a_, b_)
                diff = ((zp-zm)-(Nq-n0/q)) % (1/q)
                # independent N_q by quadrature
                Nquad = np.mean([(mu(th) <= E).sum() for th in (np.arange(400)+.5)/400/q])/q
                kind = 'real'; h = 0; extra = abs(Nq-Nquad)
            else: diff = (z1.real-z2.real) % (1/q); kind = 'complex'; h = abs(z1.imag)-lq/tp; extra = 0
            s = ((z1+z2).real-2*aq) % (1/q)
            res.append((round(E, 5), kind, 'wind %.0f' % wind, 'z+-z- err %.1e' % min(diff, 1/q-diff), '(z1+z2-2a)*q mod 1 = %.10f' % (s*q), 'height err %.1e' % h, 'N quad err %.0e' % extra))
    print("p/q = %d/%d lam=%.1f eps=%.2f phi=%.1f" % (p, q, lam, eps, phi))
    for r in res: print("  ", *r)
run(8, 13, 2.0, 0.15, 0.9)
run(13, 21, 1.5, 0.12, 2.0, y=0.08)
