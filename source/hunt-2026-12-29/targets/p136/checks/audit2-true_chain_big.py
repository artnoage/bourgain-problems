"""The half turn of 4.10-4.11 in the true geometry of the note (B=2, m=4, 20 degrees of freedom), as ONE orbit of the discretised system.
Newton for the whole chain; the linear systems are condensed arc by arc:
 unknowns of the global system: xi_l (position on the section q=pi(l+1/2), l=1..N0-1) and the times T_l of the arcs;
 equations: the momentum p (20 components, including varpi) is continuous at every section, and H=E at the start.
Every arc is a two point problem (positions at both ends given, time T_l given), linearised together with the global unknowns.
Evidence only, not proof."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys, time
import numpy as np
from multiprocessing import Pool
from scipy.linalg import solve_banded
from true_chain import Geo, mesh, R

G = None
MS = None


def init(args, ms):
    global G, MS
    G = Geo(*args); MS = ms


def arc(job):
    """z: (ns+1, 2D+2), T.  mode 0: returns residual size and sensitivities of p at both ends; mode 1: returns the update for given data"""
    z, T, mode, da, db, dtau = job
    D = G.D; d = D + 1; nz = 2 * d; ns = len(MS)
    zm = 0.5 * (z[1:] + z[:-1])
    _, g, M = G.ev(zm)
    fG = g @ G.JJ.T
    F = z[1:] - z[:-1] - (MS * T)[:, None] * fG
    Bm = np.einsum('ij,njk->nik', G.JJ, M) * (0.5 * MS * T)[:, None, None]
    L = -np.eye(nz) - Bm; Rr = np.eye(nz) - Bm
    KL = KU = nz + d - 1
    N = nz * (ns + 1)
    ab = np.zeros((KL + KU + 1, N))
    cols = nz * np.arange(ns)
    for a in range(nz):
        for b in range(nz):
            ab[KU + d + a - b, cols + b] = L[:, a, b]
            ab[KU + d + a - b - nz, cols + nz + b] = Rr[:, a, b]
    for r in range(d):  # positions (xi,q) at both ends
        ab[KU + r - (d + r), d + r] = 1.0
        ab[KU + d + nz * ns + r - (nz * ns + d + r), nz * ns + d + r] = 1.0
    hf = (MS * T)[:, None] * fG  # derivative with respect to tau, dT = T dtau
    if mode == 0:
        rhs = np.zeros((N, 2 + 2 * D))
        rhs[d:d + nz * ns, 0] = -F.ravel()
        rhs[d:d + nz * ns, 1] = hf.ravel()
        for j in range(D):
            rhs[j, 2 + j] = 1.0
            rhs[d + nz * ns + j, 2 + D + j] = 1.0
        s = solve_banded((KL, KU), ab, rhs, overwrite_ab=True, overwrite_b=True, check_finite=False)
        return np.abs(F).max(), s[:d].copy(), s[nz * ns:nz * ns + d].copy()
    rhs = np.zeros(N)
    rhs[d:d + nz * ns] = (-F + dtau * hf).ravel()
    rhs[:D] = da
    rhs[d + nz * ns:d + nz * ns + D] = db
    s = solve_banded((KL, KU), ab, rhs, overwrite_ab=True, overwrite_b=True, check_finite=False)
    return s.reshape(ns + 1, nz)


def main(N0, th0, thtot, mu, eps0, lock, ell, nproc=8, h0=0.12, tol=1e-6):
    geo = (2, 4, mu, eps0, lock)
    G = Geo(*geo)
    D = G.D; d = D + 1; nz = 2 * d
    Mx = 2 * G.yc[:, D - 2:D]
    lat = lambda eta: np.linalg.solve(Mx, np.pi + 2 * np.pi * np.round((Mx @ eta - np.pi) / (2 * np.pi)))
    Xo = [lat(np.zeros(2))]; Xh = Xo[0].copy()
    dele = thtot / N0
    for l in range(N0):
        al = th0 + l * dele
        Xh = Xh + ell * np.array([np.cos(al), np.sin(al)])
        Xo.append(lat(Xh))
    Xo = np.array(Xo)
    dX = np.diff(Xo, axis=0); len_ = np.linalg.norm(dX, axis=1); e = dX / len_[:, None]
    lam = np.sqrt(40 * mu)
    ms = mesh(ell / R, h0 / lam, 4 / lam, 1.07, 60 / lam, 1.5)
    ns = len(ms)
    cum = np.concatenate([[0], np.cumsum(ms)])
    Z = np.zeros((N0, ns + 1, nz)); T = len_ / R
    for l in range(N0):
        t = cum * T[l]
        qq = np.pi * l + 2 * np.arctan(np.exp(np.minimum(lam * t, 700))) + 2 * np.arctan(np.exp(np.maximum(lam * (t - T[l]), -700)))
        Z[l, :, 2 * D + 1] = qq
        Z[l, 0, 2 * D + 1] = np.pi * (l + .5); Z[l, -1, 2 * D + 1] = np.pi * (l + 1.5)
        Z[l, :, D] = np.sqrt(mu / 10) * np.abs(np.sin(qq))
        Z[l, :, D - 2:D] = R * e[l]
        Z[l, :, 2 * D - 1:2 * D + 1] = Xo[l] + cum[:, None] * dX[l]
    print(f"N0={N0} arcs, ns={ns} steps per arc, unknowns {N0*ns*nz}, dele={dele:.3e}", flush=True)
    with Pool(nproc, initializer=init, initargs=(geo, ms)) as pool:
        for it in range(30):
            t0 = time.time()
            out = pool.map(arc, [(Z[l], T[l], 0, None, None, None) for l in range(N0)], chunksize=8)
            rF = max(o[0] for o in out)
            # global system; unknown order: tau_0, (xi_1,tau_1), ..., (xi_{N0-1},tau_{N0-1})
            nb = D + 1
            NN = 1 + nb * (N0 - 1)
            KL = KU = 2 * nb
            ab = np.zeros((KL + KU + 1, NN)); rhs = np.zeros(NN)
            H0, G0 = G.ev(Z[:1, 0], False)

            def add(r, c, v):
                ab[KU + r - c, c] += v
            offx = lambda l: 1 + nb * (l - 1)  # xi_l
            offt = lambda l: 0 if l == 0 else 1 + nb * (l - 1) + D
            s0, s1 = out[0][1], out[0][2]
            gp = G0[0, :d]
            rhs[0] = -(H0[0] - R * R / 2) - gp @ s0[:, 0]
            add(0, 0, gp @ s0[:, 1])
            if N0 > 1:
                for j in range(D):
                    add(0, offx(1) + j, gp @ s0[:, 2 + D + j])
            jump = 0.0
            for l in range(1, N0):
                Am, Ap = out[l - 1][2], out[l][1]  # end of arc l-1, start of arc l
                pm, pp = Z[l - 1, -1, :d], Z[l, 0, :d]
                jump = max(jump, np.abs(pm - pp).max())
                r0 = 1 + nb * (l - 1)
                # pm + Am.(..) - pp - Ap.(..) = 0
                rh = pp - pm + Ap[:, 0] - Am[:, 0]
                for a in range(d):
                    r = r0 + a
                    rhs[r] = rh[a]
                    add(r, offt(l - 1), Am[a, 1]); add(r, offt(l), -Ap[a, 1])
                    for j in range(D):
                        if l - 1 >= 1:
                            add(r, offx(l - 1) + j, Am[a, 2 + j])
                        add(r, offx(l) + j, Am[a, 2 + D + j] - Ap[a, 2 + j])
                        if l + 1 <= N0 - 1:
                            add(r, offx(l + 1) + j, -Ap[a, 2 + D + j])
            res = max(rF, jump, abs(H0[0] - R * R / 2))
            print(f"  it {it}: defect of the steps {rF:.2e}, jump of p at the sections {jump:.2e}  ({time.time()-t0:.0f} s)", flush=True)
            if rF < tol and jump < 1e-12:
                break
            sol = solve_banded((KL, KU), ab, rhs)
            dxi = np.zeros((N0 + 1, D)); dtau = np.zeros(N0)
            dtau[0] = sol[0]
            for l in range(1, N0):
                dxi[l] = sol[offx(l):offx(l) + D]; dtau[l] = sol[offt(l)]
            upd = pool.map(arc, [(Z[l], T[l], 1, dxi[l], dxi[l + 1], dtau[l]) for l in range(N0)], chunksize=8)
            mx = max(max(np.abs(u[:, :2 * D - 1]).max(), np.abs(u[:, -1]).max()) for u in upd)
            st = min(1.0, 0.3 / max(mx, 1e-300))
            for l in range(N0):
                Z[l] += st * upd[l]
                T[l] *= 1 + st * dtau[l]
        else:
            print("NO CONVERGENCE")
    return G, Z, T, Xo, e, Mx, ms


def report(G, Z, T, Xo, e, Mx, ms):
    D = G.D; N0, n1, nz = Z.shape
    cr = np.concatenate([Z[:, 0], Z[-1:, -1]])
    phi = (cr[:, 2 * D - 1:2 * D + 1] - Xo) @ Mx.T
    mid = Z[:, n1 // 2]
    ang = np.unwrap(np.arctan2(mid[:, D - 1], mid[:, D - 2]))
    J4 = 1 + mid[:, :D] @ G.C[1]
    Hmax = 0; Jmin, Jmax = 9, 0; Qmax = 0; pV = 0; mono = True; dev = 0
    for l in range(N0):
        H, _ = G.ev(Z[l], False)
        Hmax = max(Hmax, np.abs(H - R * R / 2).max())
        J = (G.J0 + Z[l][:, :D] @ G.C.T) / G.J0
        Jmin, Jmax = min(Jmin, J.min()), max(Jmax, J.max())
        Qmax = max(Qmax, np.linalg.norm(Z[l][:, D + 1:2 * D - 1], axis=1).max())
        pV = max(pV, np.linalg.norm(Z[l][:, :D - 2], axis=1).max())
        dev = max(dev, np.linalg.norm(Z[l][:, D - 2:D] - R * e[l], axis=1).max())
        mono &= bool((np.diff(Z[l][:, -1]) > -1e-9).all())
    print("crossings: max|phi_a| = %.3f (gate 1), max Theta = %.4f (Step 1: < 0.1), max|Q| at the crossings %.1e, on the orbit %.1e" % (
        np.abs(phi).max(), (2 - np.cos(phi).sum(1)).max(), np.linalg.norm(cr[:, D + 1:2 * D - 1], axis=1).max(), Qmax))
    print("angle of p_U: %.6f -> %.6f;  J_4: %.6f -> %.6f (difference %.6f; the note: 2R*0.68=0.085);  monotone turning: %s" % (
        ang[0], ang[-1], J4[0], J4[-1], J4[0] - J4[-1], bool((np.diff(ang) > 0).all())))
    print("max|H-E|/E = %.1e, max|p_V| = %.1e, max|p_U-Re_l| = %.1e, J/J0 in [%.4f, %.4f], q monotone: %s, total slow time %.3e" % (
        Hmax / (R * R / 2), pV, dev, Jmin, Jmax, mono, T.sum()))


if __name__ == "__main__":
    N0 = int(sys.argv[1]); th0 = float(sys.argv[2]); thtot = float(sys.argv[3])
    eps0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.2
    t0 = time.time()
    out = main(N0, th0, thtot, 2e-4, eps0, 1e-4, 2e5)
    report(*out)
    print("wall time %.0f s" % (time.time() - t0))
    if N0 > 500:
        G_, Z, T, Xo, e, Mx, ms = out
        np.savez_compressed("true_chain_big.npz", sections=np.concatenate([Z[:, 0], Z[-1:, -1]]), mids=Z[:, Z.shape[1] // 2], T=T, Xo=Xo, e=e)
