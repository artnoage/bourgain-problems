"""Numerical test of Theorem 3 of NOTE-GIVEN-DATUM.md: the iteration of Section 2.4 (moving centre) for a few sites.

H_0 is a real trigonometric polynomial in theta and a polynomial of degree <= dy in y.  As F_n has degree <= 1 in y, every step is
exact in y (the degree is not increased), only the Fourier series in theta are truncated (grid with G points per angle).
The numbers rho_n, chi_n, K_n of the text are replaced by practical ones; the algebra is literally that of (2.10)-(2.18):
  Z (l=0), X (postponed: |l|>K or |l.omega|<chi), Y;  F = Y/(i l.omega);  Phi = time-1 flow;
  (x_{n+1}, c_n) = Phi^{-1}(x_n, 0)   (2.13);   H_{n+1} = rho^{-1} H_n o Phi_n o D_n,  D_n(theta,y) = (theta, c_n + rho y).
Then K(theta) = Psi_N(theta,0) is compared with a direct integration of the equations (2.1) of H_0 from the point (theta*,0)."""
import itertools, sys, time
import numpy as np
from math import comb
from scipy.integrate import solve_ivp

def multis(n, d):
    out = []
    def rec(pre, left, k):
        if k == 0: out.append(tuple(pre)); return
        for a in range(left+1): rec(pre+[a], left-a, k-1)
    rec([], d, n)
    return sorted(out, key=lambda m: (sum(m), m))

