"""Version 10, Lemma 7.1(a): for computed tori with 3 modes run through all B in GL(3,Z) with entries in {-2,...,2} (l* = B l) and test which
new angle coordinates have the property (7.1):
   for j=1,2,3 the largest |q^_{j,l'}| over the l' with supp l' not in {1..j-1} is attained at l' = -e_j only   (q^_{j,Bl} = q_{j,l} up to a phase).
The lemma says: only B = 1.  For comparison the property with the OLD index set {l'_j != 0} is tested as well.
Finite enumeration in floating point: evidence for the correctness of the statement, not a proof."""
import warnings
import itertools
import numpy as np
warnings.filterwarnings('ignore')
exec(open('check_torus.py').read().split("for N, I, mu, n in [")[0])

r = np.array(list(itertools.product(range(-2, 3), repeat=9)), dtype=np.int64).reshape(-1, 3, 3)
det = (r[:, 0, 0]*(r[:, 1, 1]*r[:, 2, 2]-r[:, 1, 2]*r[:, 2, 1]) - r[:, 0, 1]*(r[:, 1, 0]*r[:, 2, 2]-r[:, 1, 2]*r[:, 2, 0])
       + r[:, 0, 2]*(r[:, 1, 0]*r[:, 2, 1]-r[:, 1, 1]*r[:, 2, 0]))
Bs = r[np.abs(det) == 1]
print("matrices in GL(3,Z) with entries in {-2..2}:", len(Bs))
ident = np.eye(3, dtype=np.int64)


def survivors(qh, L, new, chunk=4000):
    ls = np.stack([L[i].ravel() for i in range(3)])              # 3 x G
    good = np.ones(len(Bs), bool)
    for j in range(3):
        d = np.abs(qh[j]).ravel()
        order = np.argsort(-d)
        order = order[d[order] > 1e-17]
        lo = ls[:, order]
        target = np.zeros(3, dtype=np.int64)
        target[j] = -1
        idx = np.nonzero(good)[0]
        for s in range(0, len(idx), chunk):
            ii = idx[s:s+chunk]
            im = Bs[ii] @ lo                                     # nB x 3 x G
            inside = (im[:, j:, :] != 0).any(axis=1) if new else im[:, j, :] != 0
            has = inside.any(axis=1)
            first = inside.argmax(axis=1)
            hit = (im[np.arange(len(ii)), :, first] == target).all(axis=1)
            good[ii] &= has & hit
    return Bs[good]


for tau in (0.1, 0.9):
    for I in ([1.0, 1e-3, 1e-6], [1.0, 1e-4, 1e-12], [1.0, 0.7, 0.5]):
        for mu in (1e-3, 1e-4):
            lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(3, I, mu, 12, tau=tau, iters=150)
            tag = f"tau={tau} I={I} mu={mu:.0e}"
            if not (np.isfinite(err) and err < 1e-12):
                print(f"{tag}: iteration not converged ({err:.1e})")
                continue
            n1 = survivors(qh, L, True)
            n0 = survivors(qh, L, False)
            only = len(n1) == 1 and (n1[0] == ident).all()
            print(f"{tag}: new condition (7.1): {len(n1)} matrix/matrices, only the identity: {only};  old index set l_j != 0: {len(n0)} matrices",
                  "" if len(n0) == 1 else "e.g. columns (images of e_1,e_2,e_3) " + str([b.T.tolist() for b in n0 if not (b == ident).all()][:2]))
