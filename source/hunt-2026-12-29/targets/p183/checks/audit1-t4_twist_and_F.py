"""Numerical illustrations (not proofs):
(1) decay of the twisted averages T_zeta^n F (Proposition 3.2),
(2) the claim F_kappa(w) <= C (U+1) M^2 M_kappa(w) of Lemma 5.2 (gamma): F_kappa stays O(1) while exp(+u) -> infinity,
(3) E exp(-u(g h^{-1})) <= C e^{-u(g)} F, transport inequality used in (delta)."""
import numpy as np
rng = np.random.default_rng(11)
PI = np.pi


def letters(E, lam):
    return [np.array([[E - lam * v, -1.0], [1.0, 0.0]]) for v in (1.0, -1.0)]


def twist(E, lam, zeta, n=2**13, steps=(20, 40, 80, 160, 320, 640)):
    x = np.arange(n) * PI / n
    data = []
    for A in letters(E, lam):
        v = A @ np.stack([np.cos(x), np.sin(x)])
        r = np.hypot(*v)
        y = np.arctan2(v[1], v[0]) % PI
        s = y / (PI / n)
        i = np.floor(s).astype(int)
        u = s - i
        w = np.stack([-u * (u - 1) * (u - 2) / 6, (u + 1) * (u - 1) * (u - 2) / 2,
                      -(u + 1) * u * (u - 2) / 2, (u + 1) * u * (u - 1) / 6])
        idx = np.stack([(i - 1) % n, i % n, (i + 1) % n, (i + 2) % n])
        data.append((np.exp(1j * zeta * np.log(r)), w, idx))
    best = np.zeros(len(steps))
    for F0 in (np.ones(n), np.cos(2 * x), np.exp(4j * x), np.abs(np.sin(x)) ** 1.0,
               sum(rng.normal() * np.exp(2j * k * x) / (1 + k * k) for k in range(-12, 13))):
        F = F0.astype(complex) / np.abs(F0).max()
        k = 0
        for t in range(1, steps[-1] + 1):
            F = sum(0.5 * ph * (w * F[idx]).sum(0) for ph, w, idx in data)
            if t == steps[k]:
                best[k] = max(best[k], np.abs(F).max())
                k += 1
    return best


def words(E, lam, s, m):
    """m samples of h = (A_{v_1}...A_{v_s})^t ; returns depth u and direction y_h"""
    H = np.tile(np.eye(2), (m, 1, 1))
    lg = np.zeros(m)
    A = np.stack(letters(E, lam))
    for _ in range(s):
        H = H @ A[rng.integers(0, 2, m)]
        nn = np.abs(H).max(axis=(1, 2))
        H /= nn[:, None, None]
        lg += np.log(nn)
    H = np.swapaxes(H, 1, 2)
    U, S, _ = np.linalg.svd(H)
    return 2 * (np.log(S[:, 0]) + lg), np.arctan2(U[:, 1, 0], U[:, 0, 0]) % PI


if __name__ == "__main__":
    print("(1) sup over 5 test functions of |T_zeta^n F| for n=20,40,80,160,320,640")
    for lam, E in ((0.5, 0.7), (0.5, 0.0), (0.3, 1.9), (0.3, 2.2)):
        for z in (3, 10, 30, 100, 300):
            print(f"  lam={lam} E={E} zeta={z}: ", " ".join(f"{q:.1e}" for q in twist(E, lam, z)))
    print("(2) E[ e^{-u}/(d(w,y_h)^2+kappa^2+e^{-2u}) ] for h=(A_1...A_s)^t, maximum over 40 directions w; kappa=1e-6")
    for lam, E in ((0.5, 0.7), (0.5, 0.0), (0.3, 1.9), (0.3, 2.2)):
        for s in (50, 100, 200, 400):
            u, y = words(E, lam, s, 400000)
            ws = np.linspace(0, PI, 40, endpoint=False)
            val = []
            for w in ws:
                d = np.sin(y - w)
                val.append(np.mean(np.exp(-u) / (d ** 2 + 1e-12 + np.exp(-2 * u))))
            print(f"  lam={lam} E={E} s={s}: mean depth {u.mean():6.2f}, E e^(+u) {np.exp(np.minimum(u,600)).mean():9.2e}, "
                  f"max_w F = {max(val):.2f}, mean_w F = {np.mean(val):.2f}")