class KAM:
    def __init__(self, n, G, dy, I):
        self.n, self.G, self.dy, self.I = n, G, dy, np.asarray(I, float)
        self.M = multis(n, dy); self.ix = {m: i for i, m in enumerate(self.M)}
        self.grid = (G,)*n; self.ax = tuple(range(1, n+1))
        fr = np.fft.fftfreq(G, 1.0/G)
        self.fr = fr
        self.l = np.meshgrid(*([fr]*n), indexing='ij')
        self.nyq = np.zeros(self.grid, bool)
        for a in self.l: self.nyq |= (a == -G//2)
        self.absl = sum(np.abs(a) for a in self.l)
        self.e = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    def hat(self, F): return np.fft.fftn(F, axes=self.ax)/self.G**self.n
    def real(self, Fh): return np.fft.ifftn(Fh, axes=self.ax).real*self.G**self.n
    def filt(self, F):
        Fh = self.hat(F); Fh[:, self.nyq] = 0
        return self.real(Fh)
    def dth(self, Fh, k): return self.real(1j*self.l[k]*Fh)
    def bracket(self, A, F):                          # {A,F}, F of degree <= 1 in y
        n = self.n; Ah = self.hat(A); F1 = F[:n+1]; Fh = self.hat(F1)
        out = np.zeros_like(A)
        i0 = self.ix[(0,)*n]; ie = [self.ix[e] for e in self.e]
        for k in range(n):
            dA = self.dth(Ah, k); dF = self.dth(Fh, k)
            out += dA*F[ie[k]]/self.I[k]
            for i, m in enumerate(self.M):
                # coefficient of y^m in (d_{y_k}A)(d_{theta_k}F)
                mk = tuple(m[j]+(j == k) for j in range(n))
                if sum(mk) <= self.dy: out[i] -= mk[k]*A[self.ix[mk]]*dF[i0]/self.I[k]
                for j in range(n):
                    if m[j] == 0: continue
                    mm = tuple(m[r]-(r == j)+(r == k) for r in range(n))
                    out[i] -= mm[k]*A[self.ix[mm]]*dF[ie[j]]/self.I[k]
        return self.filt(out)
    def lie(self, H, F, tol=1e-19):
        S = H.copy(); T = H.copy()
        for q in range(1, 60):
            T = self.bracket(T, F)/q
            S += T
            if np.abs(T).max() < tol: break
        return S
    def shift(self, H, c, rho):
        out = np.zeros_like(H)
        for i, m in enumerate(self.M):
            for mm in itertools.product(*[range(a+1) for a in m]):
                co = rho**(sum(mm)-1.0)
                for j in range(self.n): co *= comb(m[j], mm[j])*c[j]**(m[j]-mm[j])
                out[self.ix[mm]] += co*H[i]
        return out
    # ---- evaluation of the flow of F (degree <=1 in y) at arbitrary points
    def modes(self, F, thr=1e-19):
        Fh = self.hat(F[:self.n+1])
        sel = np.abs(Fh).max(axis=0) > thr
        L = np.stack([a[sel] for a in self.l], axis=1)            # modes x n
        return L, Fh[:, sel]
    def flow(self, mod, th, y, t):                                # th,y : points x n
        L, C = mod; n = self.n; P = th.shape[0]
        i0 = self.ix[(0,)*n]; ie = [self.ix[e] for e in self.e]
        C0 = C[i0]; C1 = C[ie]                                    # n x modes
        if L.shape[0] == 0: return th.copy(), y.copy()
        def rhs(_, u):
            u = u.reshape(2, P, n)
            E = np.exp(1j*(u[0]@L.T))                             # P x modes
            dth = (E@C1.T).real/self.I
            iE = 1j*E
            tot = C0[None, :]+u[1]@C1                             # P x modes
            dy = -((iE*tot)@L).real/self.I
            return np.concatenate([dth.ravel(), dy.ravel()])
        sol = solve_ivp(rhs, (0, t), np.concatenate([th.ravel(), y.ravel()]), method='DOP853', rtol=3e-14, atol=1e-18)
        u = sol.y[:, -1].reshape(2, P, n)
        return u[0], u[1]

def run(kam, omega, V, thstar, chi0=0.05, chifac=0.5, Kcut=None, nmax=12, verbose=True, rho_rule=0.5, stop=1e-15, centre=True):
    """omega: frequencies omega^(0);  V: array of the coefficients of R_0+Q_0"""
    n = kam.n; I = kam.I; i0 = kam.ix[(0,)*n]; ie = [kam.ix[e] for e in kam.e]
    deg = np.array([sum(m) for m in kam.M])
    H = V.copy()
    om = omega.astype(float).copy()
    x = thstar.astype(float).copy(); P = 1.0; z = np.zeros(n)
    steps = []; log = []
    R = H.copy(); R[deg >= 2] = 0
    chi = chi0
    for it in range(nmax):
        # H = N + R + Q, coefficients of R+Q stored in H (without N)
        H[i0] -= H[i0].mean()
        Hh = kam.hat(H)
        R1 = Hh[deg <= 1]
        r0 = np.abs(Hh[i0]).sum(); r1 = max(np.abs(Hh[ie[j]]).sum()/I[j] for j in range(n)); q = np.abs(Hh[deg >= 2]).sum() if kam.dy >= 2 else 0
        r = max(r0/I.min(), r1)
        eta = np.array([Hh[ie[j]][(0,)*n].real/I[j] for j in range(n)])
        ldo = sum(kam.l[j]*om[j] for j in range(n))
        Bset = (np.abs(ldo) < chi) | (kam.absl > (Kcut or 1e9))
        Bset &= kam.absl > 0
        sizeX = max(np.abs(Hh[i0][Bset]).sum()/I.min(), max(np.abs(Hh[ie[j]][Bset]).sum()/I[j] for j in range(n)))
        Yh = np.zeros_like(Hh)
        sel = (~Bset) & (kam.absl > 0) & (~kam.nyq)
        ld = np.where(sel, ldo, 1.0)
        for i in [i0]+ie:
            Yh[i] = np.where(sel, Hh[i]/(1j*ld), 0)
        F = kam.real(Yh)
        npost = int((np.abs(Hh[:n+1][:, Bset]).max(axis=0) > 1e-17).sum())
        log.append((it, r, q, sizeX, npost, chi, P, np.abs(z).max()))
        if verbose: print("  n=%2d r=%.2e q=%.2e |X|=%.2e (%d postponed, chi=%.1e) P_n=%.1e |z|=%.3e |x-th*|=%.2e" % (it, r, q, sizeX, npost, chi, P, np.abs(z).max(), np.abs(x-thstar).max()))
        if P*r < stop:
            om = om+eta; break                       # the averaged linear terms of the last R_n still belong to the frequencies
        # H_n o Phi_n, including N_n
        full = H.copy()
        for j in range(n): full[ie[j]] += om[j]*I[j]
        full = kam.lie(full, F)
        mod = kam.modes(F)
        if centre:
            X, C = kam.flow(mod, x[None, :], np.zeros((1, n)), -1.0)
            xn, c = X[0], C[0]
        else:
            xn, c = x, np.zeros(n)
        rho = min(0.5, max(r**rho_rule, 1e-3))
        new = kam.shift(full, c, rho)
        steps.append((mod, c, rho))
        z = z+P*c; P *= rho; x = xn
        om = om+eta
        for j in range(n): new[ie[j]] -= om[j]*I[j]
        H = new
        chi *= chifac
    return dict(steps=steps, omega=om, x=x, z=z, P=P, log=log, H=H)

def Kmap(kam, res, th):
    """K(theta) = Psi_N(theta,0)"""
    y = np.zeros_like(th); t = th.copy()
    for mod, c, rho in reversed(res['steps']):
        y = c+rho*y
        t, y = kam.flow(mod, t, y, 1.0)
    return t, y

def direct(kam, omega, V, th0, y0, T, nt, rtol=1e-13):
    n = kam.n; I = kam.I
    Vh = kam.hat(V); sel = np.abs(Vh).max(axis=0) > 1e-15*np.abs(Vh).max()
    L = np.stack([a[sel] for a in kam.l], axis=1); C = Vh[:, sel]
    M = np.array(kam.M)
    def rhs(_, u):
        th, y = u[:n], u[n:]
        E = np.exp(1j*(L@th))
        pw = np.array([[y[j]**a for a in range(kam.dy+1)] for j in range(n)])
        mon = np.prod([pw[j, M[:, j]] for j in range(n)], axis=0)
        CE = C@E
        dy_H = np.zeros(n)
        for j in range(n):
            fac = np.where(M[:, j] > 0, M[:, j]*pw[j, np.maximum(M[:, j]-1, 0)], 0.0)
            for k in range(n):
                if k != j: fac = fac*pw[k, M[:, k]]
            dy_H[j] = (fac*CE.real).sum()
        co = mon@C                                  # modes
        dth_H = ((1j*E*co)@L).real
        return np.concatenate([omega+dy_H/I, -dth_H/I])
    ts = np.linspace(0, T, nt)
    sol = solve_ivp(rhs, (0, T), np.concatenate([th0, y0]), method='DOP853', rtol=rtol, atol=1e-16, t_eval=ts)
    return ts, sol.y[:n].T, sol.y[n:].T

def random_V(kam, eps, rng, nterms, lmax):
    """R_0+Q_0: random real trigonometric polynomial; the coefficients of the terms which contain the site k are <= eps*min I_k on the support"""
    n = kam.n; th = np.meshgrid(*([2*np.pi*np.arange(kam.G)/kam.G]*n), indexing='ij')
    V = np.zeros((len(kam.M),)+kam.grid)
    for _ in range(nterms):
        while True:
            l = rng.integers(-lmax, lmax+1, n)
            m = kam.M[rng.integers(0, len(kam.M))]
            if 0 < np.abs(l).sum() <= lmax+1 or (np.abs(l).sum() == 0 and sum(m) >= 1): break
        S = [j for j in range(n) if l[j] or m[j]]
        a = eps*min(kam.I[j] for j in S)*rng.uniform(0.3, 1)
        V[kam.ix[m]] += a*np.cos(sum(l[j]*th[j] for j in range(n))+rng.uniform(0, 2*np.pi))
    return V

def test(n, G, dy, I, omega, eps, seed, nterms, lmax, T=2000., chi0=0.02, chifac=0.3, nmax=9, verbose=True):
    rng = np.random.default_rng(seed)
    kam = KAM(n, G, dy, I)
    V = random_V(kam, eps, rng, nterms, lmax)
    thstar = rng.uniform(0, 2*np.pi, n)
    t0 = time.time()
    res = run(kam, omega, V, thstar, chi0=chi0, chifac=chifac, nmax=nmax, verbose=verbose)
    th, y = Kmap(kam, res, res['x'][None, :])
    e1 = np.abs(th[0]-thstar).max(); e2 = np.abs(y[0]).max()
    nt = 101
    ts, TH, Y = direct(kam, omega, V, thstar, np.zeros(n), T, nt)
    KT, KY = Kmap(kam, res, res['x'][None, :]+ts[:, None]*res['omega'][None, :])
    eth = np.abs(KT-TH).max(); ey = np.abs(KY-Y).max()
    # without the correct centre: distance of the solution from the torus with z=0 (prescribed action, [B])
    # exactness: closed curves gamma_j
    Np = 64; act = []
    base = rng.uniform(0, 2*np.pi, n)
    for j in range(n):
        s = 2*np.pi*np.arange(Np)/Np
        pts = np.repeat(base[None, :], Np, axis=0); pts[:, j] += s
        a, b = Kmap(kam, res, pts)
        da = a-pts
        k = np.fft.fftfreq(Np, 1.0/Np)
        d = np.fft.ifft(1j*k[:, None]*np.fft.fft(da, axis=0), axis=0).real
        d[:, j] += 1
        act.append((kam.I*b*d).sum(axis=1).mean()/kam.I[j]-res['z'][j])
    print("  sites %d, eps=%.0e: K(x*)-(theta*,0): %.1e %.1e | sup_t<=%g |K(x*+t om)-solution|: theta %.1e, y %.1e (sup|y|=%.1e) | |z|=%.2e |x*-th*|=%.1e |om-om0|=%.1e | action integral/I_j - z_j: %.1e | %.0fs"
          % (n, eps, e1, e2, T, eth, ey, np.abs(Y).max(), np.abs(res['z']).max(), np.abs(res['x']-thstar).max(), np.abs(res['omega']-omega).max(), np.abs(act).max(), time.time()-t0), flush=True)
    return res, eth, ey

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "3"
    if which == "3":
        for seed in range(4):
            print("three sites, degree 3 in y, seed", seed)
            rng = np.random.default_rng(1000+seed)
            om = np.array([1, 2, 3])*0+rng.uniform(0, 1, 3)
            test(3, 24, 3, [1.0, 0.4, 0.15], om, 1e-3, seed, 14, 2)
    if which == "4":
        for seed in range(3):
            print("four sites, degree 2, seed", seed)
            rng = np.random.default_rng(2000+seed)
            test(4, 14, 2, [1.0, 0.5, 0.2, 0.1], rng.uniform(0, 1, 4), 3e-4, seed, 16, 2)
    if which == "6":
        rng = np.random.default_rng(3000)
        print("six sites")
        test(6, 8, 2, [1.0, 0.5, 0.3, 0.2, 0.1, 0.05], rng.uniform(0, 1, 6), 2e-5, 1, 24, 1, T=1000.)
