"""Lemma 7.6: (1) the identities used in the paper and in the second derivation, on random conformal matrices;
(2) (7.9), (7.10) on random boxes images; (3) a brute-force look at the statement for small families.
Floating point; an illustration, not a proof."""
import itertools
import numpy as np

rng = np.random.default_rng(7)


def rconf(d, lo=0.5, hi=2.0):
    q, r = np.linalg.qr(rng.normal(size=(d, d)))
    q = q @ np.diag(np.sign(np.diag(r)))
    if rng.random() < 0.5:
        q[:, 0] *= -1
    return rng.uniform(lo, hi) * q


# (1) product formula P_S = W prod_{j in S, increasing} htilde_j and inclusion-exclusion
worst = 0.0
for d in (1, 2, 3, 4):
    for ell in (1, 2, 3, 4, 5):
        x0 = [rconf(d) for _ in range(ell)]
        x1 = [rconf(d) for _ in range(ell)]
        Y = [np.eye(d)]
        for j in range(ell - 1, 0, -1):
            Y.insert(0, x0[j] @ Y[0])            # Y[j-1] = x_{j+1}...x_ell (paper numbering j)
        W = x0[0] @ Y[0]
        ht = [np.linalg.inv(Y[j]) @ np.linalg.inv(x0[j]) @ x1[j] @ Y[j] for j in range(ell)]
        for S in itertools.product((0, 1), repeat=ell):
            P = np.eye(d)
            for j in range(ell):
                P = P @ (x1[j] if S[j] else x0[j])
            Q = W.copy()
            for j in range(ell):
                if S[j]:
                    Q = Q @ ht[j]
            worst = max(worst, np.abs(P - Q).max() / np.abs(P).max())
            # inclusion-exclusion
            D = W.copy()
            for j in range(ell):
                if S[j]:
                    D = D @ (np.eye(d) - ht[j])
            E = np.zeros((d, d))
            idx = [j for j in range(ell) if S[j]]
            for sub in itertools.product((0, 1), repeat=len(idx)):
                P = np.eye(d)
                on = {idx[a] for a in range(len(idx)) if sub[a]}
                for j in range(ell):
                    P = P @ (x1[j] if j in on else x0[j])
                E += (-1) ** sum(sub) * P
            worst = max(worst, np.abs(D - E).max() / max(1, np.abs(E).max()))
        # norms: |1-||ht_j||| = | ||x1||/||x0|| - 1 |, |det(1-h)| >= |1-||h|||^d
        for j in range(ell):
            nh = np.linalg.norm(ht[j], 2)
            worst = max(worst, abs(nh - np.linalg.norm(x1[j], 2) / np.linalg.norm(x0[j], 2)))
            assert abs(np.linalg.det(np.eye(d) - ht[j])) >= abs(1 - nh) ** d * (1 - 1e-9)
print("identities of the second derivation, worst relative error:", worst)

# transposition formulas in Step 2 of the paper: <zeta, x1...xl u> = <G(s) zeta, Y(t) u>
d, ell, i = 3, 5, 2
xs = [rconf(d) for _ in range(ell)]
P = np.linalg.multi_dot(xs)
G = np.linalg.multi_dot(xs[:i]).T
Yt = np.linalg.multi_dot(xs[i:])
z, u = rng.normal(size=d), rng.normal(size=d)
print("transposition:", abs(z @ P @ u - (G @ z) @ (Yt @ u)))

# (3) small families in d = 1, 2: probability of (7.11) with the best form b (taken from one of the values) against probability of the conclusion
for d, vals, M, name in (
    (1, 40, 1e3, "scalars, d=1"),
    (2, 12, 1e3, "scalars, d=2"),
    (2, 12, 1e3, "similarities 1+is, d=2"),
):
    if name.startswith("scalars"):
        mats = [np.eye(d) * t for t in np.linspace(1, 2, vals)]
    else:
        mats = [np.array([[1, -s], [s, 1]]) for s in np.linspace(0, 1, vals)]
    ell = 3
    best = 0
    prods = [np.linalg.multi_dot(c) for c in itertools.product(mats, repeat=ell)]
    prods = np.array(prods)
    for r in (1.0, 1e-1, 1e-2, 1e-3):
        for s in (1.0, 1e-1, 1e-2, 1e-3):
            # boxes [-r,r] x [-1/M,1/M] ... and [-s,s] x ...
            e = np.array([r] + [1 / M] * (d - 1))
            f = np.array([s] + [1 / M] * (d - 1))
            T = prods * e[None, :, None] * f[None, None, :]
            nrm = np.abs(T).sum(axis=(1, 2))
            thr = 1 / M
            # largest ball in the norm: test centres at the values
            cnt = 0
            for c in range(0, len(T), max(1, len(T) // 200)):
                cnt = max(cnt, np.mean(np.abs(T - T[c]).sum(axis=(1, 2)) <= thr * 2))
            print(f"{name}: r={r:g}, s={s:g}: P(close to a fixed form) = {cnt:.3f}, "
                  f"P(|X|_BB <= 10/M) = {np.mean(nrm <= 10*thr):.3f}, min |X|_BB M = {nrm.min()*M:.2f}")
