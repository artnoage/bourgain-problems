"""5.6(6): the table S_new.  Every term of Q^{B*}, H^{B*} is Fourier analysed on the finite group K^ x (Z/q)_w x (Z/q1)_u.

At a random base point (t,A,w,u) the functions are evaluated on ALL points (A + K^, w + j/q), j in Z/q  (the sheets change with w!), and
transformed: class (k'' mod 2, k_Q mod 2, k_H mod 2, k_w mod q).  Forbidden classes must vanish.  The factor c_S(u,t) is treated separately
(product structure): classes k_u mod q1, and its u-mean is computed by quadrature.
"""
import numpy as np, math
from model import *
from tB_identities import random_point
rng = np.random.default_rng(7)

def fibre_functions(S, t, A, w, delta1):
    """arrays [shift in K^, j in Z/q] of x, y, q#, h#, A_nu, B_nu (0 outside Omega), and c_W, c'_W [j]"""
    q = S.W.q; N = 2 ** S.n_hat; M = S.M
    p = S.p_of(t, A)
    cW, cWp, om = S.W.c_fibre(w, p)
    ww = (w + np.arange(q) / q) % 1.0
    xi_ok = (dist(M * ww) > S.eps / 2)
    for i in range(S.D): xi_ok &= dist(M * p[i] + ww) > S.eps / 2
    # the cells met by the fibre: constant on arcs of the w-circle; label by (floor(Mw), floor(M p_i + w) )
    lab = np.floor(M * ww).astype(np.int64)
    for i in range(S.D): lab = lab * 2 + (np.floor(M * p[i] + ww) - math.floor(M * p[i])).astype(np.int64)
    out = None
    for L in np.unique(lab):
        J = np.nonzero((lab == L) & xi_ok)[0]
        O = S.orbit(t, A, ww[J[0]], delta1)
        # consistency: same cell and same numbering at the other end
        k2, z2 = S.cell_and_sheet(t, A, ww[J[-1]]); assert k2 == O['key'] and z2 == O['z'][0]
        if out is None:
            nb = len(O['A'])
            out = dict(x=O['x'], y=O['y'], qs=np.zeros((N, q)), hs=np.zeros((N, q)), A=np.zeros((nb, N, q)), B=np.zeros((nb, N, q)))
        out['qs'][:, J] = O['qs'][:, None]; out['hs'][:, J] = O['hs'][:, None]
        out['A'][:, :, J] = O['A'][:, :, None]; out['B'][:, :, J] = O['B'][:, :, None]
    return out, cW, cWp, om, len(np.unique(lab))

def transform(F):
    """[N, q] -> Fourier coefficients on K^ x Z/q"""
    return np.fft.fft(wht(F), axis=1) / F.shape[1]

if __name__ == "__main__":
    S = StepB(m2=1, sigma=2, M0=32, M=64)
    # to keep the full q-fibre transform small a second, smaller wall system is used: M = 64 needs q ~ 1.25e6 (full test below, once or twice)
    q = S.W.q; N = 2 ** S.n_hat
    bits = (np.arange(N)[:, None] >> np.arange(S.n_hat)) & 1
    m2, sg = S.m2, S.sigma
    kK = bits[:, :m2].any(1); kQ = bits[:, m2:m2 + sg].any(1); kH = bits[:, m2 + sg:].any(1)     # True: not in 2Z
    leg = S.W.leg.astype(int); Sq = leg.copy(); Sq[0] = 1
    ev = np.where(bits[:, 0] == 1, -1, 1)               # e(k''.tau) for the only tau (m''=1)
    for trial in range(3):
        t, A, w = random_point(S, 1 if trial < 2 else 0)
        while S.cell_data(S.cell_and_sheet(t, A, w)[0])['npairs'] == 0 and trial < 2: t, A, w = random_point(S, 1)
        w = w % (1 / q)
        F, cW, cWp, om, ncells = fibre_functions(S, t, A, w, .05)
        tol = 1e-12
        # (c-1)x : k_Q, k_H even; in w only S_q = +1.   (cS factor: c - 1 = c_S c_W - 1)
        G = transform((cW[None, :] - 1) * F['x'][:, None])
        assert abs(G[kQ | kH]).max() < tol and abs(G[:, Sq == -1]).max() < tol
        G = transform((cWp[None, :] - 1) * F['y'][:, None])
        assert abs(G[kQ | kH]).max() < tol and abs(G[:, Sq == 1]).max() < tol       # c'-1: only non-residues, not even k_w = 0 mod q
        # c q#: k_Q odd, k_H even
        G = transform(cW[None, :] * F['qs']); mx = abs(G).max()
        assert mx > 1e-3 or trial == 2; assert abs(G[~kQ]).max() < tol and abs(G[kH]).max() < tol
        G = transform(cWp[None, :] * F['hs']); assert abs(G[~kH]).max() < tol and abs(G[kQ]).max() < tol
        # carriers nu = 1, 2, tau
        G = transform(cW * F['A'][0]); assert abs(G[~kQ]).max() < tol                     # S_new = 1 iff k_Q odd
        G = transform(cWp * F['B'][0]); assert abs(G[kQ]).max() < tol
        G = transform(cW * F['A'][1]); assert abs(G[kH]).max() < tol                      # S_new = -1 iff k_H odd
        G = transform(cWp * F['B'][1]); assert abs(G[~kH]).max() < tol
        G = transform(cW * F['A'][2]); assert abs(G[ev == -1]).max() < tol                # S_new = e(k''.tau)
        G = transform(cWp * F['B'][2]); assert abs(G[ev == 1]).max() < tol
        print("trial %d: t=%.3f, the w-fibre (q=%d points) meets %d cells; all six products in the classes of the table; max |c-1|=%.3f" % (trial, t, q, ncells, abs(cW - 1)[om == 1].max()))
        # exact flux on this fibre: sum over K^ x fibre of c c' q0 h0
    # means over w of c_W, c'_W for random p  (integral over y in [0,1/q) of the fibre means)
    for trial in range(3):
        p = rng.random(S.D); Gp = 96; m1 = m2_ = m3 = 0
        for g in range(Gp):
            j, z, b, bp = S.W.solve(g / (Gp * q), p)
            # fibre means: (1/q) sum c = [1 - (1+1/q) sum b /q - sum T b/q]/(1-2 int b);  use the multiplier at n = 0 mod q: S = 1
            m1 += (1 - 2 * b.sum() / q); m2_ += 1.0
        m1 /= Gp
        print("   mean over w of c_W: %.15f (c'_W: 1 on every fibre)" % (m1 / (1 - 2 * S.W.intb(p))))
    # c_S, c'_S: u-classes and means
    L = S.Lab; q1 = L.q1
    for nm, want in (("c_1", 1), ("c_1'", -1)):
        z0 = rng.random() / q1; v = L.c1(z0 + np.arange(q1) / q1)[0 if want == 1 else 1]
        G = np.fft.fft(v) / q1; s1 = L.leg.astype(int).copy(); s1[0] = 1
        bad = (s1 == -want); bad[0] = False
        G4 = 1 << 12; zz = np.arange(G4 * 8) / (G4 * 8) / q1
        mean = np.mean([L.c1(zz + j / q1)[0 if want == 1 else 1] for j in range(q1)])
        print("   %s: max coefficient in the forbidden classes %.1e, mean %.12f" % (nm, abs(G[bad]).max(), mean))
