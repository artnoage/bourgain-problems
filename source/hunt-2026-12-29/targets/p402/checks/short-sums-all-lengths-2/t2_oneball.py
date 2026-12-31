#!/usr/bin/env python3
"""t2: attempt to break Theorem 3 (d=2) with sums over the orbit of a real Schottky group in PSL_2(C).

S(R) = sum_g chi(Z_g) phi(eta_g/s) exp(i R P0((Z_g-y)/h,(eta_g/s)^2)) / sum_g chi(Z_g) phi(eta_g/s).
Theorem 3 says |S(R)| <= C R^(-eps) (for R below a small power of h/s).  Numerical, not a proof.
"""
import numpy as np, sys, time

def mobius_pair(p, q, lam, th):
    # gamma(x) = p + lam e^{i th}/(x-q)  ->  matrix [[p, lam e^{ith}-pq],[1,-q]] / sqrt(-lam e^{ith})
    l = lam*np.exp(1j*th)
    M = np.array([[p, l-p*q], [1, -q]], dtype=complex)
    return M/np.sqrt(-l+0j)

def orbit(gens, o, smin, smax, zc, rad):
    """all Z_g, eta_g with smin <= eta_g <= smax (reduced words, pruned by the height)"""
    m = len(gens); L = gens+[np.linalg.inv(g) for g in gens]
    zo, to = o
    cur = [np.array([L[i]]) for i in range(2*m)]
    out = []
    def pts(A):
        a, b, c, e = A[:, 0, 0], A[:, 0, 1], A[:, 1, 0], A[:, 1, 1]
        w = c*zo+e; D = abs(w)**2+abs(c)**2*to**2
        return ((a*zo+b)*np.conj(w)+a*np.conj(c)*to**2)/D, to/D, abs(c)**-2.0, a/c
    while True:
        nxt = [[] for _ in range(2*m)]; alive = False
        for i in range(2*m):
            A = cur[i]
            if len(A) == 0: continue
            Z, eta, lam, p = pts(A)
            sel = (eta >= smin) & (eta <= smax) & (abs(Z-zc) <= rad)
            if sel.any(): out.append(np.stack([Z[sel].real, Z[sel].imag, eta[sel]], 1))
            # children lie in the disc of the word: centre p, distance <= lam/c ; prune by lam and by the ball
            keep = (lam >= smin*0.02) & (abs(p-zc) <= rad+40*lam)
            A = A[keep]
            if len(A) == 0: continue
            alive = True
            for j in range(2*m):
                if (j-i) % (2*m) == m: continue
                nxt[j].append(A@L[j])
        cur = [np.concatenate(x) if x else np.zeros((0, 2, 2), complex) for x in nxt]
        if not alive: break
    return np.concatenate(out)

def bump(x):   # smooth, support (-1,1)
    y = np.zeros_like(x); s = abs(x) < 1
    y[s] = np.exp(1-1/(1-x[s]**2)); return y

def main():
    groups = {
      "A (three pairs, generic)": ([(-1.0+0.1j, 1.05+0.0j, 0.30, 0.7), (0.05+1.0j, -0.1-1.1j, 0.28, 2.1), (0.1+0.05j, 1.3+1.2j, 0.21, -1.3)]),
      "B (three pairs, nearly on a circle)": ([(1.0+0j, -1.0+0.02j, 0.30, 0.0), (0.5+0.87j, -0.5-0.85j, 0.20, 0.3), (-0.5+0.88j, 0.5-0.87j, 0.20, -0.2)]),
    }
    o = (0.13-0.07j, 0.6)
    for name, data in groups.items():
        gens = [mobius_pair(*x) for x in data]
        t0 = time.time()
        # a limit point: attracting fixed point of a word
        W = gens[0]@gens[1]@gens[0]@gens[2]
        ev, vec = np.linalg.eig(W); k = np.argmax(abs(ev)); y = vec[0, k]/vec[1, k]
        for s, h in [(1e-6, 0.05), (1e-7, 0.05)]:
            pts = orbit(gens, o, s/3, 3*s, y, 2*h)
            Z = pts[:, 0]+1j*pts[:, 1]; eta = pts[:, 2]
            v = (Z-y)/h; t = (eta/s)**2
            wt = bump(abs(v)/2)*bump(np.log(eta/s)/np.log(3.0))
            N = wt.sum(); n2 = np.sqrt((wt**2).sum())/N
            pols = {"t": t, "v1*t": v.real*t, "v1": v.real, "v1+t": v.real+t, "t^2-2t": t*t-2*t, "|v|^2-t": abs(v)**2-t,
                    "t(v1-0.2)(v2+0.1)": t*(v.real-0.2)*(v.imag+0.1)}
            print(f"group {name}: s={s}, h={h}, points with weight: {int((wt>0).sum())}, noise level {n2:.1e}, {time.time()-t0:.0f} s")
            Rs = [1, 3, 10, 30, 100, 300, 1000, 3000]
            print("   R:                 "+"".join(f"{r:>10}" for r in Rs))
            for nm, f in pols.items():
                print(f"   |S|, P=R*({nm}):".ljust(24)+"".join(f"{abs((wt*np.exp(1j*r*f)).sum())/N:10.4f}" for r in Rs), flush=True)

if __name__ == "__main__":
    main()
