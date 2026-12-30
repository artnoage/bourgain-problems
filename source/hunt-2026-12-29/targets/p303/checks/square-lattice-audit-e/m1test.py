"""Test of 4.4 'Uniformity' and of the replacement text M1 on real coins C(lambda,eps).
For circles |sigma|=r (all six sheets): winding number of det M, max |N|, blocks of M in the splittings phi+phi^perp and Phi_lambda+Phi_lambda^perp, and Y.
usage: m1test.py seed lambda eps nphi r1,r2,..."""
import sys, time, multiprocessing as mpc, math, cmath
import mpmath as mp, numpy as np
from flint import acb, arb, acb_mat
import sixfold as S
def eigvec(C, k1, th):
    """unit eigenvector of D(k)C for 1/z at the point (k1,k2) of the level curve where the two k_2 coincide"""
    z = mp.expj(th); x = mp.expj(k1); zC = S.pre(S.m2f(C), S.A(z)); w2, _, t, R11, R22, dP = S.node(zC, S.A(x), False); y = t/(2*R11); y = S.f2m(y)
    D = mp.diag([x, 1/x, y, 1/y]); K = mp.eye(4)-z*D*C; U, s, V = mp.svd_c(K); v = V[3, :].H
    return v, s[3]
def job(a):
    r, j = a; m = SH.M(arb(r), 12*mp.pi*j/NPHI); return [S.f2m(x) for x in m]
def basis(v):
    """unitary matrix with first column v"""
    M = mp.matrix(4, 4); cols = [v/mp.norm(v)]
    for i in range(4):
        e = mp.matrix(4, 1); e[i] = 1
        for c in cols: e = e-c*(c.H*e)[0]
        if mp.norm(e) > mp.mpf('0.3') and len(cols) < 4: cols.append(e/mp.norm(e))
    for j in range(4):
        for i in range(4): M[i, j] = cols[j][i]
    return M
if __name__ == '__main__':
    seed = int(sys.argv[1]); lam = mp.mpf(sys.argv[2]); eps = mp.mpf(sys.argv[3]); NPHI = int(sys.argv[4]); radii = sys.argv[5].split(',')
    F = S.Family(seed); C, th0, p = F.solve(lam, eps); SH = S.Sheet(C, th0, lam, eps); cr = F.last
    k1 = mp.re(cr[0][0]+cr[1][0])/2; th = th0+lam**4*(3-eps); Phi, sv = eigvec(C, k1, th); ang = mp.sqrt(max(mp.mpf(0), 1-abs((F.phi.H*Phi)[0])**2))
    print('seed %d lambda %s eps %s  |C-C_3| %s  distance of Phi_lambda from phi %s  (smallest sing. value of 1-zDC there %s)' % (seed, mp.nstr(lam, 4), mp.nstr(eps, 4), mp.nstr(mp.norm(C-F.C3), 3), mp.nstr(ang, 3), mp.nstr(sv, 2)), flush=True)
    Q = {'phi': basis(F.phi), 'Phi_l': basis(Phi)}; prev = None; Ys = []
    with mpc.Pool(8) as pool:
        for r in radii:
            t0 = time.time(); js = list(range(-NPHI//2, NPHI//2)); Ms = pool.map(job, [(r, j) for j in js], chunksize=4); Ns = []; dets = []; mx = 0; st = {k: [0, 0, 1e99, 1e99] for k in Q}
            for m in Ms:
                m = mp.matrix(4, 4) if False else mp.matrix([[m[4*i+j] for j in range(4)] for i in range(4)]); d = mp.det(m); n = m**-1; dets.append(complex(d)); Ns.append(n)
                nn = np.array([[complex(n[i, j]) for j in range(4)] for i in range(4)]); mx = max(mx, np.linalg.norm(nn, 2))
                mn = np.array([[complex(m[i, j]) for j in range(4)] for i in range(4)])
                for key, q in Q.items():
                    qn = np.array([[complex(q[i, j]) for j in range(4)] for i in range(4)]); b = qn.conj().T@mn@qn
                    s = st[key]; s[0] = max(s[0], np.linalg.norm(b[0, 1:]), np.linalg.norm(b[1:, 0])); s[1] = max(s[1], np.linalg.norm(b[1:, 1:], 2)); s[2] = min(s[2], abs(b[0, 0])); s[3] = min(s[3], np.linalg.svd(b[1:, 1:], compute_uv=False)[-1])
            wind = sum(cmath.phase(dets[(i+1) % NPHI]/dets[i]) for i in range(NPHI))/(2*math.pi); step = max(abs(cmath.phase(dets[(i+1) % NPHI]/dets[i])) for i in range(NPHI))
            # Fourier coefficients c_n = nu_n r^{n/6}
            H = NPHI//2; w = [mp.expj(-2*mp.pi*k/NPHI) for k in range(NPHI)]; rng = range(-60 if NPHI >= 288 else -30, 61 if NPHI >= 288 else 31); nu = {}
            for n in rng:
                a = mp.matrix(4, 4)
                for j, N in zip(js, Ns): a += N*w[(n*j) % NPHI]
                nu[n] = a/NPHI
            Y = mp.matrix(4, 4); abssum = mp.mpf(0)
            for n in rng:
                if -6-n in nu:
                    t = nu[-6-n].H*nu[n]; Y += (1-mp.expjpi(mp.mpf(n)/3))*t; abssum += mp.norm(t)
            Y = Y*mp.mpf(r)**1*lam**4/(2*mp.pi)/mp.mpf(r)**1*mp.mpf(r)**1; abssum *= lam**4/(2*mp.pi)*mp.mpf(r)
            tail = max(mp.norm(nu[rng[0]]), mp.norm(nu[rng[-1]]))
            line = 'r=%-8s winding of det M %+.6f (step %.2f)  max|N| %.3f | phi: off %.3g low %.3g | Phi_l: off %.3g low %.3g min|m11| %.3g smin(low) %.3g | |Y| %s  sum|terms| %s tail %s' % (r, wind, step, mx, st['phi'][0], st['phi'][1], st['Phi_l'][0], st['Phi_l'][1], st['Phi_l'][2], st['Phi_l'][3], mp.nstr(mp.norm(Y), 8), mp.nstr(abssum, 3), mp.nstr(tail, 2))
            if prev is not None: line += '  |Y-Y_prev|/|Y| %s' % mp.nstr(mp.norm(Y-prev)/mp.norm(Y), 3)
            prev = Y; Ys.append(Y); print(line, ' %.0fs' % (time.time()-t0), flush=True)
    Y = Ys[0]; herm = mp.norm(Y-Y.H)/mp.norm(Y); ev = mp.eighe((Y+Y.H)/2, eigvals_only=True); print('hermitian defect', mp.nstr(herm, 3), ' eigenvalues of Y', [mp.nstr(x, 8) for x in ev])
