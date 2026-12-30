# Test G: step 6.3 on one orbit of H(5,m), idealised gadget (iid phases with density M_0 = (1+cos(3 psi)/2)/(2 pi)).
# Given a perturbation e of the profile E[w], |e| <= theta, find Omega' with |Omega'| <= q w, |E[Omega'] - e| <= tol*theta, q minimal (LP).
# (a) e corrected by the slow term (e -> e - c sin Psi with <e sin 2Psi> = 0), (b) e = theta sin 2Psi (forbidden direction), (c) e uncorrected
import numpy as np, itertools, sys, time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix
K = 5; m = int(sys.argv[1]); h = float(sys.argv[2]); Xi = float(sys.argv[3]); tol = float(sys.argv[4])
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
S = K**m; n = K*S
g = np.linspace(0, 2*np.pi, 40001); cdf = (g+np.sin(3*g)/6)/(2*np.pi)
Psi = np.interp(rng.uniform(size=(K, S)), cdf, g).reshape(-1)
dig = np.array(list(itertools.product(range(K), repeat=m))); pw = K**np.arange(m-1, -1, -1)
T1 = lambda x: np.clip(2-np.abs(x), 0, 1); T = lambda x: np.clip(1-np.abs(x), 0, None)
j = np.arange(K); rows = []; cols = []; vals = []; ws = []; nc = 0; p = 1/(K+1)
for v in dig:
    idx = np.stack([jj*S+((dig+jj*v) % K)@pw for jj in range(K)], 1)
    psi = Psi[idx]; xi = 1/np.tan(psi); z = np.tan(psi)
    C0 = xi.mean(1); Wc = np.prod(T1(xi/Xi), 1); Wt = np.prod(T1(z/Xi), 1)
    fam = [(Wc, C0, 1+xi**2), (Wt, z.mean(1), 1+z**2)]
    for r in range(1, (K-1)//2+1):
        Cr = (xi*np.exp(-2j*np.pi*r*j/K)).mean(1); ga = np.angle(Cr)
        for s in (1, -1):
            fam.append((Wc*np.clip(np.abs(Cr)-1, 0, 1), C0-s*np.abs(Cr), (1+xi**2)*(1-s*np.cos(2*np.pi*r*j/K+ga[:, None]))))
    for W, kap, E in fam:
        w = W*T(kap/h)/h; ok = np.flatnonzero(w > 0)
        for i in ok:
            rows.extend(idx[i]); cols.extend([nc]*K); vals.extend(p*E[i]*w[i]/S); ws.append(w[i]); nc += 1
M = coo_matrix((vals, (rows, cols)), shape=(n, nc)).tocsr()      # variable s = Omega/w
prof = np.asarray(M.sum(1)).ravel()
s2 = np.sin(2*Psi); s1 = np.sin(Psi)
print("K=5 m=%d h=%g Xi=%g : %d points, %d active lines ; profile E[w]: min %.3f mean %.3f max %.3f ; <E[w] sin2Psi> = %.4f (h = %g)" % (m, h, Xi, n, nc, prof.min(), prof.mean(), prof.max(), np.mean(prof*s2), h))
print("<sin Psi sin 2Psi> = %.4f (law: -1/8)" % np.mean(s1*s2))
def solve(e):
    th = np.abs(e).max(); e = e/th
    # variables s (nc), q ; |s| <= q ; |M s - e| <= tol
    A = vstack([hstack([M, csr_matrix((n, 1))]), hstack([-M, csr_matrix((n, 1))])]).tocsr()
    I = coo_matrix((np.ones(nc), (np.arange(nc), np.arange(nc))), shape=(nc, nc)); o = csr_matrix(-np.ones((nc, 1)))
    A = vstack([A, hstack([I, o]), hstack([-I, o])]).tocsr()
    b = np.concatenate([e+tol, -e+tol, np.zeros(2*nc)])
    r = linprog(np.r_[np.zeros(nc), 1.0], A_ub=A, b_ub=b, bounds=[(None, None)]*nc+[(0, None)], method='highs')
    return r.status, (r.x[-1] if r.status == 0 else np.nan)
t0 = time.time()
e0 = rng.choice([-1.0, 1.0], size=n)
c = np.mean(e0*s2)/np.mean(s1*s2)
print("(a) random signs, corrected : status %d, q/theta = %.2f" % solve(e0-c*s1), " %.0fs" % (time.time()-t0))
e1 = np.sign(s2); c1 = np.mean(e1*s2)/np.mean(s1*s2)
print("(c) sign(sin 2Psi) uncorrected: status %d, q/theta = %.2f" % solve(e1), " ; corrected: status %d, q/theta = %.2f" % solve(e1-c1*s1), " %.0fs" % (time.time()-t0))
print("(b) sin 2Psi : status %d, q/theta = %.2f" % solve(s2), " %.0fs" % (time.time()-t0))
