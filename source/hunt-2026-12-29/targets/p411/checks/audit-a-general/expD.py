"""
Experiment D (evidence only).  Two particles, box [-R,R]^2, R=26 (2809 sites), several interactions U and W, golden mean.
For all eigenvectors with centre |n0| <= R-12: mass outside Q_10(n0) and decay rate.  U = 0 is the reference (product states).
"""
import numpy as np, sys
tp = 2*np.pi; om = (np.sqrt(5)-1)/2; R = 26; n = np.arange(-R, R+1); K = len(n)
def h1(v, x):
    return np.diag(v(x+n*om))+np.diag(np.ones(K-1), 1)+np.diag(np.ones(K-1), -1)
N1, N2 = np.meshgrid(n, n, indexing='ij')
def run(name, v1, v2, U, W, th):
    I = np.eye(K); H = np.kron(h1(v1, th[0]), I)+np.kron(I, h1(v2, th[1]))
    H[np.diag_indices(K*K)] += (U(N1, N2)+W(th[0]+N1*om, th[1]+N2*om)).ravel()
    e, psi = np.linalg.eigh(H); P = (psi**2).T.reshape(-1, K, K)
    c = P.reshape(len(e), -1).argmax(1); c1, c2 = n[c//K], n[c%K]
    bulk = np.maximum(abs(c1), abs(c2)) <= R-12
    out = []; rate = []
    for j in np.where(bulk)[0]:
        d = np.maximum(abs(N1-c1[j]), abs(N2-c2[j])); out.append(P[j][d > 10].sum())
        m = [0.5*np.log(P[j][d == r].max()+1e-300) for r in (4, 12)]; rate.append((m[0]-m[1])/8)
    out = np.array(out); rate = np.array(rate)
    print("%-58s bulk %4d | mass outside Q_10: median %.0e 99%% %.0e max %.0e | rate r=4..12: min %.2f 1%% %.2f median %.2f" % (name, bulk.sum(), np.median(out), np.quantile(out, .99), out.max(), rate.min(), np.quantile(rate, .01), np.median(rate)))
    return e
v_a = lambda x: 4*(np.cos(tp*x)+0.15*np.cos(2*tp*x+0.9))
v_b = lambda x: 5.2*(np.cos(tp*x)+0.1*np.cos(2*tp*x+2.0))
v_c = lambda x: 4*np.cos(tp*x)
v_d = lambda x: 4*(np.cos(tp*x)+0.1*np.cos(3*tp*x))           # v(x+1/2) = -v(x), even
zero = lambda a, b: 0.0*a
def Uf(eps): return {"U=0": zero,
  "finite range: eps*1(n1=n2)": lambda a, b: eps*(a == b),
  "constant eps": lambda a, b: eps+0.0*a,
  "eps*(-1)^(n1+n2) (periodic, no decay)": lambda a, b: eps*(-1.0)**(a+b),
  "eps*sgn(n1-n2) (no decay)": lambda a, b: eps*np.sign(a-b),
  "eps*sgn(n1)(-1)^n2 (no decay)": lambda a, b: eps*np.sign(a+0.5)*(-1.0)**b}
eps = 0.1; rng = np.random.default_rng(3); th = rng.random(2)
print("theta", th)
for nm, U in Uf(eps).items(): run("v_a,v_b  "+nm, v_a, v_b, U, zero, th)
run("v_a,v_b  W=.05(cos(x1+x2)+sin(2x1-x2)), U=eps 1(n1=n2)", v_a, v_b, Uf(eps)["finite range: eps*1(n1=n2)"], lambda x, y: 0.05*(np.cos(tp*(x+y))+np.sin(tp*(2*x-y))), th)
for nm in ("U=0", "finite range: eps*1(n1=n2)", "eps*sgn(n1-n2) (no decay)"):
    run("v_c,v_c (AMO, equal) "+nm, v_c, v_c, Uf(eps)[nm], zero, th)
    run("v_d,v_d (antisymmetric) "+nm, v_d, v_d, Uf(eps)[nm], zero, th)
    run("v_c,v_c theta1=theta2 "+nm, v_c, v_c, Uf(eps)[nm], zero, (th[0], th[0]))
