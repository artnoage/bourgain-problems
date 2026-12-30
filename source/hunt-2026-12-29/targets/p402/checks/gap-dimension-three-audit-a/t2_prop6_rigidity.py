"""Audit A, test 2: Step 3 of Proposition 6 as an optimisation problem.
For a map c (lambda_c = sig) and points u0,u1,u2,s0,s1,s2,v',u3 with all separations >= h we minimise the
'rank one defect' eps of the two relations
 (I)  |z_k-s_j|^2 = F_j G_k (1+eps),  z_k=c(u_k) (k<3), z_3=u_3
 (II) |u_i-v|^2/|u_i-v'|^2 = const (1+eps),  v=c^{-1}(s_0).
Prediction of the second derivation: min eps >= c(h)*sig for sig -> 0 (and this is attained up to the constant);
the proposition works with eps=rho=sig^4, so there is a contradiction for small sig. """
import numpy as np, sys
from scipy.optimize import least_squares
from multiprocessing import Pool


def J(v): return v / np.dot(v, v)


def rot(w, sgn):
    q, _ = np.linalg.qr(w.reshape(3, 3)); 
    if np.sign(np.linalg.det(q)) != sgn: q = q.copy(); q[:, 0] *= -1
    return q


def unpack(x): return x[:9], x[9:].reshape(-1, 3)


def geom(x, sig, sgn):
    w, P = unpack(x); O = rot(w, sgn)
    pc, qc, u0, u1, u2, s0, s1, s2, vp, u3 = P
    u = np.array([u0, u1, u2]); s = np.array([s0, s1, s2])
    z = np.array([pc + sig * O @ J(ui - qc) for ui in u] + [u3])
    v = qc + sig * O.T @ J(s0 - pc)
    return pc, qc, u, s, vp, u3, z, v


def seps(x, sig, sgn):
    pc, qc, u, s, vp, u3, z, v = geom(x, sig, sgn); d = np.linalg.norm
    L = [d(u[0] - u[1]), d(u[0] - u[2]), d(u[1] - u[2]), d(s[0] - s[1]), d(s[0] - s[2]), d(s[1] - s[2]), d(v - vp), d(u3 - pc), d(s[0] - pc)]
    L += [d(ui - qc) for ui in u] + [d(ui - v) for ui in u] + [d(ui - vp) for ui in u] + [d(a - b) for a in z for b in s]
    return np.array(L)


def defect(x, sig, sgn):
    pc, qc, u, s, vp, u3, z, v = geom(x, sig, sgn)
    M = np.log(((z[:, None, :] - s[None, :, :]) ** 2).sum(-1))
    R1 = M - M.mean(0, keepdims=True) - M.mean(1, keepdims=True) + M.mean()
    a = np.log(((u - v) ** 2).sum(-1)) - np.log(((u - vp) ** 2).sum(-1))
    return np.concatenate([R1.ravel(), a - a.mean()])


def run(args):
    seed, sig, h, sgn, RR = args; rng = np.random.default_rng(seed)
    x0 = rng.normal(size=39); x0[9:] *= 0.6*RR
    def res(x, W):
        e = defect(x, sig, sgn) / sig
        s = np.maximum(0, h * 1.02 - seps(x, sig, sgn)) * W
        P = unpack(x)[1]; r = np.maximum(0, np.linalg.norm(P, axis=1) - RR) * W
        return np.concatenate([e, s, r])
    x = x0
    try:
        for W in (10, 100, 1e4):
            x = least_squares(res, x, args=(W,), max_nfev=250).x
    except Exception: return np.inf, None
    if seps(x, sig, sgn).min() < h * 0.99 or np.linalg.norm(unpack(x)[1], axis=1).max() > 1.01*RR: return np.inf, None
    return np.abs(defect(x, sig, sgn)).max(), x


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    with Pool(8) as pool:
        for h, RR in ((0.9, 1.0), (0.7, 1.0), (0.5, 1.0)):
            for sig in (1e-1, 1e-2, 1e-3, 1e-4):
                out = pool.map(run, [(1000 * k + 7, sig, h, 1 if k % 2 else -1, RR) for k in range(n)])
                v = sorted(o[0] for o in out if np.isfinite(o[0]))
                print(f'R={RR} h={h} sigma={sig:g}: feasible {len(v)}/{n}; min defect {v[0]:.3e}, min defect/sigma = {v[0]/sig:.4f}; median/sigma {v[len(v)//2]/sig:.3f}', flush=True)
