"""(i) F = det T/det That = det S1, block bounds; (ii) random/adversarial test of Lemma 8.1.  Own code."""
import numpy as np
from cross import *
rng = np.random.default_rng(5)

c = Crossing(10, 0.2137, 1, 9, {0: 0.9, 1: -0.5, -1: 0.4}, 6)
r = c.split(1e-2)
E = 1e-8
worst = 0
for u in np.concatenate([rng.uniform(-3e-7, 3e-7, 40), rng.uniform(-0.03, 0.03, 20)]):
    T = c.T(u) - E * np.eye(c.N1**2); T = (T + T.T) / 2
    Th = c.Qh.T @ T @ c.Qh
    Y = c.Q1.T @ T @ c.Qh
    S1 = c.Q1.T @ T @ c.Q1 - Y @ np.linalg.solve(Th, Y.T)
    sT, lT = slogdet(T); sh, lh = slogdet(Th); s1, l1 = slogdet(S1)
    err = abs(lT - lh - l1) + abs(sT - sh * s1)
    invT = np.linalg.norm(inv(T), 2); invh = np.linalg.norm(inv(Th), 2); inv1 = np.linalg.norm(inv(S1), 2)
    ratio = invT / ((1 + invh)**2 * (1 + inv1))
    worst = max(worst, ratio)
    assert err < 1e-6, (u, err)
print('F = det S1 ok, max ||T^-1||/((1+||That^-1||)^2(1+||S1^-1||)) = %.3f' % worst, ' ||S1^-1 - P1 T^-1 P1|| check:',
      np.abs(inv(S1) - (c.Q1.T @ inv(T) @ c.Q1)).max())

# Lemma 8.1: rho=1, u*=1/64.  f,g with real zeros, defect n; extra zeros of f anywhere in D(0,1) and outside
def lemma81_trial(P, n, extra, mult):
    us = 1 / 64
    pi = np.sort(rng.uniform(-us, us, P))
    if mult: pi = np.sort(np.repeat(pi[: max(1, P // 3)], 3)[:P])
    P = len(pi)
    # zeros of f: zeta_i in [pi_i, pi_{i+n}], i <= P-n (then (8.1) holds with defect n)
    mode = rng.choice(['unif', 'end', 'start', 'cluster'])
    z = []
    for i in range(P - n):
        lo_, hi_ = pi[i], pi[i + n]
        t = {'unif': rng.random(), 'end': 1 - 10.0**rng.uniform(-12, -1), 'start': 10.0**rng.uniform(-12, -1), 'cluster': 0.5}[mode]
        z.append(lo_ + t * (hi_ - lo_))
    zf = np.array(z)
    ex = (rng.uniform(-1, 1, extra) + 1j * rng.uniform(-1, 1, extra)) * 0.9
    # verify (8.1) for all intervals between poles
    ok = True
    for i in range(P):
        for j in range(i, P):
            if (zf >= pi[i]).sum() - (zf > pi[j]).sum() < (j - i + 1) - n: ok = False
    if not ok: return None
    logF = lambda u: np.log(np.abs(np.prod(u[:, None] - zf[None, :], 1))) + np.log(np.abs(np.prod(u[:, None] - ex[None, :], 1))) \
        - np.log(np.abs(np.prod(u[:, None] - pi[None, :], 1)))
    th = np.linspace(0, 2 * np.pi, 720)
    top = logF(0.5 * np.exp(1j * th)).max()
    u1 = np.concatenate([np.linspace(1 / 32, 1 / 16, 400), -np.linspace(1 / 32, 1 / 16, 400)])
    u1c = np.concatenate([r_ * np.exp(1j * th) for r_ in (1 / 32, 3 / 64, 1 / 16)])
    best = max(logF(u1).max(), logF(u1c).max())
    # normalise F -> F e^{-a} so that Xi is minimal: top-a <= Xi, best-a >= -Xi
    a = (top + best) / 2; Xi = max(1.0, (top - best) / 2)
    ug = np.concatenate([np.linspace(-1 / 16, 1 / 16, 400001), pi + np.sign(rng.normal(size=P)) * 10.0**rng.uniform(-14, -3, P)])
    lf = logF(ug) - a
    ug0 = np.linspace(-1 / 16, 1 / 16, 400001)
    lf0 = lf[:400001]
    out = []
    for K in (1, 2, 4, 8):
        meas = (lf0 < -200 * K * (Xi + n + 1)).mean() / 8
        bound = (n + 2) * np.exp(-K)
        out.append(meas / bound)
    # smallest constant c such that measure({log|F|< -c K (Xi+n+1)}) <= (n+2)e^{-K} for K in 1..8
    cs = []
    for K in (1, 2, 4, 6, 8):
        q = np.quantile(lf0, min(1, (n + 2) * np.exp(-K) * 8))
        cs.append(-q / (K * (Xi + n + 1)))
    return max(out), max(cs), Xi

mx = (0, 0, None); viol = 0; cnt = 0
for trial in range(400):
    P = int(rng.integers(1, 60)); n = int(rng.integers(1, 6)); extra = int(rng.integers(0, 6)); mult = rng.random() < 0.3
    res = lemma81_trial(P, n, extra, mult)
    if res is None: continue
    cnt += 1; viol = max(viol, res[0])
    if res[1] > mx[1]: mx = (res[0], res[1], (P, n, extra, mult, round(res[2], 2)))
print('Lemma 8.1:', cnt, 'admissible trials, max measure/bound with the constant 200:', viol, ' largest needed constant in exp(-c K(Xi+n+1)): %.2f' % mx[1], mx[2])
