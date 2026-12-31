"""Direct (scan) check of the conditions (C2), (C4), (C5), (C6) at the eight coins, not using F_2, F_4, F_5, F_6 (audit e)."""
from own_F import *
import numpy as np
from scipy.optimize import minimize

T = full_table()
npm = lambda M: np.array([[complex(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])


def ray(p):
    th, ph = p
    return np.array([np.cos(th), np.sin(th) * np.exp(1j * ph)])


def mini(fun):
    best = (1e9, None)
    for th in np.linspace(0.05, np.pi / 2 - 0.05, 9):
        for ph in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            r = minimize(fun, (th, ph), method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=2000))
            if r.fun < best[0]:
                best = (r.fun, r.x)
    return best


for name in COINS:
    o = compute(name, T)
    out = [name]
    for nm in ("Phi12", "Phi21"):
        P = [npm(x) for x in o[nm]]
        P = [x / np.abs(x).max() for x in P]
        f = lambda p: max(abs((ray(p).conj() @ x @ ray(p)).real) for x in P)
        out.append("C2(%s): min over rays of max_k|Phi_k(xi,xi)|/|Phi_k| = %.3g" % (nm[3:], mini(f)[0]))
    K = [npm(x) for x in o["K"]]
    G = npm(o["Gff"])
    # C5: residual of the 4 equations K_k(f,f)=kappa' det_k after scaling lambda so that |K_1|=1
    sc = np.abs(K[0]).max()
    lam = 1 / max((np.abs(K[k]).max() / sc) ** (1.0 / k) for k in (1, 2, 3))
    Ks = [K[k] * lam ** k / sc for k in range(4)]
    dt = lambda A, B: (A[0, 0] * B[1, 1] - A[0, 1] * B[1, 0]).real
    dets = np.array([0, dt(Ks[0], Ks[0]), dt(Ks[0], Ks[1]) + dt(Ks[1], Ks[0]), dt(Ks[0], Ks[2]) + dt(Ks[1], Ks[1]) + dt(Ks[2], Ks[0])])

    def g(p):
        v = ray(p)
        y = np.array([(v.conj() @ k @ v).real for k in Ks])
        k = (y @ dets) / (dets @ dets)
        return np.linalg.norm(y - k * dets)
    out.append("C5: min over rays and kappa' of the residual = %.3g" % mini(g)[0])
    if name[0] != "C":
        X = K[0] - npm(o["g"]).conj().T @ np.linalg.inv(npm(o["Phi12"][0])) @ npm(o["g"])
        c = np.trace(np.linalg.solve(G, X)) / 2
        out.append("C4: |X-c G|/|X| for the best c = %.3g" % (np.abs(np.linalg.solve(G, X) - c * np.eye(2)).max() / np.abs(np.linalg.solve(G, X)).max()))
    ev, fv = np.linalg.eig(np.linalg.solve(G, K[0]))
    r = []
    for i in range(2):
        z = npm(o["Gxf"]) @ fv[:, i]
        xi = np.array([-z[1].conj(), z[0].conj()]) / np.linalg.norm(z)
        P3 = npm(o["Phi12"][0])
        r.append((xi.conj() @ P3 @ xi).real / np.abs(P3).max())
    out.append("C6: eigenvalues %.3g, %.3g; Phi_3(xi,xi)/|Phi_3| = %.3g, %.3g" % (ev[0].real, ev[1].real, r[0], r[1]))
    print("\n   ".join(out))
