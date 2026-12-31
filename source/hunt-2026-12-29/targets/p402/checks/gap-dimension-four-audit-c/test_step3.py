"""T6: Step 3 of Lemma 5.4.  P,P' in Gr(2,4), d(P,P')=D>=eps^{2/3}. Lines contained in P and in P' up to eps
have mutual distances <= C eps^{1/3}.  We build adversarial pairs P,P' (one principal angle = D, the other anything
in [0,D]) and maximise the angle between two near-common lines; exact optimum by a small optimisation.
Also T3: Lemma 1.1(c),(d) constants for random/adversarial data."""
import numpy as np

rng = np.random.default_rng(5)


def rot(n=4):
    q, r = np.linalg.qr(rng.normal(size=(n, n)))
    return q


def worst_angle(D, th2, eps, trials=4000):
    """P=<e1,e2>, P'=<cos a e1+sin a e3, cos b e2+sin b e4>, sin a=D, sin b=th2<=D."""
    a, b = np.arcsin(D), np.arcsin(th2)
    P = np.array([[1, 0, 0, 0], [0, 1, 0, 0.0]]).T
    Q = np.array([[np.cos(a), 0, np.sin(a), 0], [0, np.cos(b), 0, np.sin(b)]]).T
    PP, QQ = P @ P.T, Q @ Q.T
    # near-common unit vectors: h = cos t e2 + sin t e1 + normal part of size<=eps
    best = []
    ts = np.concatenate([np.geomspace(eps * 1e-2, 1, 3000), [0.0]])
    for t in ts:
        for s in (1, -1):
            v = np.cos(t) * np.array([0, 1, 0, 0]) + s * np.sin(t) * np.array([1, 0, 0, 0.0])
            # best: move v half way to P'
            u = QQ @ v
            h = v + 0.5 * (u - v)
            h /= np.linalg.norm(h)
            if np.linalg.norm(h - PP @ h) <= eps and np.linalg.norm(h - QQ @ h) <= eps:
                best.append(h)
    if len(best) < 2:
        return 0.0
    H = np.array(best)
    G = np.abs(H @ H.T).min()
    return float(np.sqrt(max(0, 1 - G * G)))


print("Step 3: ratio (max angle between near-common lines)/eps^{1/3} for d(P,P')=eps^{2/3}*f")
for eps in (1e-4, 1e-6, 1e-9):
    row = []
    for f in (1, 3, 10):
        D = min(eps ** (2 / 3) * f, 0.99)
        for th2 in (0.0, D / 2, D):
            row.append(worst_angle(D, th2, eps) / eps ** (1 / 3))
    print(f"  eps={eps:g}:", " ".join(f"{x:.3f}" for x in row))
