"""High precision (256 bit ball arithmetic, python-flint) version of the crossing model of Section 9.
Purpose: the regime of 9.4-9.7 with a much smaller E and q than in double precision:
  q = ||W P_f|| ~ 1e-15..1e-19, |E| down to 1e-16 (case |E| >= e^{-K}) and E = 0, 1e-40 (case |E| < e^{-K}).
Own code, not the author's.  The model is a finite symmetric box around p/2 (so that (9.3) is exact)."""
import sys, time
import numpy as np
import flint
from flint import arb, acb, arb_mat, acb_mat
from multiprocessing import Pool
flint.ctx.prec = 256
PI = arb.pi()
OM = (arb(5).sqrt() - 1) / 2

def f(x): return float(x.mid()) if isinstance(x, arb) else complex(float(x.real.mid()), float(x.imag.mid()))

class Model:
    def __init__(self, lam, phi, p, L, w, K0, eta0=1e-2):
        self.lam, self.p, self.L = lam, p, L
        self.phi = arb(phi)
        n = list(range(-L + p // 2, L + p // 2 + 1)); assert p % 2 == 0
        self.n = n; N1 = self.N1 = len(n)
        ts = (arb(1) / 2 - self.phi - p * OM) / 2
        self.ts = ts
        h = [[arb(0)] * N1 for _ in range(N1)]
        for i in range(N1):
            h[i][i] = (2 * PI * (ts + n[i] * OM)).cos()
            if i + 1 < N1: h[i][i + 1] = h[i + 1][i] = arb(1) / lam
        A = acb_mat(arb_mat(h))
        ev, R = A.eig(right=True)
        order = sorted(range(N1), key=lambda j: f(ev[j]).real)
        psi = [[None] * N1 for _ in range(N1)]
        self.e = []
        for jj, j in enumerate(order):
            col = [R[i, j] for i in range(N1)]
            im = max(range(N1), key=lambda i: abs(f(col[i])))
            col = [(c / col[im]).real for c in col]
            nr = sum((c * c for c in col), arb(0)).sqrt()
            for i in range(N1): psi[i][jj] = col[i] / nr
            self.e.append(ev[j].real)
        self.psi = arb_mat(psi)
        sg = [1 if x % 2 == 0 else -1 for x in n]
        # phi_{p-a} = R psi_a, (R psi)(n) = (-1)^n psi(p-n)
        self.rpsi = arb_mat([[sg[i] * psi[N1 - 1 - i][j] for j in range(N1)] for i in range(N1)])
        cen = [sum(f(psi[i][j])**2 * n[i] for i in range(N1)) for j in range(N1)]
        self.cen = np.array(cen)
        self.g = [sum((-2 * PI * (2 * PI * (ts + n[i] * OM)).sin() * psi[i][j]**2 for i in range(N1)), arb(0)) for j in range(N1)]
        # mode index (a,c) <-> a*N1+c, function psi_a (x) Rpsi_c, energy e_a - e_c; flat: a = c
        self.D = N1 * N1
        far = [a for a in range(N1) if abs(cen[a] - p / 2) > K0]
        self.far = far
        self.idf = [a * N1 + a for a in far]
        s = set(self.idf); self.idc = [i for i in range(self.D) if i not in s]
        sites = [(i, j, arb(w[n[i] - n[j]])) for i in range(N1) for j in range(N1) if (n[i] - n[j]) in w]
        Psi = arb_mat([[psi[i][a] * self.rpsi[j, c] for (i, j, _) in sites] for a in range(N1) for c in range(N1)])
        PsiW = arb_mat([[psi[i][a] * self.rpsi[j, c] * x for (i, j, x) in sites] for a in range(N1) for c in range(N1)])
        self.Wm = PsiW * Psi.transpose()
        self.q = max(sum(f(PsiW[r, k])**2 for k in range(len(sites)))**0.5 for r in self.idf)
        # small spectral subspace of the core matrix (approximate basis in double precision is enough: only the subspace enters)
        core = self.idc
        Ac = np.array([[f(self.Wm[i, j]) for j in core] for i in core])
        for k, i in enumerate(core): Ac[k, k] += f(self.e[i // N1] - self.e[i % N1])
        evc, U = np.linalg.eigh((Ac + Ac.T) / 2)
        sm = np.abs(evc) <= eta0
        self.r = int(sm.sum()); self.eta0 = eta0; self.evc = evc
        self.Q1 = arb_mat([[arb(float(x)) for x in row] for row in U[:, sm]]) if self.r else None
        self.Q2 = arb_mat([[arb(float(x)) for x in row] for row in U[:, ~sm]])

    def H(self, u, cplx):
        """matrix of H(s(u)) in the mode basis"""
        F = acb if cplx else arb; Mat = acb_mat if cplx else arb_mat
        u = F(u); s = (PI * u).asin() / PI
        N1, n = self.N1, self.n
        def V(psi, t):
            d = [(2 * PI * (t + s / 2 + x * OM)).cos() - (2 * PI * (t + x * OM)).cos() for x in n]
            P = Mat(psi); DP = Mat([[d[i] * P[i, j] for j in range(N1)] for i in range(N1)])
            return P.transpose() * DP
        V1, V2 = V(self.psi, self.ts), V(self.rpsi, self.phi + self.ts)
        self.V1, self.V2, self.s = V1, V2, s
        M = Mat(self.Wm)
        for a in range(N1):
            for c in range(N1):
                i = a * N1 + c
                M[i, i] = M[i, i] + self.e[a] - self.e[c]
                for a2 in range(N1): M[i, a2 * N1 + c] = M[i, a2 * N1 + c] + V1[a, a2]
                for c2 in range(N1): M[i, a * N1 + c2] = M[i, a * N1 + c2] + V2[c, c2]
        return M

    def blocks(self, u, E, cplx=False):
        """returns S_hat (Schur complement of B-E on the far flat modes), S1 (Schur complement of That in T), inertia of B-E not needed"""
        Mat = acb_mat if cplx else arb_mat; F = acb if cplx else arb
        M = self.H(u, cplx); E = arb(E)
        core, idf = self.idc, self.idf
        Mcc = Mat([[M[i, j] for j in core] for i in core])
        for k in range(len(core)): Mcc[k, k] = Mcc[k, k] - E
        Mfc = Mat([[M[i, j] for j in core] for i in idf])
        Dff = Mat([[M[i, j] - (E if i == j else 0) for j in idf] for i in idf])
        Q2 = Mat(self.Q2)
        B = Q2.transpose() * (Mcc * Q2); X = Mfc * Q2
        rhs_cols = X.transpose()
        if self.r:
            Q1 = Mat(self.Q1); Y = Q1.transpose() * (Mcc * Q2); Yf = (Mfc * Q1).transpose(); A11 = Q1.transpose() * (Mcc * Q1)
            nf, r = len(idf), self.r
            R = Mat([[X[j, i] if j < nf else Y[j - nf, i] for j in range(nf + r)] for i in range(B.nrows())])
            Z = B.solve(R)
            G = Mat([[X[j, i] if j < nf else Y[j - nf, i] for i in range(B.nrows())] for j in range(nf + r)]) * Z
            Sh = Mat([[Dff[i, j] - G[i, j] for j in range(nf)] for i in range(nf)])
            Cf = Mat([[Yf[i, j] - G[nf + i, j] for j in range(nf)] for i in range(r)])
            A1 = Mat([[A11[i, j] - G[nf + i, nf + j] for j in range(r)] for i in range(r)])
            S1 = A1 - Cf * Sh.solve(Cf.transpose())
            return Sh, S1
        return Dff - X * B.solve(X.transpose()), None

def inertia_neg(S):
    """number of negative eigenvalues by LDL^T in ball arithmetic (certified if no pivot contains 0)"""
    n = S.nrows(); A = [[S[i, j] for j in range(n)] for i in range(n)]; neg = 0; ok = True
    piv = list(range(n))
    for k in range(n):
        # symmetric pivoting on the diagonal
        m = max(range(k, n), key=lambda i: abs(f(A[i][i])))
        A[k], A[m] = A[m], A[k]
        for row in A: row[k], row[m] = row[m], row[k]
        d = A[k][k]
        if d.contains(0): ok = False
        if f(d) < 0: neg += 1
        for i in range(k + 1, n):
            c = A[i][k] / d
            for j in range(k + 1, n): A[i][j] = A[i][j] - c * A[k][j]
    return neg, ok

MODEL = None

def worker(a):
    kind, u, E = a; m = MODEL
    if kind == 'cplx': u = acb(*u)
    if kind == 'real':
        Sh, S1 = m.blocks(u, E)
        n1, ok1 = inertia_neg(Sh); n2, ok2 = inertia_neg(S1) if S1 is not None else (0, True)
        uu = arb(u)
        Mu = np.array([[f(Sh[i, j] / uu) for j in range(Sh.ncols())] for i in range(Sh.nrows())])
        ev = np.linalg.eigvalsh((Mu + Mu.T) / 2)
        d = S1.det() if S1 is not None else arb(1)
        s1i = np.linalg.norm(np.array([[f(x) for x in row] for row in S1.inv().tolist()]), 2) if S1 is not None else 0
        shi = np.linalg.norm(np.array([[f(x) for x in row] for row in Sh.inv().tolist()]), 2)
        return u, n1, n2, ok1 and ok2, ev, f(d), s1i, shi
    Sh, S1 = m.blocks(u, E, cplx=True)
    dS = f(Sh.det() / abs(Sh.det())) ; dF = S1.det() if S1 is not None else acb(1)
    dFn = f(dF / abs(dF)); uu = acb(u)
    Mu = np.array([[f(Sh[i, j] / uu) for j in range(Sh.ncols())] for i in range(Sh.nrows())])
    sm = np.linalg.svd(Mu, compute_uv=False)[-1]
    return 0, dS, dFn, f(abs(dF)), sm

def rnorm(z):
    m = MODEL
    Sh, _ = m.blocks(acb(z.real, z.imag), '0', cplx=True)
    R = np.array([[f(Sh[i, j] - (acb(z.real, z.imag) * m.g[m.far[i]] if i == j else 0)) for j in range(Sh.ncols())] for i in range(Sh.nrows())])
    return m.eta0 * np.linalg.norm(R, 2) / (m.q + abs(z)**2)

if __name__ == '__main__':
    t0 = time.time()
    which = sys.argv[1] if len(sys.argv) > 1 else 'A'
    cfg = {'A': (10, '0.2137', 0, 10, {0: '0.9', 1: '-0.5', -1: '0.4'}, 7),
           'B': (10, '0.2137', 0, 10, {0: '1e-12', 1: '-2e-12'}, 7),
           'C': (20, '0', 0, 10, {0: '1.5', 1: '0.7', -1: '0.7'}, 7)}[which]
    m = Model(*cfg); MODEL = m
    G = np.array([f(m.g[a]) for a in m.far]); gm = np.abs([f(x) for x in m.g]).min(); nf = len(G)
    M0 = m.H('1e-3', False)
    err = max(abs(f(M0[a * m.N1 + a, b * m.N1 + b] - m.Wm[a * m.N1 + a, b * m.N1 + b] - (arb('1e-3') * m.g[a] if a == b else 0))) for a in range(m.N1) for b in range(m.N1))
    print(f'model {which}: {cfg}; dim {m.D}, r = {m.r}, far flat modes {nf}, g_min = {gm:.3f}, q = {m.q:.2e}, max error in (9.8) at u=1e-3: {err:.1e}, setup {time.time()-t0:.0f}s', flush=True)
    with Pool(8) as P:
        um = 2e-4
        C13 = 1.5 * max(P.map(rnorm, [complex(um * x * np.exp(1j * t)) for x in (0.05, 0.3, 1.0) for t in np.linspace(0, np.pi, 5)], chunksize=1))
        C14 = 52 * C13
        print(f'  C13 = {C13:.2e} (measured on |u|<={um}, factor 1.5) [{time.time()-t0:.0f}s]', flush=True)
        for E in {'A': [-1e-13], 'B': [-1e-20], 'C': [1e-11]}[which]:
            us = min((m.eta0 * abs(E) / C14)**0.5, um)
            hyp = (abs(E) / us <= gm / 4, m.q <= us**2, C13 / m.eta0 * m.q <= us * gm / 8)
            ex = np.sort(np.abs(E / G))
            grid = np.unique(np.concatenate([np.geomspace(0.05 * ex.min(), us, 24)] + [x * np.array([0.9, 0.99, 1.01, 1.1]) for x in ex if x * 1.1 < us]))
            out = {}
            for side in (1, -1):
                rs = P.map(worker, [('real', repr(side * float(u)), repr(E)) for u in grid], chunksize=1)
                nS = np.array([x[1] for x in rs]); n1 = np.array([x[2] for x in rs]); cert = all(x[3] for x in rs)
                ev = np.sign(E) * np.array([x[4] for x in rs])
                ev.sort(axis=1)
                rate = (ev[1:] - ev[:-1]) if side == 1 else (ev[:-1] - ev[1:])      # increase when u increases
                rate = rate / (abs(E) * (1 / grid[:-1] - 1 / grid[1:]))[:, None]
                zg = np.abs(np.diff(nS)).sum(); dz = sorted(set(np.sign(np.diff(nS)[np.diff(nS) != 0]).tolist()))
                nT = nS + n1; D = np.concatenate([[0], np.cumsum(np.abs(np.diff(nT)))]) - np.concatenate([[0], np.cumsum(np.abs(np.diff(nS)))])
                out[side] = (rate.min(), zg, dz, (n1.min(), n1.max()), (D - np.maximum.accumulate(D)).min(), np.abs(np.diff(nT)).sum(), cert)
            th = np.linspace(0, 2 * np.pi, 48, endpoint=False)
            cz = P.map(worker, [('cplx', (us * float(np.cos(t)), us * float(np.sin(t))), repr(E)) for t in th], chunksize=1)
            def wind(v):
                a = np.angle(np.array(v)); d = np.diff(np.concatenate([a, a[:1]])); d = (d + np.pi) % (2 * np.pi) - np.pi
                return d.sum() / (2 * np.pi), np.abs(d).max()
            wg = wind([x[1] for x in cz]); wF = wind([x[2] for x in cz])
            rng = np.random.default_rng(7); zz = us * 10**(-2 * rng.random(8)) * np.exp(2j * np.pi * rng.random(8))
            nr = P.map(worker, [('cplx', (z.real, z.imag), repr(E)) for z in map(complex, zz)], chunksize=1)
            smin = min(x[4] * abs(z)**2 / (abs(E) * abs(z.imag)) for x, z in zip(nr, zz))
            print(f'  E={E:.0e}: u*={us:.1e}, hyp (|E|/u*<=g/4, q<=u*^2, q small) {hyp}, |E|/u*={abs(E)/us:.1e}; '
                  f'min rate/(|E|/u^2): {out[1][0]:.4f} (u>0), {out[-1][0]:.4f} (u<0) [text: >= 0.5]; real zeros of g: {out[1][1]}+{out[-1][1]}, winding of g on |u|=u*: {wg[0]:.2f} (max step {wg[1]:.2f}), dim F_f = {nf}; '
                  f'directions {out[1][2]}, {out[-1][2]}; n_T-n_That in {out[1][3]}, {out[-1][3]} (r={m.r}); (8.1): min(f-g) = {out[1][4]}, {out[-1][4]} (allowed {-m.r} per side); sign changes of T: {out[1][5]}+{out[-1][5]}; '
                  f'winding of F=f/g: {wF[0]:.2f} (step {wF[1]:.2f}); non-real u: min sigma_min(M)|u|^2/(|E||Im u|) = {smin:.2f} [text >= 0.5]; all signs certified: {out[1][6] and out[-1][6]} [{time.time()-t0:.0f}s]', flush=True)
        # case |E| < e^{-K}: annulus
        for E in ('0', '1e-40'):
            lo = max(1e-9, 100 * m.q * C13 / m.eta0 / gm)
            gr = np.geomspace(lo, 1e-3, 40)
            res = {}
            for side in (1, -1):
                rs = P.map(worker, [('real', repr(side * float(u)), E) for u in gr], chunksize=1)
                zf = max(x[7] * abs(float(x[0])) * gm for x in rs)
                n1 = np.array([x[2] for x in rs]); s1 = max(x[6] for x in rs); F = np.array([abs(x[5]) for x in rs])
                res[side] = (zf, n1.tolist(), s1, F.min(), F.max())
            print(f'  E={E}, annulus {lo:.1e}<=|u|<=1e-3: max ||S_hat^-1|| |u| g_min = {res[1][0]:.3f}, {res[-1][0]:.3f} [text <= 2]; n_-(S1) from {res[1][1][0]} to {res[1][1][-1]} (u>0), {res[-1][1][0]} to {res[-1][1][-1]} (u<0); '
                  f'max ||S1^-1|| on the grid {res[1][2]:.1e}, {res[-1][2]:.1e}; |F| between {min(res[1][3],res[-1][3]):.1e} and {max(res[1][4],res[-1][4]):.1e} [{time.time()-t0:.0f}s]', flush=True)
