"""
Experiment A.  Test of (11.2), (11.3), (11.6) and of Lemma 13.5 for a potential that is NOT even about any point:
    v(x) = 2 lam [cos 2 pi x + eps cos(4 pi x + phi)]
Prediction: if the box eigenpair (E,psi) at phase theta is localized at the site n, then for x = theta + n omega
    x = s*(N(E)-1)/2 + a(E) + c_s  + k omega (mod 1),   s in {+1,-1}, k a small integer.
a(E) = Im W(E)/(2 pi), Re W = l(E) = L(E,y) - 2 pi y (y in the slope-2pi range).
"""
import numpy as np, sys
from numpy.linalg import eigh
np.set_printoptions(linewidth=160, precision=6, suppress=True)
lam, eps, phi = 2.0, 0.15, 0.9
if len(sys.argv) > 1: lam, eps, phi = map(float, sys.argv[1:4])
tp = 2*np.pi
def v(z): return 2*lam*(np.cos(tp*z)+eps*np.cos(2*tp*z+phi))
# golden mean and approximants
F = [1, 1]
while len(F) < 40: F.append(F[-1]+F[-2])
om = (np.sqrt(5)-1)/2

def lyap(e, y, n=400, nx=600):
    """2 L_{2n} - L_n (error exponentially small in n), average over x"""
    x = (np.arange(nx)+0.5)/nx
    a = np.ones(nx, complex); b = np.zeros(nx, complex); c = np.zeros(nx, complex); d = np.ones(nx, complex)
    lg = np.zeros(nx); out = {}
    for k in range(2*n):
        T = e - v(x+k*om+1j*y)
        a, c = T*a-c, a
        b, d = T*b-d, b
        s = np.sqrt(abs(a)**2+abs(b)**2+abs(c)**2+abs(d)**2)
        a/=s; b/=s; c/=s; d/=s; lg += np.log(s)
        if k+1 == n: out[n] = lg.mean()
    out[2*n] = lg.mean()
    return (out[2*n]-out[n])/n

def W(e, y, nx=4096, q_it=60):
    """W(e) = int log( -(T-tau) e^{2 pi i z} ) dz on Im z = y  (UH there); Re W = L(e,y) - 2 pi y"""
    x = np.arange(nx)/nx
    # Riccati: tau(x+om) = 1/(T(x)-tau(x)); compute tau at x by backward start x - q_it*om
    e = np.asarray(e)[..., None]
    tau = np.zeros(e.shape[:-1]+(nx,), complex)
    for k in range(q_it, 0, -1):
        tau = 1/(e - v(x-k*om+1j*y) - tau)
    f = -(e - v(x+1j*y) - tau)*np.exp(1j*tp*(x+1j*y))
    ang = np.unwrap(np.angle(f), axis=-1)
    wind = (ang[..., -1]-ang[..., 0])/tp
    return (np.log(abs(f))+1j*ang).mean(axis=-1), wind

