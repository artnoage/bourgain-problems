"""
Experiment C.  The label formula (11.6) for several potentials: near the border of the class, with v(x+1/2)=-v(x), and outside the class (control).
v(x) = sum_k c_k cos(2 pi k x + phi_k)
"""
import numpy as np, sys
from numpy.linalg import eigh
tp = 2*np.pi; om = (np.sqrt(5)-1)/2
F = [1, 1]
while len(F) < 40: F.append(F[-1]+F[-2])
def run(name, coef):
    def v(z): return sum(c*np.cos(tp*k*z+ph) for k, c, ph in coef)
    def lyap(e, y, n=400, nx=400):
        x = (np.arange(nx)+0.5)/nx
        a = np.ones(nx, complex); b = np.zeros(nx, complex); c = np.zeros(nx, complex); d = np.ones(nx, complex); lg = np.zeros(nx)
        for k in range(2*n):
            T = e - v(x+k*om+1j*y); a, c = T*a-c, a; b, d = T*b-d, b
            s = np.sqrt(abs(a)**2+abs(b)**2+abs(c)**2+abs(d)**2); a/=s; b/=s; c/=s; d/=s; lg += np.log(s)
            if k+1 == n: L1 = lg.mean()
        return (lg.mean()-L1)/n
    def W(e, y, nx=1024, q_it=80):
        x = np.arange(nx)/nx; e = np.asarray(e, complex)[..., None]; tau = np.zeros(e.shape[:-1]+(nx,), complex)
        for k in range(q_it, 0, -1): tau = 1/(e-v(x-k*om+1j*y)-tau)
        f = -(e-v(x+1j*y)-tau)*np.exp(1j*tp*(x+1j*y)); ang = np.unwrap(np.angle(f), axis=-1)
        return (np.log(abs(f))+1j*ang).mean(axis=-1), (ang[..., -1]-ang[..., 0])/tp
    q, p = F[15], F[14]; nth = 24; evs = []
    def box(th):
        H = np.diag(v(th+np.arange(q)*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1; return H
    for j in range(nth): evs.append(np.linalg.eigvalsh(box((j+0.5)/nth/q)))
    ev = np.sort(np.concatenate(evs))
    def N(E): return np.searchsorted(ev, E, side='right')/len(ev)
    ys = np.array([0.0005, 0.002, 0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.07, 0.09, 0.12, 0.16, 0.2])
    Es = ev[np.linspace(0, len(ev)-1, 25).astype(int)]
    Ls = np.array([[lyap(E, y) for y in ys] for E in Es]); sl = np.diff(Ls, axis=1)/np.diff(ys)/tp
    first = np.round(sl[:, 1], 2)
    # largest y with slope 1 (uniform in the sampled energies)
    ok = np.all(abs(sl-1) < 0.02, axis=0); yb = 0
    for i in range(len(ys)-1):
        if ok[i] or i == 0: yb = ys[i+1]
        else: break
    print("== %s: spectrum [%.3f, %.3f], min L = %.3f; slope/2pi near y=0: min %.2f max %.2f; slope one up to y ~ %.3f" % (name, ev[0], ev[-1], Ls[:, 0].min(), first.min(), first.max(), yb))
    y0 = max(yb*0.6, 0.0015)
    Eg = np.linspace(ev[0]-0.1, ev[-1]+0.1, 8001); w, wd = W(Eg, y0); a = np.unwrap(w.imag)/tp; print("   y used %.4f, winding of (T - tau)e^{2 pi i z}: %.2f..%.2f, range of a: %.4f" % (y0, wd.min(), wd.max(), np.ptp(a)))
    rng = np.random.default_rng(1); rec = []
    for t in range(4):
        th = rng.random()/q; e, psi = eigh(box(th)); n = np.argmax(abs(psi), axis=0)
        for j in range(q): rec.append((e[j], (th+n[j]*p/q) % 1.0))
    E, x = np.array(rec).T; NE = N(E); aE = np.interp(E, Eg, a)
    dist = lambda t: np.minimum(t % 1, 1-t % 1)
    ks = np.arange(-20, 21); R = {}
    for s in (1, -1):
        R0 = (x-s*(NE-1)/2-aE) % 1; h, ed = np.histogram(R0, bins=4000, range=(0, 1)); c = (h.argmax()+0.5)/4000
        for _ in range(4): sel = R0[dist(R0-c) < 0.001]; c = (c+np.mean((sel-c+0.5) % 1-0.5)) % 1
        R[s] = np.min([dist(R0-c-k*om) for k in ks], axis=0); 
        print("   c_%+d = %.5f (within 1e-4: %.1f%%)" % (s, c, 100*np.mean(dist(R0-c) < 1e-4)), end='')
    d = np.minimum(R[1], R[-1]); print("\n   residual to {c_s+k omega,|k|<=20}: median %.1e, 90%% %.1e, 99%% %.1e, max %.1e" % (np.median(d), *np.quantile(d, [.9, .99, 1])))
lam = 2.0
run("AMO lam=2", [(1, 4.0, 0)])
run("v(x+1/2)=-v(x): cos + .1 cos 6 pi x shifted", [(1, 4.0, 0), (3, 0.4, 0.7)])
run("near the border: 2*6(cos 2 pi x + .22 cos 4 pi x)", [(1, 12.0, 0), (2, 12*0.22, 0)])
run("near the border: 2*3(cos 2 pi x + .24 cos(4 pi x))", [(1, 6.0, 0), (2, 6*0.24, 0)])
run("three harmonics, no symmetry", [(1, 5.0, 0), (2, 0.6, 1.1), (3, 0.25, 2.0)])
run("CONTROL outside the class: 2*3(cos 2 pi x + .8 cos 4 pi x)", [(1, 6.0, 0), (2, 6*0.8, 0.4)])
