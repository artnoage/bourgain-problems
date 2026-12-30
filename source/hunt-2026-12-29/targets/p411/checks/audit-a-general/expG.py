"""
Experiment G.  Independent check of a(E) = Im W/2pi in (11.5),(11.6) on the explicit non-even type I potential of
Fan-Li-Zhou, arXiv:2612.44182v1, Appendix B (model of Cai-Yu):  v(x) = (2 lam cos 2pi x + 2 mu sin 2pi x)/(1 - b cos 2pi x).
There W_e = a_e + sqrt(a_e^2-b^2), a_e = lam + b e/2 + i mu, and their phase offset is  s(E) = arg W_E / 2pi  (mod (Z+alpha Z)/2).
(i)  ell(e) = L(e,y) - 2 pi y  versus  log|W_e| - log(1+sqrt(1-b^2))   for complex e near the spectrum;
(ii) a(E)-a(E0) by the Cauchy-Riemann equations  a'(E) = -(1/2pi) d/d(eta) ell(E+i eta)  versus s(E)-s(E0);
(iii) centres of all eigenvectors (periodic approximant p/q) versus  +-(N-1)/2 + s(E) + const + k omega.
"""
import numpy as np
tp = 2*np.pi; om = (np.sqrt(5)-1)/2
b, lam, mu = 0.5, 0.0, 2.0
v = lambda x: (2*lam*np.cos(tp*x)+2*mu*np.sin(tp*x))/(1-b*np.cos(tp*x))
def WE(e): a = lam+b*e/2+1j*mu; r = np.sqrt(a*a-b*b+0j); r = np.where(r.imag < 0, -r, r); return a+r
def lyap(e, y, n=3000, nx=400):
    x = np.arange(nx)/nx+1j*y; u = np.ones(nx, complex); w = np.zeros(nx, complex); s = np.zeros(nx)
    for k in range(n):
        u, w = (e-v(x+k*om))*u-w, u; r = np.maximum(abs(u), abs(w)); u /= r; w /= r; s += np.log(r)
    s2 = 0
    return s, u, w
def L(e, y, n1=400, n2=1600, nx=400):       # difference of two lengths removes the O(1/n) boundary term
    x = np.arange(nx)/nx+1j*y; M = np.zeros((nx, 2, 2), complex); M[:, 0, 0] = M[:, 1, 1] = 1; lg = np.zeros(nx); out = {}
    for k in range(n2):
        A = np.zeros((nx, 2, 2), complex); A[:, 0, 0] = e-v(x+k*om); A[:, 0, 1] = -1; A[:, 1, 0] = 1
        M = A@M; r = abs(M).max((1, 2)); M /= r[:, None, None]; lg += np.log(r)
        if k+1 in (n1, n2): out[k+1] = (lg+np.log(np.linalg.norm(M, 2, (1, 2)))).mean()
    return (out[n2]-out[n1])/(n2-n1)
ypole = np.arccosh(1/b)/tp; print("height of the pole of v: %.4f" % ypole)
c0 = np.log(1+np.sqrt(1-b*b)); F = [1, 1]
while F[-1] < 900: F.append(F[-1]+F[-2])
q, p = F[14], F[13]; print("p/q = %d/%d" % (p, q))
ev = np.linalg.eigvalsh(np.diag(v(0.123/q+np.arange(q)*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1)+np.eye(q, k=q-1)+np.eye(q, k=1-q)); print("spectrum approx in [%.3f, %.3f]" % (ev[0], ev[-1]))
print("(i)  e, slope of L(e,.) on [.1,.16]/2pi, ell(e) from transfer matrices, log|W_e|-c0")
for e in [ev[100], ev[300]+0.1j, ev[450]-0.15j, ev[-5]+0.2j, ev[10]+0.05j]:
    l1, l2 = L(e, .10), L(e, .16); print("   %8.3f%+.2fi  %.6f   %.8f  %.8f" % (e.real, np.imag(e), (l2-l1)/(tp*.06), l1-tp*.10, np.log(abs(WE(e)))-c0))
s = lambda E: np.angle(WE(E))/tp
print("(ii) a'(E) by Cauchy-Riemann from transfer matrices versus s'(E)")
for E in ev[[50, 200, 330, 500, 600]]:
    h = 1e-2; d = -(L(E+1j*h, .13)-L(E-1j*h, .13))/(2*h)/tp; print("   E=%7.3f  %.8f  %.8f" % (E, d, (s(E+1e-5)-s(E-1e-5))/2e-5))
nth = 8; dev = []; ks = []; n = np.arange(q); opt = None; data = []
for j in range(nth):
    th = (j+0.37)/nth/q; H = np.diag(v(th+n*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1
    e, psi = np.linalg.eigh(H); N = None; data.append((th, e, abs(psi)))
allE = np.sort(np.concatenate([d[1] for d in data])); IDS = lambda E: (np.searchsorted(allE, E)+0.5)/len(allE)
dist = lambda t: abs(t-np.round(t))
res = []
for th, e, A in data:
    c = A.argmax(0); X = th+c*p/q; N = IDS(e)
    for sg in (1, -1): res.append((sg, X-(sg*(N-1)/2+s(e)), e))
grid = np.arange(q)/q
best = np.full(len(res[0][1])*nth, 9.0); r1 = np.concatenate([r[1] for r in res if r[0] == 1]); r2 = np.concatenate([r[1] for r in res if r[0] == -1])
lat = [(k*p/q) for k in range(-8, 9)]
def err(cp, cm, r1, r2): return np.minimum(np.min([dist(r1-cp-k) for k in lat], 0), np.min([dist(r2-cm-k) for k in lat], 0))
# tau(I) in {0,1/2,om/2,(om+1)/2} according to Theorem 1.7 of Fan-Li-Zhou
for tau, nm in ((0, "0"), (.5, "1/2"), (om/2, "om/2"), ((om+1)/2, "(om+1)/2")):
    d = err(tau, tau, r1, r2); print("(iii) tau = %-9s median %.1e  90%% %.1e  max %.1e" % (nm, np.median(d), np.quantile(d, .9), d.max()))
d = err(0, 0, r1-s(np.concatenate([r[2] for r in res if r[0] == 1]))*(-1)+0, r2+s(np.concatenate([r[2] for r in res if r[0] == -1])))
print("      control without a(E): best over tau: ", ["%.1e" % np.median(err(t, t, r1+s(np.concatenate([x[1] for x in data])), r2+s(np.concatenate([x[1] for x in data])))) for t in (0, .5, om/2, (om+1)/2)], " range of s: %.3f" % np.ptp(s(allE)))