if __name__ == "__main__":
    print("lam,eps,phi =", lam, eps, phi)
    # convexity / slopes of L(E,y) at a few energies of the spectrum
    q, p = F[16], F[15]           # 1597/987 -> q = F[16]
    q, p = F[15], F[14]           # q=987,p=610
    print("approximant", p, q)
    # spectrum + IDS from the periodic approximant
    nth = 24
    evs = []
    for j in range(nth):
        th = (j+0.5)/nth/q
        H = np.diag(v(th+np.arange(q)*p/q)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1)
        H[0, -1] += 1; H[-1, 0] += 1
        evs.append(np.linalg.eigvalsh(H))
    ev = np.sort(np.concatenate(evs))
    def N(E): return np.searchsorted(ev, E, side='right')/len(ev)
    print("spectrum in [%.4f, %.4f]" % (ev[0], ev[-1]))
    # acceleration on the spectrum
    ys = np.array([0, 0.01, 0.02, 0.04, 0.06, 0.08, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35])
    for E in ev[np.linspace(0, len(ev)-1, 9).astype(int)]:
        Ls = np.array([lyap(E, y, n=300, nx=300) for y in ys])
        sl = np.diff(Ls)/np.diff(ys)/tp
        print("E=%8.4f L(E)=%.4f slopes/2pi:" % (E, Ls[0]), np.round(sl, 3))
    # W and a on real energies
    Eg = np.linspace(ev[0]-0.3, ev[-1]+0.3, 4001)
    for y in (0.1, 0.13):
        w, wd = W(Eg, y, nx=1024)
        ang = np.unwrap(w.imag)
        print("y=%.2f: winding %.3f..%.3f; Re W range %.5f..%.5f ; a range %.5f .. %.5f" % (y, wd.min(), wd.max(), w.real.min(), w.real.max(), ang.min()/tp, ang.max()/tp))
        if y == 0.1: a0 = ang/tp; l0 = w.real
        else: print("  max|a(y=.1)-a(y=.13)-const| = %.2e, max|l diff| = %.2e" % (np.ptp(a0-ang/tp), abs(l0-w.real).max()))
    a = lambda E: np.interp(E, Eg, a0)
    # eigenpairs with localization centre
    rng = np.random.default_rng(1)
    rec = []
    for t in range(6):
        th = rng.random()/q
        H = np.diag(v(th+np.arange(q)*p/q)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1)
        H[0, -1] += 1; H[-1, 0] += 1
        e, psi = eigh(H)
        n = np.argmax(abs(psi), axis=0)
        for j in range(q): rec.append((e[j], (th+n[j]*p/q) % 1.0))
    rec = np.array(rec)
    E, x = rec[:, 0], rec[:, 1]
    NE = np.array([N(t) for t in E]); aE = a(E)
    # residues for both signs
    Rp = (x-(NE-1)/2-aE) % 1; Rm = (x+(NE-1)/2-aE) % 1
    # find c_+ , c_-: use histogram maxima
    def best(R):
        h, ed = np.histogram(R, bins=2000, range=(0, 1)); i = h.argmax(); return (ed[i]+ed[i+1])/2, h.max()
    cp, hp = best(Rp); cm, hm = best(Rm)
    print("c+ ~ %.4f (peak %d of %d), c- ~ %.4f (peak %d)" % (cp, hp, len(E), cm, hm))
    def dist(t): t = np.asarray(t) % 1; return np.minimum(t, 1-t)
    # refine
    for _ in range(3):
        s = Rp[dist(Rp-cp) < 0.002]; cp = (cp+np.mean((s-cp+0.5) % 1-0.5)) % 1
        s = Rm[dist(Rm-cm) < 0.002]; cm = (cm+np.mean((s-cm+0.5) % 1-0.5)) % 1
    print("refined c+ = %.6f, c- = %.6f" % (cp, cm))
    ks = np.arange(-12, 13)
    d_p = np.min([dist(Rp-cp-k*om) for k in ks], axis=0); d_m = np.min([dist(Rm-cm-k*om) for k in ks], axis=0)
    d = np.minimum(d_p, d_m)
    kp = ks[np.argmin([dist(Rp-cp-k*om) for k in ks], axis=0)]; km = ks[np.argmin([dist(Rm-cm-k*om) for k in ks], axis=0)]
    best_k = np.where(d_p < d_m, kp, km)
    print("dist of residual to {c_s + k om, |k|<=12}: quantiles 50%%,90%%,99%%,max: ", np.quantile(d, [.5, .9, .99, 1]))
    print("k = 0 used in %.1f%%, |k|<=2 in %.1f%%" % (100*np.mean(best_k == 0), 100*np.mean(abs(best_k) <= 2)))
    # control: the same test with a(E) replaced by a constant, and with a wrong sign
    for name, aa in (("a=0", 0*aE), ("-a", -aE)):
        Rp2 = (x-(NE-1)/2-aa) % 1; Rm2 = (x+(NE-1)/2-aa) % 1
        c1, h1 = best(Rp2); c2, h2 = best(Rm2)
        dd = np.minimum(np.min([dist(Rp2-c1-k*om) for k in ks], axis=0), np.min([dist(Rm2-c2-k*om) for k in ks], axis=0))
        print("control %s: peaks %d,%d; quantiles" % (name, h1, h2), np.quantile(dd, [.5, .9, .99, 1]))
    print("two constants: c+ - c- mod (Z+omZ): ", [(k, round(float(dist(cp-cm-k*om)), 5)) for k in range(-4, 5)])
